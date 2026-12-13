# 0x3bdo Academy — Setup Guide

The Academy front-end is 100% static (it ships with the blog on GitHub Pages).
Accounts, synced progress and certificates are powered by **Firebase**
(Auth + Firestore). Firebase has a generous free tier that is more than enough
for a blog.

You only need to do this **once**. Until it's done, the blog still works:
readers can track progress on their own device (saved in the browser), they
just can't sign in or download a certificate.

---

## 1. Create the Firebase project

1. Go to <https://console.firebase.google.com> and **Add project**
   (name it e.g. `0x3bdo-academy`). Google Analytics is optional.
2. Inside the project, click the **Web** icon (`</>`) to **Add a web app**.
   Give it a nickname; you do **not** need Firebase Hosting.
3. Firebase shows you a `firebaseConfig` object. Copy those values.

## 2. Paste the config into the blog

Edit **`assets/js/academy/firebase-config.js`** and fill in the values:

```js
export const firebaseConfig = {
  apiKey: "AIza……",
  authDomain: "0x3bdo-academy.firebaseapp.com",
  projectId: "0x3bdo-academy",
  storageBucket: "0x3bdo-academy.appspot.com",
  messagingSenderId: "0000000000",
  appId: "1:0000000000:web:abcdef……"
};
```

> These values are **public by design** — Firebase web config is not a secret.
> Your data is protected by the Firestore rules in step 5, not by hiding this.
> Never put an admin / service-account key here.

While you're in that file, set your name under the seal:

```js
export const BRAND = {
  …,
  signatory: "0x3bdo",                     // ← your name as it should sign the cert
  signatoryTitle: "Author — 0x3bdo Security"
};
```

## 3. Turn on the sign-in methods

Firebase Console → **Build → Authentication → Get started → Sign-in method**,
then enable:

- **Email/Password**
- **Google** (one click)
- **GitHub** — you'll need an OAuth app:
  1. GitHub → *Settings → Developer settings → OAuth Apps → New OAuth App*.
  2. **Authorization callback URL** = the one Firebase shows on the GitHub
     provider screen (looks like
     `https://0x3bdo-academy.firebaseapp.com/__/auth/handler`).
  3. Copy the GitHub **Client ID** and **Client secret** back into Firebase.

## 4. Authorize your domain

Authentication → **Settings → Authorized domains → Add domain**:

```
3bdo-fathi.github.io
```

(Keep `localhost` too if you test locally.)

## 5. Create Firestore and deploy the rules

1. Build → **Firestore Database → Create database → Production mode**.
   Pick a region close to you (e.g. `eur3` / `europe-west`).
2. Deploy the security rules from **`firestore.rules`** (in the repo root).

   **Easiest (console):** Firestore → **Rules** tab → paste the full contents
   of `firestore.rules` → **Publish**.

   **Or with the CLI:**
   ```bash
   npm i -g firebase-tools
   firebase login
   firebase use 0x3bdo-academy
   firebase deploy --only firestore:rules
   ```

These rules guarantee:
- each user only sees their own profile & progress;
- a certificate can be created **only** by its owner and **only** after that
  user's progress for the course hits **100%** (checked server-side);
- certificates are publicly readable (for the verify page) but can never be
  edited or deleted.

## 6. Commit & deploy

Commit the edited `firebase-config.js` and push. GitHub Pages rebuilds, and the
Academy is live:

- Dashboard & sign-in: `/academy/`
- Verify a certificate: `/academy/verify/?id=0X3-XXXX-XXXX`
- Every multi-part course post shows a progress widget at the bottom.

---

## How it fits together

```
Reader's browser (static JS)         Firebase
┌───────────────────────────┐        ┌──────────────────────────────┐
│ ui-progress.js  (in posts) │──auth──▶│ Authentication (Email/Google/│
│ academy.html    (dashboard)│         │                 GitHub)      │
│ certificate.js  (PDF/PNG)  │──data──▶│ Firestore                    │
│ verify.html     (public)   │         │  users/{uid}/progress/{course}│
└───────────────────────────┘         │  certificates/{certId} (public)│
                                       └──────────────────────────────┘
```

- **Course list** is generated automatically from your posts into
  `/assets/data/courses.json` (grouped by the `series:` front-matter field) —
  no manual editing, new posts appear on their own.
- **Progress** is honour-based: the reader marks each part complete. Signed-in
  progress is stored per user in Firestore; signed-out progress lives in the
  browser and is merged into the account on first sign-in.
- **Certificates** carry a unique ID, the blog name, your seal and signature,
  and are verifiable by anyone at `/academy/verify/`.

## Notes on scope

These are **non-accredited, educational** completion certificates for this
blog's own courses — a record that someone read the material here. They are
intentionally *not* modelled on, and must not be confused with, any real-world
certification (vendor or commercial). That's by design.
