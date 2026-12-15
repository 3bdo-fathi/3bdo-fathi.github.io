// ===========================================================================
// 0x3bdo Academy — core module (fully static)
// Course manifest + localStorage progress + client-side certificate tokens.
// No back-end, no login: everything happens in the reader's browser.
// ===========================================================================
import { BRAND, CERT_TITLES } from "./config.js";

export { BRAND };

// The title to print on a certificate for a course (clean override, else the
// course's own title).
export function certTitleFor(courseId, courseTitle) {
  return (CERT_TITLES && CERT_TITLES[courseId]) || courseTitle || courseId;
}
export const base = () =>
  document.documentElement.getAttribute("data-baseurl") || "";

// --- Course manifest (generated from _posts) -------------------------------
let _courses = null;
export async function loadCourses() {
  if (_courses) return _courses;
  const res = await fetch(`${base()}/assets/data/courses.json`, { cache: "no-cache" });
  const data = await res.json();
  _courses = data.courses || [];
  return _courses;
}
export async function getCourse(id) {
  const list = await loadCourses();
  return list.find((c) => c.id === id) || null;
}

// --- Progress (localStorage, per device) -----------------------------------
const pKey = (courseId) => `academy:progress:${courseId}`;

export function getProgress(courseId, total) {
  let parts = [];
  try { parts = (JSON.parse(localStorage.getItem(pKey(courseId))) || {}).parts || []; }
  catch { parts = []; }
  const percent = total ? Math.round((parts.length / total) * 100) : 0;
  return { parts, percent };
}
function setParts(courseId, parts) {
  localStorage.setItem(pKey(courseId), JSON.stringify({ parts }));
}
export function markComplete(courseId, n, total) {
  const s = new Set(getProgress(courseId, total).parts);
  s.add(n);
  const arr = [...s].sort((a, b) => a - b);
  setParts(courseId, arr);
  return Math.round((arr.length / total) * 100);
}
export function unmark(courseId, n, total) {
  const s = new Set(getProgress(courseId, total).parts);
  s.delete(n);
  const arr = [...s].sort((a, b) => a - b);
  setParts(courseId, arr);
  return Math.round((arr.length / total) * 100);
}
export function isComplete(courseId, n, total) {
  return getProgress(courseId, total).parts.includes(n);
}

// --- Certificate tokens (self-contained, checksummed) ----------------------
// A certificate is a compact, URL-safe token that embeds its own data plus a
// checksum. The verify page decodes it offline — no server needed. It is not
// cryptographically unforgeable (this is an honour-based badge), but it detects
// typos/tampering and lets anyone read a certificate's details from its code.

function crc32(str) {
  let c, crc = 0xFFFFFFFF;
  for (let i = 0; i < str.length; i++) {
    c = (crc ^ str.charCodeAt(i)) & 0xFF;
    for (let k = 0; k < 8; k++) c = c & 1 ? (c >>> 1) ^ 0xEDB88320 : c >>> 1;
    crc = (crc >>> 8) ^ c;
  }
  return ((crc ^ 0xFFFFFFFF) >>> 0).toString(36);
}
function b64urlEncode(str) {
  return btoa(unescape(encodeURIComponent(str)))
    .replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}
function b64urlDecode(b64) {
  b64 = b64.replace(/-/g, "+").replace(/_/g, "/");
  return decodeURIComponent(escape(atob(b64)));
}
function shortId() {
  const a = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789";
  const rnd = (n) => Array.from(crypto.getRandomValues(new Uint8Array(n)))
    .map((b) => a[b % a.length]).join("");
  return `0X3-${rnd(4)}-${rnd(4)}`;
}

function payloadToCert(p, token) {
  return {
    id: p.id,
    name: p.n,
    courseId: p.ci,
    courseTitle: p.ct,
    parts: p.p,
    category: p.cat || "",
    unit: p.u || "",
    issuer: BRAND.issuer,
    site: BRAND.site,
    issuedAt: p.d,
    token
  };
}

export function makeCertToken({ name, courseId, courseTitle, parts, category, unit }) {
  const p = {
    v: 1, id: shortId(), n: (name || "Learner").trim().slice(0, 80),
    ci: courseId, ct: courseTitle, p: parts,
    cat: category || "", u: unit || "",
    d: new Date().toISOString().slice(0, 10)
  };
  const body = b64urlEncode(JSON.stringify(p));
  const token = `${body}.${crc32(body)}`;
  return { token, payload: p };
}

export function parseCertToken(token) {
  if (!token || token.indexOf(".") < 0) return null;
  const [body, crc] = token.split(".");
  if (crc32(body) !== crc) return null;        // typo or tampering
  try {
    const p = JSON.parse(b64urlDecode(body));
    if (!p || p.v !== 1) return null;
    return payloadToCert(p, token);
  } catch { return null; }
}

const cKey = (courseId) => `academy:cert:${courseId}`;

export function getSavedCert(courseId) {
  const tok = localStorage.getItem(cKey(courseId));
  return tok ? parseCertToken(tok) : null;
}

// Issue (or return the saved) certificate for a completed course.
export async function issueCertificate(courseId, name) {
  const existing = getSavedCert(courseId);
  if (existing && (!name || name.trim() === existing.name)) return existing;

  const course = await getCourse(courseId);
  const total = course ? course.total : 0;
  const { percent } = getProgress(courseId, total);
  if (percent !== 100) throw new Error("not-complete");

  const { token } = makeCertToken({
    name, courseId,
    courseTitle: certTitleFor(courseId, course ? course.title : courseId),
    parts: total,
    category: course ? course.category : "",
    unit: course ? course.unit : ""
  });
  localStorage.setItem(cKey(courseId), token);
  return parseCertToken(token);
}

export const verifyCertificate = (token) => parseCertToken(token);

export function fmtDate(ts) {
  const d = ts ? new Date(ts) : new Date();
  if (isNaN(d)) return String(ts || "");
  return d.toLocaleDateString("en-GB", { year: "numeric", month: "long", day: "numeric" });
}
