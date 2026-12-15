---
mermaid: true
title: "Application Security & DevSecOps: Part 10 - Secure CI/CD: Hardening the Pipeline, SCM and Dependencies"
date: 2026-10-22 09:00:00 +0200
categories: [Cyber Security, Application Security]
tags: [appsec, devsecops, ci-cd, pipeline-security, scm, protected-branches, signed-commits, dependency-management, dependency-confusion, typosquatting, supply-chain, application-security]
description: "The second half of the secure-delivery journey: securing the CI/CD pipeline itself. Why automating build-and-deploy expands your attack surface and forces high-privilege identities into the loop; then the three components that need hardening most — source code management (protected branches, mandatory review, signed commits, MFA), the pipeline and execution environment (isolated nodes, encrypted and IP-restricted communication, IaC/SAST/DAST scanning, logging), and dependency management (the supply-chain attacks: dependency confusion, typosquatting and maintainer account takeover) — with the fixes for each."
image:
  path: /assets/images/posts/appsec-devsecops/part-10-cover.png
  alt: "Application Security & DevSecOps Part 10 - Secure CI/CD: Hardening the Pipeline, SCM and Dependencies"
series: "Application Security & DevSecOps"
part: 10
toc: true
---

Part 9 secured *how the code is produced*. This part secures *how it is automatically built and shipped* — the **CI/CD pipeline** itself. Automation buys you speed, but it also **widens the attack surface** and drags **high-privilege identities** into the loop, so the pipeline becomes a target as valuable as the app. We'll define CI/CD, see the risks it introduces, then harden the **three components that matter most**: **source code management (SCM)**, the **pipeline and execution environment**, and **dependency management** — closing the secure-delivery journey that began in Part 9.

---

## Key Takeaways

- **Secure delivery = Secure SDLC (Part 9) + Secure CI/CD (this part).** The two halves complete each other — securing one and ignoring the other still leaves you exposed.
- **CI = Continuous Integration** (writing, building, running, collaborating on code); **CD = Continuous Delivery** (getting that code onto servers and to the end user). Together they **automate** integration and deployment for faster, more frequent, more reliable releases.
- Automation also **introduces risk**: an **expanded attack surface** (more people, tools and processes touching the code) and **high-privilege identities** (the pipeline needs admin access to deploy). Both demand security controls across the *whole* cycle.
- **Harden SCM:** no auto-merge, **mandatory un-bypassable review**, **protected branches**, **signed commits**, **MFA**, restricted forking of private repos, least-privilege permissions, and lock the "make repo public" option.
- **Harden the pipeline/execution environment:** **isolated build nodes**, **encrypted** node-to-node communication, **IP-restricted** access between components, **IaC/SAST/DAST scanning**, **logging**, and **MFA**.
- **Harden dependencies:** the three classic supply-chain attacks — **dependency confusion**, **typosquatting**, and **maintainer account takeover** — all get auto-pulled by the pipeline. Defend with a **private registry**, **version pinning**, and **integrity verification** before use.

---

## What is CI/CD?

**CI/CD** stands for **Continuous Integration** and **Continuous Delivery**:

- **CI — Continuous Integration:** everything to do with *producing* the code — writing it, building it, running it, and **collaborating** with teammates on the same codebase. This is the "integration" half.
- **CD — Continuous Delivery:** everything to do with *getting that code out* — onto the servers and, ultimately, to the **end user**, who sees the application *up and running*.

Together, CI/CD is a process that **automates software integration and deployment**. The goal is the same one that drives all of DevSecOps: **shrink time-to-market**, ship **more releases in less time**, and make delivery **faster and more reliable**.

```mermaid
flowchart LR
    DEV["Developer writes code"] --> CI["CI: build, test, integrate, collaborate"]
    CI --> CD["CD: deliver to servers"]
    CD --> USER["End user: app up and running"]
```

Beyond speed, CI/CD gives you:

- **Early issue detection.** By writing out *every* step from the IDE to the server **now** — months before a release — you hit the errors early, fix them, and face far fewer surprises when the pipeline actually runs for the real release.
- **Collaboration.** Dev, Ops and Security all work inside the same cycle, which is the whole point of **DevSecOps**.

> **Recap link:** the pipeline and GitHub Actions mechanics were introduced in **[Part 4](/posts/appsec-devsecops-part-4-devsecops-cicd/#cicd-and-the-devsecops-pipeline)**, and the OWASP **Top 10 CI/CD Security Risks** (CICD-SEC-1…10) are catalogued there too. This part is the *how-to-harden* companion to that catalogue.
{: .prompt-tip }

---

## What risks does CI/CD introduce?

No new technology is free. CI/CD buys speed, but every new process **also introduces risk**. Two stand out:

### 1. The attack surface expands

You've brought **more people, more processes and more technologies** into contact with the code than ever before. The people and tools running CI/CD never touched the codebase under the old model; now they do. Every new tool, integration or runner is **new attack surface** — and if any one of them is compromised, it's a foothold.

### 2. High-privilege identities enter the loop

To deploy software onto a server, the pipeline needs **admin-level access** — to the servers and to every CI/CD tool. That means **high-privilege identities live inside the cycle**. Powerful credentials in an automated system are exactly what an attacker wants, so **security measures must cover the entire cycle**; leave gaps and those privileges become unmitigated risk.

```mermaid
flowchart TD
    CICD["Adopting CI/CD"] --> SPEED["Benefits:<br/>speed, frequency, reliability"]
    CICD --> RISK["New risks"]
    RISK --> SURF["Expanded attack surface<br/>(more people, tools, processes)"]
    RISK --> PRIV["High-privilege identities<br/>(admin to deploy)"]
    SURF --> NEED["Security controls across the WHOLE cycle"]
    PRIV --> NEED
```

CI/CD is built from several components — **SCM**, identity and access, secret management, pipeline execution, dependency management. We'll harden the **three most important**: **SCM**, the **pipeline/execution environment**, and **dependency management**.

---

## Component 1 — Securing SCM (Source Code Management)

**SCM — Source Code Management** is where your code lives: it lets you **store, track, and collaborate** across developers. The moment you have more than one developer, you need it. Examples: **GitHub, GitLab, Bitbucket**. (Version control itself is covered in **[Part 5](/posts/appsec-devsecops-part-5-pipeline-version-control/)**.) Because the pipeline pulls *from* the SCM, a weak SCM poisons everything downstream. Harden it:

1. **Avoid auto-merge rules.** Any rule that lets *anyone* merge straight to `master`/`main` without review must go — remove it entirely.
2. **Require reviewed pull requests.** Every PR passes through a **mandatory review step** that **cannot be bypassed**.
3. **Use protected branches.** Enable branch protection (a built-in GitHub/GitLab/Bitbucket feature) on critical branches like `main`. It **blocks direct pushes**, forces a **merge request → review → approval**, and rejects anything that tries to go around it.
4. **Require signed commits.** With a developer's **cryptographic key**, every commit is **signed** — proving it genuinely came from that developer and wasn't tampered with before reaching the SCM. This is the classic **non-repudiation** control. (Covered hands-on in **[Part 5](/posts/appsec-devsecops-part-5-pipeline-version-control/)**.)
5. **Enforce MFA.** Require **multi-factor authentication** on developer accounts before they can reach the SCM — so a stolen password alone can't hijack the account.
6. **Restrict forking of private repos.** A fork is a full copy; disable the ability to fork **private** repositories.
7. **Review permissions.** Audit who has what, strip unnecessary access, and apply **least privilege** to every user.
8. **Lock the "make public" option.** Disable the ability to flip a private repo to **public** — it's a favourite move for a disgruntled or terminated employee to leak a codebase. Take the option away.

![Terminal: git push to a protected main branch is rejected by the remote — the push is blocked because changes must go through a pull request, required reviews are missing, and an unsigned commit is refused](/assets/images/posts/appsec-devsecops/part-10-protected-branch.png)
_SCM hardening doing its job: a direct `git push` to a protected `main` is rejected — changes must go through a reviewed pull request, and the unsigned commit is refused. No bypass, even for the repo owner._

```mermaid
flowchart LR
    DEVB["Developer: feature branch"] --> PR["Pull request"]
    PR --> REV{"Mandatory review<br/>+ signed commit?"}
    REV -->|"no"| BLOCK["Rejected (protected branch)"]
    REV -->|"yes"| MERGE["Merge to main"]
    PUSH["Direct push to main"] -->|"blocked"| BLOCK
```

---

## Component 2 — Securing the Pipeline and Execution Environment

Think of the pipeline as **plumbing**. The water plant is your **code factory (the IDE)**; the house is the **end user**; the **pipes** are the pipeline, carrying the code through many **stages** — filtering, treatment, and so on — until it arrives. Pipeline management means defining those **steps/stages** for everything that happens from the IDE to deployment.

The flow: the **SCM (e.g. Bitbucket) hands the code to the pipeline**, and from there every configured stage runs — deploy a copy to **QA servers**, spin up a **security-testing environment**, run specific **checks**, deploy with a given **config**, execute **deployment scripts**, gather the **results** from QA/QC/security and surface them to the right team (e.g. a **high-severity** finding → a report to the security team), and feed any needed **secrets** into the run. The objective: take the code from SCM and **deliver it all the way to production**. Examples: **Jenkins, GitHub Actions, GitLab CI/CD, Azure DevOps Pipelines**.

### Why pipelines are worth it (and worth securing)

- **Automation** — the steps from development to deployment run automatically, fast, giving a **reliable** release where you're certain the same successful steps ran again.
- **Configurability** — every factor is **configurable**: "deploy to 5 servers" becomes "deploy to 10" in seconds; which tests run and when is a one-line change. (The old way: email a team and wait days.)
- **Consistency and reliability** — run the pipeline today or next month and it executes the **same steps** and yields the **same result** — reproducible and dependable.

### Hardening the pipeline

```mermaid
flowchart TD
    P["Pipeline / execution environment"] --> ISO["Isolated build nodes<br/>(dev / QA / security / prod separate)"]
    P --> ENC["Encrypted node-to-node comms<br/>(never plaintext)"]
    P --> IP["IP-restricted access<br/>(only Jenkins IP talks to the server)"]
    P --> SCAN["Scanning: IaC + SAST + DAST"]
    P --> LOG["Logging (detect misuse of privileged accounts)"]
    P --> MFA["MFA enforcement"]
```

- **Isolated build nodes.** Don't run everything on one node/environment. Give each purpose its **own node** — a node to develop on, a node to build for QA/QC, a node for security, a node for production — so a compromise in one doesn't spread.
- **Encrypted communication.** All traffic **between nodes/components** must be encrypted, never **plaintext**, or it's exposed to interception and manipulation.
- **IP-based access restriction.** Restrict which component may talk to which — e.g. *only* the **Jenkins IP** is allowed to reach a particular server. Lock the paths down by IP.
- **Scanning tools.** Scan the **Infrastructure-as-Code** (the code that *builds* your infrastructure — e.g. your Jenkins/pipeline definitions) with an **IaC scanner**, plus **SAST** and **DAST** (see **[Part 7](/posts/appsec-devsecops-part-7-testing-security-testing/)**).
- **Logging.** Keep logs rich enough to see what happened — crucial for spotting a **privileged account being misused** to run something malicious.
- **MFA enforcement.** Again, protect the accounts that can touch the pipeline.
- **Limit break-glass/bypass steps.** Minimise and tightly control any step written to **bypass** the normal gates; every bypass is a hole in the controls above.

> **This maps straight to the OWASP CI/CD risks.** Isolated nodes and least-privilege counter *CICD-SEC-4 (Poisoned Pipeline Execution)* and *-SEC-6 (Insufficient Credential Hygiene)*; IaC scanning and logging counter *-SEC-7 (Insecure System Configuration)* and *-SEC-10 (Insufficient Logging and Visibility)*. See the full list in **[Part 4](/posts/appsec-devsecops-part-4-devsecops-cicd/#owasp-top-10-cicd-security-risks)**.
{: .prompt-tip }

---

## Component 3 — Securing Dependency Management

A **dependency** is anything you pull into your code — chiefly **third-party libraries** (covered in depth in **[Part 6](/posts/appsec-devsecops-part-6-dependency-management/)**). **Dependency management** is the process/tool/platform that organises how you use both **internal packages** (ones your org built for reuse) and **third-party libraries** (built outside, used for their capabilities). Examples: **NPM, PyPI, Maven, Gradle, NuGet**.

### Why CI/CD raises the stakes

Your app **relies on** internal and third-party dependencies, so pulling them becomes a **pipeline step** — automated, run on every build. That automation is the danger: if a library is **compromised**, your pipeline now **auto-executes malicious code**. Worse, scale multiplies it — **1,000 pipelines for 1,000 apps all using the same poisoned library = 1,000 compromised applications**, instantly.

The **traditional** risk was manageable: you knew exactly which dependencies you used and scanned them. Under CI/CD, dependencies flow through the **automated chain**, so an attacker who slips malicious code into one gets it **deployed automatically** — without you ever noticing.

```mermaid
flowchart LR
    LIB["Compromised dependency"] --> PULL["Pipeline auto-pulls it"]
    PULL --> RUN["Auto-executed on build/deploy"]
    RUN --> MANY["Every app/pipeline using it is compromised"]
```

### The three supply-chain attacks

**1. Dependency confusion.** An attacker watches a public registry (NPM, PyPI…). When an internal/public package becomes **unavailable** — deleted, renamed, or broken — they publish a package with the **same name** (often a higher version) containing malicious code. Unaware teams **auto-download** it, and the pipeline runs the attacker's code inside the internal build.

**2. Typosquatting.** The supply-chain cousin of social engineering. The attacker registers a package whose name is **one character off** a popular one — a misspelling or a swapped letter (`requets` for `requests`). A developer mistypes or copies the wrong name, pulls the **lookalike** (same icon, same look, malicious code), and it runs instead of the real library.

**3. Maintainer account takeover.** Here the library is *correct* — right name, legitimate code — but the **maintainer's account is hacked**. The attacker takes the legit project and **swaps in malicious code**. Once automation runs, the pipeline pulls the now-poisoned version in place of the good one. (Dependency confusion and typosquatting are also dissected in **[Part 6](/posts/appsec-devsecops-part-6-dependency-management/#the-core-security-concerns)**.)

| Attack | Trick | Core fix |
| --- | --- | --- |
| **Dependency confusion** | same-named public package shadows the internal one | **private registry** + scope/namespace; verify availability before pull |
| **Typosquatting** | lookalike name, one character off | **verify the exact package name** before adding a new library |
| **Account takeover** | legit package, compromised maintainer | **pin versions** + **verify integrity (checksums)** before use |

### The defences

- **Secure package management with a local/private registry.** Don't pull from *any* random public repo. Keep a **review cycle** on packages, confirm each is genuinely available and clean, and **vet a new package before downloading** — like patching, test it on a small set first so you know **exactly** what you're pulling in.
- **Pin versions.** Use a **specific, known version number** and track every version you use, so an unexpected "latest" can't silently swap in.
- **Verify integrity before use.** Run a **checksum/signature verification** on each library before it's used, so a tampered or swapped package is caught *before* the pipeline executes it.

![Terminal: npm ci fails with an EINTEGRITY error — the resolved package's checksum does not match the hash pinned in the lockfile, so the compromised/tampered dependency is rejected before the build runs it](/assets/images/posts/appsec-devsecops/part-10-integrity-mismatch.png)
_Integrity verification catching a poisoned dependency: `npm ci` refuses to install because the downloaded package's hash doesn't match the one **pinned in the lockfile**. A tampered or swapped library is stopped **before** the pipeline ever runs it._

---

## The Secure CI/CD Model at a Glance

| Component | Hardening controls |
| --- | --- |
| **SCM** | no auto-merge · mandatory review · protected branches · signed commits · MFA · restricted forking · least-privilege perms · lock "make public" |
| **Pipeline / execution** | isolated nodes · encrypted comms · IP-restricted access · IaC/SAST/DAST scanning · logging · MFA · limit bypass steps |
| **Dependencies** | private registry · review cycle · version pinning · integrity verification · beware confusion / typosquatting / account takeover |

```mermaid
flowchart LR
    SCM["Secure SCM"] --> PIPE["Secure pipeline / execution"]
    PIPE --> DEPS["Secure dependencies"]
    DEPS --> OUT["Secure CI/CD"]
    SDLC["Secure SDLC (Part 9)"] --> JOURNEY["Secure delivery journey"]
    OUT --> JOURNEY
```

---

## Good Practice and Common Pitfalls

- **Treat the pipeline as production.** It holds deploy-grade credentials; a compromised runner is a compromised prod environment.
- **No un-reviewed path to `main`.** Protected branches + mandatory review + signed commits, with **no bypass** — not even for admins.
- **Isolate and least-privilege everything.** Separate nodes, scoped credentials, IP-restricted paths. Don't let one foothold become total.
- **Scan the pipeline's own code.** Your IaC and workflow definitions are code too — SAST/IaC-scan them like any app.
- **Never trust a dependency blindly.** Private registry, pinned versions, verified checksums. Automation turns one bad package into a fleet-wide incident.
- **Log the privileged actions.** You can't investigate pipeline abuse you never recorded.
- **Both halves or neither.** A secure SDLC on an insecure pipeline (or vice versa) still ships compromised software — secure the **whole journey**.

---

## Hands-On Practice

- Turn on **branch protection** for `main` on a test repo: require reviews, require signed commits, block direct pushes — then try to push directly and watch it fail.
- Set up **commit signing** (GPG or SSH) and verify the "Verified" badge appears on your commits.
- In a pipeline (GitHub Actions / GitLab CI), practise **least privilege**: scope the token/permissions to the minimum and confirm the job still works.
- Reproduce a **dependency-confusion** defence: configure a **scoped/private registry** so an internal package name can't be shadowed by a public one.
- Pin a dependency to an exact version + hash (a **lockfile**) and show that a tampered package **fails** the integrity check (`npm ci` / `pip install --require-hashes`).

---

## Frequently Asked Questions

**Why does adopting CI/CD increase security risk?**  
Two reasons. The attack surface expands — more people, tools and runners now touch the code than ever did under the old model, and any one of them is a potential foothold. And high-privilege identities enter the loop, because the pipeline needs admin access to deploy. Powerful credentials inside an automated system are exactly what an attacker wants, so controls have to cover the whole cycle.

**What's the single most important SCM control?**  
Protected branches with mandatory, un-bypassable review — no auto-merge and no direct pushes to `main`, not even for admins. Pair it with signed commits (non-repudiation) and MFA. The pipeline pulls *from* the SCM, so a weak SCM poisons everything downstream.

**What are the three classic supply-chain dependency attacks?**  
Dependency confusion (an attacker publishes a public package with the same name as your internal one, often a higher version, and your pipeline auto-pulls it); typosquatting (a lookalike name one character off a popular package); and maintainer account takeover (the real package, but a hijacked maintainer swaps in malicious code). Under CI/CD all three get auto-executed on every build.

**How do I defend my dependencies?**  
Use a private/local registry with a review cycle instead of pulling from any public repo, pin exact versions (and hashes in a lockfile) so "latest" can't silently swap in, and verify integrity (checksums/signatures) before use — so a tampered package is caught before the pipeline runs it. `npm ci` and `pip install --require-hashes` enforce this.

**How is this different from the OWASP Top 10 CI/CD risks in Part 4?**  
Part 4 catalogues *what* can go wrong (CICD-SEC-1…10); this part is the *how-to-harden* companion. Isolated nodes and least privilege counter poisoned pipeline execution and credential hygiene; IaC scanning and logging counter insecure configuration and insufficient visibility. See [Part 4](/posts/appsec-devsecops-part-4-devsecops-cicd/#owasp-top-10-cicd-security-risks).

---

## Related

- **[Part 9: Secure SDLC](/posts/appsec-devsecops-part-9-secure-sdlc/)** — the other half of secure delivery: building security into every phase of producing the code.
- **[Part 4: DevSecOps and the CI/CD Pipeline](/posts/appsec-devsecops-part-4-devsecops-cicd/#owasp-top-10-cicd-security-risks)** — the OWASP Top 10 CI/CD risk catalogue this part hardens against.
- **[Part 6: Dependency Management](/posts/appsec-devsecops-part-6-dependency-management/)** — a deeper look at dependency confusion, typosquatting and SCA.
- **[Part 5: Version Control and Secret Scanning](/posts/appsec-devsecops-part-5-pipeline-version-control/)** — the SCM foundations (signed commits, branch protection) hardened here.

---

## References

* [OWASP Top 10 CI/CD Security Risks](https://owasp.org/www-project-top-10-ci-cd-security-risks/)
* [CISA / SLSA — Supply-chain Levels for Software Artifacts](https://slsa.dev/)
* [NIST SP 800-218 — Secure Software Development Framework (SSDF)](https://csrc.nist.gov/pubs/sp/800/218/final)
* [GitHub Docs: About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)
* [GitHub Docs: About commit signature verification](https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification)
* [Alex Birsan: Dependency Confusion (the original research)](https://medium.com/@alex.birsan/dependency-confusion-4a5d60fec610)
* [OWASP CI/CD Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/CI_CD_Security_Cheat_Sheet.html)
* [OWASP Software Component Verification Standard (SCVS)](https://owasp.org/www-project-software-component-verification-standard/)
* [SLSA: Threats to the software supply chain](https://slsa.dev/spec/v1.0/threats-overview)

---

That completes the secure-delivery journey — **Secure SDLC (Part 9)** and **Secure CI/CD (this part)** together. Next up, **[Part 11: Secure Design Principles](/posts/appsec-devsecops-part-11-secure-design-principles/)** — the timeless rules that make a design safe by construction: least privilege, separation of duties, defense in depth, fail-safe defaults and open design, each with a vulnerable snippet and its fix.
