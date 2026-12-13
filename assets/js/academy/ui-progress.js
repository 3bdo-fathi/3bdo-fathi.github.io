// ===========================================================================
// 0x3bdo Academy — per-post widget (reading progress + end-of-part quiz)
// A part counts as complete when its short quiz is passed. Parts that don't
// have a quiz bank yet fall back to an honour "mark as read" button, so every
// course still works and can reach a certificate.
// ===========================================================================
import {
  base, getCourse, getProgress, markComplete, unmark, isComplete
} from "./academy.js";
import { hasQuiz, renderQuiz } from "./quiz.js";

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
  const quiz = await hasQuiz(seriesId, part);

  const render = () => {
    const { parts, percent } = getProgress(seriesId, course.total);
    const done = isComplete(seriesId, part, course.total);

    mount.innerHTML = "";
    const card = el("div", "ac-prog");
    card.appendChild(el("div", "ac-prog__head",
      `<span class="ac-prog__eyebrow">${course.category || "Course"}</span>
       <strong>${course.title}</strong>
       <span class="ac-prog__count">${parts.length} / ${course.total} parts</span>`));

    const bar = el("div", "ac-prog__bar");
    bar.appendChild(el("i", null, "")).style.width = percent + "%";
    card.appendChild(bar);

    if (done) {
      const row = el("div", "ac-prog__row");
      row.appendChild(el("span", "ac-prog__done", "✓ Part completed"));
      const undo = el("button", "ac-link", "undo");
      undo.addEventListener("click", () => { unmark(seriesId, part, course.total); render(); });
      row.appendChild(undo);
      if (percent === 100) {
        row.appendChild(el("a", "ac-btn ac-btn--gold",
          "🎓 Get your certificate")).href = `${BASE}/academy/?course=${seriesId}`;
      } else {
        row.appendChild(el("a", "ac-link",
          "Course progress →")).href = `${BASE}/academy/?course=${seriesId}`;
      }
      card.appendChild(row);
    } else if (quiz) {
      // Must pass the quiz to complete this part.
      const qmount = el("div", "ac-quiz-mount");
      card.appendChild(el("p", "ac-prog__note",
        "Pass this quick check to mark the part complete. Questions are drawn at random, so each attempt is different."));
      card.appendChild(qmount);
      renderQuiz(qmount, quiz, {
        onPass: () => { markComplete(seriesId, part, course.total); render(); }
      });
    } else {
      // No quiz for this part yet — honour "mark as read".
      const row = el("div", "ac-prog__row");
      const btn = el("button", "ac-btn ac-btn--primary", "Mark this part as read");
      btn.addEventListener("click", () => { markComplete(seriesId, part, course.total); render(); });
      row.appendChild(btn);
      row.appendChild(el("a", "ac-link",
        "Course progress →")).href = `${BASE}/academy/?course=${seriesId}`;
      card.appendChild(row);
    }

    card.appendChild(el("p", "ac-prog__note",
      "Progress is saved on this device. Finish every part to earn your certificate."));
    mount.appendChild(card);
  };

  render();
}

if (document.readyState !== "loading") boot();
else document.addEventListener("DOMContentLoaded", boot);
