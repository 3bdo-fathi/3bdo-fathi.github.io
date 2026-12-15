// ===========================================================================
// 0x3bdo Academy — certificate renderer + export
// Modern, left-aligned layout (dark + geometric) themed per course, with the
// badge inlined so it also shows in PNG/PDF exports. jsPDF is loaded lazily.
// Clearly a non-accredited, 0x3bdo-issued educational completion badge.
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

// --- Geometric "network" lines on the right -------------------------------
const NET = [
  [980, 0, 1300, 1030], [1600, 120, 1040, 1030], [900, 360, 1600, 230],
  [1180, 0, 1600, 720], [1600, 540, 980, 1030], [1260, 0, 1600, 940],
  [900, 700, 1600, 600], [1040, 0, 1540, 560], [1600, 300, 1120, 1030],
  [940, 150, 1420, 1030]
];
function network(t) {
  return `<g stroke="${t.net}" stroke-opacity=".05" stroke-width="1.2">` +
    NET.map(([a, b, c, d]) => `<line x1="${a}" y1="${b}" x2="${c}" y2="${d}"/>`).join("") +
    `</g><g stroke="${t.a1}" stroke-opacity=".10" stroke-width="1.2">` +
    `<line x1="1180" y1="0" x2="1600" y2="720"/><line x1="900" y1="360" x2="1600" y2="230"/>` +
    `</g>`;
}

// --- Circular badge (shield + 0x3bdo ring text) ----------------------------
function badge(cx, cy, t, label) {
  const topR = `M${cx},${cy} m-150,0 a150,150 0 1,1 300,0`;
  const botR = `M${cx},${cy} m150,0 a150,150 0 1,1 -300,0`;
  return `
  <defs>
    <linearGradient id="shield" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="${t.a2}"/><stop offset="1" stop-color="${t.a1}"/>
    </linearGradient>
    <path id="bTop" d="${topR}" fill="none"/>
    <path id="bBot" d="${botR}" fill="none"/>
  </defs>
  <circle cx="${cx}" cy="${cy}" r="175" fill="none" stroke="${t.a1}" stroke-width="2.5"/>
  <circle cx="${cx}" cy="${cy}" r="128" fill="${t.bg1}" fill-opacity=".6" stroke="${t.line}" stroke-width="1.5"/>
  <g fill="${t.a2}" font-family="'Courier New',monospace" font-weight="700" font-size="17" letter-spacing="4">
    <text><textPath href="#bTop" startOffset="50%" text-anchor="middle">0x3bdo SECURITY ACADEMY</textPath></text>
  </g>
  <g fill="${t.sub}" font-family="'Courier New',monospace" font-weight="700" font-size="15" letter-spacing="5">
    <text><textPath href="#bBot" startOffset="50%" text-anchor="middle">${esc(label)}</textPath></text>
  </g>
  <g stroke="${t.a1}" stroke-width="2">
    <line x1="${cx}" y1="${cy - 175}" x2="${cx}" y2="${cy - 160}"/>
    <line x1="${cx}" y1="${cy + 160}" x2="${cx}" y2="${cy + 175}"/>
    <line x1="${cx - 175}" y1="${cy}" x2="${cx - 160}" y2="${cy}"/>
    <line x1="${cx + 160}" y1="${cy}" x2="${cx + 175}" y2="${cy}"/>
  </g>
  <g transform="translate(${cx},${cy - 4})">
    <path d="M-48,-54 L48,-54 L48,16 Q48,52 0,74 Q-48,52 -48,16 Z" fill="url(#shield)"/>
    <text x="0" y="14" text-anchor="middle" font-family="'Courier New',monospace" font-weight="700"
          font-size="44" fill="${t.bg1}">&gt;_</text>
  </g>`;
}

// 0x3bdo logo mark (small shield + wordmark), top-left.
function logo(x, y, t) {
  return `
  <g transform="translate(${x},${y})">
    <path d="M0,0 L34,0 L34,22 Q34,34 17,42 Q0,34 0,22 Z" fill="url(#acc)"/>
    <text x="17" y="27" text-anchor="middle" font-family="'Courier New',monospace" font-weight="700" font-size="15" fill="${t.bg1}">0x</text>
    <text x="48" y="19" font-family="'Helvetica Neue',Arial,sans-serif" font-weight="700" font-size="22" letter-spacing="1" fill="#ffffff">0x3bdo</text>
    <text x="48" y="40" font-family="'Courier New',monospace" font-size="12" letter-spacing="5" fill="${t.sub}">SECURITY ACADEMY</text>
  </g>`;
}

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
  const LX = 130; // left column

  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${CW} ${CH}" width="${CW}" height="${CH}"
     font-family="'Helvetica Neue',Arial,sans-serif">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="0.6" y2="1">
      <stop offset="0" stop-color="${t.bg1}"/><stop offset="1" stop-color="${t.bg2}"/>
    </linearGradient>
    <linearGradient id="acc" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="${t.a1}"/><stop offset=".5" stop-color="${t.a2}"/><stop offset="1" stop-color="${t.a1}"/>
    </linearGradient>
    <radialGradient id="glow" cx="74%" cy="52%" r="46%">
      <stop offset="0" stop-color="${t.a1}" stop-opacity=".12"/><stop offset="1" stop-color="${t.a1}" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <rect width="${CW}" height="${CH}" fill="url(#bg)"/>
  ${network(t)}
  <rect width="${CW}" height="${CH}" fill="url(#glow)"/>
  <rect x="20" y="20" width="${CW - 40}" height="${CH - 40}" rx="6" fill="none" stroke="${t.line}" stroke-width="1.5" stroke-opacity=".8"/>

  ${logo(LX, 96, t)}

  <!-- title -->
  <text x="${LX}" y="330" fill="#ffffff" font-size="74" font-weight="800" letter-spacing="1">CERTIFICATE OF</text>
  <text x="${LX}" y="408" fill="#ffffff" font-size="74" font-weight="800" letter-spacing="1">COMPLETION</text>
  <rect x="${LX}" y="452" width="92" height="5" rx="2.5" fill="url(#acc)"/>
  <text x="${LX}" y="500" fill="${t.a2}" font-size="30" font-weight="600">${course}</text>

  <!-- recipient -->
  <text x="${LX}" y="604" fill="${t.sub}" font-size="18" font-family="'Courier New',monospace" letter-spacing="4">AWARDED TO</text>
  <text x="${LX}" y="660" fill="#ffffff" font-size="54" font-weight="700">${name}</text>
  <text x="${LX}" y="712" fill="${t.sub}" font-size="22">who has successfully completed all ${parts} ${unitWord} of this self-paced course.</text>
  <text x="${LX}" y="752" fill="${t.a2}" font-size="21" font-weight="600">${esc(congrats)}</text>

  <!-- meta row -->
  <g font-family="'Courier New',monospace">
    <text x="${LX}" y="812" fill="${t.sub}" font-size="16" letter-spacing="3">DATE EARNED</text>
    <text x="${LX}" y="848" fill="#ffffff" font-size="26" font-family="'Helvetica Neue',Arial,sans-serif" font-weight="600">${date}</text>
    <text x="${LX + 300}" y="812" fill="${t.sub}" font-size="16" letter-spacing="3">COMPLETED</text>
    <text x="${LX + 300}" y="848" fill="#ffffff" font-size="26" font-family="'Helvetica Neue',Arial,sans-serif" font-weight="600">${parts} ${unitWord}</text>
    <text x="${LX + 580}" y="812" fill="${t.sub}" font-size="16" letter-spacing="3">PROGRAM TYPE</text>
    <text x="${LX + 580}" y="848" fill="#ffffff" font-size="26" font-family="'Helvetica Neue',Arial,sans-serif" font-weight="600">Non-accredited</text>
  </g>

  <!-- signature -->
  <line x1="${LX}" y1="938" x2="${LX + 300}" y2="938" stroke="${t.line}" stroke-width="2"/>
  <text x="${LX}" y="930" fill="#ffffff" font-size="30" font-style="italic" font-family="Georgia,serif">${esc(BRAND.signatory)}</text>
  <text x="${LX}" y="968" fill="${t.sub}" font-size="18" font-family="'Courier New',monospace" letter-spacing="2">${esc(BRAND.signatoryTitle.toUpperCase())}</text>

  <text x="${LX}" y="1000" fill="${t.sub}" font-size="16" font-family="'Courier New',monospace" opacity=".75">Certificate ID: ${id} · verify at ${esc(verifyUrl)}</text>

  <!-- badge + vertical id -->
  ${badge(1200, 548, t, "VERIFIED · COMPLETION")}
  <text transform="translate(${CW - 54},${CH - 60}) rotate(-90)" fill="${t.sub}"
        font-family="'Courier New',monospace" font-size="16" letter-spacing="3" opacity=".8">CERTIFICATE ID No. ${id}</text>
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
