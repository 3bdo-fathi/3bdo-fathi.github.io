# Academy back-end (PocketBase)

Self-hosted API for the 0x3bdo Academy. The blog stays on GitHub Pages; this
runs on your own VPS and handles accounts, reading progress and certificates.

## Files

| File                 | Purpose                                            |
|----------------------|----------------------------------------------------|
| `firewall.sh`        | ufw: allow SSH + 80 + 443, deny the rest.          |
| `install.sh`         | One-shot installer: PocketBase + Caddy + systemd.  |
| `pocketbase.service` | systemd unit (PocketBase on `127.0.0.1:8090`).     |
| `Caddyfile`          | Reverse proxy + automatic HTTPS for the API domain.|
| `backup.sh`          | Daily pb_data snapshot (+ rotation, optional rclone).|

## Quick start

```bash
# on a fresh Ubuntu/Debian VPS, as root:
sudo bash firewall.sh                                   # SSH + 80 + 443
sudo API_DOMAIN=api.your-domain.com bash install.sh     # PocketBase + Caddy + HTTPS
```

(Point an `A` record for `api.your-domain.com` at the server first — see
[`/academy/SETUP.md`](../academy/SETUP.md) §1.)

Then open `https://api.your-domain.com/_/`, create the admin account, and set
up the collections + OAuth providers.

**Full step-by-step (collections, fields, API rules, OAuth, backups) is in
[`/academy/SETUP.md`](../academy/SETUP.md).**

## Notes

- PocketBase listens only on localhost; Caddy terminates TLS in front of it.
- Data (SQLite + uploads) lives in `/opt/pocketbase/pb_data` — back this up.
- CORS: PocketBase uses token auth (not cookies), so the static blog on
  `3bdo-fathi.github.io` can call this API cross-origin out of the box.
