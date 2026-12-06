---
mermaid: true
title: "TryHackMe Walkthrough: Intro to Pipeline Automation (DevSecOps)"
date: 2026-12-10 09:00:00 +0200
categories: [Cyber Security, Application Security]
tags: [tryhackme, devsecops, pipeline, ci-cd, version-control, dependency-management, sast, dast, environments, walkthrough, application-security]
description: "A complete, task-by-task walkthrough of the TryHackMe 'Intro to Pipeline Automation' room (DevSecOps path): DevOps pipelines, source code and version control with GittyLeaks, dependency management, automated testing (SAST/DAST), continuous integration and delivery, environments, and the final pipeline-builder challenge — every question answered, with the concepts explained."
image:
  path: /assets/images/posts/appsec-devsecops/thm-pipeline-cover.png
  alt: "TryHackMe Intro to Pipeline Automation - complete walkthrough"
toc: true
---

This is a **complete, task-by-task walkthrough** of the TryHackMe room **[Intro to Pipeline Automation](https://tryhackme.com/room/introtopipelineautomation)** — the foundational room on TryHackMe's **DevSecOps** path. It tours the whole DevOps pipeline from a security angle: version control, dependency management, automated testing, CI/CD and environments, ending in a hands-on pipeline-builder challenge.

It's the practical companion to my **Application Security & DevSecOps** series — each room section has a matching deep-dive part, linked as we go. Here I walk every section, explain the concept, and give the exact answer.

> **Companion to the series.** The room covers the same ground as Parts 5-7 of my [Application Security & DevSecOps](/archives/#series) series. Where a section has a full write-up, I link it — use this page to solve the room, and the series parts to go deep.
{: .prompt-info }

> **Spoilers ahead.** Every answer (including the final flag) is below. Try each task yourself first — it sticks far better.
{: .prompt-warning }

---

## Room Map

The room is a sequence of explanatory sections, each ending in a short question set:

```mermaid
flowchart TD
    I["Introduction"] --> P["DevOps Pipelines Explained"]
    P --> V["Source Code and Version Control"]
    V --> D["Dependency Management"]
    D --> T["Automated Testing"]
    T --> C["Continuous Integration and Delivery"]
    C --> E["Environments"]
    E --> CH["Challenge (build the pipeline, get the flag)"]
    CH --> CO["Conclusion"]
```

The whole arc is one idea: **automation makes delivery fast, but it moves the attacker's target from people's credentials onto the pipeline itself.** Securing the pipeline is the job.

---

## Introduction

No questions here — just the framing. Automation is central to the modern **SDLC** and **DevOps**: it accelerates delivery, but that speed shifts the attack surface. Instead of phishing a developer, an attacker who owns a stage of your **pipeline** can tamper with everything that flows through it. Tick the "ready to learn" box and move on.

*Deep dive: [Part 4 — DevSecOps, CI/CD and the Top 10 CI/CD Security Risks](/posts/appsec-devsecops-part-4-devsecops-cicd/).*

---

## DevOps Pipelines Explained

The room shows a pipeline diagram and explains that each stage will get its own room later, with its tools, security concerns and a case study. The pipeline runs from planning all the way to the deployed product.

```mermaid
flowchart LR
    PLAN["Plan"] --> CODE["Source and<br/>version control"]
    CODE --> DEP["Dependencies"]
    DEP --> TEST["Automated testing"]
    TEST --> CICD["CI / CD"]
    CICD --> ENV["Environments<br/>(deploy here)"]
```

**Q: Where in the pipeline is our end product deployed?** *(Hint: look at the last block in the diagram.)*

> **Answer:** `Environment`

The last stage is where the built, tested product lands for users — the **environment**.

---

## Source Code and Version Control

Covers the fundamentals: **access control** on the repo, **change tracking**, and the **Git vs SVN** distinction — **Git is distributed** (every developer holds a full copy), **SVN (Subversion) is centralized** (one server). The security sting in the tail: **secrets committed to history stay recoverable even after you "delete" them**, because Git keeps every past commit.

The case study has you **scan a repo's commits for leftover secrets** with **GittyLeaks**:

```bash
# make the locally-installed tool available on PATH, then scan a repo's history
export PATH=/home/kali/.local/bin:$PATH
gittyleaks --link https://github.com/kootenpv/yagmail
```

![Terminal: GittyLeaks scanning the yagmail repository's git history and flagging lines that look like secrets across several source files](/assets/images/posts/appsec-devsecops/thm-pipeline-gittyleaks.png)
_GittyLeaks walks the repo's commit history and surfaces anything that looks like a credential — across source files, tests and docs. The point: deleting a secret in a later commit never removes it from history._

### Questions

**Q: Who is the largest online provider of Git?**

> **Answer:** `Github`

**Q: What popular Git product is used to host your own Git server?**

> **Answer:** `Gitlab`

**Q: What tool can be used to scan the commits of a repo for sensitive information?**

> **Answer:** `GittyLeaks`

> **Note on the tool name.** The room's answer is **GittyLeaks** ([kootenpv/gittyleaks](https://github.com/kootenpv/gittyleaks)). In the wider industry the more popular, actively-maintained equivalent is **Gitleaks** ([gitleaks/gitleaks](https://github.com/gitleaks/gitleaks)) — the one I use in the series. Same job (scan *all* history for secrets), different project; for this room, answer **GittyLeaks**.
{: .prompt-tip }

*Deep dive: [Part 5 — The DevOps Pipeline, Version Control and Secret Scanning](/posts/appsec-devsecops-part-5-pipeline-version-control/).*

---

## Dependency Management

Most of your code is **third-party**. The room splits dependencies into **external** (public registries like PyPI, NuGet, RubyGems) and **internal** (built by your own organisation, served from something like JFrog Artifactory or Azure Artifacts) — each with different risks. The case study is **Log4Shell**, the 2021 zero-day in **Log4j** that set the world ablaze because the library sat underneath an enormous number of products.

### Questions

**Q: Internal or external — a dependency created by our organisation?**

> **Answer:** `Internal`

**Q: Internal or external — jQuery?**

> **Answer:** `External`

**Q: What is the name of Python's public dependency repo?**

> **Answer:** `Pypi`

**Q: What dependency 0-day vulnerability set the world ablaze in 2021?**

> **Answer:** `Log4j`

*Deep dive: [Part 6 — Dependency Management and Supply-Chain Risk](/posts/appsec-devsecops-part-6-dependency-management/).*

---

## Automated Testing

Unit and integration tests mostly check **function**, not security. **Security testing** is primarily **SAST** (reads source code) and **DAST** (runs the app and injects test cases, tracing **sources** to **sinks** to find flaws like XSS and SQLi). The room is explicit that **manual penetration testing is still required** for **business logic** and **access-control** flaws, which automated tools struggle with. Case study: dropping a scanner into the pipeline **without planning** (performance, calibration, where the gates sit) disrupts delivery.

```mermaid
flowchart LR
    SAST["SAST<br/>reads source code"] --> EARLY["early, no run needed"]
    DAST["DAST<br/>runs the app, injects cases"] --> LATE["needs a running build"]
    MANUAL["Manual pentest"] --> LOGIC["business logic and<br/>access control"]
```

### Questions

**Q: What type of tool scans code to look for potential vulnerabilities?**

> **Answer:** `SAST`

**Q: What type of tool runs code and injects test cases to look for potential vulnerabilities?**

> **Answer:** `DAST`

**Q: Can SAST and DAST be used as a replacement for penetration tests? (Yea / Nay)**

> **Answer:** `Nay`

*Deep dive: [Part 7 — Testing, Security Testing and the SAST/DAST/IAST/RASP Landscape](/posts/appsec-devsecops-part-7-testing-security-testing/).*

---

## Continuous Integration and Delivery

The room explains the acronym's evolution and the pipeline stages — **trigger → build → test → deploy → deliver** — then the build infrastructure. A **build orchestrator** directs one or more **build agents** that actually perform the builds (think Jenkins controller and its workers, or a GitLab runner setup).

```mermaid
flowchart TD
    ORCH["Build orchestrator<br/>(controls all builds)"] --> A1["Build agent 1"]
    ORCH --> A2["Build agent 2"]
    ORCH --> A3["Build agent 3"]
    A1 --> OUT["Artifacts"]
    A2 --> OUT
    A3 --> OUT
```

The case study is a sharp one: **sharing build agents between DEV and PROD** lets a compromised DEV build **persist on the agent** and inject code into the PROD build later. Isolate your agents.

### Questions

**Q: What does CI in CI/CD stand for?**

> **Answer:** `Continuous Integration`

**Q: What does CD in CI/CD stand for?**

> **Answer:** `Continuous Delivery`

**Q: What do we call the build infrastructure element that controls all builds?**

> **Answer:** `build orchestrator`

**Q: What do we call the build infrastructure element that performs the build?**

> **Answer:** `build agent`

> **Security takeaway.** The DEV→PROD agent-sharing attack is a real pipeline risk (it maps to *Poisoned Pipeline Execution* and *insufficient pipeline access controls* from the [OWASP Top 10 CI/CD risks](/posts/appsec-devsecops-part-4-devsecops-cicd/#owasp-top-10-cicd-security-risks)). Give each environment its own isolated, ephemeral agents.
{: .prompt-tip }

---

## Environments

The room compares environments by **stability** and **security**:

| Environment | Purpose | Security posture |
| --- | --- | --- |
| **DEV** | active development | **weakest** — convenience over hardening |
| **UAT** | user-acceptance testing | moderate |
| **PreProd** | mirror of PROD, final verification | near-PROD |
| **PROD** | live, user-facing | strongest |
| **DR / HA** | disaster recovery / high availability | PROD-grade |

It also covers **Blue/Green** and **Canary** deployments, **Infrastructure as Code (IaC)** and **containers**, **host hardening**, and a subtle risk: **developer conveniences** (bypasses for MFA, OTP, CAPTCHA added to make DEV easier) **leaking into PROD**.

```mermaid
flowchart LR
    DEV["DEV<br/>weakest"] --> UAT["UAT<br/>testing"]
    UAT --> PRE["PreProd<br/>verify vs PROD"]
    PRE --> PROD["PROD<br/>strongest"]
    PROD --> DR["DR / HA"]
```

### Questions

**Q: Which environment usually has the weakest security configuration?**

> **Answer:** `DEV`

**Q: Which environment is used to test the application?**

> **Answer:** `UAT`

**Q: Which environment is similar to PROD but is used to verify that everything is working before it is pushed to PROD?**

> **Answer:** `PreProd`

**Q: What is a common class of vulnerabilities discovered in PROD due to insecure code creeping in from DEV?**

> **Answer:** `Developer Bypasses`

---

## The Challenge: Build the Pipeline

The final task gives you a site where you **drag the pipeline stages into the correct order** and map the right **security concern** to each stage — everything the room taught, applied. Order the stages (source/version control → dependencies → build/CI → test → deploy/environments) and match each to its risk (secret leakage, supply-chain, poisoned builds, missed logic flaws, environment bypasses). Build it correctly and the room returns the flag:

![Terminal: the pipeline challenge solved, returning the flag THM{Pipeline.Automation.Is.Fun}](/assets/images/posts/appsec-devsecops/thm-pipeline-flag.png)
_Assemble the stages in order and pair each with its security concern — the room hands back the flag._

**Q: What is the flag received after successfully building your pipeline?**

> **Answer:** `THM{Pipeline.Automation.Is.Fun}`

---

## All Answers at a Glance

| Section | Question | Answer |
| --- | --- | --- |
| Pipelines Explained | Where is the end product deployed? | `Environment` |
| Version Control | Largest online Git provider? | `Github` |
| Version Control | Product to host your own Git server? | `Gitlab` |
| Version Control | Tool to scan commits for secrets? | `GittyLeaks` |
| Dependencies | Dependency built by our org — internal/external? | `Internal` |
| Dependencies | jQuery — internal/external? | `External` |
| Dependencies | Python's public dependency repo? | `Pypi` |
| Dependencies | 2021 0-day that set the world ablaze? | `Log4j` |
| Automated Testing | Tool that scans code for vulns? | `SAST` |
| Automated Testing | Tool that runs code and injects test cases? | `DAST` |
| Automated Testing | SAST/DAST replace pentests? | `Nay` |
| CI/CD | CI stands for? | `Continuous Integration` |
| CI/CD | CD stands for? | `Continuous Delivery` |
| CI/CD | Element that controls all builds? | `build orchestrator` |
| CI/CD | Element that performs the build? | `build agent` |
| Environments | Weakest security configuration? | `DEV` |
| Environments | Used to test the application? | `UAT` |
| Environments | Mirror of PROD for final checks? | `PreProd` |
| Environments | Insecure code creeping from DEV to PROD? | `Developer Bypasses` |
| Challenge | Flag | `THM{Pipeline.Automation.Is.Fun}` |

---

## Where to Go Deeper

This room is the map; the series is the territory. For the full treatment of each stage:

- **[Part 4 — DevSecOps, CI/CD and the Top 10 CI/CD Security Risks](/posts/appsec-devsecops-part-4-devsecops-cicd/)** — the pipeline and the risks to it.
- **[Part 5 — Version Control and Secret Scanning](/posts/appsec-devsecops-part-5-pipeline-version-control/)** — Git, GitHub/GitLab, the secret-in-history trap.
- **[Part 6 — Dependency Management and Supply-Chain Risk](/posts/appsec-devsecops-part-6-dependency-management/)** — SCA, SBOM, Log4Shell.
- **[Part 7 — Testing and the SAST/DAST/IAST/RASP Landscape](/posts/appsec-devsecops-part-7-testing-security-testing/)** — security testing and its limits.

---

## References

* [TryHackMe: Intro to Pipeline Automation](https://tryhackme.com/room/introtopipelineautomation)
* [GittyLeaks (kootenpv/gittyleaks)](https://github.com/kootenpv/gittyleaks)
* [Gitleaks (gitleaks/gitleaks)](https://github.com/gitleaks/gitleaks)
* [OWASP Top 10 CI/CD Security Risks](https://owasp.org/www-project-top-10-ci-cd-security-risks/)
* [NVD: CVE-2021-44228 (Log4Shell)](https://nvd.nist.gov/vuln/detail/CVE-2021-44228)
* [OWASP DevSecOps Guideline](https://owasp.org/www-project-devsecops-guideline/)
