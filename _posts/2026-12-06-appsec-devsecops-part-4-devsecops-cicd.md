---
mermaid: true
title: "Application Security & DevSecOps: Part 4 - DevSecOps, CI/CD and the Top 10 CI/CD Security Risks"
date: 2026-09-24 09:00:00 +0200
categories: [Cyber Security, Application Security]
tags: [appsec, devsecops, ci-cd, shift-left, sast, dast, sca, iast, sbom, supply-chain, owasp, pipeline-security]
description: "What DevSecOps actually is and why DevOps alone broke security, the speed-security-quality balance, the key principles (security by design, automation, shift-left), the tool landscape (SAST/DAST/SCA/IAST/IaC/container/mobile), what CI/CD and a DevSecOps pipeline really mean, and a deep walk through the OWASP Top 10 CI/CD Security Risks — grounded in the CrowdStrike and SolarWinds incidents."
image:
  path: /assets/images/posts/appsec-devsecops/part-4-cover.png
  alt: "Application Security & DevSecOps Part 4 - DevSecOps, CI/CD and the Top 10 CI/CD Security Risks"
series: "Application Security & DevSecOps"
part: 4
toc: true
---

The first three parts were about *finding* risk before any code ships — thinking like an AppSec engineer, and threat-modeling a design. This part is about the machine that ships the code: the **pipeline**. We'll define **DevSecOps** properly (and why plain DevOps quietly broke security), walk its **principles** and **tool landscape**, pin down what **CI/CD** actually means, and then spend most of our time on the **OWASP Top 10 CI/CD Security Risks** — the list of ways the pipeline itself gets attacked. Two real incidents, **CrowdStrike** and **SolarWinds**, run through the whole discussion as cautionary tales.

---

## Key Takeaways

- **DevOps** made shipping fast; that speed shipped **insecure software faster**. **DevSecOps** folds *security* into the same automated flow so speed doesn't cost safety.
- The goal is a **balance of speed, security and quality** — not one at the expense of the others.
- **Shift left**: move security as *early* as possible in the lifecycle. The cheapest bug is the one caught in design.
- A **DevSecOps pipeline** is every stage from idea to production, documented and automated, with a **security gate attached to each stage**.
- The **OWASP Top 10 CI/CD Security Risks** (CICD-SEC-1…10) describe attacks on the *pipeline itself* — flow control, identity, dependencies, poisoned execution, secrets, artifact integrity, logging.
- **CrowdStrike** (an unvetted update) and **SolarWinds** (a poisoned build) show what happens when the pipeline is trusted blindly.

---

## What is DevSecOps?

DevSecOps is a young term, and it's easiest to understand through the two stages that came before it.

**Before DevOps.** Developers wrote code, then had to deploy it themselves — wrestling with servers, builds and environments that had nothing to do with the code they were paid to write. Slow and painful.

**DevOps.** A dedicated team (or automation) owns everything *after* the code is written: once a developer finishes and the code runs, **Operations** takes over — building the artifacts, then deploying/delivering them to the servers so users can reach the software. This made releases dramatically faster.

**The problem that speed created.** When software ships this fast, it's easy to ship it *without* checking for vulnerabilities. Lots of software reached production untested for security.

**DevSecOps** is the fix: integrate **Dev**elopment, **Sec**urity and **Op**erations into one flow, usually with a team whose only job is making sure the required security standards are applied — so the end product is **both secure and fast**.

```mermaid
flowchart LR
    subgraph PRE["Before DevOps"]
      D0["Developer writes code<br/>AND fights deployment"]
    end
    subgraph DO["DevOps"]
      D1["Dev writes code"] --> O1["Ops builds<br/>and deploys — fast"]
    end
    subgraph DSO["DevSecOps"]
      D2["Dev"] --> S2["Sec<br/>(gates every stage)"]
      S2 --> O2["Ops"]
    end
    PRE --> DO --> DSO
```

### How do speed, security and quality balance?

The core equation of DevSecOps is that you can have **speed, security and quality at the same time** — the three constantly pull on each other, and the job is to keep them balanced rather than sacrifice one.

```mermaid
flowchart TD
    SP["Speed<br/>ship fixes and features<br/>without delaying clients"]
    SE["Security<br/>no vulnerable code<br/>reaches production"]
    QU["Quality<br/>it actually works,<br/>and keeps working"]
    SP --- SE
    SE --- QU
    QU --- SP
```

> A fix that ships in an hour but opens a breach isn't fast — it's a future outage. A perfectly secure release that takes six months isn't safe either; the business routes around you. DevSecOps is the discipline of refusing that false choice.
{: .prompt-tip }

---

## Why do you need DevSecOps? Two stories and a shift

### CrowdStrike, 19 July 2024

One of the most famous recent DevSecOps failures. CrowdStrike pushed a **content update** for its **Falcon Sensor** (the endpoint-protection agent running on protected machines). The update hadn't passed sufficient testing/validation, and it drove roughly **8.5 million Windows devices worldwide into a Blue Screen of Death (BSOD)**.

Airports, hospitals and banks went dark. Every machine running the agent was down, with no fix but to pull it offline and apply manual remediation steps. Estimated financial impact: around **five billion dollars**, plus lawsuits. All of it because a patch inside the company shipped **without passing a DevSecOps gate**.

> **The lesson isn't "scanning catches everything."** CrowdStrike's failure was a *release* that skipped validation at scale. DevSecOps is as much about **controlled, tested, staged rollout** as it is about vulnerability scanning. A canary / phased deployment alone would have contained this.
{: .prompt-warning }

### Traditional security is too slow

Old-style security — a big audit bolted on at the *end* — can't keep up with this pace. It slows the whole process to a crawl. So the objective is **shift left**: pull the security stage much **earlier** in the lifecycle instead of after release.

```mermaid
flowchart LR
    subgraph OLD["Traditional — security bolted on last"]
      A1["Plan"] --> A2["Code"] --> A3["Test"] --> A4["Deploy"] --> A5["Security audit<br/>(too late, too slow)"]
    end
    subgraph NEW["Shift left — security everywhere, earliest first"]
      B1["Plan<br/>threat model"] --> B2["Code<br/>SAST in IDE"] --> B3["Build<br/>SCA"] --> B4["Test<br/>DAST"] --> B5["Deploy<br/>monitor"]
    end
    OLD --> NEW
```

The economic argument is blunt: a flaw caught in **design** costs a meeting; the same flaw in **production** can cost a breach. Shifting left moves the catch toward the cheap end.

### Compliance

Shifting left isn't only hygiene — it's increasingly **mandatory**. Standards and partners (think **Visa / Mastercard** and PCI-style requirements) expect a credible secure-development lifecycle and a trustworthy deployment pipeline before they'll do business.

---

## What are the key principles of DevSecOps?

### Security by design

Apply every control you reasonably can to protect the code — starting at the code the developer writes: **code review** and **code scanning**. But the two goals that make it *sustainable* are **automation** (speed) and **scalability** (today one line of code, tomorrow ten million). You don't just point a scanner at the web app — you cover **every stage**:

- **Infrastructure as Code (IaC)** — scan the scripts that build the infrastructure.
- **Policy as Code** — verify compliance rules *as code*.
- **CI/CD** — secure the pipeline itself.
- **Containers** — scan images and their layers.

### Automation, with human balance

Automate the repetitive, deterministic work — **automated security tests**, automated deployment — so it happens reliably and fast. Then spend the **human brain** on what actually needs judgement (design review, triaging ambiguous findings). It's a loop: *plan → act → learn → plan again*, an integrated process rather than a one-off.

```mermaid
flowchart LR
    PLAN["Plan"] --> AUTO["Automate the<br/>repetitive checks"]
    AUTO --> HUMAN["Human review<br/>for judgement calls"]
    HUMAN --> LEARN["Learn and feed back"]
    LEARN -. "next iteration" .-> PLAN
```

### Security code reviews

Every piece of code a developer writes should be reviewable — **automated** (SAST in the pipeline / IDE) **and manual** (an engineer reading it). The two catch different things; you want both.

### Report and track findings

Discovering a vulnerability is only half the job. What happens *after*? It needs to land on a platform where the **remediation and its stages are tracked** — not an email that disappears. Vulnerability management is a first-class part of the loop.

---

## What tools make up the DevSecOps landscape?

A quick map first, then the tools. The captions in the source video shuffled a couple of tool names; here's the accurate picture.

```mermaid
flowchart TD
    SAST["SAST<br/>reads source code"] --> CODE["Code flaws:<br/>SQLi, XSS patterns"]
    DAST["DAST<br/>attacks the running app"] --> RUN["Runtime flaws<br/>via real requests"]
    SCA["SCA<br/>inspects dependencies"] --> DEP["Known CVEs in<br/>third-party libraries"]
    IAST["IAST<br/>instruments the app"] --> HYB["SAST plus DAST,<br/>from inside"]
    IAC["IaC and container scanners"] --> INF["Misconfig in<br/>infrastructure code"]
```

| Family | Full name | Looks at | Runs the app? | Example tools |
| --- | --- | --- | :-: | --- |
| **SAST** | Static Application Security Testing | source code (pattern match) | ✗ | Veracode, SonarQube, Semgrep |
| **DAST** | Dynamic Application Security Testing | the running app / API URL | ✓ | OWASP ZAP, Burp, Veracode DAST |
| **SCA** | Software Composition Analysis | third-party dependencies | ✗ | Snyk, Black Duck, OWASP Dependency-Check |
| **IAST** | Interactive AST | the instrumented running app | ✓ | combines SAST + DAST from inside |
| **IaC / container** | infra and image scanning | Terraform, k8s, images | ✗ | Trivy, Checkov, tfsec |
| **Mobile (MASVS)** | mobile static + dynamic | Android / iOS binaries | both | MobSF, OWASP MASTG tooling |

A few clarifications the video blurred:

- **SAST** reads your *code* and **matches known-vulnerable patterns** — e.g. user input flowing to a SQL query without sanitisation (SQLi), or output without encoding (XSS). Its weakness is **false positives**: it doesn't *run* the code, so it can't always tell a real bug from a safe one. **Veracode** and **SonarQube** are common.
- **DAST** takes the final **URL / API endpoint** and **executes real attacks** against the running server (automated SQLi, XSS, etc.), reporting what actually fired. It's the black-box complement to SAST.
- **SCA** checks the **third-party components** you pull in (Bootstrap, npm/JS libraries…) for known issues. **Snyk** and **Black Duck** are the headline names here.
- **Trivy** is primarily a **container / IaC / dependency scanner** — not a mobile tool. For **mobile (MASVS)** static + dynamic analysis, reach for **MobSF** and the **OWASP MASTG** tooling.
- **IAST** ("a hooked application test") **instruments** the running app to combine static and dynamic signals from the inside — fewer false positives than SAST alone.
- **IaC scanners** like **tfsec** and **Checkov** read infrastructure scripts (Terraform, CloudFormation, Kubernetes) for misconfigurations before they're ever deployed.

> **Why no single tool is enough:** SAST catches code flaws early but cries wolf; DAST confirms what's exploitable at runtime but only sees the surface; SCA catches the 80% of your code that *you didn't write*; IaC scanners catch the server that was wide open before the app even started. Layered, they cover the lifecycle. Any one alone leaves a hole.
{: .prompt-tip }

---

## CI/CD and the DevSecOps Pipeline

### What CI/CD means

Two abbreviations that anchor the deploy stages:

- **CI — Continuous Integration:** everything to do with **building** the code — compiling in the IDE, then producing **build files** (WAR/JAR, bundles, images) from the source.
- **CD — Continuous Deployment (/Delivery):** taking those build files and **deploying** them to the servers so users can use the software.

### The pipeline is a train

A **DevSecOps pipeline** is *all* the stages of the software documented and wired together — like **train cars** coupled in a line. To get from the first car (a developer typing in the IDE) to the last (a user opening the app on web or mobile), you pass through **every car in order**. You define each step explicitly, from first keystroke to running software.

```mermaid
flowchart LR
    PLAN["Plan<br/>architecture, use cases"] --> DEV["Develop<br/>secure coding, code review"]
    DEV --> BUILD["Build<br/>compile to artifacts"]
    BUILD --> REL["Release<br/>signed artifact"]
    REL --> DEP["Deploy<br/>to servers"]
    DEP --> MON["Monitor<br/>detect and alert on attacks"]
    MON -. "feedback" .-> PLAN
```

The security activity attached to each car:

| Stage | What happens | Security gate |
| --- | --- | --- |
| **Plan** | Define architecture, use cases, stories | Threat modeling (Parts 2-3) |
| **Develop** | Developer writes code in the IDE | Secure coding, SAST, code review |
| **Build** | Compile source into build files | SCA on dependencies, SBOM |
| **Release** | Produce a final **signed** artifact | Artifact signing + integrity (hash) |
| **Deploy** | Install artifacts on the servers | Hardened config, secrets management |
| **Monitor** | Watch production | Logging, alerting, anomaly detection |

> The source slide labelled the last stage incorrectly — the final car is **Monitoring**, where you watch for and get alerted to attacks. A pipeline that deploys but doesn't watch is a car with no brakes.
{: .prompt-warning }

Here's that pipeline as a real **GitHub Actions** workflow, with a security gate per stage:

```yaml
name: devsecops-pipeline
on: [push, pull_request]

jobs:
  build-and-scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      # DEVELOP — static analysis on the source (SAST)
      - name: SAST (Semgrep)
        run: semgrep ci --config auto

      # BUILD — dependency analysis (SCA) + Software Bill of Materials
      - name: SCA (dependencies)
        run: trivy fs --scanners vuln,secret --exit-code 1 .
      - name: Generate SBOM
        run: syft dir:. -o cyclonedx-json > sbom.json

      # BUILD — infrastructure-as-code scan
      - name: IaC scan (Checkov)
        run: checkov -d ./infra --quiet

      # RELEASE — sign the artifact so its integrity can be verified
      - name: Sign artifact
        run: cosign sign-blob --yes build/app.jar > app.jar.sig
```

A **DAST** job (OWASP ZAP against a deployed staging URL) and a **monitoring** step close the loop after deploy.

---

## OWASP Top 10 CI/CD Security Risks

Securing the app isn't enough if the **pipeline that ships it** can be attacked. The **[OWASP Top 10 CI/CD Security Risks](https://owasp.org/www-project-top-10-ci-cd-security-risks/)** (CICD-SEC-1 through 10) catalogue exactly those attacks. Treat the pipeline as an **asset that can be compromised** — then ask, at each risk, "what would that let an attacker do?"

```mermaid
flowchart TD
    R1["CICD-SEC-1<br/>Insufficient Flow Control"]
    R2["CICD-SEC-2<br/>Inadequate IAM"]
    R3["CICD-SEC-3<br/>Dependency Chain Abuse"]
    R4["CICD-SEC-4<br/>Poisoned Pipeline Execution"]
    R5["CICD-SEC-5<br/>Insufficient PBAC"]
    R6["CICD-SEC-6<br/>Insufficient Credential Hygiene"]
    R7["CICD-SEC-7<br/>Insecure System Configuration"]
    R8["CICD-SEC-8<br/>Ungoverned 3rd-Party Services"]
    R9["CICD-SEC-9<br/>Improper Artifact Integrity"]
    R10["CICD-SEC-10<br/>Insufficient Logging and Visibility"]
    R1 --> R2 --> R3 --> R4 --> R5
    R6 --> R7 --> R8 --> R9 --> R10
```

**1 — Insufficient Flow Control Mechanisms.** Missing enforcement over how code moves through the pipeline: no required approvals, no controls on **promotions** (dev → prod) or **rollbacks**. If anyone can push straight to production, or merge without review, insecure code walks right in. Fix: branch protection, required reviews, gated promotions.

**2 — Inadequate Identity and Access Management.** Pipelines and the platforms around them (GitHub, GitLab, Jenkins) hang on identities. The anti-patterns: **overprivileged accounts**, **no MFA**, **no RBAC**. One famous breach was executed through a **single over-privileged account** — and once you hold that, you control what gets released: you can plant a backdoor or slip in insecure code. Fix: least privilege, MFA everywhere, role-based access, defined roles with scoped permissions.

**3 — Dependency Chain Abuse.** You can't write all your own code — roughly **80% of what ships is other people's code**. So a **vulnerable or malicious package** poisons you. Attacks include **dependency confusion**, typosquatting and compromised upstreams (**SolarWinds**, discussed below). The defence is a **Software Bill of Materials (SBOM)** — an inventory of every library and version you use — plus **regular SCA scans** of it, so a new CVE in something you depend on raises a flag immediately.

```bash
# Generate an SBOM (CycloneDX) and continuously scan it
syft dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high     # fail the build on a known high-severity CVE
```

**4 — Poisoned Pipeline Execution (PPE).** The pipeline definition is, in the end, **code** (a YAML/script with stages). An engineer who grabs a random "DevSecOps script" off the internet and drops it in **without reading it** can execute malicious steps. Related: **dynamic agents** — the VMs/containers (GitHub/GitLab runners, Jenkins agents) that run your jobs. Trust them too much and a compromised runner can **poison your build** — e.g. **hijack the build to inject a backdoor** into the released artifact. Fix: review pipeline changes like code, pin and isolate runners, don't run untrusted definitions.

**5 — Insufficient Pipeline-Based Access Controls (PBAC).** *Assume* the pipeline gets compromised — then what can it reach? Does the build job have access to **other repos, secrets, the host, other nodes, the open internet**? If a poisoned job can pull more secrets or pivot to other systems, one foothold becomes total. Fix: scope each job's access to exactly what it needs, isolate runners, deny egress by default.

**6 — Insufficient Credential Hygiene.** No **secrets in plaintext** in code or storage. **Rotate** access keys on a schedule. **No shared secrets** — engineers must not share one account or pass passwords around. Fix: a secrets manager, short-lived credentials, automated rotation, secret-scanning in CI.

```yaml
# DON'T: a secret pasted into the pipeline or code
env:
  API_KEY: "sk_live_51H...plaintext..."   # leaks to logs, history, forks

# DO: inject at runtime from a managed secret store
env:
  API_KEY: ${{ secrets.API_KEY }}         # never printed, rotatable, scoped
```

**7 — Insecure System Configuration.** The classic: leaving systems on **defaults** — an exposed port, unrestricted file/network access, an unhardened CI server. You can do everything else right and still get owned because the **CI server itself** was left open. Fix: harden the CI/CD infrastructure, restrict network/file access, patch it like production.

**8 — Ungoverned Usage of 3rd-Party Services.** You can't just bolt **any plugin or tool** (even a bought SAST/DAST) into the pipeline without **due diligence**: verify the vendor/owner, confirm it's a **trusted plugin**, and make sure it meets the org's security standards. Every integration should be **governed and monitored** by the org's governance function. Fix: an allowlist of vetted integrations, ownership verification, periodic review.

**9 — Improper Artifact Integrity Validation.** You need to prove a release **wasn't tampered with** — no injected/poisoned code between stages. Do it with a **checksum / hash (and signatures)** generated for the artifact, verified at **every** stage so you know it's the same bytes end to end.

```bash
# Produce a hash at build time, verify it before deploy
sha256sum app.jar > app.jar.sha256
sha256sum -c app.jar.sha256      # fails loudly if a byte changed in transit

# Stronger: cryptographically sign and verify (Sigstore cosign)
cosign verify-blob --signature app.jar.sig app.jar
```

**10 — Insufficient Logging and Visibility.** Track logs for everything important in the org, then run a tool that flags **anomalies** in pipeline execution and **alerts** you — and, crucially, lets you **investigate** via those logs afterwards. Without visibility, a compromise is invisible until the damage is public. Fix: centralised logging (SIEM), anomaly detection, alerting, retained audit trails.

> Map these back onto the pipeline train: risks **1, 5** are about *who can move things and how far they reach*; **2, 6** are *identity and secrets*; **3, 8** are *what you pull in*; **4** is *the pipeline code itself*; **7** is *the ground it runs on*; **9** is *proving the artifact is untampered*; **10** is *seeing all of it*. A gap in any car derails the train.
{: .prompt-tip }

---

## Real-World Incidents

### SolarWinds — a poisoned build (CICD-SEC-3 + 4 + 9)

Malicious code was pushed to **every SolarWinds customer** through the **normal update process** of its **Orion** IT-monitoring software — not a security product, just widely trusted server-monitoring. Because the build pipeline itself was compromised, the backdoor was **signed and delivered like a legitimate update**, reaching a vast base of government and enterprise customers.

```mermaid
sequenceDiagram
    participant A as Attacker
    participant B as Build pipeline
    participant V as Vendor (SolarWinds)
    participant C as Thousands of customers
    A->>B: compromise the build, inject backdoor
    B->>V: produces a SIGNED, "legitimate" update
    V->>C: normal auto-update rollout
    C-->>A: backdoor active across the customer base
```

Two lessons:

- **Don't auto-update blindly.** Trusting vendors *too much* — especially security vendors — is itself a risk. Stage updates in an **isolated environment / sandbox** and test before rolling them everywhere. (This is also the CrowdStrike lesson: a phased rollout contains a bad update.)
- **Artifact integrity isn't enough if the pipeline is owned.** A signature proves the build pipeline produced it — not that the pipeline was trustworthy. Secure the pipeline (risks 4, 5) *and* validate artifacts (risk 9).

### CrowdStrike, again

The CrowdStrike BSOD (above) is the mirror image: not an external attacker, but an **internal release that skipped the gates**. Same root cause class — **the pipeline shipped something that shouldn't have shipped** — and the same fix: staged rollout, validation, and the humility to not trust any single update at global scale.

---

## Good Practice and Common Pitfalls

- **Secure the pipeline, not just the app.** The Top 10 CI/CD risks are a checklist for the machine that ships your code.
- **Least privilege everywhere** — accounts (risk 2), pipeline jobs (risk 5), database roles. Assume each one gets compromised and limit the blast radius.
- **Never trust an update blindly** — yours or a vendor's. Stage, sandbox, canary, then roll out.
- **Treat pipeline definitions as code** — review them, pin runners, don't paste scripts you haven't read (risk 4).
- **Keep an SBOM and scan it continuously** (risk 3) — the CVE you care about is often in code you didn't write.
- **Sign and verify artifacts** (risk 9), and **log everything with alerting** (risk 10) so you can see and investigate an attack.
- **Balance automation with human judgement** — automate the repetitive checks, reserve brains for design and ambiguous findings.

---

## Hands-On Practice

- Take a repo and add a **GitHub Actions** workflow with a SAST step (**Semgrep**), an **SCA**/secret step (**Trivy**), and an **SBOM** (**syft**) — watch a seeded vulnerable dependency fail the build.
- Generate a **checksum and a signature** for a build artifact and verify both; then change one byte and watch verification fail (risk 9).
- Read the **[OWASP Top 10 CI/CD Security Risks](https://owasp.org/www-project-top-10-ci-cd-security-risks/)** in full and map each risk onto a pipeline you know.
- Write up the **CrowdStrike** and **SolarWinds** incidents in terms of *which CI/CD risks* each one exercised — a great way to make the list stick.

---

## Frequently Asked Questions

**What's the difference between DevOps and DevSecOps?**  
DevOps automates everything *after* the code is written — building and deploying it fast. That speed made it easy to ship software without ever checking it for vulnerabilities. DevSecOps folds **security** into the same automated flow, with a gate at every stage, so you get speed *and* safety instead of trading one for the other.

**What does "shift left" actually mean?**  
Moving security as early as possible in the lifecycle — threat modeling at design, SAST in the IDE, SCA at build — instead of a single audit bolted on at the end. The economics are blunt: a flaw caught in design costs a meeting; the same flaw in production can cost a breach.

**Do I need SAST and DAST and SCA, or can I pick one?**  
You need the layers. SAST catches code flaws early but produces false positives; DAST confirms what's exploitable at runtime but only sees the surface; SCA covers the ~80% of your app that you didn't write. Any one alone leaves a hole — they're complementary, not alternatives.

**What are the OWASP Top 10 CI/CD Security Risks?**  
A catalogue (CICD-SEC-1…10) of attacks on the *pipeline itself* rather than the app — insufficient flow control, weak identity and access management, dependency-chain abuse, poisoned pipeline execution, loose credential hygiene, improper artifact integrity, insufficient logging, and more. They treat the pipeline as an asset that can be compromised.

**What do CrowdStrike and SolarWinds teach about CI/CD?**  
Both are what happens when a pipeline is trusted blindly. SolarWinds was a *poisoned build* — a signed, "legitimate" update that carried a backdoor to thousands of customers. CrowdStrike was an *internal release that skipped the gates* and BSOD'd ~8.5M machines. The shared fix: staged, validated, canary rollouts, and never trusting a single update at global scale.

---

## Related

- **[Part 3: Threat Modeling with OWASP Threat Dragon](/posts/appsec-devsecops-part-3-threat-dragon/)** — the design-stage security work that feeds the "Plan" car of this pipeline.
- **[Part 5: Version Control and Secret Scanning](/posts/appsec-devsecops-part-5-pipeline-version-control/)** — the first car of the train: where code lives and how secrets leak into history.
- **[Part 10: Secure CI/CD](/posts/appsec-devsecops-part-10-secure-cicd/)** — hardening the pipeline, SCM and dependencies against the supply-chain attacks introduced here.
- **[OWASP Top 10 CI/CD Security Risks](https://owasp.org/www-project-top-10-ci-cd-security-risks/)** — the authoritative source for the risk list walked through above.

---

## References

* [OWASP Top 10 CI/CD Security Risks](https://owasp.org/www-project-top-10-ci-cd-security-risks/)
* [OWASP DevSecOps Guideline](https://owasp.org/www-project-devsecops-guideline/)
* [OWASP CycloneDX (SBOM standard)](https://cyclonedx.org/)
* [NIST SP 800-218: Secure Software Development Framework (SSDF)](https://csrc.nist.gov/pubs/sp/800/218/final)
* [NIST SP 800-204D: Integrating Software Supply Chain Security in DevSecOps CI/CD](https://csrc.nist.gov/pubs/sp/800/204/d/final)
* [CISA / NSA: Defending CI/CD Environments](https://www.cisa.gov/resources-tools/resources/defending-continuous-integrationcontinuous-delivery-cicd-environments)
* [Sigstore cosign (artifact signing)](https://docs.sigstore.dev/)
* [CrowdStrike: External Technical Root Cause Analysis (Falcon content update)](https://www.crowdstrike.com/falcon-content-update-remediation-and-guidance-hub/)
* [CISA: SolarWinds Orion supply-chain compromise](https://www.cisa.gov/news-events/alerts/2020/12/13/active-exploitation-solarwinds-software)

---

Next up, **[Part 5: The DevOps Pipeline, Version Control and Secret Scanning](/posts/appsec-devsecops-part-5-pipeline-version-control/)** — the first car of the pipeline train: where code lives, Git vs SVN, GitHub vs GitLab, and why a secret you "deleted" is still sitting in your Git history.
