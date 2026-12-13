// ===========================================================================
// 0x3bdo Academy — certificate renderer + export
// Builds the certificate as an SVG (crisp at any size), then exports it as a
// PNG or a PDF. jsPDF is loaded lazily from the CDN only when the learner
// actually clicks "Download PDF", so pages stay light.
// ===========================================================================
import { BRAND, fmtDate } from "./academy.js";

const SEAL_HREF = (base) => `${base}/assets/images/academy/seal.svg`;

function esc(s) {
  return String(s == null ? "" : s)
    .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
}

// Build the certificate as an SVG string (1600×1130, ~A4 landscape ratio).
export function certificateSVG(cert, opts = {}) {
  const base = opts.baseurl || "";
  const name = esc(cert.name || "Learner");
  const course = esc(cert.courseTitle || cert.courseId || "");
  const parts = cert.parts || 0;
  const date = fmtDate(cert.issuedAt);
  const id = esc(cert.id || "");
  const verifyUrl = `${BRAND.domain}${base}/academy/verify/?id=${id}`;

  return `<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
     viewBox="0 0 1600 1130" width="1600" height="1130" font-family="Georgia, 'Times New Roman', serif">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0b1020"/>
      <stop offset="1" stop-color="#121a33"/>
    </linearGradient>
    <linearGradient id="gold" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#d4af37"/>
      <stop offset="0.5" stop-color="#f7e7a8"/>
      <stop offset="1" stop-color="#d4af37"/>
    </linearGradient>
  </defs>

  <rect width="1600" height="1130" fill="url(#bg)"/>
  <rect x="34" y="34" width="1532" height="1062" fill="none" stroke="url(#gold)" stroke-width="4"/>
  <rect x="52" y="52" width="1496" height="1026" fill="none" stroke="#2b3a66" stroke-width="2"/>

  <!-- watermark -->
  <text x="800" y="640" text-anchor="middle" font-size="420" fill="#ffffff" opacity="0.03"
        font-family="'Courier New', monospace" font-weight="700">0x3b</text>

  <!-- header -->
  <text x="800" y="150" text-anchor="middle" fill="#9fb0d8" font-size="30"
        letter-spacing="8" font-family="'Courier New', monospace">${esc(BRAND.issuer.toUpperCase())}</text>
  <text x="800" y="250" text-anchor="middle" fill="url(#gold)" font-size="78" font-weight="700">Certificate of Completion</text>
  <line x1="620" y1="286" x2="980" y2="286" stroke="url(#gold)" stroke-width="3"/>

  <text x="800" y="368" text-anchor="middle" fill="#9fb0d8" font-size="30">This certifies that</text>
  <text x="800" y="470" text-anchor="middle" fill="#ffffff" font-size="88" font-weight="700" font-style="italic">${name}</text>
  <line x1="420" y1="508" x2="1180" y2="508" stroke="#2b3a66" stroke-width="2"/>

  <text x="800" y="580" text-anchor="middle" fill="#9fb0d8" font-size="30">has read and completed every part of the course</text>
  <text x="800" y="664" text-anchor="middle" fill="#f7e7a8" font-size="52" font-weight="700">${course}</text>
  <text x="800" y="716" text-anchor="middle" fill="#7f8cb0" font-size="26">${parts} ${parts === 1 ? "part" : "parts"} · self-paced · non-accredited educational program</text>

  <!-- seal -->
  <image x="700" y="770" width="200" height="200" xlink:href="${SEAL_HREF(base)}"/>

  <!-- signature -->
  <line x1="1060" y1="930" x2="1420" y2="930" stroke="#2b3a66" stroke-width="2"/>
  <text x="1240" y="968" text-anchor="middle" fill="#ffffff" font-size="34" font-style="italic">${esc(BRAND.signatory)}</text>
  <text x="1240" y="1000" text-anchor="middle" fill="#7f8cb0" font-size="22">${esc(BRAND.signatoryTitle)}</text>

  <!-- date -->
  <line x1="180" y1="930" x2="540" y2="930" stroke="#2b3a66" stroke-width="2"/>
  <text x="360" y="968" text-anchor="middle" fill="#ffffff" font-size="30">${esc(date)}</text>
  <text x="360" y="1000" text-anchor="middle" fill="#7f8cb0" font-size="22">Date issued</text>

  <!-- id + verify -->
  <text x="800" y="1056" text-anchor="middle" fill="#9fb0d8" font-size="24"
        font-family="'Courier New', monospace">Certificate ID: ${id}</text>
  <text x="800" y="1086" text-anchor="middle" fill="#59688f" font-size="20">Verify at ${esc(verifyUrl)}</text>
</svg>`;
}

// Mount the certificate into a container element as an <img> (so right-click
// save works too). Returns the rendered SVG string.
export function renderCertificate(container, cert, opts = {}) {
  const svg = certificateSVG(cert, opts);
  const url = "data:image/svg+xml;charset=utf-8," + encodeURIComponent(svg);
  container.innerHTML =
    `<img src="${url}" alt="Certificate ${esc(cert.id)}" style="width:100%;height:auto;display:block;border-radius:12px"/>`;
  return svg;
}

// Rasterise the SVG to a canvas at a chosen scale (default 2× for crisp PDF).
function svgToCanvas(svg, scale = 2) {
  return new Promise((resolve, reject) => {
    const img = new Image();
    img.onload = () => {
      const c = document.createElement("canvas");
      c.width = 1600 * scale; c.height = 1130 * scale;
      const ctx = c.getContext("2d");
      ctx.drawImage(img, 0, 0, c.width, c.height);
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
  const pw = pdf.internal.pageSize.getWidth();
  const ph = pdf.internal.pageSize.getHeight();
  // Fit the 1600×1130 image into the page, centered.
  const ratio = Math.min(pw / 1600, ph / 1130);
  const w = 1600 * ratio, h = 1130 * ratio;
  pdf.addImage(canvas.toDataURL("image/png"), "PNG", (pw - w) / 2, (ph - h) / 2, w, h);
  pdf.save(`0x3bdo-certificate-${cert.id}.pdf`);
}
