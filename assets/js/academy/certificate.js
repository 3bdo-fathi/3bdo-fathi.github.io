// ===========================================================================
// 0x3bdo Academy — certificate renderer + export
// A crisp SVG certificate that themes itself per course, with the seal inlined
// (so it also shows in PNG/PDF exports). jsPDF is loaded lazily on download.
// ===========================================================================
import { BRAND, fmtDate } from "./academy.js";

function esc(s) {
  return String(s == null ? "" : s)
    .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
}

// --- Per-course theme -------------------------------------------------------
// Each course gets a distinct, consistent colour scheme derived from its id.
const PALETTES = [
  { name: "Midnight Gold",  bg1: "#0b1020", bg2: "#131a33", a1: "#d4af37", a2: "#f7e7a8", line: "#2b3a66", sub: "#9fb0d8", seal: "#d4af37" },
  { name: "Emerald",        bg1: "#06130f", bg2: "#0c2419", a1: "#34d399", a2: "#b9f6d8", line: "#1f3d33", sub: "#8fcdb4", seal: "#34d399" },
  { name: "Royal Amethyst", bg1: "#120a1f", bg2: "#1e1232", a1: "#b98be0", a2: "#e9d6ff", line: "#36234f", sub: "#c0abdf", seal: "#b98be0" },
  { name: "Crimson Rose",   bg1: "#17090e", bg2: "#28101a", a1: "#f0829a", a2: "#ffd6df", line: "#45202f", sub: "#e0a9b7", seal: "#f0829a" },
  { name: "Cyan Deep",      bg1: "#061417", bg2: "#0a2430", a1: "#4fd0d8", a2: "#c7f6f9", line: "#1e3d45", sub: "#8fcdd4", seal: "#4fd0d8" },
  { name: "Steel Blue",     bg1: "#0a0f1a", bg2: "#111d33", a1: "#6aa6e0", a2: "#d4e6ff", line: "#243a5e", sub: "#9fb4d8", seal: "#6aa6e0" },
  { name: "Bronze Lime",    bg1: "#10120a", bg2: "#1d2411", a1: "#a7d35a", a2: "#e7f6c7", line: "#36401f", sub: "#bcd08f", seal: "#a7d35a" },
  { name: "Amber Sunset",   bg1: "#17110a", bg2: "#2a1d10", a1: "#f0a860", a2: "#ffe2c0", line: "#45341f", sub: "#e0c29f", seal: "#f0a860" }
];
function hashStr(s) {
  let h = 2166136261 >>> 0;
  for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619) >>> 0; }
  return h >>> 0;
}
export function themeFor(courseId) {
  return PALETTES[hashStr(String(courseId || "")) % PALETTES.length];
}

// --- Inlined seal (recoloured to the theme) ---------------------------------
function seal(t) {
  return `
  <g transform="translate(700,772)">
    <defs>
      <linearGradient id="sg" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" stop-color="${t.a1}"/><stop offset=".5" stop-color="${t.a2}"/><stop offset="1" stop-color="${t.a1}"/>
      </linearGradient>
      <path id="sealTop" d="M100,100 m-72,0 a72,72 0 1,1 144,0" fill="none"/>
      <path id="sealBot" d="M100,100 m72,0 a72,72 0 1,1 -144,0" fill="none"/>
    </defs>
    <circle cx="100" cy="100" r="95" fill="none" stroke="url(#sg)" stroke-width="3"/>
    <circle cx="100" cy="100" r="84" fill="none" stroke="url(#sg)" stroke-width="1.5"/>
    <circle cx="100" cy="100" r="58" fill="${t.bg1}" stroke="url(#sg)" stroke-width="2"/>
    <g fill="url(#sg)" font-family="'Courier New',monospace" font-size="13" letter-spacing="3" font-weight="700">
      <text><textPath href="#sealTop" startOffset="50%" text-anchor="middle">0x3bdo SECURITY</textPath></text>
      <text><textPath href="#sealBot" startOffset="50%" text-anchor="middle">· ACADEMY · VERIFIED ·</textPath></text>
    </g>
    <g stroke="url(#sg)" stroke-width="2">
      <line x1="100" y1="6" x2="100" y2="16"/><line x1="100" y1="184" x2="100" y2="194"/>
      <line x1="6" y1="100" x2="16" y2="100"/><line x1="184" y1="100" x2="194" y2="100"/>
    </g>
    <text x="100" y="94" text-anchor="middle" fill="url(#sg)" font-family="'Courier New',monospace" font-size="34" font-weight="700">0x3b</text>
    <text x="100" y="120" text-anchor="middle" fill="${t.sub}" font-family="'Courier New',monospace" font-size="11" letter-spacing="2">COMPLETION</text>
    <g stroke="url(#sg)" stroke-width="2" fill="none" stroke-linecap="round">
      <path d="M70,138 q-10,-10 -8,-26 M74,142 q-8,-6 -8,-18 M78,146 q-6,-4 -7,-13"/>
      <path d="M130,138 q10,-10 8,-26 M126,142 q8,-6 8,-18 M122,146 q6,-4 7,-13"/>
    </g>
  </g>`;
}

// A decorative corner flourish, placed via transform at each corner.
function corner(x, y, rot, t) {
  return `<g transform="translate(${x},${y}) rotate(${rot})" fill="none" stroke="url(#acc)" stroke-width="2.5" stroke-linecap="round">
    <path d="M0,46 C0,20 20,0 46,0"/>
    <path d="M14,52 C14,30 30,14 52,14" opacity=".6"/>
    <circle cx="46" cy="46" r="3.5" fill="url(#acc)" stroke="none"/>
  </g>`;
}

// Build the certificate SVG (1600×1130, ~A4 landscape).
export function certificateSVG(cert, opts = {}) {
  const t = opts.theme || themeFor(cert.courseId);
  const name = esc(cert.name || "Learner");
  const course = esc(cert.courseTitle || cert.courseId || "");
  const parts = cert.parts || 0;
  const date = fmtDate(cert.issuedAt);
  const id = esc(cert.id || "");
  const verifyUrl = `${BRAND.domain}${opts.baseurl || ""}/academy/verify/`;

  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1130" width="1600" height="1130"
     font-family="Georgia,'Times New Roman',serif">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="${t.bg1}"/><stop offset="1" stop-color="${t.bg2}"/>
    </linearGradient>
    <linearGradient id="acc" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="${t.a1}"/><stop offset=".5" stop-color="${t.a2}"/><stop offset="1" stop-color="${t.a1}"/>
    </linearGradient>
    <radialGradient id="glow" cx="50%" cy="34%" r="60%">
      <stop offset="0" stop-color="${t.a1}" stop-opacity=".10"/><stop offset="1" stop-color="${t.a1}" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <rect width="1600" height="1130" fill="url(#bg)"/>
  <rect width="1600" height="1130" fill="url(#glow)"/>

  <!-- guilloché arcs -->
  <g fill="none" stroke="${t.a1}" stroke-opacity=".05">
    ${[0, 1, 2, 3, 4].map((i) => `<ellipse cx="800" cy="565" rx="${720 - i * 26}" ry="${470 - i * 18}"/>`).join("")}
  </g>
  <text x="800" y="648" text-anchor="middle" font-size="430" fill="#ffffff" opacity=".028"
        font-family="'Courier New',monospace" font-weight="700">0x3b</text>

  <!-- frame + corners -->
  <rect x="34" y="34" width="1532" height="1062" rx="8" fill="none" stroke="url(#acc)" stroke-width="4"/>
  <rect x="52" y="52" width="1496" height="1026" rx="4" fill="none" stroke="${t.line}" stroke-width="2"/>
  ${corner(60, 60, 0, t)}${corner(1540, 60, 90, t)}
  ${corner(1540, 1070, 180, t)}${corner(60, 1070, 270, t)}

  <!-- header -->
  <text x="800" y="152" text-anchor="middle" fill="${t.sub}" font-size="29" letter-spacing="9"
        font-family="'Courier New',monospace">${esc(BRAND.issuer.toUpperCase())}</text>
  <text x="800" y="250" text-anchor="middle" fill="url(#acc)" font-size="80" font-weight="700">Certificate of Completion</text>
  <g stroke="url(#acc)" stroke-width="3"><line x1="650" y1="286" x2="950" y2="286"/></g>
  <circle cx="800" cy="286" r="6" fill="url(#acc)"/>

  <text x="800" y="366" text-anchor="middle" fill="${t.sub}" font-size="29">This certificate is proudly presented to</text>
  <text x="800" y="474" text-anchor="middle" fill="#ffffff" font-size="90" font-weight="700" font-style="italic">${name}</text>
  <g stroke="${t.line}" stroke-width="2"><line x1="430" y1="512" x2="1170" y2="512"/></g>

  <text x="800" y="584" text-anchor="middle" fill="${t.sub}" font-size="29">for reading and completing every part of</text>
  <text x="800" y="668" text-anchor="middle" fill="url(#acc)" font-size="54" font-weight="700">${course}</text>
  <text x="800" y="720" text-anchor="middle" fill="${t.sub}" font-size="25" opacity=".85">${parts} ${parts === 1 ? "part" : "parts"} · self-paced · non-accredited educational program</text>

  ${seal(t)}

  <!-- signature -->
  <g stroke="${t.line}" stroke-width="2"><line x1="1050" y1="936" x2="1430" y2="936"/></g>
  <text x="1240" y="974" text-anchor="middle" fill="#ffffff" font-size="34" font-style="italic">${esc(BRAND.signatory)}</text>
  <text x="1240" y="1006" text-anchor="middle" fill="${t.sub}" font-size="22">${esc(BRAND.signatoryTitle)}</text>

  <!-- date -->
  <g stroke="${t.line}" stroke-width="2"><line x1="170" y1="936" x2="550" y2="936"/></g>
  <text x="360" y="974" text-anchor="middle" fill="#ffffff" font-size="30">${esc(date)}</text>
  <text x="360" y="1006" text-anchor="middle" fill="${t.sub}" font-size="22">Date issued</text>

  <!-- id + verify -->
  <text x="800" y="1056" text-anchor="middle" fill="${t.sub}" font-size="23"
        font-family="'Courier New',monospace">Certificate ID: ${id}</text>
  <text x="800" y="1084" text-anchor="middle" fill="${t.sub}" font-size="19" opacity=".7">Verify at ${esc(verifyUrl)}</text>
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
      c.width = 1600 * scale; c.height = 1130 * scale;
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
  const ratio = Math.min(pw / 1600, ph / 1130);
  const w = 1600 * ratio, h = 1130 * ratio;
  pdf.addImage(canvas.toDataURL("image/png"), "PNG", (pw - w) / 2, (ph - h) / 2, w, h);
  pdf.save(`0x3bdo-certificate-${cert.id}.pdf`);
}
