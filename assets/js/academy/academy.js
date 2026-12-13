// ===========================================================================
// 0x3bdo Academy — core module (auth + progress + certificates)
// Static front-end (GitHub Pages) talking to Firebase Auth + Firestore.
// Firebase modular SDK is loaded from the CDN (ESM), so there is no build step.
// ===========================================================================
import { initializeApp } from "https://www.gstatic.com/firebasejs/10.12.2/firebase-app.js";
import {
  getAuth, onAuthStateChanged, signOut,
  signInWithEmailAndPassword, createUserWithEmailAndPassword, sendEmailVerification,
  signInWithPopup, GoogleAuthProvider, GithubAuthProvider, updateProfile,
  sendPasswordResetEmail
} from "https://www.gstatic.com/firebasejs/10.12.2/firebase-auth.js";
import {
  getFirestore, doc, getDoc, setDoc, updateDoc, collection,
  serverTimestamp, runTransaction
} from "https://www.gstatic.com/firebasejs/10.12.2/firebase-firestore.js";
import { firebaseConfig, FIREBASE_READY, BRAND } from "./firebase-config.js";

export { BRAND, FIREBASE_READY };

let app, auth, db;
if (FIREBASE_READY) {
  app = initializeApp(firebaseConfig);
  auth = getAuth(app);
  db = getFirestore(app);
}
export { auth, db };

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
export function watchAuth(cb) {
  if (!FIREBASE_READY) { cb(null); return () => {}; }
  return onAuthStateChanged(auth, cb);
}
export const logout = () => signOut(auth);

export async function loginEmail(email, pw) {
  return signInWithEmailAndPassword(auth, email, pw);
}
export async function registerEmail(email, pw, name) {
  const cred = await createUserWithEmailAndPassword(auth, email, pw);
  if (name) await updateProfile(cred.user, { displayName: name });
  await sendEmailVerification(cred.user);
  await ensureUserDoc(cred.user);
  return cred;
}
export const resetPassword = (email) => sendPasswordResetEmail(auth, email);

export async function loginGoogle() {
  const cred = await signInWithPopup(auth, new GoogleAuthProvider());
  await ensureUserDoc(cred.user);
  return cred;
}
export async function loginGithub() {
  const cred = await signInWithPopup(auth, new GithubAuthProvider());
  await ensureUserDoc(cred.user);
  return cred;
}

async function ensureUserDoc(user) {
  const ref = doc(db, "users", user.uid);
  const snap = await getDoc(ref);
  if (!snap.exists()) {
    await setDoc(ref, {
      name: user.displayName || "",
      email: user.email || "",
      createdAt: serverTimestamp()
    });
  }
  return ref;
}

// --- Progress --------------------------------------------------------------
// Logged-out visitors get localStorage progress (per-device); logged-in users
// get it synced to Firestore so it follows them and can mint a certificate.
const lsKey = (courseId) => `academy:progress:${courseId}`;

export function localProgress(courseId) {
  try { return JSON.parse(localStorage.getItem(lsKey(courseId))) || { parts: [] }; }
  catch { return { parts: [] }; }
}
function saveLocal(courseId, parts) {
  localStorage.setItem(lsKey(courseId), JSON.stringify({ parts }));
}

export async function getProgress(courseId, user) {
  if (user && FIREBASE_READY) {
    const ref = doc(db, "users", user.uid, "progress", courseId);
    const snap = await getDoc(ref);
    return snap.exists() ? snap.data() : { parts: [], percent: 0 };
  }
  return localProgress(courseId);
}

// Mark one part complete. `n` is the 1-based part number. Returns new percent.
export async function markPart(courseId, n, total, user) {
  const parts = new Set((await getProgress(courseId, user)).parts || []);
  parts.add(n);
  const arr = [...parts].sort((a, b) => a - b);
  const percent = Math.round((arr.length / total) * 100);
  if (user && FIREBASE_READY) {
    const ref = doc(db, "users", user.uid, "progress", courseId);
    await setDoc(ref, {
      parts: arr, total, completed: arr.length, percent,
      updatedAt: serverTimestamp(),
      completedAt: percent === 100 ? serverTimestamp() : null
    }, { merge: true });
  } else {
    saveLocal(courseId, arr);
  }
  return percent;
}

export async function unmarkPart(courseId, n, total, user) {
  const parts = new Set((await getProgress(courseId, user)).parts || []);
  parts.delete(n);
  const arr = [...parts].sort((a, b) => a - b);
  const percent = Math.round((arr.length / total) * 100);
  if (user && FIREBASE_READY) {
    const ref = doc(db, "users", user.uid, "progress", courseId);
    await setDoc(ref, { parts: arr, total, completed: arr.length, percent, updatedAt: serverTimestamp(), completedAt: null }, { merge: true });
  } else {
    saveLocal(courseId, arr);
  }
  return percent;
}

// When a user signs in, lift any local progress into their account (union).
export async function syncLocalToCloud(user) {
  if (!user || !FIREBASE_READY) return;
  const courses = await loadCourses();
  for (const c of courses) {
    const local = localProgress(c.id).parts || [];
    if (!local.length) continue;
    const cloud = await getProgress(c.id, user);
    const union = [...new Set([...(cloud.parts || []), ...local])].sort((a, b) => a - b);
    const percent = Math.round((union.length / c.total) * 100);
    const ref = doc(db, "users", user.uid, "progress", c.id);
    await setDoc(ref, {
      parts: union, total: c.total, completed: union.length, percent,
      updatedAt: serverTimestamp(),
      completedAt: percent === 100 ? serverTimestamp() : null
    }, { merge: true });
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

// Issue (or fetch existing) certificate for a completed course.
// Firestore rules enforce that progress.percent == 100 before a doc is created,
// and that the caller owns the certificate — the client can't forge it.
export async function issueCertificate(courseId, user) {
  if (!user || !FIREBASE_READY) throw new Error("login-required");
  // One certificate per user+course: deterministic lookup doc.
  const lookupRef = doc(db, "users", user.uid, "certs", courseId);
  const existing = await getDoc(lookupRef);
  if (existing.exists()) {
    const certRef = doc(db, "certificates", existing.data().certId);
    const certSnap = await getDoc(certRef);
    if (certSnap.exists()) return { id: existing.data().certId, ...certSnap.data() };
  }

  const course = await getCourse(courseId);
  const progress = await getProgress(courseId, user);
  if (!progress || progress.percent !== 100) throw new Error("not-complete");

  // Create the public certificate doc + the user's private lookup atomically.
  const certId = newCertId();
  const certRef = doc(db, "certificates", certId);
  await runTransaction(db, async (tx) => {
    const c = await tx.get(certRef);
    if (c.exists()) throw new Error("id-collision"); // astronomically unlikely
    const payload = {
      uid: user.uid,
      name: user.displayName || (await getDoc(doc(db, "users", user.uid))).data()?.name || "Learner",
      courseId,
      courseTitle: course ? course.title : courseId,
      parts: course ? course.total : (progress.total || 0),
      issuer: BRAND.issuer,
      site: BRAND.site,
      issuedAt: serverTimestamp()
    };
    tx.set(certRef, payload);
    tx.set(lookupRef, { certId, issuedAt: serverTimestamp() });
  });
  const saved = await getDoc(certRef);
  return { id: certId, ...saved.data() };
}

// Public verification — no auth required (rules allow read on certificates).
export async function verifyCertificate(certId) {
  if (!FIREBASE_READY) throw new Error("not-configured");
  const snap = await getDoc(doc(db, "certificates", certId.trim().toUpperCase()));
  return snap.exists() ? { id: snap.id, ...snap.data() } : null;
}

export function fmtDate(ts) {
  const d = ts?.toDate ? ts.toDate() : (ts ? new Date(ts) : new Date());
  return d.toLocaleDateString("en-GB", { year: "numeric", month: "long", day: "numeric" });
}
