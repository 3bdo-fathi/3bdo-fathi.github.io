// ===========================================================================
// 0x3bdo Academy — quiz engine (static)
// Loads a per-course question bank from /assets/data/quiz/<courseId>.json,
// shows a random subset of a part's questions (shuffled), grades the attempt,
// and reports pass/fail. Each attempt differs, so it varies per person.
//
// Bank format:
//   {
//     "course": "bug-bounty-bootcamp",
//     "perAttempt": 3,          // optional, overrides global default
//     "passScore": 0.7,         // optional, overrides global default
//     "parts": {
//       "6": [
//         { "q": "…?", "choices": ["a","b","c","d"], "answer": 2, "explain": "…" },
//         …
//       ]
//     }
//   }
// ===========================================================================
import { base, QUIZ } from "./academy.js";

const _banks = {};
export async function loadBank(courseId) {
  if (courseId in _banks) return _banks[courseId];
  try {
    const res = await fetch(`${base()}/assets/data/quiz/${courseId}.json`, { cache: "no-cache" });
    _banks[courseId] = res.ok ? await res.json() : null;
  } catch { _banks[courseId] = null; }
  return _banks[courseId];
}

// Does this (course, part) have a quiz? -> settings, or null.
export async function hasQuiz(courseId, part) {
  const bank = await loadBank(courseId);
  const pool = bank && bank.parts && bank.parts[String(part)];
  if (!pool || !pool.length) return null;
  return {
    pool,
    perAttempt: Math.min(bank.perAttempt || QUIZ.perAttempt, pool.length),
    passScore: bank.passScore || QUIZ.passScore
  };
}

function shuffle(arr) {
  const a = arr.slice();
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

// Build one randomised attempt: a subset of questions, each with shuffled
// choices (tracking where the correct answer moved to).
function buildAttempt(settings) {
  const picked = shuffle(settings.pool).slice(0, settings.perAttempt);
  return picked.map((item) => {
    const order = shuffle(item.choices.map((_, i) => i));
    return {
      q: item.q,
      choices: order.map((i) => item.choices[i]),
      correct: order.indexOf(item.answer),
      explain: item.explain || ""
    };
  });
}

const esc = (s) => String(s == null ? "" : s)
  .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

// Render the quiz into `mount`. Calls onPass() once the learner passes.
export function renderQuiz(mount, settings, { onPass } = {}) {
  let attempt = buildAttempt(settings);

  const draw = (review) => {
    const need = Math.ceil(settings.pool.length ? settings.perAttempt * settings.passScore : 0);
    mount.innerHTML = `
      <div class="ac-quiz">
        <div class="ac-quiz__head">
          <strong>Quick check</strong>
          <span class="ac-quiz__meta">${attempt.length} questions · pass ${Math.round(settings.passScore * 100)}%</span>
        </div>
        <form class="ac-quiz__form">
          ${attempt.map((item, qi) => `
            <fieldset class="ac-quiz__q" data-q="${qi}">
              <legend>${qi + 1}. ${esc(item.q)}</legend>
              ${item.choices.map((ch, ci) => `
                <label class="ac-quiz__opt">
                  <input type="radio" name="q${qi}" value="${ci}">
                  <span>${esc(ch)}</span>
                </label>`).join("")}
              <p class="ac-quiz__explain" hidden></p>
            </fieldset>`).join("")}
          <div class="ac-quiz__row">
            <button type="submit" class="ac-btn ac-btn--primary">Submit answers</button>
            <span class="ac-quiz__score" aria-live="polite"></span>
          </div>
        </form>
      </div>`;

    const form = mount.querySelector(".ac-quiz__form");
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      let correct = 0;
      attempt.forEach((item, qi) => {
        const chosen = form.querySelector(`input[name="q${qi}"]:checked`);
        const fs = form.querySelector(`fieldset[data-q="${qi}"]`);
        fs.classList.remove("is-right", "is-wrong");
        const exp = fs.querySelector(".ac-quiz__explain");
        if (chosen && Number(chosen.value) === item.correct) {
          correct++; fs.classList.add("is-right");
        } else {
          fs.classList.add("is-wrong");
        }
        // mark the correct option
        fs.querySelectorAll(".ac-quiz__opt")[item.correct].classList.add("is-answer");
        if (item.explain) { exp.textContent = item.explain; exp.hidden = false; }
      });

      const ratio = correct / attempt.length;
      const passed = ratio >= settings.passScore;
      const scoreEl = form.querySelector(".ac-quiz__score");
      scoreEl.textContent = `${correct}/${attempt.length} — ${passed ? "Passed ✓" : "Not yet"}`;
      scoreEl.className = "ac-quiz__score " + (passed ? "is-pass" : "is-fail");

      const btn = form.querySelector("button[type=submit]");
      if (passed) {
        btn.remove();
        if (onPass) onPass();
      } else {
        btn.type = "button";
        btn.textContent = "Try again (new questions)";
        btn.onclick = () => { attempt = buildAttempt(settings); draw(); };
      }
    });
  };

  draw();
}
