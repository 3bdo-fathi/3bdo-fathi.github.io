// ---------------------------------------------------------------------------
// 0x3bdo Academy — config (fully static, no back-end)
//
// Everything runs in the reader's browser:
//   * reading + quiz progress is saved in localStorage (per device),
//   * certificates are generated client-side and carry a self-contained,
//     checksummed verification code that the /academy/verify/ page can decode
//     offline. This is an honour-based educational badge, by design.
// ---------------------------------------------------------------------------

// Branding shown on certificates and the verify page.
export const BRAND = {
  site: "0x3bdo Security",
  domain: "3bdo-fathi.github.io",
  issuer: "0x3bdo Security Academy",
  signatory: "Abdulrahman M. Fathi",
  signatoryTitle: "Founder — 0x3bdo Security"
};

// Clean certificate titles for courses whose series name shouldn't appear on a
// certificate (e.g. the name of a real-world credential). The blog series keeps
// its own name; only the certificate uses the override below. Keyed by course id.
export const CERT_TITLES = {
  "ecpptv3-certified-professional-penetration-tester": "Penetration Testing Fundamentals",
  "htb-labs": "Hands-on Offensive Security Labs"
};

// Quiz behaviour.
export const QUIZ = {
  perAttempt: 3,     // questions shown each attempt (picked at random from the
                     // part's pool, so it varies from person to person / retry)
  passScore: 0.7     // fraction correct needed to pass a part's quiz (0–1)
};
