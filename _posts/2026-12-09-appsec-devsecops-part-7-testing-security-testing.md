---
mermaid: true
title: "Application Security & DevSecOps: Part 7 - Testing, Security Testing and the SAST/DAST/IAST/RASP Landscape"
date: 2026-10-06 09:00:00 +0200
categories: [Cyber Security, Application Security]
tags: [appsec, devsecops, testing, sast, dast, iast, rasp, security-gate, business-logic, tryhackme, application-security]
description: "The difference between QA testing (unit, integration, regression) and security testing; how SAST reads source-to-sink in your code, how DAST attacks the running app, and where IAST and RASP fit; why automated tools save time but never replace a pentester on business logic and access control; and the real challenges of wiring these tools into the pipeline — scan time, gate placement and the speed-vs-security balance — plus how the four layer across the SDLC and the controls they don't cover: SCA, secrets, IaC, API authorization (BOLA) and ASPM."
image:
  path: /assets/images/posts/appsec-devsecops/part-7-cover.png
  alt: "Application Security & DevSecOps Part 7 - Testing, Security Testing and the SAST/DAST/IAST/RASP Landscape"
series: "Application Security & DevSecOps"
part: 7
toc: true
---

A pipeline is only as trustworthy as what it *tests*. This part covers both halves of testing: **QA testing** (does the software work?) and **security testing** (can it be abused?). We'll walk the QA types — **unit, integration, regression** — then the security tooling that matters in DevSecOps: **SAST, DAST, IAST and RASP**, what each one actually looks at, and the hard truth that none of them replaces a human pentester on **business logic and access control**. We close on the *real* challenge: wiring these tools into the pipeline without strangling it.

---

## Key Takeaways

- **Testing = checking something works as intended.** Two families: **QA testing** (quality) and **security testing** (abuse-resistance).
- QA has layers: **unit** (one function), **integration** (functions together), **regression** (did a change break what already worked?).
- **SAST** reads your **source code** (source → sink, pattern-matched) *without running it*; noisy with **false positives**. **DAST** attacks the **running app** like a real attacker; sees data, not code.
- **IAST** instruments the running app (SAST + DAST from inside); **RASP** defends it at runtime in production.
- These tools are a **security gate**, not a quality gate — they can **block a deploy** on a critical/high finding.
- **No silver bullet.** Automation saves time and closes common attack vectors, but **business logic and access-control flaws need a human** — tools can't reason about intent.
- Wiring them in is its own problem: **scan time, integration point, and where the gates sit** must be balanced against the release deadline.

---

## What does "testing" actually mean?

Testing, broadly, is the process of **checking or examining** that something behaves as intended. In security we usually mean **security testing** — but that's not the only kind. There's also **QA testing** (Quality Assurance / Quality Control): testing that assesses whether the software *works correctly*, independent of whether it's *secure*.

```mermaid
flowchart TD
    T["Testing"] --> QA["QA testing<br/>does it work correctly?"]
    T --> SEC["Security testing<br/>can it be abused?"]
    QA --> U["Unit"]
    QA --> I["Integration"]
    QA --> R["Regression"]
    SEC --> SAST["SAST"]
    SEC --> DAST["DAST"]
    SEC --> IAST["IAST / RASP"]
```

Both matter, and both belong in the pipeline. A feature that works perfectly but leaks data is a failure; so is a perfectly secure feature that returns wrong numbers.

---

## What are unit, integration and regression testing?

### Unit testing

Test a **single unit** — usually one function — in isolation. You write **test cases** describing what it must do, and the function has to pass them. Classic examples: a calculation that must only ever return **positive** numbers, or a money transfer where **an account must never go negative**.

```python
# The function under test
def withdraw(balance, amount):
    if amount > balance:
        raise ValueError("insufficient funds")
    return balance - amount

# Unit tests — small, fast, one behaviour each
def test_normal_withdrawal():
    assert withdraw(100, 40) == 60

def test_cannot_go_negative():
    import pytest
    with pytest.raises(ValueError):
        withdraw(100, 150)      # balance must never go negative
```

### Integration testing

Unit tests pass for function A and function B individually — but what happens when you **combine them**? Integration testing runs things **together** and checks the whole flow still produces the right behaviour and output. Bugs love the seams between components.

```mermaid
flowchart LR
    A["Function A<br/>(unit-tested)"] --> COMBINE["A + B integrated"]
    B["Function B<br/>(unit-tested)"] --> COMBINE
    COMBINE --> CHECK["Does the combined<br/>behaviour still hold?"]
```

### Regression testing

A **type of integration testing** aimed backwards: when you add a new function, does it **break something that already worked?** Regression suites re-run the previously-passing tests to confirm new code didn't disrupt old, functioning code. It's the safety net that lets you change things with confidence.

![Terminal: pytest running four tests — unit and integration pass, but a regression test fails because a new feature let a negative transfer through](/assets/images/posts/appsec-devsecops/part-7-qa-tests.png)
_Unit and integration tests pass, but the **regression** test catches it: a new feature let a negative amount slip through a flow that used to reject it. That's the safety net doing its job._

> **Why QA matters to security:** many security bugs *are* correctness bugs — an off-by-one, a missing validation, a broken state transition. A strong regression suite catches a whole class of issues before any security tool runs. Quality and security overlap more than people admit.
{: .prompt-tip }

---

## What does SAST actually check?

**SAST — Static Application Security Testing** reviews your application's **static source code** and reports vulnerabilities *without running it*. The mental model is **source → sink**:

- A **source** is where untrusted input enters (a form field, a header, an API parameter).
- A **sink** is a dangerous operation (a SQL query, a shell command, HTML output).
- SAST traces whether tainted data flows from a source to a sink **without proper validation/encoding** — the signature of injection, XSS and friends.

```mermaid
flowchart LR
    SRC["SOURCE<br/>user input"] --> FLOW["data flows through<br/>the code"]
    FLOW --> CHECK{"validated /<br/>encoded?"}
    CHECK -->|"no"| SINK["SINK<br/>SQL query, exec, HTML"]
    CHECK -->|"yes"| SAFE["safe"]
    SINK --> VULN["potential vulnerability<br/>(SQLi, XSS, RCE)"]
```

```python
# A SAST tool flags this: a SOURCE reaches a SQL SINK unsanitised
name = request.args["name"]                       # source (tainted)
db.execute("SELECT * FROM users WHERE name = '" + name + "'")  # sink -> SQLi
```

**Strengths:** it runs early (even in the IDE), reads *all* paths, and does **automated secure code review** on every scan. **Weakness:** it doesn't execute the code, so it produces **false positives** — e.g. it may not "see" that a framework filter or a custom sanitiser already made the input safe, and flags it anyway (or misses a real one hidden behind an unusual filter).

### SAST is a security gate

Unlike QA tests (quality gates), SAST is a **security gate** in CI/CD: configure it so that any **critical/high/medium** finding (your choice) **stops the deployment** and blocks that build from reaching production.

![Terminal: Semgrep flagging an SQL-injection where user input (source) reaches a SQL query (sink) unsanitised, marked as a blocking HIGH finding that fails the security gate](/assets/images/posts/appsec-devsecops/part-7-sast-gate.png)
_SAST traces the taint from a **source** (`request.args["name"]`) to a **sink** (the SQL query) and fails the build. Configured as a gate, a HIGH finding stops the deploy before it reaches production._

---

## How is DAST different from SAST?

**DAST — Dynamic Application Security Testing** is SAST's opposite: instead of the code, it looks at the **running build**. Once the app is deployed (to a UAT/staging server), DAST reaches it over its **URL** and interacts with it like a **real user — or a real attacker**.

It finds the input points (the same source → sink idea, but observed from outside) and **fires payloads** at them: SQL injection, XSS and so on. A time-based SQLi check, for instance, sends a payload with a `SLEEP()` and watches whether the response is delayed — proving the input reached the database.

```http
# DAST sends an attack payload at a running endpoint and watches the response
GET /search?q=1'%20OR%20SLEEP(5)--%20- HTTP/1.1
Host: staging.example

# If the response takes ~5s, the input reached the DB -> SQLi confirmed
```

**The key difference: DAST looks at the *data/behaviour*, not the code.** It confirms what's actually exploitable on a live system, with far fewer false positives than SAST — but only sees the surface it can reach, and needs a **running app** to work at all.

---

## SAST vs DAST vs IAST vs RASP: what's the difference?

Two more tools round out the picture. **IAST (Interactive AST)** instruments the running application to combine static and dynamic signals **from the inside** (fewer false positives). **RASP (Runtime Application Self-Protection)** sits inside the app **in production** and blocks attacks as they happen.

| | SAST | DAST | IAST | RASP |
| --- | --- | --- | --- | --- |
| **Full name** | Static AST | Dynamic AST | Interactive AST | Runtime App Self-Protection |
| **Goal** | flaws in the code | flaws in the running app | confirm exploitable paths in tests | block attacks in production |
| **When it runs** | build / CI (shift-left) | staging / pre-prod | functional / QA tests | production runtime |
| **Visibility** | white-box (source) | black-box (external) | grey-box (instrumented) | in-app runtime context |
| **Needs a running app?** | ✗ | ✓ | ✓ | ✓ |
| **False positives** | high (≈30–50%+ untuned) | medium | low (≈5–10% on tested paths) | n/a — defensive |
| **Blocks attacks?** | ✗ | ✗ | ✗ | ✓ |

> **Treat those figures as starting points, not constants.** False-positive rates — and RASP's runtime overhead (commonly cited around **3–15%**) — depend on your language, rule packs, test coverage, traffic and tuning. Measure them on *your* stack rather than trusting a vendor number.
{: .prompt-tip }

```mermaid
flowchart LR
    CODE["Source code"] --> SAST["SAST<br/>(reads code)"]
    CODE --> BUILD["Build and deploy"]
    BUILD --> DAST["DAST<br/>(attacks running app)"]
    BUILD --> IAST["IAST<br/>(instruments app)"]
    BUILD --> PROD["Production"]
    PROD --> RASP["RASP<br/>(self-protects live)"]
```

> **Quiz pointer (TryHackMe):** *which method needs the application binary/runtime already running to do its detection?* That's **DAST** — and, by the same logic, **IAST** and **RASP**, which all require a live, running target. SAST is the odd one out: it works on static code, no running app needed.
{: .prompt-tip }

### Which should you run, and where?

Reading the comparison as a decision: what you're trying to catch tells you which tool to reach for and where in the lifecycle it belongs.

| You want to… | Reach for | Where it runs | What a finding means |
| --- | --- | --- | --- |
| Catch flaws in code **before** it runs | **SAST** | IDE + every pull request | a tainted source→sink path — triage for false positives |
| Confirm a flaw is **actually exploitable** | **DAST** | staging (running app) | a real, reachable vulnerability — fix with priority |
| Cut false positives with runtime **context** | **IAST** | instrumented staging | a confirmed flaw with the exact code path |
| **Block** attacks live in production | **RASP** | production | an attack was stopped — investigate the attempt |
| Find **logic / access-control** flaws | **manual pentest** | staging / pre-prod | something no scanner reports — fix the design |

### Tools you'll actually see

Names shift with acquisitions, but the open-source options are enough to learn every category hands-on:

| Category | Open source | Commercial |
| --- | --- | --- |
| **SAST** | Semgrep, SonarQube, Bandit, Brakeman | Checkmarx, Veracode, Fortify |
| **DAST** | OWASP ZAP, Nikto | Burp Suite Enterprise, Invicti, StackHawk |
| **IAST** | Contrast Community (limited) | Contrast Security, HCL AppScan |
| **RASP** | — | Contrast Protect, Imperva, Waratek |
| **SCA / SBOM** | Trivy, Grype, Syft, OSV-Scanner | Snyk, Mend, Black Duck, Dependabot |
| **Secrets** | Gitleaks, TruffleHog | GitGuardian, GitHub secret scanning |
| **IaC / containers** | Checkov, Trivy, KICS | Wiz, Prisma Cloud, Aqua |
| **API security** | OWASP ZAP, Schemathesis | 42Crunch, Salt, Burp |

For an apples-to-apples look at detection accuracy, the **[OWASP Benchmark Project](https://owasp.org/www-project-benchmark/)** scores tools against a known test corpus.

---

## How do the controls layer across the SDLC?

The four tools are really a **timeline**: SAST while you code, IAST while tests run, DAST against a deployed build, RASP in production. But a mature program doesn't stop at four — it puts a control at every stage and feeds them all into one risk-based backlog:

| Phase | Controls | Purpose |
| --- | --- | --- |
| **Design** | Threat modeling | find architectural flaws before they become code ([Part 2](/posts/appsec-devsecops-part-2-threat-modeling/), [Part 3](/posts/appsec-devsecops-part-3-threat-dragon/)) |
| **Pre-commit / PR** | Secrets + fast SAST + SCA + IaC scan | stop credentials, coding flaws, bad dependencies and cloud misconfig before merge |
| **Build** | SBOM + container scan | record what shipped and scan image layers |
| **QA / staging** | IAST + DAST + API authorization tests | confirm exploitability with tests, external scans and access-control checks |
| **Pre-release** | Risk-based gates + pentest | block high-confidence, high-severity issues; exercise business logic |
| **Production** | WAF + RASP + monitoring | edge filtering, in-app blocking, detection and response |

```mermaid
flowchart LR
    DESIGN["Design<br/>threat modeling"] --> PR["Pre-commit / PR<br/>secrets, SAST, SCA, IaC"]
    PR --> BUILD["Build<br/>SBOM, container scan"]
    BUILD --> QA["QA / staging<br/>IAST, DAST, API authz"]
    QA --> REL["Pre-release<br/>risk-based gate, pentest"]
    REL --> PROD["Production<br/>WAF, RASP, monitoring"]
```

> **No single row is a silver bullet.** SAST alone misses runtime misconfig; DAST alone misses unexposed code paths; IAST depends on test quality; RASP doesn't fix the bug. The strength is in the *layering* — and in correlating their findings instead of running each scanner in isolation.
{: .prompt-tip }

---

## Do these tools replace a pentester?

Do SAST, DAST, IAST and RASP make manual penetration testing obsolete? **No — definitively not.**

What they *do* is **save time**. Instead of two weeks of manual code review plus a week of running injections and access-control checks by hand, an automated engine closes a huge number of common attack vectors fast, freeing the human to focus on what tools can't do.

And there's a lot they can't do. The two big blind spots:

### Business logic flaws

Tools pattern-match; they don't *reason about intent*. Consider:

- A **KYC** flow where documents can be submitted in a particular way that gets them "verified" **without** passing the real, strict checks.
- A **financial** function where **skipping a step**, sending a **negative value**, or **reversing the order** of operations bypasses a control.

These are found by a **pentester thinking carefully** and constructing the scenario. No SAST/DAST signature describes "this specific sequence of valid actions produces an invalid outcome."

```mermaid
flowchart TD
    TOOL["Automated tools"] --> CAN["Catch: known payloads,<br/>injection, XSS, known CVEs"]
    TOOL --> CANT["Miss: business logic,<br/>access control, intent"]
    CANT --> HUMAN["Human pentester<br/>reasons about the scenario"]
```

### Access control

Broken access control (e.g. **IDOR**) is notoriously hard for DAST/API scanners, because often **there's no payload to execute** — you just **change a number**, swap an ID, or put a different value in a token. There's nothing "malicious" in the request for a signature to match; only a human who understands *who should be allowed to do what* spots it.

> **The real model is combined effort.** Automated tools for speed and coverage of the known; **manual precision testing** — even if brief, aimed at specific logic-heavy functions — for the things that need a brain. Release nothing logic-critical on tool output alone.
{: .prompt-warning }

---

## How do you wire these tools into the pipeline?

You don't just announce "from tomorrow we run SAST and DAST on everything." In practice these tools have **real costs**, and dropping them in naively breaks your delivery:

- **Scan time.** A **full SAST scan** of a large codebase can take **hours — even a day**. **DAST** can be slow too. Run them blindly on every commit and you stall the pipeline.
- **Performance vs. deadline.** You have a release date. More security that **slows delivery** too much isn't a win — the business routes around it. You must **balance** both.
- **Integration point.** *Where* do you run each tool? Scan every function, or the whole app? Full scan, or incremental/targeted for better turnaround?
- **Gate placement.** *Which environment* do the **quality gates and security gates** sit in — on every PR, at the release stage, in a dedicated staging run, or only before production?

```mermaid
flowchart LR
    PR["Pull request<br/>fast SAST / secret scan"] --> MERGE["Merge to main"]
    MERGE --> BUILD["Build<br/>SCA / full SAST (scheduled)"]
    BUILD --> STAGE["Staging<br/>DAST / IAST"]
    STAGE --> GATE{"Security gate:<br/>critical/high?"}
    GATE -->|"fail"| STOP["Block the release"]
    GATE -->|"pass"| PROD["Production<br/>RASP / monitoring"]
```

The common answer: **fast checks on every PR** (quick SAST, secret scanning), **heavier scans scheduled or on the build** (full SAST, SCA), **DAST/IAST in staging**, and **gates tuned per environment** so you catch the serious issues without blocking on noise. There are several decisions to settle *before* you start, not after.

---

## What the four acronyms don't cover

SAST, DAST, IAST and RASP answer important questions, but they never see most of a modern app's attack surface. Treat these as first-class controls too — most already have a home elsewhere in this series:

- **Open-source dependencies (SCA + SBOM).** Roughly 80% of your app is code you didn't write. Software Composition Analysis maps your direct and transitive dependencies to known CVEs; an SBOM records exactly what shipped. See **[Part 6](/posts/appsec-devsecops-part-6-dependency-management/)**.
- **Leaked secrets.** SAST catches a hardcoded key *sometimes*, but a dedicated scanner walks **git history**, verifies live credentials and drives rotation. See **[Part 5](/posts/appsec-devsecops-part-5-pipeline-version-control/#the-secret-in-history-trap)** and **[Part 8](/posts/appsec-devsecops-part-8-secure-coding-pitfalls/#mistake-3--secret-management)**.
- **Infrastructure and containers.** IaC scanners (Checkov, Trivy, KICS) catch a public bucket or over-broad IAM *before* it deploys; container scanning covers base-image CVEs. See **[Part 4](/posts/appsec-devsecops-part-4-devsecops-cicd/)** and **[Part 9](/posts/appsec-devsecops-part-9-secure-sdlc/)**.
- **API authorization.** Generic DAST misses **Broken Object Level Authorization (BOLA)** and Broken Function Level Authorization (BFLA) — the highest-impact API risks — because there's no payload to match, just a swapped ID or role. Test them explicitly against the spec (the [OWASP API Security Top 10](https://owasp.org/API-Security/)); it's the same access-control blind spot the pentester section above describes.
- **Correlation and prioritization (ASPM).** One app emits SAST, DAST, SCA, secrets, IaC and pentest findings that often describe the **same** weakness from different angles. **Application Security Posture Management** deduplicates and ranks them by severity, exploitability ([EPSS](https://www.first.org/epss/), [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)), reachability and business impact — so developers see one prioritized backlog, not ten dashboards.
- **WAF vs RASP.** RASP sits *inside* the runtime with full app context; a **WAF** sits at the *edge*, cheaply dropping bots and volumetric abuse and applying virtual patches. They fail and bypass differently — use both.

> **Risk-based gates, not blanket blocking.** Blocking every low-severity finding trains people to route around the pipeline. Block high-confidence, high-severity, *reachable* issues — and give every suppression an owner, a reason and an **expiry date**. Then measure what matters: scan coverage, vulnerability escape rate, false-positive rate, and mean time to remediate.
{: .prompt-warning }

---

## Hands-On: TryHackMe "Intro to Pipeline Automation"

The room's automated-testing section and quiz map directly onto this lesson:

| Question | Answer | Why |
| --- | --- | --- |
| Do these tools replace pentesters? | **No** | they save time, not judgement |
| Which method needs the app **binary/runtime running**? | **DAST** | it attacks a live, deployed app (as do IAST/RASP) |
| Which reads static source code, no run needed? | **SAST** | static analysis of the code itself |

> **Try it yourself.** Write two `pytest` unit tests for a `withdraw()` function (normal + must-not-go-negative), then run a SAST tool like **Semgrep** on a deliberately injectable snippet and watch it trace source → sink. Seeing both a quality test and a security finding side by side makes the QA-vs-security split click.
{: .prompt-tip }

> **Want the whole room solved?** I wrote a complete, task-by-task walkthrough of every section and question — including the CI/CD, Environments and final-challenge tasks the lectures didn't reach: **[TryHackMe: Intro to Pipeline Automation — Complete Walkthrough](/posts/tryhackme-intro-to-pipeline-automation-walkthrough/)**.
{: .prompt-info }

---

## Good Practice and Common Pitfalls

- **Run both QA and security testing.** Correct *and* safe — neither substitutes for the other.
- **Layer your security tools.** SAST early (code), DAST in staging (runtime), IAST for context, RASP in prod — each covers the others' blind spots.
- **Budget for false positives.** SAST is noisy; tune rules and triage, or the gate gets ignored.
- **Keep a human in the loop** for business logic and access control. Tools don't reason about intent.
- **Mind the clock.** Full scans are slow — schedule heavy ones, keep PR checks fast.
- **Place gates deliberately.** Decide which environment blocks on which severity *before* rollout.
- **Balance security and speed.** Security that halts delivery gets removed; make it fast enough to keep.
- **Don't mistake the four for the whole program.** They don't see dependency CVEs, leaked keys in git history, Terraform mistakes or BOLA — add SCA, secrets, IaC and API-authorization tests.
- **Correlate, don't just collect.** Ten scanners with no correlation is ten backlogs; ASPM (or a disciplined process) turns them into one ranked list.

---

## Hands-On Practice

- Finish the automated-testing section of **[Intro to Pipeline Automation](https://tryhackme.com/room/introtopipelineautomation)** and answer the DAST quiz question.
- Write unit + regression tests for a small module and watch a deliberately-introduced bug get caught by the regression run.
- Run **Semgrep** (SAST) on an injectable snippet, then **OWASP ZAP** (DAST) against a running vulnerable app (e.g. OWASP Juice Shop) and compare what each finds.
- Try to find a **business-logic bypass** in a lab app (Juice Shop has several) — the kind of flaw no scanner reports.

---

## Frequently Asked Questions

**What's the difference between SAST and DAST?**  
SAST reads your **source code** without running it, tracing a tainted source to a dangerous sink — it runs early (even in the IDE) but is noisy with false positives. DAST attacks the **running app** over its URL with real payloads, so it confirms what's actually exploitable with far fewer false positives — but needs a deployed, running target. They're complementary; run both.

**Do SAST and DAST replace a penetration tester?**  
No. They **save time** by covering the known, automatable vulnerability classes fast, but they can't reason about *intent*. Business-logic flaws and broken access control (like IDOR) have no payload for a signature to match — only a human who understands who should be allowed to do what will find them.

**Why does SAST produce so many false positives?**  
Because it never executes the code. It can't "see" that a framework filter or custom sanitiser already made an input safe, so it flags the pattern anyway (and can miss a real bug hidden behind an unusual filter). Budget for **rule tuning and triage**, or the gate gets ignored.

**Where should the security gate sit in the pipeline?**  
Run **fast checks on every PR** (quick SAST, secret scanning), **heavier scans scheduled or on the build** (full SAST, SCA), and **DAST/IAST in staging**. Tune *which severity blocks* per environment so you stop the serious issues without blocking on noise.

**What's the difference between IAST and RASP?**  
**IAST** instruments a running app *during testing* to combine static and dynamic signals from the inside (fewest false positives). **RASP** sits inside the app *in production* and blocks attacks as they happen. IAST **finds**; RASP **defends**.

**Can RASP replace a WAF?**  
No. RASP protects from *inside* the application runtime with full context; a WAF protects at the *network edge* and can virtual-patch before traffic even reaches the app. They fail and bypass differently — run both for defense in depth, and still fix the underlying bug.

**Does SCA replace SAST?**  
No. SCA reasons about the third-party components you *imported* (their known CVEs); SAST reasons about the code you *wrote*. You need both — plus secret scanning for credentials neither handles well on its own.

**Which tool should I stand up first?**  
SAST in CI (lowest friction, highest shift-left value), then secret scanning and SCA on pull requests. Add DAST and API-authorization tests once you have a stable staging environment, IAST once automated test coverage is mature, and evaluate WAF/RASP for exposed production workloads.

---

## Related

- **[Part 6 — Dependency Management and Supply-Chain Risk](/posts/appsec-devsecops-part-6-dependency-management/)** — where SCA fits alongside SAST/DAST.
- **[Part 8 — Secure Coding: Five Mistakes a Developer Must Not Make](/posts/appsec-devsecops-part-8-secure-coding-pitfalls/)** — the manual code-review side.
- **[TryHackMe: Intro to Pipeline Automation — Complete Walkthrough](/posts/tryhackme-intro-to-pipeline-automation-walkthrough/)** — the room this part draws on, solved end to end.
- [OWASP Web Security Testing Guide (WSTG)](https://owasp.org/www-project-web-security-testing-guide/) — the testing reference.
- [OWASP Business Logic Testing](https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/10-Business_Logic_Testing/README) — the flaws scanners miss.

---

## References

* [OWASP Web Security Testing Guide (WSTG)](https://owasp.org/www-project-web-security-testing-guide/)
* [OWASP: Source Code Analysis Tools (SAST)](https://owasp.org/www-community/Source_Code_Analysis_Tools)
* [OWASP: Vulnerability Scanning / DAST](https://owasp.org/www-community/Vulnerability_Scanning_Tools)
* [OWASP: Interactive Application Security Testing (IAST)](https://owasp.org/www-community/Types_of_IAST)
* [OWASP: Runtime Application Self-Protection (RASP)](https://owasp.org/www-community/Runtime_Application_Self_Protection)
* [OWASP Testing Guide: Business Logic Testing](https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/10-Business_Logic_Testing/README)
* [NIST SP 800-218 (SSDF): review and test the code](https://csrc.nist.gov/pubs/sp/800/218/final)
* [Semgrep (open-source SAST)](https://semgrep.dev/)
* [OWASP API Security Top 10](https://owasp.org/API-Security/)
* [OWASP Benchmark Project (tool accuracy)](https://owasp.org/www-project-benchmark/)
* [OWASP Application Security Verification Standard (ASVS)](https://owasp.org/www-project-application-security-verification-standard/)
* [OWASP Software Assurance Maturity Model (SAMM)](https://owaspsamm.org/)
* [MITRE CWE Top 25 Most Dangerous Software Weaknesses](https://cwe.mitre.org/top25/)
* [FIRST EPSS — Exploit Prediction Scoring System](https://www.first.org/epss/)
* [CISA Known Exploited Vulnerabilities (KEV) Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
* [Verizon Data Breach Investigations Report (DBIR)](https://www.verizon.com/business/resources/reports/dbir/)
* [TryHackMe: Intro to Pipeline Automation (DevSecOps track)](https://tryhackme.com/room/introtopipelineautomation)

---

Next up, **Part 8: Secure Coding — Five Mistakes a Developer Must Not Make** — the other half of code review: the five recurring mistakes (input validation, authN/authZ, secrets, error handling, insecure defaults) that the tools often miss, each as a vulnerable snippet and a real fix, mapped to the OWASP Top 10.
