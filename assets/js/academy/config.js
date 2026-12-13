// ---------------------------------------------------------------------------
// 0x3bdo Academy — front-end config
//
// The Academy back-end is a self-hosted PocketBase instance (Auth + DB) running
// on your own server. The blog itself stays static on GitHub Pages; only this
// URL points the browser at your API.
//
// HOW TO FILL:
//   1. Stand up PocketBase on your server (see /academy/SETUP.md + /server/).
//   2. Put its public HTTPS URL below, e.g. "https://api.your-domain.com".
//      No trailing slash.
//   3. In the PocketBase admin, add this blog's origin to the allowed origins
//      and configure the Google/GitHub OAuth providers.
// ---------------------------------------------------------------------------

export const API_URL = ""; // e.g. "https://api.3bdo-fathi.com"

// True once the API URL is set — the UI shows a friendly "setup needed"
// message instead of failing when this is empty.
export const READY = !!API_URL;

// Branding shown on certificates and the verify page.
export const BRAND = {
  site: "0x3bdo Security",
  domain: "3bdo-fathi.github.io",
  issuer: "0x3bdo Security Academy",
  // Your name/title as they should appear under the seal on the certificate.
  signatory: "0x3bdo",
  signatoryTitle: "Author — 0x3bdo Security"
};
