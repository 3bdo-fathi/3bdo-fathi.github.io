// ---------------------------------------------------------------------------
// Firebase web configuration for the 0x3bdo Academy.
//
// These values are PUBLIC by design (Firebase web config is not a secret).
// Security is enforced by Firestore Security Rules + Firebase Auth, NOT by
// hiding this config. Do NOT put service-account / admin keys here.
//
// HOW TO FILL:
//   1. Create a Firebase project  -> https://console.firebase.google.com
//   2. Add a Web App, copy its config object, paste the values below.
//   3. Enable Authentication providers: Email/Password, Google, GitHub.
//   4. Create a Firestore database (production mode) and deploy firestore.rules.
//   5. In Auth > Settings > Authorized domains, add: 3bdo-fathi.github.io
//   Full walkthrough: /academy/SETUP.md
// ---------------------------------------------------------------------------

export const firebaseConfig = {
  apiKey: "",
  authDomain: "",
  projectId: "",
  storageBucket: "",
  messagingSenderId: "",
  appId: ""
};

// True only once the config has been filled in. The Academy UI uses this to
// show a friendly "setup needed" message instead of crashing.
export const FIREBASE_READY =
  !!firebaseConfig.apiKey && !!firebaseConfig.projectId && !!firebaseConfig.appId;

// Branding shown on certificates and the verify page.
export const BRAND = {
  site: "0x3bdo Security",
  domain: "3bdo-fathi.github.io",
  issuer: "0x3bdo Security Academy",
  // Set these to your name/title as they should appear under the seal.
  signatory: "0x3bdo",
  signatoryTitle: "Author — 0x3bdo Security"
};
