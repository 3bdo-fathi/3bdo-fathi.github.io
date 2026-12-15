---
mermaid: true
title: "Application Security & DevSecOps: Part 9 - Secure SDLC: Building Security Into Every Phase"
date: 2026-10-18 09:00:00 +0200
categories: [Cyber Security, Application Security]
tags: [appsec, devsecops, secure-sdlc, sdlc, shift-left, threat-modeling, security-requirements, data-classification, compliance, secure-design, secure-code-review, pentest, dast, artifact-integrity, application-security]
description: "There is no single switch that makes code '100% secure' — security is a journey woven through every phase of the SDLC. This part walks the full secure SDLC: secure requirements (security requirements, data classification, compliance), secure design (architecture review and threat modeling), secure implementation (secure coding, code review/SAST, secret handling), secure testing (pentest and DAST), and secure deployment (change control, artifact integrity, environment hardening, logging) — the organisation-wide half of the story, with Secure CI/CD to follow."
image:
  path: /assets/images/posts/appsec-devsecops/part-9-cover.png
  alt: "Application Security & DevSecOps Part 9 - Secure SDLC: Building Security Into Every Phase"
series: "Application Security & DevSecOps"
part: 9
toc: true
---

Parts 4–8 were about *things you do* — scan a pipeline, review a function, fix a bug. This part zooms out to the **process** that makes all of it repeatable. There is **no single action** that makes software "100% secure"; security is a **journey** you weave through **every phase** of the Software Development Life Cycle. We walk that journey end to end — **secure requirements, secure design, secure implementation, secure testing, secure deployment** — so security is *built in* at each step instead of bolted on at the end. This is the **Secure SDLC** half of the secure-delivery story; **Secure CI/CD** is Part 10.

---

## Key Takeaways

- **No silver bullet.** Nothing single makes code "100% secure". Security is a **journey** across many factors; the goal is to clear the essential checks at **every phase**, not to chase a mythical perfect state.
- **Secure delivery = Secure SDLC + Secure CI/CD.** The SDLC is *how the code is produced*; CI/CD is *how it's automatically built and deployed*. Both need security injected; this part is the **SDLC** half.
- The **SDLC** is the software's life from idea to end user — commonly **five phases**: **Requirements → Design → Implementation → Testing → Deployment**.
- **Inject security into each phase**, not at the end: secure requirements, secure design, secure coding, secure testing, secure deployment. That's the essence of **shift-left**.
- **Requirements:** add **security requirements**, **classify data** (PII/cardholder vs public), and fold in **compliance** (PCI DSS, banking regulators, GDPR).
- **Design:** do a **secure architecture review** and **threat modeling** (trust boundaries → threats → mitigations) — still on paper, before any code.
- **Implementation:** **secure coding practices** (OWASP ASVS / checklists), **secure code review** (SAST + manual, white-box), and **secret handling** (a dedicated secret manager).
- **Testing:** **penetration testing** for what tools can't reason about (logic, access control) plus **DAST** against the running app.
- **Deployment:** **change control / approval**, **artifact integrity verification** (hashes/signatures), **environment hardening**, and **logging** for detection and root-cause.

---

## Is there a single switch that makes code secure?

Start from the worst case: an organisation with **no application security at all**. What one thing do you turn on to guarantee every app ships secure? **Nothing** — there isn't one. Security isn't a feature you toggle; it's a **journey** across many factors. You won't reach "perfectly secure" (no one does), but by passing the **essential checks at every stage** you reach *defensibly* secure — the basics covered, maybe a small test or two outstanding, but the core factors in place.

```mermaid
flowchart LR
    JOURNEY["Secure delivery journey"] --> SDLC["Secure SDLC<br/>(how code is produced)"]
    JOURNEY --> CICD["Secure CI/CD<br/>(how it's built and deployed)"]
    SDLC --> THIS["This part"]
    CICD --> NEXT["Part 10"]
```

**Secure delivery = Secure SDLC + Secure CI/CD.** The **SDLC** covers every phase of *producing* the code. **CI/CD** is the *automation* of build and deployment — and it carries a large attack surface of its own (covered next). Securing only the SDLC and ignoring the pipeline leaves you exposed; you need **both**. This part focuses on the **Secure SDLC**.

---

## What is the SDLC?

The **SDLC — Software Development Life Cycle** is every stage your code passes through, **from the first idea to the end user** running it as an app. Different teams count **five, six or seven** phases, but they all describe the same flow. We'll use **five**:

```mermaid
flowchart LR
    R["1 - Requirements<br/>business asks for features"] --> D["2 - Design<br/>architecture and tech choices"]
    D --> I["3 - Implementation<br/>developers write the code"]
    I --> T["4 - Testing<br/>QA verifies it works"]
    T --> DEP["5 - Deployment<br/>ship to production"]
```

- **Requirements** — the **business analyst** gathers what's needed and hands it to the **product owner**, who writes the requirements (e.g. "a car marketplace: a page to list cars for sale, a page to buy, model images, support chat").
- **Design** — the **architect** turns requirements into a design: 2-tier / 3-tier, microservices vs monolith, which language, which framework, infrastructure.
- **Implementation** — developers **write the code**, test locally, and **merge** into the shared codebase.
- **Testing** — **QA / QC** compares the software to the business requirements: does it work, does it match what was asked?
- **Deployment** — move from UAT/testing to **production** (on-prem or cloud) where real users reach it.

### Security belongs in *every* phase

To end up with secure code, you **inject security into every one of those phases** — not as a final gate. Each phase gets a security counterpart:

```mermaid
flowchart TD
    subgraph SDLC["Standard SDLC"]
      R["Requirements"] --> D["Design"] --> I["Implementation"] --> T["Testing"] --> DEP["Deployment"]
    end
    R --> SR["Secure requirements:<br/>security reqs, data classification, compliance"]
    D --> SD["Secure design:<br/>architecture review, threat modeling"]
    I --> SI["Secure coding:<br/>practices, code review/SAST, secrets"]
    T --> ST["Secure testing:<br/>pentest, DAST"]
    DEP --> SDE["Secure deployment:<br/>change control, integrity, hardening, logging"]
```

The rest of this part takes each phase in turn.

---

## Phase 1 — Secure Requirements

Just as the business defines *functional* requirements, the **security team joins the cycle early** and defines **security requirements** — *before* design starts. Three pillars:

### 1. Define security requirements

Alongside "the app must list cars", the security team writes the controls the software must have, for example:

- **Authentication** done a specific way; a defined **password complexity**; **OTP / multi-factor authentication**.
- **HTTPS, not HTTP**; **encryption** of traffic in transit.
- **Hardened servers** as a baseline.

These become **checklist requirements** added on top of the functional ones, so the design phase has to account for them from the start.

### 2. Classify the data

**Data classification**: look at every kind of data the app transmits or stores and label it. Prices of cars might be **public information**; a user's **cardholder data** or **PII** is **sensitive**. You **cannot** apply the same security controls to both — sensitive data demands stronger handling (encryption, tighter access, masking). Classification tells design and implementation *how* each data type must be treated.

```mermaid
flowchart LR
    DATA["App data"] --> PUB["Public<br/>(car prices, listings)"]
    DATA --> SENS["Sensitive<br/>(PII, cardholder data)"]
    PUB --> LIGHT["Standard handling"]
    SENS --> STRONG["Encrypt, restrict access,<br/>mask in logs, extra controls"]
```

### 3. Regulatory and compliance

Ask **which legal/compliance umbrellas you fall under**. Handling payments or storing cards → **PCI DSS**. A banking app → your **central bank / financial regulator**'s rules. Personal data → **GDPR** and similar. Where they apply, their requirements get **added to the requirement set** right here, so they shape the design rather than surprising you at an audit.

> **Why so early?** A security or compliance requirement discovered after launch is a redesign; discovered at the requirements stage, it's a line item. This is the cheapest place in the whole lifecycle to add security — the far left of shift-left.
{: .prompt-tip }

---

## Phase 2 — Secure Design

Now the architect has produced a design. Two activities make it a **secure** design — both still **on paper**, before a line of code:

### Secure architecture review

Review the proposed architecture specifically for security: does it actually **implement the security requirements** from Phase 1? Where are the **gaps**? You surface every architectural weakness as a **gap to close** before build.

### Threat modeling

Then **threat modeling** — covered in depth in **[Part 2 (STRIDE and Threat Canvas)](/posts/appsec-devsecops-part-2-threat-modeling/)** and **[Part 3 (hands-on with Threat Dragon)](/posts/appsec-devsecops-part-3-threat-dragon/)**. In every case you:

1. Map the system's **use cases, workflows and data flows**.
2. Define the **trust boundaries** so you know how to treat everything crossing them.
3. Enumerate the **threats** that could hit the app.
4. Define the **mitigations** for each, and take them back to the **architecture/design team** to work out how to implement them so the threat can't occur.

```mermaid
flowchart LR
    DESIGN["Proposed design"] --> REVIEW["Secure architecture review<br/>(implements the reqs? gaps?)"]
    DESIGN --> TM["Threat modeling"]
    TM --> TB["Trust boundaries"]
    TM --> TH["Threats"]
    TH --> MIT["Mitigations"]
    REVIEW --> PLAN["Hardened design to build"]
    MIT --> PLAN
```

Both activities are still **theoretical** — the design lives on paper, in parallel with the requirements work — but by the end you have a **complete picture of what security looks like** at the design level before implementation begins.

---

## Phase 3 — Secure Implementation

Code is being written. Three factors matter most:

### Secure coding practices

Developers work against a **security checklist** as they code: the **common pitfalls** (the five from **[Part 8](/posts/appsec-devsecops-part-8-secure-coding-pitfalls/)** — input validation, authN/authZ, secrets, error handling, insecure defaults), plus **framework-specific vulnerabilities** they should watch for. The best-known reference is the **OWASP ASVS (Application Security Verification Standard)** — an excellent, thorough checklist a developer can walk and apply to their software; the **OWASP Secure Coding Practices** quick-reference and **Proactive Controls** complement it.

### Secure code review

Have the **security team review the code** for problems. Two complementary methods:

- **SAST tools** — automated analysis that pattern-matches the source and flags issues (detailed in **[Part 7](/posts/appsec-devsecops-part-7-testing-security-testing/)**).
- **Manual code review** — a security engineer reads the code line by line for exploitation paths a tool misses. With both the **source *and* a deployed instance**, this becomes a **white-box** approach: spot a flaw in the code, then try to exploit it on the running build to confirm it.

### Secret handling

Finally, **secret handling** (from **[Part 5](/posts/appsec-devsecops-part-5-pipeline-version-control/#the-secret-in-history-trap)** and Part 8): use a **dedicated secret manager** the software reads from, so credentials are stored securely and **never exposed in the code**.

```mermaid
flowchart TD
    IMPL["Implementation phase"] --> SC["Secure coding practices<br/>(checklist, ASVS, framework pitfalls)"]
    IMPL --> CR["Secure code review"]
    IMPL --> SH["Secret handling<br/>(dedicated secret manager)"]
    CR --> SAST["SAST (automated)"]
    CR --> MAN["Manual review (white-box)"]
```

---

## Phase 4 — Secure Testing

The build exists and is deployed to a test environment (UAT). The **security team works alongside QA**. Two activities:

### Penetration testing

Hand the running app to a **penetration tester** to find what **automated tools can't** — **business-logic flaws**, **broken access control**, anything that needs *human understanding* of how the app is meant to work. As covered in Part 7, **automation (even approaching AI) still can't reason about intent**; a human constructs the scenario that breaks the logic.

### DAST

Run a **DAST** tool in the testing phase to fire the **known attack classes** — injection, XSS and friends — **fuzzing** the parameters and attempting to exploit what it finds. Like pentesting, DAST needs a **deployed, running app**: the code is on a UAT server and reachable over a **URL** (or a built mobile app), live and available (`running`) so the tool can interact with it.

```mermaid
flowchart LR
    BUILD["Deployed app (UAT)"] --> PT["Pentest<br/>logic, access control, intent"]
    BUILD --> DAST["DAST<br/>known payloads, fuzzing"]
    PT --> FIND["Findings to fix before prod"]
    DAST --> FIND
```

---

## Phase 5 — Secure Deployment

Everything pre-deployment is done: code written, tested, verified. Now we go to production **safely**, through four stages:

### 1. Change control / approval

Automation is powerful, but it's sometimes wise **not** to make deployment *fully* automated. A **change-control gate** — often a **release approval cycle** — lets stakeholders confirm every prior phase happened correctly and **sign off** that the release may go live. The right amount of automation depends on your maturity: **Netflix**, for example, is **fully automated** and releases continuously; other organisations keep an **approval cycle** where stakeholders who took part in the SDLC approve the release.

### 2. Artifact integrity verification

Confirm the build you're shipping is **exactly** the one you produced — that no **tampering or manipulation** happened between build and deploy (**integrity**). This is done by **comparing hashes** and running **integrity checks** on the artifact, typically backed by **signing** (sign the build, verify the signature before deploy).

![Terminal: computing the SHA-256 of a release artifact and comparing it to the expected digest (match), then cosign verifying the artifact's signature — integrity and provenance both confirmed before deploy](/assets/images/posts/appsec-devsecops/part-9-artifact-integrity.png)
_Artifact integrity in practice: the build's SHA-256 matches the expected digest, and a **signature check** (cosign) confirms it was produced by the real pipeline — so a tampered or swapped artifact never reaches production._

### 3. Environment hardening

Make sure the **production servers** you deploy onto are **hardened**: no known vulnerabilities, **all ports secured**, **no unused/open ports**, **no default access or credentials**, confirmed to be a **production** (not a leftover test) server, with **all software updated** — *then* deploy the app onto it.

![Terminal: a pre-deploy hardening check on the production host — default credentials removed, firewall limited to 443, no unexpected open ports, TLS enforced, and OS packages up to date — all passing before the app is deployed](/assets/images/posts/appsec-devsecops/part-9-hardening.png)
_A pre-deploy hardening gate: default creds gone, only 443 exposed, no stray ports, TLS enforced and packages patched. The app deploys only onto a host that passes — not a forgotten test box with `admin/admin` still enabled._

### 4. Logging

Ensure **logging is sufficient** to **detect, retrieve and root-cause** any problem that happens *after* deployment. Good logs serve the **SOC**, the **incident-response team** and the **application owners**: when something goes wrong, you consult the **audit trails** and logs to confirm what happened and trace it to the cause. (As in Part 8: log the right things, but **never secrets or PII**.)

```mermaid
flowchart LR
    READY["Release candidate"] --> CC["1 - Change control / approval"]
    CC --> AI["2 - Artifact integrity (hashes/signatures)"]
    AI --> EH["3 - Environment hardening"]
    EH --> LOG["4 - Logging for detection/root-cause"]
    LOG --> PROD["Production"]
```

---

## The Secure SDLC at a Glance

| SDLC phase | Secure activity | What you produce / use |
| --- | --- | --- |
| **Requirements** | Security requirements, **data classification**, compliance | Security checklist, data labels, PCI/GDPR items |
| **Design** | **Secure architecture review**, **threat modeling** | Gap list, trust boundaries, mitigations |
| **Implementation** | **Secure coding**, **code review** (SAST + manual), secret handling | OWASP ASVS checklist, SAST findings, secret manager |
| **Testing** | **Pentest**, **DAST** | Logic/access-control findings, injection findings |
| **Deployment** | Change control, **artifact integrity**, hardening, logging | Approval, signatures/hashes, hardened hosts, audit logs |

> **Frameworks that formalise this:** the secure SDLC isn't a single vendor idea — it's codified by **Microsoft SDL**, **OWASP SAMM**, **BSIMM**, and **NIST SP 800-218 (SSDF)**. If you're standing one up in a real org, pick one as your maturity model rather than inventing phases from scratch.
{: .prompt-tip }

---

## Good Practice and Common Pitfalls

- **Shift left, but don't skip right.** Requirements and design are the cheapest places to add security — but testing and deployment still need their own gates.
- **Classify data first.** Controls follow classification; without it you either over-protect everything (slow) or under-protect the sensitive bits (dangerous).
- **Threat model on paper.** The design phase is where a whiteboard beats a scanner — catch structural flaws before they're code.
- **Pair SAST with humans.** Automated review for coverage, manual/white-box for the logic and access-control bugs tools can't see.
- **Verify what you ship.** Hash and sign artifacts; a passing pipeline means nothing if a tampered build gets deployed.
- **Harden the target, not just the app.** A perfect app on a default-credential server is still owned.
- **Log for the day after.** You can't investigate what you never recorded — and you can't record secrets safely, so log events, not payloads.
- **Securing the SDLC is only half.** Without a **Secure CI/CD** pipeline (next part), the automation becomes the soft underbelly.

---

## Hands-On Practice

- Take a small app idea and write a one-page **secure requirements** doc: security requirements, a **data-classification** table, and any **compliance** items that apply.
- **Threat model** it with the method from Parts 2–3: trust boundaries, threats, mitigations.
- Walk a slice of the **[OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/)** against a real repo and note which controls are met.
- Build an artifact, compute its **SHA-256**, then **sign and verify** it (e.g. with **cosign**) — reproduce the integrity check from the deployment phase.
- Run a **hardening audit** (e.g. **Lynis**) on a test host and close what it flags before you'd "deploy".

---

## Frequently Asked Questions

**Is there one thing that makes software "100% secure"?**  
No — there's no silver bullet. Security is a journey across many factors, not a switch you flip. You won't reach "perfectly secure" (no one does), but by clearing the essential checks at every phase of the lifecycle you reach *defensibly* secure, with the core controls in place.

**What's the difference between a Secure SDLC and Secure CI/CD?**  
The SDLC is *how the code is produced* — requirements, design, implementation, testing, deployment. CI/CD is the *automation* that builds and deploys it. Secure delivery needs both: securing the SDLC while ignoring the pipeline leaves the automation as a soft underbelly. This part is the SDLC half; Part 10 is the pipeline.

**Why classify data before designing anything?**  
Because controls follow classification. Public data (car prices) and sensitive data (PII, cardholder data) can't get the same handling — sensitive data demands encryption, tighter access and masking. Classify first, or you'll either over-protect everything (slow) or under-protect the sensitive parts (dangerous).

**Where does threat modeling fit in the SDLC?**  
In the **design** phase, on paper, before a line of code — alongside a secure architecture review. You map data flows, define trust boundaries, enumerate threats and define mitigations, then hand those back to the design team. It's the cheapest place to catch structural flaws. See [Part 2](/posts/appsec-devsecops-part-2-threat-modeling/) and [Part 3](/posts/appsec-devsecops-part-3-threat-dragon/).

**Do I still need manual testing if I run SAST and DAST?**  
Yes. Automated tools catch known patterns, but they can't reason about *intent* — business-logic flaws and broken access control need a human who understands how the app is meant to work. Pair SAST (and a white-box manual code review) in implementation with a penetration test and DAST in testing.

---

## Related

- **[Part 8: Secure Coding — Five Mistakes](/posts/appsec-devsecops-part-8-secure-coding-pitfalls/)** — the per-feature habits this process makes repeatable across the whole lifecycle.
- **[Part 10: Secure CI/CD](/posts/appsec-devsecops-part-10-secure-cicd/)** — the other half of secure delivery: hardening the automated build-and-deploy pipeline.
- **[Part 2: Threat Modeling](/posts/appsec-devsecops-part-2-threat-modeling/)** — the secure-design activity that sits in Phase 2.
- **[OWASP SAMM](https://owaspsamm.org/)** and **[NIST SSDF (SP 800-218)](https://csrc.nist.gov/pubs/sp/800/218/final)** — the maturity models that formalise a secure SDLC.

---

## References

* [OWASP: Secure SDLC / Software Assurance Maturity Model (SAMM)](https://owaspsamm.org/)
* [Microsoft Security Development Lifecycle (SDL)](https://www.microsoft.com/en-us/securityengineering/sdl)
* [NIST SP 800-218 — Secure Software Development Framework (SSDF)](https://csrc.nist.gov/pubs/sp/800/218/final)
* [OWASP Application Security Verification Standard (ASVS)](https://owasp.org/www-project-application-security-verification-standard/)
* [OWASP Secure Coding Practices Quick Reference Guide](https://owasp.org/www-project-secure-coding-practices-quick-reference-guide/)
* [OWASP Proactive Controls](https://owasp.org/www-project-proactive-controls/)
* [OWASP Threat Modeling](https://owasp.org/www-community/Threat_Modeling)
* [NIST FIPS 199 — Data Classification (categorising information)](https://csrc.nist.gov/pubs/fips/199/final)
* [PCI DSS (Payment Card Industry Data Security Standard)](https://www.pcisecuritystandards.org/)
* [Sigstore / cosign — artifact signing and verification](https://docs.sigstore.dev/)
* [SLSA — Supply-chain Levels for Software Artifacts (integrity)](https://slsa.dev/)
* [CIS Benchmarks — environment hardening](https://www.cisecurity.org/cis-benchmarks)

---

Next up, **[Part 10: Secure CI/CD](/posts/appsec-devsecops-part-10-secure-cicd/)** — the *other* half of the journey: securing the automated build-and-deploy pipeline itself, where a single compromised step can undo everything the secure SDLC achieved.
