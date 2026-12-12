---
mermaid: true
title: "Bug Bounty Bootcamp: Part 22 - Conducting Code Reviews"
date: 2027-01-05 09:00:00 +0200
categories: [Cyber Security, Web Security]
tags: [bug-bounty, bug-bounty-bootcamp, code-review, source-code-audit, sast, grep, web-security, vickie-li]
description: "Finding bugs in the source itself. A study guide built from Chapter 22 of Vickie Li's Bug Bounty Bootcamp: why white-box review finds what black-box misses, getting source (open source, leaks, client bundles), a sources-to-sinks methodology, dangerous-function grep patterns by language, reviewing auth and access control, using SAST tools, and turning a source finding into a proven bug. Expanded with diagrams, extra sources and hands-on practice."
image:
  path: /assets/images/posts/bug-bounty-bootcamp/part-22-cover.png
  alt: "Bug Bounty Bootcamp Part 22 - Conducting Code Reviews"
series: "Bug Bounty Bootcamp"
toc: true
---

Black-box testing finds bugs by probing behavior from the outside. **Code review** finds them by reading the source — and it finds the ones probing misses: a subtle auth check in the wrong place, a dangerous function fed user input, a logic flaw you'd never guess from the UI. You don't always have the code, but you have it more often than you'd think: open-source components, leaked repositories (Part 21), and the client-side bundles every web app ships. This part is a practical white-box methodology: get the source, trace **sources to sinks**, grep for danger, review auth, use tools, and convert a source finding into a proven bug.

---

> **About this series.** I bought my own copy of *Bug Bounty Bootcamp* by Vickie Li (No Starch Press) and wrote these notes in my own words while studying it — a free, independent summary I'm sharing in the hope it helps someone getting into bug bounty. It is **not** a substitute for the book, which goes much deeper: if these notes help you, [buy a copy](https://nostarch.com/bug-bounty-bootcamp) and support the author. Everything here is for education and **authorized** testing only — test only systems you own or have explicit permission to test.
{: .prompt-info }

## Key Takeaways

- **White-box review** reveals bugs black-box testing can't see — exact logic, hidden endpoints, and the precise conditions that make input dangerous.
- You can get source from **open-source dependencies**, **leaks** (exposed `.git`, public repos), and **client-side JS bundles**.
- The core method is **sources → sinks**: find where untrusted input enters (sources) and where it reaches something dangerous (sinks), then check the path between.
- **Grep for dangerous functions** per language (exec, deserialize, raw SQL, template render, file ops) to jump straight to risk.
- **Review authentication and access control** deliberately — these are where logic bugs (Part 17) and the costliest findings hide.
- **SAST tools** (Semgrep, CodeQL) scale the search but produce noise; use them to triage, then verify by hand.
- A code finding isn't done until you **prove it against the running target** (or clearly explain the exploit path if you can't).

---

## Why review code at all?

Behavioral testing infers the implementation; code review *reads* it. That difference matters when a bug depends on a condition you can't see from outside — an authorization check that runs for one route but not a sibling, a sanitizer applied in the wrong order, a feature flag that disables a control. Review also reveals **attack surface** (undocumented endpoints, parameters, admin functions) and lets you understand a bug well enough to exploit it reliably.

```mermaid
flowchart LR
    BB["Black-box"] -->|"infers behavior"| GUESS["Guess at logic; miss hidden paths"]
    WB["White-box (code review)"] -->|"reads implementation"| EXACT["Exact logic, hidden endpoints,<br/>precise danger conditions"]
    EXACT --> PROVE["Target testing to confirm"]
```

> **Combine the two.** Code review tells you *where* and *why* a bug exists; black-box testing proves it on the live system. The strongest reports pair a source snippet with a working request against production.
{: .prompt-info }

---

## How do you get the source?

```mermaid
flowchart TD
    SRC["Where to get source"] --> OSS["Open-source components<br/>(deps, CMS, libraries)"]
    SRC --> LEAK["Leaks: exposed .git, public repos,<br/>CI artifacts, Docker layers (Part 21)"]
    SRC --> CLIENT["Client-side: JS bundles + source maps"]
    OSS --> KNOWN["Match versions -> known CVEs + audit the dep"]
    LEAK --> FULL["Full server-side logic + history secrets"]
    CLIENT --> ENDPOINTS["Endpoints, params, client logic, flags"]
```

- **Open-source dependencies** — frameworks, CMSes, and libraries the target uses are public; audit them and match versions to known CVEs.
- **Leaked source** — an exposed `.git`, a public or former-employee repo, CI logs, or Docker image layers (straight from Part 21) can hand you the server-side code.
- **Client-side bundles** — every web app ships JavaScript; with source maps you can reconstruct much of the frontend, revealing endpoints, parameters, and client logic even without server code.

---

## The sources-to-sinks method

The backbone of security code review: untrusted input (**source**) is dangerous only when it reaches a sensitive operation (**sink**) without adequate handling in between.

```mermaid
flowchart LR
    SOURCE["Source: untrusted input<br/>(params, headers, body, files, DB)"] --> FLOW["Data flow"]
    FLOW --> CHECK{"Sanitized / validated<br/>/ authorized on the way?"}
    CHECK -->|"No"| SINK["Sink: exec, SQL, template,<br/>file op, deserialize, redirect"]
    CHECK -->|"Yes"| SAFE["Safe"]
    SINK --> BUG["Vulnerability"]
```

1. **Enumerate sources** — request parameters, headers, cookies, uploaded files, message queues, and data read back from storage.
2. **Enumerate sinks** — operations that are dangerous with attacker data (command exec, SQL, template render, deserialize, file read/write, redirect, HTML output).
3. **Trace the path** — does input flow from a source to a sink? Is it validated, encoded, or authorized along the way, and *correctly for that sink's context*?
4. **Flag the gaps** — unsanitized or mis-sanitized paths are your candidate bugs.

---

## Grep for dangerous functions

You don't read everything — you jump to risk. Search for sink functions, then work backward to see if user input reaches them.

| Risk | Grep for (examples) |
| --- | --- |
| Command exec / RCE | `exec`, `system`, `popen`, `shell_exec`, `child_process`, `Runtime.exec`, `subprocess`, `eval` |
| SQL injection | string-built queries, `query(`, `rawQuery`, `.raw(`, `execute(` with concatenation |
| Deserialization | `unserialize`, `pickle.loads`, `readObject`, `Marshal.load`, `BinaryFormatter` |
| Template injection | `render_template_string`, template-from-string, `Twig` string loaders |
| File ops / traversal | `fopen`, `readFile`, `include`, `require`, path joins with input |
| SSRF | HTTP client calls with user-supplied URLs (`requests.get`, `fetch`, `curl`) |
| XSS | `innerHTML`, `dangerouslySetInnerHTML`, `document.write`, unescaped output |
| Secrets | `password`, `api_key`, `secret`, `token`, `BEGIN PRIVATE KEY` |

> **Grep finds the sink; you find the bug.** A hit on `exec(` isn't a vulnerability — it's a place to ask "can user input reach this, unsanitized?" Trace backward from each hit to a source. Most hits are safe; the few that aren't are your findings.
{: .prompt-tip }

---

## Review auth and access control deliberately

The highest-value bugs (Part 17) live in authentication and authorization, and these are exactly where reading the code beats guessing:

- **Where are authorization checks enforced?** Middleware, per-route, or scattered — and are there routes/methods that miss them?
- **Is the check correct?** Does it verify *object ownership* (IDOR, Part 10), not just "is logged in"?
- **Auth logic** — token validation, session handling, password reset, SSO (Part 20): are signatures/algorithms/claims verified; is `state` enforced; is email ownership checked before linking?
- **Mass assignment** — do create/update handlers bind all fields or an allowlist?
- **Trust boundaries** — which client-supplied values (price, role, flags) does the server trust?

```mermaid
flowchart TD
    ROUTES["Enumerate routes/handlers"] --> AUTHZ{"Each has correct authz?"}
    AUTHZ -->|"missing route"| BAC["Broken access control"]
    AUTHZ -->|"ownership not checked"| IDOR3["IDOR"]
    ROUTES --> BIND{"Explicit field allowlist?"}
    BIND -->|"No"| MASS3["Mass assignment"]
```

---

## Using SAST tools

Static Application Security Testing tools scale the search by modeling data flow and matching patterns.

- **Semgrep** — fast, rule-based pattern matching across many languages; great for custom dangerous-function rules and quick sweeps.
- **CodeQL** — query the code as a database with proper taint tracking (source→sink), powerful for data-flow analysis.
- **Language linters/security plugins** — `bandit` (Python), `brakeman` (Rails), `gosec` (Go), `npm audit`/`retire.js` (JS deps).

Treat their output as **leads, not findings** — SAST produces false positives and misses context. Triage the alerts, then verify the real ones by hand and against the live target.

> **Tools triage; humans confirm.** A SAST alert is a hypothesis. Read the code around it, confirm input really reaches the sink unsanitized, and reproduce it on the target before reporting. Pasting raw scanner output is how reports get rejected.
{: .prompt-warning }

---

## How is a review turned into a report?

```mermaid
flowchart LR
    FIND["Source-level finding"] --> UNDERSTAND["Understand exact condition"]
    UNDERSTAND --> REPRO{"Can you hit it on prod?"}
    REPRO -->|"Yes"| PROOF["Craft request -> prove impact"]
    REPRO -->|"No (code only)"| EXPLAIN["Explain exploit path clearly;<br/>note constraints"]
    PROOF --> REPORT["Report: code snippet + PoC + impact"]
    EXPLAIN --> REPORT
```

A source finding becomes a strong report when you **prove it on the running target** — the review tells you precisely what request to send. When you genuinely can't reproduce externally (e.g. the vulnerable path isn't exposed), explain the exploit path from the code clearly and state the constraints, but prefer a working PoC whenever possible.

---

## Tools of the Trade

| Tool | Role |
| --- | --- |
| **Semgrep** | Fast multi-language pattern rules; huge community ruleset |
| **CodeQL** | Taint-tracking data-flow queries (source→sink) |
| **ripgrep (`rg`)** | Instant grep to dangerous sinks across a big tree |
| **bandit / brakeman / gosec / phpcs-security-audit** | Language-specific security linters |
| **retire.js / npm audit / dependency-check** | Vulnerable-dependency detection |
| **git-dumper + trufflehog** | Recover source & secrets to review (Part 21) |
| **jadx / sourcemapper** | Recover client/mobile source to read (Parts 21, 23) |
| **Burp** | Prove the source finding against the live target |

```mermaid
flowchart LR
    GET["Get source (OSS / leak / JS maps)"] --> RG["rg to sinks (exec/sql/innerHTML/...)"]
    GET --> SG["Semgrep rules sweep"]
    GET --> QL["CodeQL taint queries"]
    RG --> BACK["Trace each hit back to a source"]
    SG --> BACK
    QL --> BACK
    BACK --> AUTH["Focus: auth + access-control handlers"]
    AUTH --> VERIFY["Reproduce on live target (Burp)"]
```

> **Grep to the sink, think backward to the source.** `rg` gets you to every dangerous call in seconds; the review is deciding, per hit, whether untrusted input can reach it unsanitized. Semgrep and CodeQL automate that reasoning but still need human verification.
{: .prompt-tip }

---

## Command & Payload Cheat Sheet

Grep straight to the dangerous sinks:

```bash
# command exec / eval
rg -n --pcre2 '\b(system|exec|popen|shell_exec|proc_open|child_process|Runtime\.exec|eval)\s*\('
# raw SQL built from strings
rg -n -i "(query|execute|rawQuery)\(.*(\+|\$\{|%s|f\"|format)"
# deserialization
rg -n '(unserialize|pickle\.loads|readObject|Marshal\.load|BinaryFormatter)'
# template-from-string (SSTI)
rg -n '(render_template_string|Template\(|new Twig|createTemplate)'
# client-side XSS sinks
rg -n '(innerHTML|outerHTML|document\.write|dangerouslySetInnerHTML|insertAdjacentHTML)'
# file / path
rg -n '(include|require|fopen|readFile|sendFile|File\()'
# secrets
rg -n -i '(api[_-]?key|secret|passwd|password|token|BEGIN .*PRIVATE KEY)'
```

Run the scanners:

```bash
semgrep --config auto .                          # or: --config p/owasp-top-ten
codeql database create db --language=javascript --source-root .
codeql database analyze db codeql/javascript-queries --format=sarifv2.1.0 --output=out.sarif
bandit -r .            # Python
brakeman -q .          # Rails
gosec ./...            # Go
retire --path .        # JS deps
```

Write a quick custom Semgrep rule (dangerous sink + taint):

```yaml
rules:
  - id: user-input-to-exec
    languages: [python]
    message: user input reaches os.system
    severity: ERROR
    patterns:
      - pattern: os.system(...)
      - pattern-not: os.system("...")
```

Then reproduce each confirmed source→sink path against the running app in Burp before reporting.

---

## Good Practice and Common Pitfalls

- **Combine white-box and black-box** — code shows *why*, the live test shows *that*.
- **Work sources→sinks** instead of reading top-to-bottom; let the dangerous operations guide you.
- **Grep to risk, then trace backward** — don't treat a grep hit as a bug.
- **Spend your time on auth and access control** — that's where the money is.
- **Use SAST to triage, verify by hand** — scanner output alone isn't a finding.
- **Scan leaked repo history** for secrets (Part 21) while you have the source.
- **Always try to reproduce on the target** before reporting a source-only finding.

---

## Hands-On Practice

- Pick an open-source app (e.g. a vulnerable-by-design project like **DVWA**/**Juice Shop** source or an old CMS version) and run a sources→sinks review on one feature.
- Write three **Semgrep** rules for dangerous functions in your target's language and triage the hits.
- Reconstruct a web app's frontend from its **JS bundles + source maps** and list every endpoint and parameter you find.
- Find an access-control gap by reading route handlers, then **prove it** against a running instance.
- Run **CodeQL** (or a language SAST like `bandit`/`brakeman`) on a sample repo and verify one real finding by hand.

---

## Frequently Asked Questions

**Why bother with code review when I can test the live app?**  
Because reading the source finds bugs that behavioral testing can't see and lets you understand the ones it can. From the outside you're guessing at the implementation; the code shows you the exact logic — an authorization check that's missing on one route, a sanitizer applied in the wrong order, a dangerous function fed user input, a hidden admin endpoint. It also reveals attack surface you'd never discover by clicking around. The best approach combines both: the code tells you where and why a bug exists, and the live test proves it.

**I don't have the server-side source — can I still do code review?**  
Often, yes. Open-source dependencies, frameworks, and CMSes the target uses are public, so you can audit them directly and match versions to known CVEs. Leaked source appears more than you'd expect — an exposed `.git` directory, a public or former-employee repository, CI logs, Docker image layers. And every web app ships client-side JavaScript, which you can reconstruct (especially with source maps) to recover endpoints, parameters, feature flags, and client logic even without any server code.

**What does "sources to sinks" actually mean?**  
It's the core security-review method. A source is any place untrusted input enters the program — request parameters, headers, cookies, uploaded files, even data read back from storage. A sink is any operation that's dangerous when fed attacker-controlled data — command execution, SQL queries, template rendering, deserialization, file operations, redirects, HTML output. You find the sources and sinks, then trace whether input flows from a source to a sink without being properly validated, encoded, or authorized for that sink's context. The unguarded paths are your candidate vulnerabilities.

**How do I use grep effectively without drowning in results?**  
Grep for the sinks — the dangerous functions like `exec`, `unserialize`, raw SQL calls, `innerHTML`, template-from-string, file includes — rather than trying to read everything. Each hit is a question, not an answer: "can unsanitized user input reach this?" Trace backward from the hit toward a source. The vast majority of hits will be safe (constant arguments, already-sanitized input), and the few where attacker data reaches the sink unguarded are your findings. This turns a huge codebase into a short list of places to think hard about.

**Are SAST tools like Semgrep and CodeQL enough on their own?**  
No — they're accelerators, not oracles. Semgrep matches patterns quickly across many languages and is great for custom dangerous-function rules; CodeQL models the code as a queryable database with real taint tracking for source-to-sink analysis. Both produce false positives and miss context, so treat their output as leads: triage the alerts, read the surrounding code to confirm input genuinely reaches the sink unsanitized, and reproduce the real ones against the live target before reporting. Pasting raw scanner output without verification is a reliable way to get a report rejected.

---

## Related

- **[Part 21: Information Disclosure](/posts/bug-bounty-bootcamp-part-21-information-disclosure/)** — the previous part; how leaked source becomes available.
- **[Part 17: Application Logic Errors and Broken Access Control](/posts/bug-bounty-bootcamp-part-17-application-logic-errors-and-broken-access-control/)** — the bug family code review is best at finding.
- **[Part 25: Automated Vulnerability Discovery with Fuzzers](/posts/bug-bounty-bootcamp-part-25-automated-vulnerability-discovery-with-fuzzers/)** — the dynamic counterpart to static review.

---

## References

* [Bug Bounty Bootcamp — Vickie Li (No Starch Press)](https://nostarch.com/bug-bounty-bootcamp) — the book this series is built from.
* [OWASP Code Review Guide](https://owasp.org/www-project-code-review-guide/) — a full white-box methodology.
* [CodeQL — documentation & query help](https://codeql.github.com/docs/) — writing taint-tracking queries.
* [Semgrep Registry](https://semgrep.dev/explore) — ready-made security rules to adapt.
* [Real-World Bug Hunting — Peter Yaworski](https://nostarch.com/bughunting) — source-informed bug stories.
* [OWASP — Code Review Guide](https://owasp.org/www-project-code-review-guide/) · [Source Code Analysis Tools](https://owasp.org/www-community/Source_Code_Analysis_Tools)
* [Semgrep](https://semgrep.dev/) · [CodeQL](https://codeql.github.com/) · [Bandit](https://github.com/PyCQA/bandit) · [Brakeman](https://brakemanscanner.org/)
* [PortSwigger Web Security Academy](https://portswigger.net/web-security) · [OWASP Juice Shop](https://owasp.org/www-project-juice-shop/)
* [CWE — Weaknesses by software category](https://cwe.mitre.org/)

---

Code review reads an application's *server* logic. The next part reads a different kind of client entirely: **Hacking Android Apps**, where the "frontend" is a decompilable APK full of endpoints, secrets, and logic you can inspect and instrument.
