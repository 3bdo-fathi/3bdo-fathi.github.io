// ===========================================================================
// 0x3bdo Academy — core module (auth + progress + certificates)
// Static front-end (GitHub Pages) talking to a self-hosted PocketBase back-end.
// The PocketBase JS SDK is loaded from the CDN (ESM), so there is no build step.
// ===========================================================================
import PocketBase from "https://cdn.jsdelivr.net/npm/pocketbase@0.22.0/dist/pocketbase.es.mjs";
import { API_URL, READY, BRAND } from "./config.js";

export { BRAND, READY };

export const pb = READY ? new PocketBase(API_URL) : null;
const is404 = (e) => e && (e.status === 404 || e.status === 0);

// --- Course manifest (generated from _posts) -------------------------------
let _courses = null;
export async function loadCourses() {
  if (_courses) return _courses;
  const base = document.documentElement.getAttribute("data-baseurl") || "";
  const res = await fetch(`${base}/assets/data/courses.json`, { cache: "no-cache" });
  const data = await res.json();
  _courses = data.courses || [];
  return _courses;
}
export async function getCourse(id) {
  const list = await loadCourses();
  return list.find((c) => c.id === id) || null;
}

// --- Auth helpers ----------------------------------------------------------
// Fires cb(user|null) immediately and on every auth change.
export function watchAuth(cb) {
  if (!READY) { cb(null); return () => {}; }
  return pb.authStore.onChange(() => cb(pb.authStore.model || null), true);
}
export function currentUser() { return (pb && pb.authStore.model) || null; }
export function logout() { if (pb) pb.authStore.clear(); }

export async function loginEmail(email, pw) {
  return pb.collection("users").authWithPassword(email.trim(), pw);
}
export async function registerEmail(email, pw, name) {
  await pb.collection("users").create({
    email: email.trim(), password: pw, passwordConfirm: pw, name: name || "",
    emailVisibility: false
  });
  const auth = await pb.collection("users").authWithPassword(email.trim(), pw);
  try { await pb.collection("users").requestVerification(email.trim()); } catch (e) {}
  return auth;
}
export const resetPassword = (email) =>
  pb.collection("users").requestPasswordReset(email.trim());

export async function loginGoogle() {
  return pb.collection("users").authWithOAuth2({ provider: "google" });
}
export async function loginGithub() {
  return pb.collection("users").authWithOAuth2({ provider: "github" });
}

// Normalise a user model to a stable shape for the UI.
export function userName(u) {
  return (u && (u.name || u.username)) || "Learner";
}
export function userEmail(u) { return (u && u.email) || ""; }

// --- Progress --------------------------------------------------------------
// Logged-out visitors get localStorage progress (per-device); logged-in users
// get it synced to PocketBase so it follows them and can mint a certificate.
const lsKey = (courseId) => `academy:progress:${courseId}`;

export function localProgress(courseId) {
  try { return JSON.parse(localStorage.getItem(lsKey(courseId))) || { parts: [] }; }
  catch { return { parts: [] }; }
}
function saveLocal(courseId, parts) {
  localStorage.setItem(lsKey(courseId), JSON.stringify({ parts }));
}

// Fetch the single progress record for (user, course), or null.
async function fetchRecord(courseId, uid) {
  try {
    return await pb.collection("progress").getFirstListItem(
      `user="${uid}" && courseId="${courseId}"`);
  } catch (e) { if (is404(e)) return null; throw e; }
}

export async function getProgress(courseId, user) {
  if (user && READY) {
    const rec = await fetchRecord(courseId, user.id);
    if (!rec) return { parts: [], percent: 0 };
    return { parts: rec.parts || [], total: rec.total, completed: rec.completed, percent: rec.percent };
  }
  return localProgress(courseId);
}

async function writeProgress(courseId, uid, arr, total) {
  const percent = Math.round((arr.length / total) * 100);
  const data = {
    user: uid, courseId, parts: arr, total,
    completed: arr.length, percent,
    completedAt: percent === 100 ? new Date().toISOString() : ""
  };
  const rec = await fetchRecord(courseId, uid);
  if (rec) await pb.collection("progress").update(rec.id, data);
  else await pb.collection("progress").create(data);
  return percent;
}

export async function markPart(courseId, n, total, user) {
  const parts = new Set((await getProgress(courseId, user)).parts || []);
  parts.add(n);
  const arr = [...parts].sort((a, b) => a - b);
  if (user && READY) return writeProgress(courseId, user.id, arr, total);
  saveLocal(courseId, arr);
  return Math.round((arr.length / total) * 100);
}

export async function unmarkPart(courseId, n, total, user) {
  const parts = new Set((await getProgress(courseId, user)).parts || []);
  parts.delete(n);
  const arr = [...parts].sort((a, b) => a - b);
  if (user && READY) return writeProgress(courseId, user.id, arr, total);
  saveLocal(courseId, arr);
  return Math.round((arr.length / total) * 100);
}

// When a user signs in, lift any local progress into their account (union).
export async function syncLocalToCloud(user) {
  if (!user || !READY) return;
  const courses = await loadCourses();
  for (const c of courses) {
    const local = localProgress(c.id).parts || [];
    if (!local.length) continue;
    const cloud = (await getProgress(c.id, user)).parts || [];
    const union = [...new Set([...cloud, ...local])].sort((a, b) => a - b);
    await writeProgress(c.id, user.id, union, c.total);
    localStorage.removeItem(lsKey(c.id));
  }
}

// --- Certificates ----------------------------------------------------------
// A short, human-friendly, collision-resistant ID, e.g. 0X3-7F4K-9Q2M.
function newCertId() {
  const a = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"; // no ambiguous chars
  const rnd = (n) => Array.from(crypto.getRandomValues(new Uint8Array(n)))
    .map((b) => a[b % a.length]).join("");
  return `0X3-${rnd(4)}-${rnd(4)}`;
}

function shapeCert(rec) {
  return {
    id: rec.certId,
    name: rec.name,
    courseId: rec.courseId,
    courseTitle: rec.courseTitle,
    parts: rec.parts,
    issuer: rec.issuer,
    site: rec.site,
    issuedAt: rec.created
  };
}

// Issue (or fetch existing) certificate for a completed course.
// The PocketBase API rule enforces that the caller owns the record AND that
// their progress for the course is at 100% — the client can't forge it.
export async function issueCertificate(courseId, user) {
  if (!user || !READY) throw new Error("login-required");

  // One certificate per user+course.
  try {
    const existing = await pb.collection("certificates").getFirstListItem(
      `user="${user.id}" && courseId="${courseId}"`);
    return shapeCert(existing);
  } catch (e) { if (!is404(e)) throw e; }

  const course = await getCourse(courseId);
  const progress = await getProgress(courseId, user);
  if (!progress || progress.percent !== 100) throw new Error("not-complete");

  const rec = await pb.collection("certificates").create({
    certId: newCertId(),
    user: user.id,
    name: userName(user),
    courseId,
    courseTitle: course ? course.title : courseId,
    parts: course ? course.total : (progress.total || 0),
    issuer: BRAND.issuer,
    site: BRAND.site
  });
  return shapeCert(rec);
}

// Public verification — no auth required (list/view rules are public).
export async function verifyCertificate(certId) {
  if (!READY) throw new Error("not-configured");
  try {
    const rec = await pb.collection("certificates").getFirstListItem(
      `certId="${certId.trim().toUpperCase()}"`);
    return shapeCert(rec);
  } catch (e) { if (is404(e)) return null; throw e; }
}

export function fmtDate(ts) {
  const d = ts ? new Date(ts) : new Date();
  if (isNaN(d)) return "";
  return d.toLocaleDateString("en-GB", { year: "numeric", month: "long", day: "numeric" });
}
