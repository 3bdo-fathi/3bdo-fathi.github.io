---
mermaid: true
title: "Application Security & DevSecOps: Part 1 - Introduction & Roadmap"
date: 2026-09-10 08:00:00 +0200
categories: [Cyber Security, Application Security]
tags: [appsec, devsecops, sdlc, threat-modeling, ci-cd, devops, application-security, secure-sdlc, shift-left]
description: "What Application Security and DevSecOps really are, how an AppSec engineer and architect think differently from a penetration tester, the full roadmap of this series, and the tool landscape (SAST, DAST, IAST, SCA) — with diagrams and authoritative sources."
image:
  path: /assets/images/posts/appsec-devsecops/part-1-cover.png
  alt: "Application Security & DevSecOps Part 1 - Introduction & Roadmap"
series: "Application Security & DevSecOps"
part: 1
toc: true
---

Most people enter security from the **offensive** side: they learn to *find* vulnerabilities. Application Security (AppSec) asks a harder, more valuable question — **how do you stop whole classes of vulnerabilities from ever being written?** That shift, from *finding bugs* to *building security into the way software is made*, is what this series is about.

This is Part 1: the introduction. It frames the whole journey — what AppSec and DevSecOps are, how the roles differ, the big ideas you need up front, the roadmap of everything we'll cover, and the tooling landscape — with diagrams and references you can keep going back to.

> **About this series:** my English study guide to **Application Security & DevSecOps**, built from **Mohamed Talaat**'s Arabic course **[Application Security & DevSecOps بالعربي](https://www.youtube.com/playlist?list=PLnEu5z2HM4uyIl-361XCrPR-WV0iLGvT4)** — re-explained in my own words and expanded with diagrams, worked code and authoritative sources (OWASP, NIST). Each part is written to stand on its own as a reference.
{: .about-series }

---

## Key Takeaways

- **AppSec is a mindset, not a scan.** The goal is to *think like an Application Security engineer or architect* — designing security in — rather than only pen-testing at the end.
- **Security belongs in every phase of the SDLC**, from requirements and design through to operations. This is a *Secure SDLC (SSDLC)*.
- **"Shift left"** means moving security activities *earlier* and *cheaper* — a design flaw caught on a whiteboard costs almost nothing; the same flaw in production can cost a breach.
- **DevSecOps** is DevOps with security built into the automated pipeline, so every commit is checked by tools like **SAST, SCA, DAST and IAST** automatically.
- By the end of the series you'll be able to **design an AppSec program**, **threat model** an application, **secure a CI/CD pipeline**, and **build a secure SDLC end-to-end using only open-source tools**.

---

## Where will you be by the end?

The end goal of this series is to **think like an Application Security Engineer or Application Security Architect** — not only like a penetration tester. That is a real change in perspective:

| A penetration tester asks… | An AppSec engineer / architect asks… |
| --- | --- |
| *Can I break into this app?* | *Why was this class of bug possible, and how do we make it impossible by design?* |
| Tests a finished system from the outside | Influences requirements, design and code so flaws never ship |
| Delivers a point-in-time report | Builds repeatable controls, guardrails and automation |
| Works mostly at the end | Works across the **whole** software lifecycle |

A penetration test tells you *where you are bleeding today*. Application Security is the discipline that **stops the bleeding at the source** and keeps it stopped as the code changes every day. Both matter — but AppSec scales, because one good design decision or one pipeline check protects every future release.

It helps to see how the roles line up against the lifecycle — who acts, and *when*:

```mermaid
flowchart LR
    DES["Developer<br/>writes the code"] 
    ARC["Security Architect<br/>designs security in"]
    ENG["AppSec Engineer<br/>reviews, threat models,<br/>wires up tooling"]
    DSO["DevSecOps Engineer<br/>automates checks<br/>in the pipeline"]
    PEN["Penetration Tester<br/>attacks the finished app"]
    ARC --> ENG --> DSO --> DES --> PEN
    PEN -. "findings feed back" .-> ARC
```

The pentester sits at the far right, confirming. Everyone to the left is *preventing* — and this series is about moving your thinking leftward, toward design.

Concretely, by the end of the series you will be able to:

- Perform **threat modeling** on a real application and turn threats into requirements.
- Understand the **SDLC** and design an **application security program** on top of it.
- Know **which security tools** fit **where** in the lifecycle, and why.
- Secure **continuous integration and continuous delivery (CI/CD)** pipelines.
- Apply **DevOps fundamentals** and start a path toward a **DevSecOps** role.
- Build a **complete secure SDLC and DevSecOps pipeline using open-source tools** (the capstone project).

---

## Who is this series for?

You'll get the most out of this if you already have a **computer science background** — you understand how applications are built, what an HTTP request is, and can read code. Without that, you can still watch for the big picture, but many explanations assume those fundamentals.

It is written for:

- **Anyone who wants to become an Application Security Engineer.**
- **Penetration testers** who want to move upstream from *finding* bugs to *preventing* them.
- **Aspiring Security Architects** who need the design-level view.
- **DevOps engineers** who want to add the "Sec" and become DevSecOps engineers.
- **Developers** who want to understand vulnerabilities and write secure code from the start.

> **Prerequisite, not gatekeeping:** if you're missing the CS background, that's fixable. A little time with a language you like, basic web fundamentals, and the [OWASP WSTG series on this blog](/posts/owasp-wstg-part-1-introduction-and-methodology/) will get you ready.
{: .prompt-tip }

---

## What do the big terms actually mean?

The rest of this series uses a handful of terms constantly. Here's what each one actually means, so nothing later is fuzzy.

**SDLC — Software Development Life Cycle.** The stages software goes through: *requirements → design → development → testing → deployment → operations/maintenance*, then round again for the next change. It's just a model of *how software gets made*.

**Secure SDLC (SSDLC).** The SDLC with a **security activity attached to every stage** — security requirements, threat modeling at design, secure coding and SAST during development, security testing before release, and monitoring in operations. Security stops being a final gate and becomes a thread through everything.

**Threat Modeling.** A structured way to ask, *at design time*, "what can go wrong?" You draw how the system works, find where an attacker could interfere, and decide what to do about each threat — **before a single line of vulnerable code is written.** We'll do this hands-on using frameworks like **STRIDE**.

**Shift Left.** "Left" is *earlier* in the timeline above. Shifting left means catching problems in design and code review instead of in production. The economics are brutal and well documented: the later a flaw is found, the more it costs to fix — by orders of magnitude.

**CI/CD — Continuous Integration / Continuous Delivery.** *Integration* = every code change is automatically merged, built and tested. *Delivery/Deployment* = those changes flow automatically toward (or into) production. This automation is the perfect place to **insert security checks that run on every commit, forever.**

**DevOps.** A culture and tooling practice that unites *development* and *operations* so teams ship small changes quickly and reliably, through automation.

**DevSecOps.** DevOps with **security as a first-class, automated participant** — not a team you ask for permission at the end, but checks and guardrails wired into the same pipeline. "Everyone is responsible for security."

---

## Why does security shift left?

"Shift left" is the single economic argument that justifies this whole field, so it's worth seeing *why*. A flaw's cost to fix grows the later you catch it, because later fixes mean rework, re-testing, redeployment — and, at the far end, incident response and breach cost.

| Where the flaw is caught | Relative cost to fix (commonly cited) |
| --- | --- |
| Requirements / design | **1×** |
| Development (coding) | ~5× |
| Testing / QA | ~10× |
| Production (post-release) | ~30× |
| After a breach | **100×+** |

> The exact multipliers are debated (they trace back to IBM Systems Sciences Institute and NIST studies), but the *shape* is not: the curve climbs steeply. A threat modeled away on a whiteboard costs a meeting; the same flaw exploited in production can cost a company.
{: .prompt-info }

```mermaid
flowchart LR
    R["Design<br/>1x"] --> D["Code<br/>~5x"] --> T["Test<br/>~10x"] --> P["Production<br/>~30x"] --> B["Breach<br/>100x+"]
    style R fill:#14532d,stroke:#4ade80,color:#fff
    style D fill:#3f6212,stroke:#a3e635,color:#fff
    style T fill:#78350f,stroke:#fbbf24,color:#fff
    style P fill:#7c2d12,stroke:#fb923c,color:#fff
    style B fill:#7f1d1d,stroke:#f87171,color:#fff
```

Everything in this series — threat modeling, secure design, pipeline checks — is a way of pushing detection to the **left (green) end** of that line, where fixes are cheap.

> **Real-world reminder:** the 2017 **Equifax** breach (~147 million people) came from a known, unpatched vulnerability in a web framework (Apache Struts, CVE-2017-5638). A dependency scanner (SCA) in the pipeline — a single shift-left control — flags exactly that class of issue automatically, on every build.
{: .prompt-warning }

---

## What does this series cover? (The roadmap)

Here's the full map of the subject and the order we'll tackle it in. Each block is a mini-discipline that builds on the previous one.

```mermaid
flowchart TD
    A["1 · Threat Modeling<br/>Understand the app, find threats by design"] --> B["2 · SDLC Security<br/>Security in every lifecycle phase"]
    B --> C["3 · CI/CD Security<br/>Securing the build and release pipeline"]
    C --> D["4 · DevOps Principles<br/>Culture, automation, fast feedback"]
    D --> E["5 · AppSec Design Principles<br/>Designing security in"]
    E --> F["6 · DevSecOps Tooling<br/>SAST · DAST · IAST · SCA and more"]
    F --> G["7 · Capstone Project<br/>A full secure SDLC + DevSecOps pipeline<br/>built with open-source tools"]
```

We **start with threat modeling on purpose**: once you can look at an application and reason about how it works and where it can be attacked, everything else — which controls to add, which tools to run, how to design safely — has a reason behind it instead of being a checklist.

---

## How does security fit across the SDLC?

The single most important picture in this whole field: security is **not** a phase at the end. It's an activity in *every* phase.

```mermaid
flowchart LR
    R["Requirements<br/><br/>Security requirements<br/>Abuse cases"] --> D["Design<br/><br/>Threat modeling<br/>Secure design review"]
    D --> C["Development<br/><br/>Secure coding<br/>SAST · secret scanning"]
    C --> T["Testing<br/><br/>DAST · IAST<br/>Pen testing"]
    T --> DP["Deployment<br/><br/>IaC and container scanning<br/>Hardening"]
    DP --> O["Operations<br/><br/>Monitoring · RASP<br/>Patch and response"]
    O -. "next change" .-> R
```

Notice the loop: software never "finishes," so neither does security. Every new feature re-enters at requirements and threat modeling. The earlier boxes are the cheap ones — that's the whole argument for **shifting left**.

> **A balanced approach:** spend most effort *early* — requirements, design reviews, threat modeling — and use penetration testing to **confirm** you got it right, not to discover everything for the first time.
{: .prompt-tip }

---

## Where does each tool run in the pipeline?

When we automate the lifecycle, security tools slot into specific stages of CI/CD. This is what "DevSecOps" looks like in practice:

```mermaid
flowchart LR
    DEV["Developer<br/>writes code"] --> COMMIT
    subgraph CI["CI/CD Pipeline (runs on every commit)"]
      direction LR
      COMMIT["Commit<br/><br/>Secret scanning<br/>Pre-commit hooks"] --> BUILD["Build<br/><br/>SCA (dependencies)<br/>SAST (source)"]
      BUILD --> TEST["Test<br/><br/>DAST · IAST<br/>Container and IaC scan"]
      TEST --> REL["Release<br/><br/>Signing · SBOM<br/>Policy gates"]
    end
    REL --> PROD["Production<br/><br/>RASP · WAF<br/>Monitoring and alerting"]
    PROD -. "feedback and findings" .-> DEV
```

Every arrow is an opportunity to **fail the build** if something insecure is detected — a dependency with a known CVE, a hardcoded secret, an injection flaw in new code. That automated "stop" is how security scales to hundreds of releases a week without a human reviewing each one.

### What this looks like in code

None of this is abstract — it's a few steps in a pipeline file. Here's a minimal **GitHub Actions** workflow that runs three shift-left checks on every push and *fails the build* when any of them trips:

```yaml
# .github/workflows/security.yml — runs on every push/PR
name: security-checks
on: [push, pull_request]

jobs:
  appsec:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Secret scanning (gitleaks)
        uses: gitleaks/gitleaks-action@v2   # fails if a key/token is committed

      - name: SCA — dependency CVEs (Trivy)
        uses: aquasecurity/trivy-action@master
        with:
          scan-type: fs
          severity: HIGH,CRITICAL
          exit-code: '1'                    # fail on vulnerable dependencies

      - name: SAST — source analysis (Semgrep)
        uses: returntocorp/semgrep-action@v1
        with:
          config: p/ci                      # fail on injection, XSS, etc.
```

A developer who pushes a hardcoded AWS key, a `log4j` version with a known CVE, or a raw SQL string now gets a **red build in minutes** — not a finding in a pen-test report six months later. That is the whole point of DevSecOps, in about twenty lines.

---

## What culture does DevSecOps need? CALMS and the Three Ways

DevSecOps is as much culture as tooling — the pipeline only works if the team is set up to use it. Two models capture the mindset.

**CALMS** — the five pillars of a DevOps/DevSecOps culture:

```mermaid
flowchart LR
    C["Culture<br/>shared ownership<br/>of security"] --- A["Automation<br/>checks run<br/>themselves"]
    A --- L["Lean<br/>small, fast<br/>changes"]
    L --- M["Measurement<br/>metrics drive<br/>decisions"]
    M --- S["Sharing<br/>devs and security<br/>work together"]
```

**The Three Ways** (from *The Phoenix Project* / DevOps canon) describe how work should flow:

1. **Flow** — fast, smooth delivery from development to production (security must not be a bottleneck).
2. **Feedback** — fast signals back when something is wrong (a failing security check *is* feedback).
3. **Continual learning** — treat every incident and finding as a lesson that improves the system.

Put simply: security that blocks delivery gets bypassed; security built *into* fast delivery gets used. The rest of this series keeps both in mind.

---

## What tools make up the AppSec landscape?

People throw around tool names like **SAST and DAST, and so on.** Those are categories, each answering a different question. Here's the full map — keep it as a reference; later parts go deep on each.

| Category | Full name | What it analyzes | When (SDLC) | Open-source examples |
| --- | --- | --- | --- | --- |
| **SAST** | Static Application Security Testing | Source code, without running it ("white box") | Development / build | Semgrep, SonarQube, CodeQL, Bandit |
| **DAST** | Dynamic Application Security Testing | The *running* app from outside ("black box") | Testing / staging | OWASP ZAP, Nikto, Nuclei |
| **IAST** | Interactive Application Security Testing | The app *from the inside* while it runs (instrumented) | Testing | OWASP, commercial agents |
| **SCA** | Software Composition Analysis | Third-party / open-source **dependencies** for known CVEs & licenses | Build | OWASP Dependency-Check, Trivy, Grype, Syft (SBOM) |
| **Secret scanning** | — | Hardcoded credentials, keys, tokens in code/history | Commit | gitleaks, trufflehog |
| **IaC scanning** | Infrastructure-as-Code scanning | Terraform / K8s / CloudFormation misconfig | Build / deploy | Checkov, tfsec, KICS |
| **Container scanning** | Image/container analysis | OS & library CVEs in images, bad Dockerfiles | Build / deploy | Trivy, Grype, Dockle |
| **MAST** | Mobile Application Security Testing | Mobile apps (static + dynamic) | Testing | MobSF |
| **RASP** | Runtime Application Self-Protection | Attacks *at runtime*, from inside the app | Operations | commercial, some OSS |

> **Transcript correction:** the auto-captions of the intro video garbled this list as "SAST, ST, MAST, IST." In standard AppSec terminology the core families are **SAST, DAST, IAST and SCA**, with **MAST** for mobile and **RASP** at runtime. That's the taxonomy we'll use throughout.
{: .prompt-warning }

No single tool "does security." A real program layers them: **SCA + SAST + secret scanning** catch most issues cheaply at build time, **DAST/IAST** validate the running app, and **monitoring/RASP** cover what slips through to production.

To make one category concrete, here's a **DAST** tool — **OWASP ZAP** — proxying a target app: it records every request/response, flags alerts by severity, and lets you attack the running site from the outside:

![The OWASP ZAP desktop proxying a web app, showing the sites tree, request/response panes and a history of alerts by severity](/assets/images/posts/appsec-devsecops/zap-dark-desktop.png)
_OWASP ZAP (a DAST tool) intercepting traffic and listing alerts by severity. Screenshot: OWASP ZAP website, MIT licence._

---

## Which frameworks underpin the field?

AppSec isn't improvised — it stands on well-known, free standards. You'll meet these repeatedly:

- **OWASP SAMM** (Software Assurance Maturity Model) — how to *measure and grow* an AppSec program. This is the architect's map.
- **OWASP ASVS** (Application Security Verification Standard) — a concrete, testable list of security requirements by level. Great source of **security requirements**.
- **OWASP Top 10** — the most common web risk categories; the shared vocabulary of the field.
- **OWASP WSTG** — how to *test* for issues (covered in depth in the [WSTG series on this blog](/posts/owasp-wstg-part-1-introduction-and-methodology/)).
- **OWASP Threat Modeling** + **STRIDE** (Microsoft) — structured ways to find threats at design time.
- **Microsoft SDL** (Security Development Lifecycle) — the original blueprint for a secure SDLC.
- **NIST SSDF — SP 800-218** (Secure Software Development Framework) — the US government's baseline for building software securely.
- **BSIMM** — a study of what real companies' security programs actually do (benchmarking).
- **SLSA** and **NIST SP 800-190** — supply-chain integrity and container security, for the DevSecOps pipeline.

You don't need to memorize these now. Just know the canon exists, and that almost every recommendation in this series traces back to one of them.

---

## The Capstone

The series ends with a **project**: implementing DevOps and a **complete secure SDLC using only open-source tools** — wiring SCA, SAST, secret scanning, DAST, container and IaC scanning into a real CI/CD pipeline, failing builds on policy violations, and aggregating findings. By then every piece will be something you already understand in isolation; the capstone connects them into a working whole.

---

## How to Use This Series

Read it in order — each part assumes the one before. Where a concept has an authoritative home (OWASP, NIST, Microsoft), I link it so you can go deeper than any summary. Code and configuration are shown in full and are meant to be run against **your own** lab, not anyone else's systems.

> **Authorization first.** Everything here is for software you own or are explicitly authorized to work on. Building and testing security controls on your own applications and labs is the whole point; probing systems you don't own is not.
{: .prompt-warning }

---

## Frequently Asked Questions

**What's the difference between AppSec and penetration testing?**  
A pentester asks "can I break into this app?" and tests a finished system from the outside, delivering a point-in-time report. An AppSec engineer asks "why was this class of bug possible, and how do we make it impossible by design?" and works across the whole lifecycle — requirements, design, code and pipeline. Pentesting tells you where you're bleeding today; AppSec stops the bleeding at the source.

**Do I need a programming background to follow this series?**  
It helps a lot. You'll get the most out of it if you understand how applications are built, what an HTTP request is, and can read code. If you're missing that, it's fixable — some time with a language you like, basic web fundamentals, and the [OWASP WSTG series](/posts/owasp-wstg-part-1-introduction-and-methodology/) will get you ready.

**What does "shift left" mean, and why does it matter?**  
"Left" is earlier in the timeline — design and code review rather than production. It matters because the cost to fix a flaw climbs steeply the later you catch it: roughly 1× in design versus 100×+ after a breach. Everything in this series is a way of pushing detection toward the cheap, early end.

**SAST, DAST, IAST, SCA — which one do I actually need?**  
All of them, layered. SCA + SAST + secret scanning catch most issues cheaply at build time; DAST and IAST validate the running app; monitoring and RASP cover what slips through to production. No single tool "does security" — each family answers a different question at a different stage.

**Is DevSecOps just tooling, or is it culture too?**  
Both, and the culture comes first. The pipeline only works if the team shares ownership of security (the CALMS pillars) and treats a failing security check as useful feedback rather than a blocker. Security that blocks delivery gets bypassed; security built into fast delivery gets used.

---

## Related

- **[Part 2: Threat Modeling](/posts/appsec-devsecops-part-2-threat-modeling/)** — the next part: taking a real application apart and finding its threats by design with STRIDE.
- **[Part 4: DevSecOps and the CI/CD Pipeline](/posts/appsec-devsecops-part-4-devsecops-cicd/)** — a deeper look at the pipeline and the OWASP Top 10 CI/CD security risks.
- **[OWASP WSTG series](/posts/owasp-wstg-part-1-introduction-and-methodology/)** — the testing-focused companion series for the web-fundamentals prerequisite.
- **[OWASP SAMM](https://owaspsamm.org/)** — the maturity model for measuring and growing an AppSec program.

---

## References

* [OWASP Software Assurance Maturity Model (SAMM)](https://owaspsamm.org/)
* [OWASP Application Security Verification Standard (ASVS)](https://owasp.org/www-project-application-security-verification-standard/)
* [OWASP Top 10](https://owasp.org/www-project-top-ten/)
* [OWASP Threat Modeling](https://owasp.org/www-community/Threat_Modeling)
* [OWASP DevSecOps Guideline](https://owasp.org/www-project-devsecops-guideline/)
* [OWASP Web Security Testing Guide (WSTG)](https://owasp.org/www-project-web-security-testing-guide/)
* [Microsoft Security Development Lifecycle (SDL)](https://www.microsoft.com/en-us/securityengineering/sdl)
* [Microsoft STRIDE threat model](https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-threats)
* [NIST Secure Software Development Framework (SSDF) — SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final)
* [NIST SP 800-190: Application Container Security Guide](https://csrc.nist.gov/pubs/sp/800/190/final)
* [BSIMM (Building Security In Maturity Model)](https://www.bsimm.com/)
* [SLSA — Supply-chain Levels for Software Artifacts](https://slsa.dev/)
* [OWASP DevSecOps Maturity Model (DSOMM)](https://owasp.org/www-project-devsecops-maturity-model/)
* [CALMS framework (Atlassian)](https://www.atlassian.com/devops/frameworks/calms-framework)
* Book: Adam Shostack, *Threat Modeling: Designing for Security*
* Book: Julien Vehent, *Securing DevOps*
* Book: Tanya Janca, *Alice and Bob Learn Application Security*
* Book: Gene Kim et al., *The Phoenix Project* and *The DevOps Handbook* (the Three Ways)

> **Image credits:** the OWASP ZAP screenshot is from the [OWASP ZAP website](https://github.com/zaproxy/zaproxy-website) (MIT licence).
{: .prompt-info }

---

Next up, **[Part 2: Threat Modeling](/posts/appsec-devsecops-part-2-threat-modeling/)** — we take a real application apart, map how it works, and find its threats by design using STRIDE, before writing a line of code.
