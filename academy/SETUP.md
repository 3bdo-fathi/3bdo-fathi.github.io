# 0x3bdo Academy — Setup Guide

**Architecture:** the blog stays static on GitHub Pages (fast, free, on a CDN).
Only the **back-end** — accounts, reading progress, certificates — runs on your
own server, powered by [PocketBase](https://pocketbase.io) (a single Go binary
with built-in auth + database + admin UI).

```
Reader's browser (static JS on GitHub Pages)          Your VPS
┌──────────────────────────────────────────┐          ┌─────────────────────────┐
│ ui-progress.js  (widget in every post)     │          │ Caddy  (HTTPS, :443)     │
│ academy.html    (dashboard + login)        │──HTTPS──▶ │   └─▶ PocketBase (:8090) │
│ certificate.js  (PDF/PNG export)           │   API     │        pb_data (SQLite)  │
│ verify.html     (public verification)      │          │   users / progress /     │
└──────────────────────────────────────────┘          │   certificates           │
                                                        └─────────────────────────┘
```

Until the server is up, the blog still works: readers track progress on their
own device (stored in the browser); they just can't sign in or get a
certificate yet.

---

## 1. Get a server + a domain

- A small **VPS** is plenty (1 vCPU / 1 GB RAM — Hetzner, DigitalOcean, Vultr…).
  PocketBase + Caddy use very little. Use **Ubuntu 22.04/24.04 LTS**.
- Pick a subdomain for the API, e.g. **`api.your-domain.com`**.

### DNS records

In your domain registrar / DNS provider, add this record (replace
`SERVER_IP` with your VPS's public IPv4):

| Type | Name / Host | Value        | TTL  | Proxy        |
|------|-------------|--------------|------|--------------|
| A    | `api`       | `SERVER_IP`  | Auto | **DNS only** |

- "Name" is just the subdomain label `api` (some panels want the full
  `api.your-domain.com`).
- If you have IPv6, add an **AAAA** record for `api` → your IPv6 too.
- **Cloudflare users:** set the record to **DNS only** (grey cloud), *not*
  proxied — Caddy needs to obtain its own TLS certificate over ports 80/443.
  You can switch the orange cloud back on later if you want Cloudflare in front.

Verify it has propagated before installing (run from your laptop):

```bash
dig +short api.your-domain.com     # should print your SERVER_IP
```

## 1b. Lock down the firewall

On the server, allow only SSH + web, and enable the firewall:

```bash
sudo bash server/firewall.sh
# non-standard SSH port? -> sudo SSH_PORT=2222 bash server/firewall.sh
```

Keep your current SSH session open and test a fresh login in another terminal
before closing it. (PocketBase's port 8090 is **not** opened — it stays on
localhost behind Caddy.)

## 2. Install PocketBase (one command)

Copy the `server/` folder to the VPS, then:

```bash
sudo API_DOMAIN=api.your-domain.com bash server/install.sh
```

This installs Caddy, downloads PocketBase, runs it as a `systemd` service on
`127.0.0.1:8090`, and puts Caddy in front with **automatic HTTPS**. When it
finishes you'll have `https://api.your-domain.com` live.

> Prefer Docker or a different web server? PocketBase is just one binary —
> `pocketbase serve`. The only requirements are HTTPS and that the URL is
> reachable from the browser.

## 3. Create the admin account

Open **`https://api.your-domain.com/_/`** and create the superuser (admin)
account. This is the PocketBase dashboard where you manage everything.

## 4. Create the two collections

PocketBase already has a built-in **`users`** auth collection — leave it as is
(it stores name, email, and OAuth identities). Add these two:

### `progress`  (type: **Base**)

| Field        | Type     | Notes                              |
|--------------|----------|------------------------------------|
| `user`       | Relation | → `users`, single, **required**, cascade-delete |
| `courseId`   | Text     | required                           |
| `parts`      | JSON     | array of completed part numbers    |
| `total`      | Number   |                                    |
| `completed`  | Number   |                                    |
| `percent`    | Number   | 0–100                              |
| `completedAt`| Text     | ISO date or empty                  |

**API rules** (click the lock on each and paste):

- List / View / Create / Update:
  ```
  @request.auth.id != "" && user = @request.auth.id
  ```
- Delete: leave **locked** (admin only).
- For Create specifically, make sure the record's `user` is the caller:
  ```
  @request.auth.id != "" && @request.data.user = @request.auth.id
  ```

### `certificates`  (type: **Base**)

| Field         | Type     | Notes                               |
|---------------|----------|-------------------------------------|
| `certId`      | Text     | **required**, **Unique** (turn on)  |
| `user`        | Relation | → `users`, single, required         |
| `name`        | Text     | recipient name                      |
| `courseId`    | Text     | required                            |
| `courseTitle` | Text     |                                     |
| `parts`       | Number   |                                     |
| `issuer`      | Text     |                                     |
| `site`        | Text     |                                     |

**API rules:**

- **List / View → public** (unlock and leave the box **empty** = anyone can
  read, so the verify page works for everyone).
- **Create** (owner, and only once they've truly finished the course — this is
  checked against the `progress` collection server-side):
  ```
  @request.auth.id != "" &&
  @request.data.user = @request.auth.id &&
  @collection.progress:p.user ?= @request.auth.id &&
  @collection.progress:p.courseId ?= @request.data.courseId &&
  @collection.progress:p.percent ?= 100
  ```
- **Update / Delete → locked** (admin only) so certificates are tamper-proof.

> The `:p` alias ties all three `progress` conditions to the *same* record, so
> this means: "a certificate can only be created by its owner, and only if that
> same user has a progress row for this course at 100%." A reader can't forge one.

## 5. Turn on sign-in methods

PocketBase dashboard → **Settings → Auth providers**:

- **Email/Password** — on by default.
- **Google** — paste a Google OAuth **Client ID + secret**. In Google Cloud
  Console the **Authorized redirect URI** is:
  `https://api.your-domain.com/api/oauth2-redirect`
- **GitHub** — create a GitHub OAuth App; its **Authorization callback URL** is
  the same: `https://api.your-domain.com/api/oauth2-redirect`.

(Optional) Settings → **Mail** — add SMTP so verification / password-reset
emails actually send. Without it those emails are skipped but login still works.

## 6. Point the blog at the API

Edit **`assets/js/academy/config.js`**:

```js
export const API_URL = "https://api.your-domain.com"; // no trailing slash
```

While there, set your signature under the seal:

```js
export const BRAND = {
  …,
  signatory: "0x3bdo",
  signatoryTitle: "Author — 0x3bdo Security"
};
```

Commit and push. GitHub Pages rebuilds and the Academy is fully live:

- Dashboard / sign-in: `/academy/`
- Verify a certificate: `/academy/verify/?id=0X3-XXXX-XXXX`
- Every multi-part course post shows the progress widget at the bottom.

---

## How it fits together

- **Course list** is generated automatically from your posts into
  `/assets/data/courses.json` (grouped by the `series:` front-matter field).
  New posts join their course on their own — nothing to edit by hand.
- **Progress** is honour-based: the reader marks each part complete. Signed-in
  progress lives in PocketBase per user; signed-out progress lives in the
  browser and merges into the account on first sign-in.
- **Certificates** carry a unique ID, the blog name, your seal and signature,
  and anyone can confirm them at `/academy/verify/`.

## Backups & upkeep

Everything lives in **`/opt/pocketbase/pb_data`** (SQLite + uploaded files).
Pick **one** of these:

**Easiest — PocketBase's built-in backups (no scripts):**
Admin dashboard → **Settings → Backups** → turn on a schedule (e.g. daily).
You can download any snapshot with one click, and optionally point it at S3 /
Cloudflare R2 for off-site copies. For most people this is enough.

**Or — the included daily script (`server/backup.sh`):**
Makes a consistent snapshot, keeps the newest 14, and can push off-site.

```bash
# one-time: install a daily cron job at 03:30
sudo bash server/backup.sh --install-cron

# run one now to test
sudo bash server/backup.sh
```

Off-site copy (recommended — a backup that lives only on the same server isn't
really a backup). Set up [rclone](https://rclone.org) once to a cheap bucket
(Cloudflare R2, Backblaze B2, S3…):

```bash
curl https://rclone.org/install.sh | sudo bash
rclone config                      # create a remote, e.g. named "r2"
# then re-install the cron with the remote so every nightly run uploads too:
sudo RCLONE_REMOTE="r2:academy-backups" bash server/backup.sh --install-cron
```

Snapshots land in `/opt/pocketbase/backups/` and (if set) your rclone remote.
Restore = stop PocketBase, unpack a snapshot's `pb_data` back into place, start.

**Other upkeep**
- Update PocketBase: replace the binary, then `systemctl restart pocketbase`.
- Caddy renews TLS automatically — nothing to do.

## Scope note

These are **non-accredited, educational** completion certificates for this
blog's own courses — a record that someone read the material here. They are
intentionally *not* modelled on, and must not be confused with, any real-world
(vendor or commercial) certification. That's by design.
