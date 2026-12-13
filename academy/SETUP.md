# 0x3bdo Academy — how it works

The Academy is **100% static** — it ships with the blog on GitHub Pages and
needs **no server, no database, and no login**. Everything runs in the
reader's browser. There is nothing to install or configure.

## The flow

1. **Read + quiz.** Every multi-part course post shows a widget at the bottom:
   a short **quick check** (a few multiple-choice questions, drawn at random so
   each attempt differs). Passing it marks that part complete. Parts that don't
   have a question bank yet fall back to an honour "mark as read" button, so
   every course still works.
2. **Progress** is saved in the browser (`localStorage`), per device — a bar
   fills up as parts are completed.
3. **Certificate.** On `/academy/`, once a course hits 100%, the reader types
   the name they want on the certificate and downloads it as **PDF or PNG**. It
   carries a unique ID, the blog name, and the author's seal.
4. **Verify.** Each certificate has a self-describing **verification code**
   (checksum-protected). Anyone can paste it at `/academy/verify/` to read the
   certificate's details and confirm it's well-formed — entirely offline.

## Adding quizzes to a course

Question banks live in **`assets/data/quiz/<course-id>.json`**, where
`<course-id>` is the slugified series name (see `/assets/data/courses.json`).
Format:

```json
{
  "course": "bug-bounty-bootcamp",
  "perAttempt": 3,
  "passScore": 0.7,
  "parts": {
    "6": [
      {
        "q": "Which header best mitigates reflected XSS?",
        "choices": ["X-Frame-Options", "Content-Security-Policy", "X-XSS-Protection", "Referrer-Policy"],
        "answer": 1,
        "explain": "A strict CSP limits where scripts may load/execute from."
      }
    ]
  }
}
```

- The key in `parts` is the **part number** (1-based, matching the order in the
  course manifest).
- `answer` is the **0-based index** of the correct choice.
- Put several questions in each part's array; `perAttempt` of them are shown at
  random, with the choices shuffled, so the quiz varies per person and per try.
- No file / no entry for a part → that part uses the "mark as read" fallback.

Currently bundled: **`bug-bounty-bootcamp.json`** (all 25 parts). Add more
courses by dropping in another file — no code changes needed.

## Scope note

These are **non-accredited, educational** completion badges for this blog's own
courses — a record that someone read the material and passed its checks. They
are intentionally *not* modelled on, and must not be confused with, any
real-world (vendor or commercial) certification. The verification code is
tamper-evident, not cryptographically unforgeable — that's by design for an
honour-based badge.
