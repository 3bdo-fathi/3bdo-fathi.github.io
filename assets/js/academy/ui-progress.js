// ===========================================================================
// 0x3bdo Academy — per-post reading widget.
// A part counts as complete when the reader has read it through and marks it
// done. The "mark complete" button unlocks once the reader reaches the end of
// the article, so completion reflects actual reading. No quizzes.
// ===========================================================================
import {
  base, getCourse, getProgress, markComplete, unmark, isComplete
} from "./academy.js";

const BASE = base();
function el(tag, cls, html) {
  const n = document.createElement(tag);
  if (cls) n.className = cls;
  if (html != null) n.innerHTML = html;
  return n;
}

async function boot() {
  const mount = document.getElementById("academy-progress");
  if (!mount) return;
  const seriesId = mount.getAttribute("data-course");
  if (!seriesId) return;

  const course = await getCourse(seriesId);
  if (!course) return;

  const here = location.pathname.replace(/\/+$/, "");
  const match = (course.parts || []).find((p) => p.url.replace(/\/+$/, "") === here);
  const part = match ? match.n : null;
  if (!part) return;

  mount.hidden = false;

  // The reader has to reach the widget (it sits at the foot of the article)
  // before completing. Once seen, stay unlocked for this page view.
  let reachedEnd = isComplete(seriesId, part, course.total);

  const render = () => {
    const { parts, percent } = getProgress(seriesId, course.total);
    const done = isComplete(seriesId, part, course.total);
    const left = course.total - parts.length;

    mount.innerHTML = "";
    const card = el("div", "ac-prog" + (done ? " is-done" : ""));

    card.appendChild(el("div", "ac-prog__head",
      `<span class="ac-prog__eyebrow">${course.category || "Course"}</span>
       <strong>${course.title}</strong>
       <span class="ac-prog__count">${parts.length} / ${course.total} parts</span>`));

    const bar = el("div", "ac-prog__bar");
    bar.appendChild(el("i", null, "")).style.width = percent + "%";
    card.appendChild(bar);

    const row = el("div", "ac-prog__row");

    if (done) {
      row.appendChild(el("span", "ac-prog__done", "✓ Part completed"));
      const undo = el("button", "ac-link", "undo");
      undo.addEventListener("click", () => { unmark(seriesId, part, course.total); render(); });
      row.appendChild(undo);
      if (percent === 100) {
        row.appendChild(el("a", "ac-btn ac-btn--gold",
          "🎓 Get your certificate")).href = `${BASE}/academy/?course=${seriesId}`;
      } else {
        const next = (course.parts || []).find((p) => p.n === part + 1);
        if (next) {
          row.appendChild(el("a", "ac-btn ac-btn--primary", "Next part →")).href = next.url;
        }
        row.appendChild(el("a", "ac-link",
          "All parts →")).href = `${BASE}/academy/?course=${seriesId}`;
      }
    } else {
      const btn = el("button", "ac-btn ac-btn--primary ac-prog__complete",
        reachedEnd ? "✓ Mark this part as complete" : "Read to the end to complete");
      btn.disabled = !reachedEnd;
      btn.addEventListener("click", () => { markComplete(seriesId, part, course.total); render(); });
      row.appendChild(btn);
      row.appendChild(el("a", "ac-link",
        "All parts →")).href = `${BASE}/academy/?course=${seriesId}`;
    }
    card.appendChild(row);

    const tail = done
      ? (percent === 100
          ? "Every part is done — your certificate is ready."
          : `Nice work. ${left} part${left === 1 ? "" : "s"} to go for the certificate.`)
      : "Progress is saved on this device. Finish every part to earn your certificate.";
    card.appendChild(el("p", "ac-prog__note", tail));

    mount.appendChild(card);
  };

  render();

  // Unlock the complete button when the reader reaches the widget.
  if (!reachedEnd && "IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      if (entries.some((e) => e.isIntersecting)) {
        reachedEnd = true;
        io.disconnect();
        if (!isComplete(seriesId, part, course.total)) render();
      }
    }, { rootMargin: "0px 0px -20% 0px" });
    io.observe(mount);
  }
}

if (document.readyState !== "loading") boot();
else document.addEventListener("DOMContentLoaded", boot);
