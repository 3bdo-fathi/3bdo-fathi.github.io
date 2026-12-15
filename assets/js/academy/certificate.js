// ===========================================================================
// 0x3bdo Academy — certificate renderer + export
// Simple, centered dark layout, themed per course (accent from themeFor).
// Renders to an inline SVG so it also shows in PNG/PDF exports; jsPDF is loaded
// lazily. A 0x3bdo-issued educational completion badge (self-paced course).
// ===========================================================================
import { BRAND, fmtDate } from "./academy.js";

const CW = 1600, CH = 1030;

function esc(s) {
  return String(s == null ? "" : s)
    .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
}

// The unit word for a course ("challenges", "parts", "modules", "lessons"…),
// singular when there is only one.
function unitWordFor(cert) {
  const lc = (cert.unit || "parts").toString().toLowerCase();
  const n = cert.parts || 0;
  return n === 1 ? lc.replace(/s$/, "") : lc;
}

// A short, warm closing line tailored to the kind of course.
function congratsFor(cat) {
  const c = (cat || "").toLowerCase();
  if (c.indexOf("mobile") >= 0) return "Congratulations — wishing you success and safe hacking in mobile security.";
  if (c.indexOf("application") >= 0 || c.indexOf("web") >= 0) return "Congratulations — wishing you continued success in application security.";
  if (c.indexOf("hack-the-box") >= 0 || c.indexOf("penetration") >= 0) return "Congratulations — keep rooting boxes. Wishing you continued success.";
  if (c.indexOf("threat") >= 0) return "Congratulations — stay sharp out there. Wishing you continued success.";
  if (c.indexOf("osint") >= 0) return "Congratulations — keep digging. Wishing you continued success.";
  if (c.indexOf("reverse") >= 0) return "Congratulations — keep breaking things down. Wishing you continued success.";
  return "Congratulations — we wish you continued success on your learning journey.";
}

// --- Per-course theme -------------------------------------------------------
const PALETTES = [
  { bg1: "#0b1020", bg2: "#0e1428", a1: "#d4af37", a2: "#f7e7a8", line: "#26304f", sub: "#9fb0d8", net: "#cfe0ff" },
  { bg1: "#06130f", bg2: "#0a1b16", a1: "#34d399", a2: "#b9f6d8", line: "#1c3730", sub: "#8fcdb4", net: "#c7f6e6" },
  { bg1: "#100a1d", bg2: "#17102a", a1: "#b98be0", a2: "#e9d6ff", line: "#312148", sub: "#c0abdf", net: "#e9d6ff" },
  { bg1: "#15090d", bg2: "#200e18", a1: "#f0829a", a2: "#ffd6df", line: "#40202d", sub: "#e0a9b7", net: "#ffd6df" },
  { bg1: "#061417", bg2: "#0a1e27", a1: "#4fd0d8", a2: "#c7f6f9", line: "#1b3740", sub: "#8fcdd4", net: "#c7f6f9" },
  { bg1: "#0a0f1a", bg2: "#0f192c", a1: "#6aa6e0", a2: "#d4e6ff", line: "#213556", sub: "#9fb4d8", net: "#d4e6ff" },
  { bg1: "#0f1109", bg2: "#171f0e", a1: "#a7d35a", a2: "#e7f6c7", line: "#30391c", sub: "#bcd08f", net: "#e7f6c7" },
  { bg1: "#15100a", bg2: "#231811", a1: "#f0a860", a2: "#ffe2c0", line: "#40301d", sub: "#e0c29f", net: "#ffe2c0" }
];
function hashStr(s) {
  let h = 2166136261 >>> 0;
  for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619) >>> 0; }
  return h >>> 0;
}
export function themeFor(courseId) {
  return PALETTES[hashStr(String(courseId || "")) % PALETTES.length];
}

// --- Certificate (simple, centered, dark) ----------------------------------
export function certificateSVG(cert, opts = {}) {
  const t = opts.theme || themeFor(cert.courseId);
  const name = esc(cert.name || "Learner");
  const course = esc(cert.courseTitle || cert.courseId || "");
  const parts = cert.parts || 0;
  const unitWord = unitWordFor(cert);
  const congrats = congratsFor(cert.category);
  const date = esc(fmtDate(cert.issuedAt));
  const id = esc(cert.id || "");
  const verifyUrl = `${BRAND.domain}${opts.baseurl || ""}/academy/verify/`;
  const CX = CW / 2; // centered layout

  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${CW} ${CH}" width="${CW}" height="${CH}"
     font-family="'Helvetica Neue',Arial,sans-serif">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="0.5" y2="1">
      <stop offset="0" stop-color="${t.bg1}"/><stop offset="1" stop-color="${t.bg2}"/>
    </linearGradient>
  </defs>

  <rect width="${CW}" height="${CH}" fill="url(#bg)"/>
  <rect x="44" y="44" width="${CW - 88}" height="${CH - 88}" rx="6" fill="none" stroke="${t.line}" stroke-width="1.5"/>

  <!-- academy wordmark -->
  <text x="${CX}" y="150" text-anchor="middle" fill="${t.sub}" font-family="'Courier New',monospace" font-size="19" letter-spacing="6">&gt;_ 0x3bdo SECURITY ACADEMY</text>

  <!-- title -->
  <text x="${CX}" y="362" text-anchor="middle" fill="#ffffff" font-size="56" font-weight="800" letter-spacing="4">CERTIFICATE OF COMPLETION</text>
  <rect x="${CX - 32}" y="398" width="64" height="4" rx="2" fill="${t.a1}"/>
  <text x="${CX}" y="474" text-anchor="middle" fill="${t.a1}" font-size="27" font-weight="600">${course}</text>

  <!-- recipient -->
  <text x="${CX}" y="574" text-anchor="middle" fill="${t.sub}" font-family="'Courier New',monospace" font-size="16" letter-spacing="5">AWARDED TO</text>
  <text x="${CX}" y="642" text-anchor="middle" fill="#ffffff" font-size="52" font-weight="700">${name}</text>
  <text x="${CX}" y="700" text-anchor="middle" fill="${t.sub}" font-size="22">has successfully completed all ${parts} ${unitWord} of this self-paced course.</text>
  <text x="${CX}" y="742" text-anchor="middle" fill="${t.a2}" font-size="21" font-weight="600">${esc(congrats)}</text>

  <!-- footer: date (left) + signature (right) -->
  <line x1="230" y1="866" x2="${CW - 230}" y2="866" stroke="${t.line}" stroke-width="1"/>
  <text x="230" y="856" fill="#ffffff" font-size="25" font-weight="600">${date}</text>
  <text x="230" y="900" fill="${t.sub}" font-family="'Courier New',monospace" font-size="15" letter-spacing="3">DATE EARNED</text>
  <text x="${CW - 230}" y="856" text-anchor="end" fill="#ffffff" font-size="27" font-style="italic" font-family="Georgia,serif">${esc(BRAND.signatory)}</text>
  <text x="${CW - 230}" y="900" text-anchor="end" fill="${t.sub}" font-family="'Courier New',monospace" font-size="15" letter-spacing="2">${esc(BRAND.signatoryTitle.toUpperCase())}</text>

  <text x="${CX}" y="958" text-anchor="middle" fill="${t.sub}" font-family="'Courier New',monospace" font-size="15" opacity=".8">Certificate ID: ${id} · verify at ${esc(verifyUrl)}</text>
</svg>`;
}

export function renderCertificate(container, cert, opts = {}) {
  const svg = certificateSVG(cert, opts);
  const url = "data:image/svg+xml;charset=utf-8," + encodeURIComponent(svg);
  container.innerHTML =
    `<img src="${url}" alt="Certificate ${esc(cert.id)}" style="width:100%;height:auto;display:block;border-radius:12px"/>`;
  return svg;
}

function svgToCanvas(svg, scale = 2) {
  return new Promise((resolve, reject) => {
    const img = new Image();
    img.onload = () => {
      const c = document.createElement("canvas");
      c.width = CW * scale; c.height = CH * scale;
      c.getContext("2d").drawImage(img, 0, 0, c.width, c.height);
      resolve(c);
    };
    img.onerror = reject;
    img.src = "data:image/svg+xml;charset=utf-8," + encodeURIComponent(svg);
  });
}

export async function downloadPNG(cert, opts = {}) {
  const canvas = await svgToCanvas(certificateSVG(cert, opts), 2);
  const a = document.createElement("a");
  a.href = canvas.toDataURL("image/png");
  a.download = `0x3bdo-certificate-${cert.id}.png`;
  a.click();
}

let _jspdf = null;
async function loadJsPDF() {
  if (_jspdf) return _jspdf;
  await import("https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js");
  _jspdf = window.jspdf.jsPDF;
  return _jspdf;
}

export async function downloadPDF(cert, opts = {}) {
  const JsPDF = await loadJsPDF();
  const canvas = await svgToCanvas(certificateSVG(cert, opts), 2);
  const pdf = new JsPDF({ orientation: "landscape", unit: "pt", format: "a4" });
  const pw = pdf.internal.pageSize.getWidth(), ph = pdf.internal.pageSize.getHeight();
  const ratio = Math.min(pw / CW, ph / CH);
  const w = CW * ratio, h = CH * ratio;
  pdf.addImage(canvas.toDataURL("image/png"), "PNG", (pw - w) / 2, (ph - h) / 2, w, h);
  pdf.save(`0x3bdo-certificate-${cert.id}.pdf`);
}
