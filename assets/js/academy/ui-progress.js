// ===========================================================================
// 0x3bdo Academy — per-post progress widget
// Dropped at the end of every series post. Lets the reader mark the part they
// just finished, shows a live course progress bar, and — at 100% — links
// straight to the certificate on the Academy page.
// ===========================================================================
import {
  FIREBASE_READY, watchAuth, getCourse, getProgress,
  markPart, unmarkPart, syncLocalToCloud
} from "./academy.js";

const BASE = document.documentElement.getAttribute("data-baseurl") || "";

function el(tag, cls, html) {
  const n = document.createElement(tag);
  if (cls) n.className = cls;
  if (html != null) n.innerHTML = html;
  return n;
}

async function boot() {
  const mount = document.getElementById("academy-progress");
  if (!mount) return;
  const seriesId = mount.getAttribute("data-course");   // slugified series id
  if (!seriesId) return;

  const course = await getCourse(seriesId);
  if (!course) return; // post not part of a known multi-part course

  // Find which part this page is by matching the current path to the manifest.
  const here = location.pathname.replace(/\/+$/, "");
  const match = (course.parts || []).find(
    (p) => p.url.replace(/\/+$/, "") === here);
  const part = match ? match.n : null;
  if (!part) return;

  mount.hidden = false;
  let user = null;

  const render = async () => {
    const prog = await getProgress(seriesId, user);
    const done = new Set(prog.parts || []);
    const isDone = done.has(part);
    const pct = Math.round((done.size / course.total) * 100);

    mount.innerHTML = "";
    const card = el("div", "ac-prog");

    card.appendChild(el("div", "ac-prog__head",
      `<span class="ac-prog__eyebrow">${course.category || "Course"}</span>
       <strong>${course.title}</strong>
       <span class="ac-prog__count">${done.size} / ${course.total} parts</span>`));

    const bar = el("div", "ac-prog__bar");
    bar.appendChild(el("i", null, "")).style.width = pct + "%";
    card.appendChild(bar);

    const row = el("div", "ac-prog__row");
    const btn = el("button", "ac-btn " + (isDone ? "ac-btn--done" : "ac-btn--primary"),
      isDone ? "✓ Part completed — click to undo" : "Mark this part as complete");
    btn.addEventListener("click", async () => {
      btn.disabled = true;
      if (isDone) await unmarkPart(seriesId, part, course.total, user);
      else await markPart(seriesId, part, course.total, user);
      await render();
    });
    row.appendChild(btn);

    if (pct === 100) {
      row.appendChild(el("a", "ac-btn ac-btn--gold",
        "🎓 Get your certificate")).href = `${BASE}/academy/?course=${seriesId}`;
    } else {
      row.appendChild(el("a", "ac-link",
        "View course progress →")).href = `${BASE}/academy/?course=${seriesId}`;
    }
    card.appendChild(row);

    const note = user
      ? `Signed in — progress is saved to your account.`
      : (FIREBASE_READY
          ? `Progress is saved on this device. <a href="${BASE}/academy/">Sign in</a> to save it to your account and earn a certificate.`
          : `Progress is saved on this device.`);
    card.appendChild(el("p", "ac-prog__note", note));

    mount.appendChild(card);
  };

  if (FIREBASE_READY) {
    watchAuth(async (u) => {
      const wasAnon = !user;
      user = u;
      if (u && wasAnon) { try { await syncLocalToCloud(u); } catch (e) {} }
      await render();
    });
  } else {
    await render();
  }
}

if (document.readyState !== "loading") boot();
else document.addEventListener("DOMContentLoaded", boot);
