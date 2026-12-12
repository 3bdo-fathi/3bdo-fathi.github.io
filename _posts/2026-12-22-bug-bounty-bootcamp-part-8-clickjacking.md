---
mermaid: true
title: "Bug Bounty Bootcamp: Part 8 - Clickjacking"
date: 2026-12-22 09:00:00 +0200
categories: [Cyber Security, Web Security]
tags: [bug-bounty, bug-bounty-bootcamp, clickjacking, ui-redressing, x-frame-options, csp, web-security, vickie-li]
description: "Tricking users into clicking what they can't see. A study guide built from Chapter 8 of Vickie Li's Bug Bounty Bootcamp: what clickjacking (UI redressing) is, how invisible iframes and opacity overlays work, how to find and prove a framed state-changing action, variants like drag-and-drop and keystroke theft, why SameSite cookies and framebusting defeat many PoCs, and the defenses — X-Frame-Options and CSP frame-ancestors. Expanded with diagrams and hands-on practice."
image:
  path: /assets/images/posts/bug-bounty-bootcamp/part-8-cover.png
  alt: "Bug Bounty Bootcamp Part 8 - Clickjacking"
series: "Bug Bounty Bootcamp"
toc: true
---

**Clickjacking** — also called **UI redressing** — tricks a victim into clicking something they never meant to. The attacker loads a real, logged-in page inside an invisible frame on their own site, lines up a sensitive button under the victim's cursor, and overlays bait they *do* want to click. The victim thinks they're playing a game or claiming a prize; they're actually transferring money, changing a setting, or confirming an OAuth grant. This part covers how it works, how to find and prove it, its variants, and the headers that stop it.

---

> **About this series.** I bought my own copy of *Bug Bounty Bootcamp* by Vickie Li (No Starch Press) and wrote these notes in my own words while studying it — a free, independent summary I'm sharing in the hope it helps someone getting into bug bounty. It is **not** a substitute for the book, which goes much deeper: if these notes help you, [buy a copy](https://nostarch.com/bug-bounty-bootcamp) and support the author. Everything here is for education and **authorized** testing only — test only systems you own or have explicit permission to test.
{: .prompt-info }

## Key Takeaways

- **Clickjacking** frames a target page in a transparent/overlaid iframe so the victim clicks a hidden control on the real site.
- It only matters when a **state-changing action** can be triggered with a click and the victim's existing **session** carries the request.
- A finding needs **proof in a real browser** — the page must frame *and* the sensitive action must actually fire cross-site. Header absence alone is not a bug.
- **SameSite cookies and framebusting JavaScript defeat many PoCs**; if the action's cookies aren't sent in the framed context, the attack fails.
- Variants include **drag-and-drop** data theft, **cursorjacking**, and **keystroke redressing**.
- Defenses: **`X-Frame-Options`** (legacy) and the modern **`Content-Security-Policy: frame-ancestors`**, plus `SameSite` cookies.

---

## What is clickjacking?

The attacker's page embeds the target site in an `<iframe>`, makes that frame transparent (`opacity: 0`) or hides it behind decoy content, and positions it so a sensitive button sits exactly where the victim will click. The victim interacts with what *looks* like the attacker's page, but their clicks land on the invisible real page underneath.

```mermaid
flowchart TD
    A["Attacker page<br/>(visible decoy: 'Click to win')"] --> F["Transparent iframe<br/>of target.com (opacity 0)"]
    F --> T["Real 'Delete account' /<br/>'Confirm payment' button"]
    V["Victim clicks decoy"] --> T
    T --> ACT["Action runs in victim's<br/>logged-in session"]
```

Because the framed page is the genuine site and the victim is logged in, the action executes with their authority — no XSS or injection needed. The whole trick is **visual deception plus an authenticated session**.

---

## How does the overlay work?

Two building blocks:

- **Framing** — `<iframe src="https://target.com/settings">` loads the real page.
- **Deception** — CSS stacks a decoy on top and either makes the frame invisible (`opacity:0`) or the decoy transparent, aligning the hidden button under the bait with `position`, `z-index` and pointer-events.

```html
<style>
  iframe { position:absolute; top:0; left:0; opacity:0; z-index:2; }
  #bait  { position:absolute; /* aligned under the target button */ z-index:1; }
</style>
<div id="bait">You won! Click here 🎁</div>
<iframe src="https://target.com/account/delete"></iframe>
```

The attacker tunes positions so the target's real button lands under the cursor when the victim clicks the bait. Some PoCs lower the iframe opacity slightly during testing to align elements, then set it to zero for the real attack.

---

## How do you find and prove it?

```mermaid
flowchart LR
    H["Check framing headers<br/>(XFO / CSP frame-ancestors)"] --> F{"Missing/weak?"}
    F -->|"No"| STOP["Not framable - no finding"]
    F -->|"Yes"| PoC["Build PoC: frame the real page"]
    PoC --> B{"Does it render framed?"}
    B -->|"No (framebuster/JS)"| STOP2["Defeated client-side"]
    B -->|"Yes"| ACT{"Can a click fire a<br/>state-changing action?"}
    ACT -->|"Yes, cookies sent"| CONF["Clickjacking confirmed"]
    ACT -->|"Cookies blocked (SameSite)"| STOP3["No real impact"]
```

1. **Check the headers.** Look for `X-Frame-Options` and `Content-Security-Policy: frame-ancestors`. Absence is a prerequisite, not a finding.
2. **Actually frame it.** Build an HTML page that iframes the target and open it in a real browser — confirm it renders rather than being blocked by framebusting JS.
3. **Confirm a sensitive action.** Find a one-click state-changing control (delete account, change email, confirm payment, authorize an app) and show that clicking through the frame fires it **in a logged-in session**, with cookies sent in the framed context.

> **Prove it end to end.** A report that only says "`X-Frame-Options` is missing" is usually rejected. You must show the page frames *and* that a meaningful action executes cross-site while logged in. If `SameSite` or a framebuster blocks the action, there's no impact to report.
{: .prompt-warning }

---

## What are the variants?

| Variant | Idea |
| --- | --- |
| **Classic clickjacking** | Single hidden click triggers one sensitive action |
| **Multi-step / likejacking** | Chain several aligned clicks (e.g., follow → confirm) |
| **Drag-and-drop** | Trick victim into dragging data out of or into the framed app, stealing or planting content |
| **Cursorjacking** | Fake cursor offset from the real one so clicks land elsewhere |
| **Keystroke redressing** | Overlay a hidden input so the victim's typing goes to the framed field |

The constant across variants: the victim's intent is redirected to the real application under the frame.

---

## Why do many clickjacking PoCs fail?

- **`SameSite` cookies.** If the target's session cookie is `SameSite=Lax` or `Strict`, it won't be sent on the cross-site framed request for many action types — so the action runs unauthenticated and fails. This is the most common reason a "framable" page still isn't exploitable.
- **Framebusting JavaScript.** Pages may detect being framed (`if (top !== self) top.location = self.location`) and break out, though older/naive framebusters can sometimes be defeated with `sandbox` attributes.
- **Actions needing confirmation or re-auth.** If the sensitive action requires a password, CSRF token, or extra confirmation that a single click can't supply, framing alone doesn't finish the job.

> **Check cookies before celebrating.** Frame the page, log in, perform the action through the frame, and verify in DevTools that the session cookie was actually sent. `SameSite` quietly kills a huge fraction of clickjacking PoCs.
{: .prompt-info }

---

## How is clickjacking prevented?

```mermaid
flowchart TD
    RESP["Page response"] --> CSP["CSP: frame-ancestors 'self'<br/>(or explicit allowlist)"]
    RESP --> XFO["X-Frame-Options: DENY / SAMEORIGIN<br/>(legacy, still honored)"]
    CSP --> SAFE["Browser refuses to frame"]
    XFO --> SAFE
    RESP --> SS["SameSite cookies<br/>(action won't authenticate in frame)"]
```

- **`Content-Security-Policy: frame-ancestors`** is the modern control — `'self'` or a strict allowlist tells browsers who may frame the page.
- **`X-Frame-Options: DENY` or `SAMEORIGIN`** is the legacy header, still widely honored; use alongside CSP for older browser coverage.
- **`SameSite` cookies** defend in depth by preventing the framed action from carrying the victim's session.
- Apply framing protection on **every sensitive page**, not just the homepage — the attacker frames the specific action route.

---

## Tools of the Trade

| Tool | Role |
| --- | --- |
| **Burp Suite — Clickbandit** | Generates a working clickjacking PoC from a recorded click |
| **Burp / nuclei** (header checks) | Flag missing `X-Frame-Options` / CSP `frame-ancestors` at scale |
| **A plain HTML file + browser** | The real test — framing must work in a live, logged-in browser |
| **DevTools (Application → Cookies)** | Verify the session cookie is actually sent in the framed context |
| **`curl -I`** | Quick header inspection for framing policy |

```mermaid
flowchart LR
    SCAN["nuclei: missing XFO/CSP?"] --> CB["Burp Clickbandit: auto-build PoC"]
    CB --> BR["Open PoC in logged-in browser"]
    BR --> DT["DevTools: cookie sent in frame?"]
    DT -->|"Yes + action fires"| OK["Valid finding (with impact)"]
    DT -->|"SameSite blocks / framebuster"| NO["Not exploitable - document why"]
```

> **Clickbandit does the alignment for you.** Instead of hand-tuning CSS offsets, use Burp's Clickbandit: you click the target action once in a guided session and it emits a ready PoC page. Then your job is just to confirm cookies and impact.
{: .prompt-tip }

---

## Command & Payload Cheat Sheet

Header check:

```bash
curl -sI https://target/account/delete | grep -iE 'x-frame-options|content-security-policy'
# No XFO and no 'frame-ancestors' in CSP = framable (necessary, not sufficient)
```

Minimal PoC template (align the iframe so the sensitive button sits under the decoy):

```html
<!DOCTYPE html>
<style>
  iframe{ position:absolute; top:0; left:0; width:1000px; height:800px;
          opacity:0.0; z-index:2; }           /* set to 0.1 while aligning */
  #decoy{ position:absolute; top:410px; left:300px; z-index:1;
          font:700 20px sans-serif; }
</style>
<div id="decoy">🎁 Click to claim your prize</div>
<iframe src="https://target/account/delete"></iframe>
```

Drag-and-drop data-theft variant and framebuster test:

```html
<!-- Try to defeat a naive framebuster with sandbox (modern browsers often still block) -->
<iframe sandbox="allow-forms allow-scripts allow-same-origin"
        src="https://target/settings"></iframe>
```

Verification checklist before reporting: (1) page renders in the frame, (2) a sensitive one-click action exists, (3) the action fires while logged in, (4) DevTools shows the session cookie was sent cross-site (not blocked by `SameSite`).

---

## Good Practice and Common Pitfalls

- **Lead with impact, not headers.** Identify a concrete one-click action and prove it fires; don't report a missing header in isolation.
- **Test in a real, logged-in browser** — Burp's response view won't tell you whether framing and cookies actually work.
- **Verify `SameSite` behavior** before claiming exploitability; it defeats most naive PoCs.
- **Try to bypass framebusters** with the iframe `sandbox` attribute only where it's legitimately in scope — and note it's often patched in modern browsers.
- **Target the exact sensitive route**, since protection is applied per-response and the home page being protected says nothing about `/account/delete`.
- **Keep PoCs self-contained** — a single HTML file the triager can open to reproduce.

---

## Hands-On Practice

- Build a minimal HTML page that frames a deliberately vulnerable lab (PortSwigger Academy clickjacking labs) and align a decoy over a sensitive button.
- Confirm the framed action fires in a logged-in session, then re-test with the target cookie set to `SameSite=Lax` and observe the failure.
- Add `Content-Security-Policy: frame-ancestors 'none'` to a test page and verify the browser refuses to frame it.
- Reproduce a **drag-and-drop** clickjacking PoC to move text out of a framed field.
- Try to defeat a simple framebuster using the iframe `sandbox` attribute and note which browsers still block it.

---

## Frequently Asked Questions

**Is a missing `X-Frame-Options` header enough to report as clickjacking?**  
No. A missing framing header only means the page *could* be framed. A valid finding also requires a sensitive, state-changing action that a single (or few) click can trigger, and proof that the action actually executes cross-site in a logged-in session. Many programs reject bare "header missing" reports; show the end-to-end attack with real impact instead.

**Why does my clickjacking PoC frame the page but the action never happens?**  
Usually `SameSite` cookies. If the target's session cookie is `SameSite=Lax` or `Strict`, the browser won't attach it to the cross-site framed request, so the action runs without the victim's session and fails. Framebusting JavaScript that breaks the page out of the frame, or actions that require a password/CSRF token/confirmation, also stop single-click PoCs.

**What's the difference between clickjacking and CSRF?**  
Both make a victim perform an unintended action, but by different means. CSRF forges the request itself using the victim's cookies, with no UI involved. Clickjacking keeps the real UI and tricks the victim into *physically clicking* the genuine control through an invisible frame. They sometimes overlap, and `SameSite` cookies plus framing protection defend against both.

**What are the modern defenses?**  
The primary control is `Content-Security-Policy: frame-ancestors`, set to `'self'` or a strict allowlist of hosts allowed to frame the page. The legacy `X-Frame-Options: DENY`/`SAMEORIGIN` header is still honored and worth adding for older browsers. `SameSite` cookies provide defense in depth by preventing the framed action from authenticating. Apply these on every sensitive route, not just the home page.

**Does clickjacking still earn bounties?**  
Yes, but only with demonstrated impact. A framable page where one click confirms a payment, deletes an account, changes an email, or authorizes an OAuth app — proven in a real logged-in browser with cookies actually sent — is a legitimate finding. A framable page with no meaningful one-click action, or where `SameSite`/framebusting blocks execution, generally isn't.

---

## Related

- **[Part 7: Open Redirects](/posts/bug-bounty-bootcamp-part-7-open-redirects/)** — another "small" bug whose value is in the chain.
- **[Part 9: Cross-Site Request Forgery](/posts/bug-bounty-bootcamp-part-9-cross-site-request-forgery-csrf/)** — the sibling attack that forges the request instead of the click.
- **[Part 6: Cross-Site Scripting](/posts/bug-bounty-bootcamp-part-6-cross-site-scripting-xss/)** — when you can inject script, you rarely need to redress the UI.

---

## References

* [Bug Bounty Bootcamp — Vickie Li (No Starch Press)](https://nostarch.com/bug-bounty-bootcamp) — the book this series is built from.
* [HackTricks — Clickjacking](https://book.hacktricks.xyz/pentesting-web/clickjacking) — PoC patterns and defeats.
* [PayloadsAllTheThings — Clickjacking](https://github.com/swisskyrepo/PayloadsAllTheThings/tree/master/Clickjacking)
* [PortSwigger — clickjacking labs](https://portswigger.net/web-security/all-labs#clickjacking) — practice framing real actions.
* [HackerOne Hacktivity](https://hackerone.com/hacktivity) — disclosed clickjacking reports (and how impact is judged).
* [OWASP — Clickjacking](https://owasp.org/www-community/attacks/Clickjacking) · [Clickjacking Defense Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Clickjacking_Defense_Cheat_Sheet.html)
* [PortSwigger — Clickjacking (UI redressing)](https://portswigger.net/web-security/clickjacking)
* [MDN — CSP frame-ancestors](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Content-Security-Policy/frame-ancestors) · [X-Frame-Options](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/X-Frame-Options)
* [MDN — SameSite cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Set-Cookie/SameSite)

---

Clickjacking forges a *click*; the next bug forges the *request* behind it. **Cross-Site Request Forgery** makes a victim's browser send a state-changing request to a site they're logged into — no visible interaction required.
