---
mermaid: true
title: "Bug Bounty Bootcamp: Part 2 - Sustaining Your Success: Reports, Relationships and Bug Slumps"
date: 2026-12-16 09:00:00 +0200
categories: [Cyber Security, Web Security]
tags: [bug-bounty, bug-bounty-bootcamp, report-writing, vulnerability-report, triage, cvss, disclosure, web-security, vickie-li]
description: "Finding the bug is only half the job — getting it fixed and paid is the other half. A study guide built from Chapter 2 of Vickie Li's Bug Bounty Bootcamp: the eight parts of a report that gets triaged (title, summary, severity, repro steps, PoC, impact, mitigation, validation), the report states you'll see (need-more-info, informative, duplicate, N/A, triaged, resolved), how to handle conflict professionally, why your reports get dismissed, and how to climb out of a bug slump — expanded with CVSS, templates, diagrams and hands-on practice."
image:
  path: /assets/images/posts/bug-bounty-bootcamp/part-2-cover.png
  alt: "Bug Bounty Bootcamp Part 2 - Writing Reports That Get Paid"
series: "Bug Bounty Bootcamp"
toc: true
---

Part 1 was about *picking* a program. This part is about *succeeding* in one. A bug bounty hunter's job isn't just finding vulnerabilities — it's **explaining** them so clearly that the security team can reproduce, prioritize and fix them fast. A great bug buried in a bad report pays nothing. So we break down the **eight parts of a report that gets triaged**, the **report states** you'll live through after you hit submit, how to **handle conflict** without torching your reputation, the reasons reports get dismissed, and what to do when you hit the inevitable **bug slump**. This is the unglamorous craft that separates hunters who get paid from hunters who just find bugs.

---

> **About this series.** I bought my own copy of *Bug Bounty Bootcamp* by Vickie Li (No Starch Press) and wrote these notes in my own words while studying it — a free, independent summary I'm sharing in the hope it helps someone getting into bug bounty. It is **not** a substitute for the book, which goes much deeper: if these notes help you, [buy a copy](https://nostarch.com/bug-bounty-bootcamp) and support the author. Everything here is for education and **authorized** testing only — test only systems you own or have explicit permission to test.
{: .prompt-info }

## Key Takeaways

- A report has **eight parts**: descriptive **title**, clear **summary**, honest **severity**, explicit **steps to reproduce**, a **proof of concept**, a realistic **impact/attack scenario**, optional **mitigation**, and a final **validation** pass.
- Write for a stranger: assume the reader has **no knowledge** of the bug and often isn't a security specialist — be verbose on substance, concise on fluff.
- **Severity** communicates how bad the consequences are; **impact/attack scenario** shows what those consequences actually look like — they're different sections.
- Your report moves through **states**: *need more information → informative / duplicate / N/A → triaged → resolved*. Only **triaged/resolved** pay.
- Handle **conflict** by fixing real mistakes first, then calmly re-arguing validity, severity or payout with evidence — never with resentment.
- Reports get dismissed because they're **out of scope**, the company **doesn't care** about that issue, you **didn't chain** minor bugs, or you **communicated impact poorly**.
- Stuck? **Take a break, build a new skill, then return with a fresh angle** — bug slumps are normal and temporary.

---

## What makes a vulnerability report that gets triaged?

A good report helps the team reproduce the exploit, route it to the right engineers, and fix it before a malicious actor finds the same hole. Build every report from these eight parts.

```mermaid
flowchart TD
    T["1. Title (one-line, what and where)"] --> S["2. Summary (endpoint, params, what happens)"]
    S --> SEV["3. Severity (Low to Critical)"]
    SEV --> R["4. Steps to reproduce (explicit, from zero)"]
    R --> POC["5. Proof of concept (file, script, video)"]
    POC --> I["6. Impact and attack scenario"]
    I --> M["7. Mitigation (only if you know the root cause)"]
    M --> V["8. Validate (re-check before sending)"]
```

### 1. A descriptive title

One sentence that answers *what* the bug is, *where* it is, and its likely *severity*. Weak: "IDOR on a Critical Endpoint." Strong: **"IDOR on `/change_password` lets any user take over any account."**

### 2. A clear summary

The details that didn't fit in the title — the endpoint, the parameters, how you found it. Clear and concise, containing *what* the bug is, *where* it lives, and what an attacker gains.

> **Example summary.** The `/change_password` endpoint takes two POST parameters, `user_id` and `new_password`. It never checks that `user_id` belongs to the logged-in user, so any user can reset anyone's password by changing `user_id`.
{: .prompt-info }

### 3. An honest severity assessment

Help the team prioritize with a single line like `Severity: High`. Use a consistent scale, and lean on **CVSS** or a platform's rating system when unsure.

| Severity | Meaning | Example |
| --- | --- | --- |
| **Low** | Little real damage | Open redirect usable only for phishing |
| **Medium** | Moderate impact, or a high-severity bug that's hard to exploit | CSRF on password change |
| **High** | Hits many users, consequences are serious | Open redirect that steals OAuth tokens |
| **Critical** | Endangers most users or core infrastructure | SQLi leading to RCE on production |

> **Severity is relative to the business.** A leaked birth date is trivial on a dating site (age is public) but serious on a job-search site (age discrimination). Banking data leaks are almost always high. Customize the rating to what the company actually cares about.
{: .prompt-tip }

### 4. Explicit steps to reproduce

Assume the reader knows nothing about your bug or the app. Spell out prerequisites (e.g. *"create two accounts, A and B"*), then number every click and request. Vague steps are the top cause of a "need more information" bounce.

### 5. A proof of concept

For complex bugs, attach a PoC that does the work for them — a CSRF HTML file, a crafted XML/DOCX, a short screen-recording. A PoC saves the team from building the attack themselves.

### 6. Impact and attack scenario

Separate from severity: here you *tell the story* of exploitation. Put on the attacker's hat and escalate realistically to the worst plausible case — without overstating or inventing hypotheticals.

### 7. Possible mitigations

Optional, and only when you genuinely understand the root cause. Point a direction (e.g. "validate that `user_id` belongs to the session") without pretending to know the internal codebase.

### 8. Validate the report

Re-read it. Follow your own repro steps. Open your own PoC files. Catching one broken URL here prevents an invalid report and a wasted round-trip.

> **Write what you'd want to read.** Be verbose on relevant detail, concise on everything else — no greetings, jokes, leetspeak or memes. A report is a business document. Worst case of being wordy: two extra minutes of reading. Worst case of omitting a detail: the fix is delayed and an attacker beats the patch.
{: .prompt-warning }

---

## A report template you can copy

Keep this in your notes and fill it in every time — it forces all eight parts and reads the way triagers expect. Lift it as-is:

```markdown
## Title
[Vuln type] on [endpoint] leads to [impact] — e.g.
"IDOR on /api/change_password lets any user take over any account"

## Summary
The [endpoint] takes [parameters]. It fails to [missing check],
so [who] can [do what] by [how]. Discovered via [tool/flow].

## Severity
Severity: [Low / Medium / High / Critical]
CVSS: [vector string]  (e.g. CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N = 8.1 High)

## Steps to Reproduce
Prerequisites: [e.g. create two accounts, A and B]
1. [explicit step with exact clicks / request]
2. [intercept the request to <endpoint>]
3. [change <param> from A's value to B's value]
4. [observe the result that proves the bug]

## Proof of Concept
[attached: poc.html / request.txt / screen-recording.mp4]
[or inline: the exact request/response, redacting your own session]

## Impact
If exploited, an attacker can [realistic worst case]. Because
[mitigating/aggravating factors], the blast radius is [scope].

## Suggested Mitigation (optional)
[Only if you understand the root cause] The server should
[validate X / enforce Y]; unauthorized requests should be rejected
and logged.
```

> **CVSS in ten seconds.** A score is just a vector you build from a few drop-downs at the [FIRST calculator](https://www.first.org/cvss/calculator/3.1): attack vector (Network?), complexity (Low?), privileges required, user interaction, and the C/I/A impact. An unauthenticated remote account-takeover lands Critical; a self-only info leak lands Low. Paste the **vector string** in your report so the team can see exactly how you scored it.
{: .prompt-tip }

---

## What happens after you hit submit? (report states)

Once submitted, the team classifies your report into a **state** that changes as mitigation progresses. Only two of them pay.

```mermaid
flowchart LR
    SUB["Submitted"] --> NMI["Need more info"]
    NMI -->|you clarify| TRI["Triaged (validated)"]
    SUB --> INF["Informative (valid, won't fix)"]
    SUB --> DUP["Duplicate (someone was first)"]
    SUB --> NA["N/A (not a valid issue)"]
    SUB --> TRI
    TRI --> RES["Resolved (fixed + paid)"]
```

| State | What it means | What you do |
| --- | --- | --- |
| **Need more information** | They couldn't reproduce or understand it | Revise, add the missing detail, answer their questions |
| **Informative** | Valid concern, not worth a fix (no bounty) | Note it; try to **chain** it into something bigger later |
| **Duplicate** | Someone reported it first (no bounty) | Help resolve; try to escalate into a *separate* bigger bug |
| **N/A** | No valid security issue (technical error or intended behavior) | Move on and keep hunting |
| **Triaged** | Validated — usually means a bounty is coming | Stay responsive; supply anything they ask |
| **Resolved** | Fixed — payment arrives here if it's a paid program | Celebrate; keep hunting |

---

## How do you handle conflict without hurting your reputation?

Disagreements over validity, severity or payout are inevitable, and handling them professionally is a career skill. A rude hunter gets banned; a composed one gets rewarded and re-invited.

```mermaid
flowchart TD
    D["You disagree with the team"] --> C{"Was there a mistake in your report?"}
    C -->|Yes| FIX["Send a corrected follow-up fast"]
    C -->|No| ARG["Re-explain validity with evidence"]
    ARG --> SEVD{"Is it about severity?"}
    SEVD -->|Yes| SCN["Walk through real attack scenarios to show impact"]
    SEVD -->|No, it's payout| PAY["Ask their reasoning, make your case calmly, no resentment"]
    FIX --> MED["Still stuck? Ask platform or other engineers to mediate"]
    SCN --> MED
    PAY --> MED
    MED --> RESPECT["Respect the final decision"]
```

The order matters: **check your own work first** (most "informative/N/A" calls come from a technical or writing mistake), then re-argue calmly with evidence, then escalate to **mediation** if needed. Whatever happens, never demand more money without explanation, and respect the final call.

---

## Why do your reports keep getting dismissed?

Three verdicts never pay: **N/A, informative, duplicate**. Cutting them down saves everyone time.

| Reason | Fix |
| --- | --- |
| **Out of scope** (most N/As) | Read the policy carefully and repeatedly; stay in bounds |
| **The company doesn't care** (informatives) | Put yourself in their shoes — learn the business and target what they value |
| **You report the first minor bug you find** | **Chain** low-severity findings into something critical before reporting |
| **You communicate impact poorly** | Even a real bug dies if the team can't see why it matters — write the impact clearly |
| **Duplicates** | Reduce them with large scopes, private programs, deep recon and a unique methodology |

> **Chain, don't dump.** Instead of reporting an open redirect on its own (likely informative), save it and use it inside a bigger attack — an SSRF, an OAuth-token theft, an account takeover. A chain of "minor" issues is often a critical bug.
{: .prompt-tip }

---

## How do you build a lasting relationship with a security team?

Your job doesn't end at submit. Helping the team through the fix builds trust that gets future reports resolved faster — and has landed some hunters interviews and job offers.

- **Always submit validated reports.** Don't spam, pester for money, or abuse the team — that gets you banned.
- **Learn each team's style.** How much detail and media do they expect? Read their disclosed reports and adapt.
- **Support them through resolution.** Many pay on triage — don't vanish afterward. If asked, help confirm the fix, and take paid **retests** when offered.

---

## What do you do when you're stuck in a bug slump?

Going days or weeks without a find is **normal**, especially early. Vickie Li's three-step reset:

```mermaid
flowchart LR
    STUCK["Bug slump"] --> B1["1. Take a break (rest beats grinding)"]
    B1 --> B2["2. Build a skill (OWASP guides, a new technique, CTFs)"]
    B2 --> B3["3. Return with a fresh angle"]
    B3 --> TIPS["Diversify targets, hunt specific bug classes, look for weird behavior to chain"]
```

1. **Take a break.** Hunting is mentally draining; creativity returns after rest.
2. **Build your skill set.** Solidify fundamentals with the **OWASP testing guides**, learn one new technique or recon angle, and play **CTFs** to meet new vulnerability classes.
3. **Gain a fresh perspective.** Keep a few targets to rotate between, hunt for *specific* bug classes rather than wandering, and hunt for **weird behavior** you can chain rather than a single silver-bullet vuln.

---

## Good Practice and Common Pitfalls

- **Lead with a title that sells the impact** — it's the first (sometimes only) thing read closely.
- **Separate severity from impact.** One rates the consequence; the other narrates it.
- **Never assume knowledge.** Over-explaining costs minutes; under-explaining costs the fix.
- **Only propose mitigations you understand.** A wrong fix suggestion confuses the reader.
- **Validate before sending** — follow your own steps, open your own PoC.
- **Stay professional in every message**, especially in conflict. Reputation is the whole game.
- **Keep an "informatives" log** — today's dismissed bug is tomorrow's chain link.

---

## Hands-On Practice

- Take a bug you've found (or a lab bug, e.g. on **PortSwigger Web Security Academy**) and write a **full eight-part report** for it.
- Score that bug with the **CVSS v3.1 calculator** and compare your gut severity to the computed one.
- Build a reusable **report template** (title / summary / severity / steps / PoC / impact / mitigation) in your notes tool.
- Read **five disclosed reports** on HackerOne Hacktivity and mark which of the eight parts each one does well or badly.
- Draft a **CSRF PoC HTML file** for a test app so you've got a working PoC pattern ready to reuse.

---

## Frequently Asked Questions

**What are the parts of a good vulnerability report?**  
A descriptive title, a clear summary, an honest severity rating, explicit steps to reproduce, a proof of concept, an impact/attack-scenario section, optional mitigation advice, and a final validation pass. Together they let a stranger reproduce, prioritize and fix the bug quickly.

**What's the difference between severity and impact in a report?**  
Severity rates *how bad* the consequences are (Low to Critical), usually as a single line or a CVSS score. Impact *narrates* those consequences — the realistic attack scenario showing what an attacker actually achieves. Severity is the number; impact is the story behind it.

**My report was marked "informative" — what does that mean?**  
The team agrees it's a real security concern but won't fix it, so there's no bounty. It often happens with low-severity, best-practice issues the business doesn't prioritize. Keep a note of it and try to chain it into a higher-impact bug later.

**Why do so many reports get rejected as N/A?**  
Most commonly because they're out of scope, so read the policy carefully and stay in bounds. N/A also happens when the report has a technical error or describes intended application behavior. Validating your own report before sending cuts most of these.

**How do I get unstuck during a bug slump?**  
Take an actual break, then use the downtime to build a skill — work through OWASP testing guides, learn a new technique or recon angle, and play CTFs. Come back with a fresh angle: rotate targets, hunt specific bug classes, and look for weird behavior you can chain rather than one silver-bullet vulnerability.

---

## Related

- **[Part 1: Picking a Bug Bounty Program](/posts/bug-bounty-bootcamp-part-1-picking-a-program/)** — choosing a target you can succeed in, and reading scope/payout/response metrics.
- **[Part 3: How the Internet Works](/posts/bug-bounty-bootcamp-part-3-how-the-internet-works/)** — the HTTP, session and token foundations you'll cite in your reports.
- **[Application Security & DevSecOps — Part 1](/posts/appsec-devsecops-part-1-introduction-and-roadmap/)** — the triage side of the table: how security teams receive and prioritize what you report.

---

## References

* [Bug Bounty Bootcamp — Vickie Li (No Starch Press)](https://nostarch.com/bug-bounty-bootcamp) — the book this series is built from.
* [HackerOne — writing quality reports](https://docs.hackerone.com/en/articles/8368814-quality-reports) — what triagers want to see.
* [FIRST — CVSS v3.1 calculator & specification](https://www.first.org/cvss/calculator/3.1) — score severity consistently.
* [Google Bug Hunter University — learn](https://bughunters.google.com/learn) — report-writing and impact guidance.
* [PortSwigger — how to write a good vulnerability report](https://portswigger.net/web-security) — framing and reproduction steps.
* [CVSS v3.1 Specification (FIRST)](https://www.first.org/cvss/v3.1/specification-document) · [CVSS v3.1 Calculator](https://www.first.org/cvss/calculator/3.1)
* [HackerOne — severity / CVSS calculator](https://docs.hackerone.com/en/articles/8368457-severity) · [Hacktivity (disclosed reports)](https://hackerone.com/hacktivity)
* [Bugcrowd — Vulnerability Rating Taxonomy (VRT)](https://bugcrowd.com/vulnerability-rating-taxonomy)
* [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/) · [OWASP Mobile Security Testing Guide](https://owasp.org/www-project-mobile-application-security-testing-guide/)
* [PortSwigger Web Security Academy — free labs](https://portswigger.net/web-security)
* [How to write a good vulnerability report (HackerOne)](https://www.hackerone.com/vulnerability-management/how-write-vulnerability-report)
* [disclose.io — coordinated disclosure terms](https://disclose.io/)

---

Next up, **Part 3** goes back to fundamentals every hunter needs in their bones: how the internet actually works — DNS, ports, HTTP requests and responses, sessions and cookies, tokens and JWTs (and how they're attacked), and the Same-Origin Policy.
