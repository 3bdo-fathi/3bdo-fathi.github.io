---
mermaid: true
title: "Application Security & DevSecOps: Part 2 - Threat Modeling with STRIDE and Threat Canvas"
date: 2026-11-25 09:00:00 +0200
categories: [Cyber Security, Application Security]
tags: [appsec, devsecops, threat-modeling, stride, dfd, owasp, threat-canvas, secure-design, application-security]
description: "What threat modeling is and why it belongs in the design phase: the four questions, attack-surface mapping, data flow diagrams, trust boundaries, the STRIDE/PASTA/OCTAVE/VAST frameworks, and a full worked model of a bookstore app in OWASP Threat Canvas with STRIDE mapping and mitigations."
image:
  path: /assets/images/posts/appsec-devsecops/part-2-cover.png
  alt: "Application Security & DevSecOps Part 2 - Threat Modeling with STRIDE and Threat Canvas"
series: "Application Security & DevSecOps"
toc: true
---

The cheapest vulnerability to fix is the one you never write. **Threat modeling** is how you get there: a structured look at a system *while it's still a design*, so you can find what could go wrong and decide what to do about it **before a single line of code exists.** It's the first real discipline of Application Security, and the one every later activity depends on.

This is Part 2. We'll define threat modeling properly, see exactly where it sits in the lifecycle, learn the building blocks (data flow diagrams, trust boundaries), compare the major frameworks, and then **build a complete model for a bookstore web app** — the same worked scenario used in the lesson — mapping each component to concrete threats and mitigations.

> **About this series:** written, corrected and expanded English notes from the Arabic *"AppSec & DevOps بالعربي"* course. This part follows the lesson *"Introduction to Threat Modeling with Threat Canvas"* by **Mohamed Talaat** (AppSec Academy) and adds the STRIDE detail, diagrams and sources around it.
{: .prompt-info }

---

## Key Takeaways

- **Threat modeling finds threats before attackers do** — by reasoning about the design, not by scanning a finished app.
- It answers **four questions**: *What are we building? What can go wrong? What are we going to do about it? Did we do a good job?*
- It lives in the **design phase** of the SDLC, whatever methodology you use.
- The core artifact is a **Data Flow Diagram (DFD)**: entities, processes and data stores connected by labelled flows, divided by **trust boundaries**.
- **STRIDE** gives you a repeatable checklist of *what can go wrong* per element: Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege.
- Every threat ends with a **decision**: mitigate, accept, or treat later — tracked with a status and a rationale.

---

## What Threat Modeling Is

> Threat modeling is the process of **identifying the potential threats facing your application or system before attackers find them.**

In practice, it means building an **attack-surface map**: what is exposed, which **assets** an attacker would go after, and whether each component is **internet-facing or internal**. You're drawing the system the way an attacker would study it — then getting there first.

It's done in two settings:

- **In-house** — you're on a company's AppSec/security team, modeling the organisation's own applications.
- **As a service** — you're a consultancy modeling an application for a client.

A useful way to frame the whole exercise is **Adam Shostack's four questions** — the canonical structure behind every method:

```mermaid
flowchart LR
    Q1["1 · What are we building?<br/>Draw the system (DFD)"] --> Q2["2 · What can go wrong?<br/>Find threats (STRIDE)"]
    Q2 --> Q3["3 · What are we going<br/>to do about it?<br/>Mitigate, accept or defer"]
    Q3 --> Q4["4 · Did we do<br/>a good job?<br/>Review and iterate"]
    Q4 -. "every change" .-> Q1
```

Everything that follows is just these four questions, made concrete.

---

## Why Bother — The Business Case

Threat modeling is not box-ticking. It pays for itself:

- **Cost reduction.** Finding an issue at *design* time and adding the right control is dramatically cheaper than fixing it after release — no rework, no incident, no breach. Time is money, and late fixes cost the most.
- **A holistic view.** In one artifact you capture: who the app talks to, where the **trust boundaries** are, which components it's built from, how data flows, which threats exist, and whether each one is controlled.
- **It feeds other tooling.** SAST, DAST and similar tools need baseline information about the application to be effective — the endpoints, the data flows, the sensitive assets. A good threat model *is* that baseline.
- **It makes conversations concrete.** Instead of hand-waving about "security," you discuss *specific, named risks* with developers, owners and project managers — each with a status you can track: **mitigated, accepted, in progress, open.**

---

## Where It Sits in the SDLC

Threat modeling happens in the **design phase** — whatever methodology you run (Waterfall, Agile, DevOps). The phases are roughly the same: *analysis → design → development → testing → deployment → maintenance*. The model is built while the design is still on the whiteboard: data flows drawn, use cases and user stories defined, **before code is written.**

```mermaid
flowchart LR
    A["Analysis<br/>requirements"] --> D["Design<br/><br/>★ Threat modeling<br/>data flows, use cases"]
    D --> DEV["Development"]
    DEV --> T["Testing"]
    T --> DEP["Deployment"]
    DEP --> M["Maintenance"]
    M -. "new features" .-> A
    style D fill:#312e81,stroke:#818cf8,color:#e7e9ea
```

The AppSec engineer sits with that design and models the risk of each step. Doing it here is exactly what "shift left" (from Part 1) means in practice.

---

## The Building Blocks and the DFD

A threat model is drawn from four kinds of building block. Get these right and the rest follows.

| Block | What it is | Examples |
| --- | --- | --- |
| **Entity / threat actor** | A person or thing playing a role whose actions could introduce an attack | a user browsing, an employee, an external system |
| **Process** | What the application actually *does* | web service, mobile app, backend on AWS |
| **Data store** | Anything that holds data | database, S3 bucket, FTP server |
| **Trust boundary** | The edge where the level of trust changes | internet vs internal, internet-facing vs not |

Knowing each component's **trust boundary** is what lets you make accurate mitigation decisions later — a database on a protected internal network has a very different risk profile from one exposed to the internet.

Connect these blocks with **labelled arrows** showing how they interact, and you have a **Data Flow Diagram (DFD)** — the output of the whole exercise.

**Arrow direction matters.** Most flows are **two-way** (a request gets a response). Some are **one-way** — the classic example is a **camera/sensor** that only *pushes* readings to a system and can never be queried back:

```mermaid
flowchart LR
    CAM["Camera sensor"] -->|"readings (one-way)"| SYS["Collector system"]
    USER["User"] <-->|"request / response (two-way)"| WEB["Web app"]
```

That distinction changes the threats: a one-way push has no response channel to tamper with or exfiltrate through.

---

## The Frameworks

Four well-known frameworks exist; each works differently and suits a different audience. This series focuses on **STRIDE**.

| Framework | Origin | Approach | Best for |
| --- | --- | --- | --- |
| **STRIDE** | Microsoft | Technical, **per-element** threat checklist | engineers modeling a concrete design |
| **PASTA** | Risk-centric, 7 stages | Ties threats to **business impact** and attacker simulation | aligning security with business risk |
| **OCTAVE** | CERT/SEI | **Organisational**, asset- and risk-driven | enterprise/organisational risk |
| **VAST** | Agile-oriented | **Scalable**, process + application threat models | large orgs, DevOps-scale modeling |

**Tools** that implement these: **OWASP Threat Dragon**, the **Microsoft Threat Modeling Tool**, **SecureFlag**'s modeler, and **OWASP Threat Canvas** — the one used in the worked example below.

### STRIDE in depth

STRIDE is a mnemonic for six threat categories. Its power is that each maps to a **security property it violates**, and to the **DFD elements** it typically applies to — turning "what can go wrong?" into a checklist you run per node.

| Letter | Threat | Property violated | Typical on | Example on a web app |
| --- | --- | --- | --- | --- |
| **S** | Spoofing | Authentication | entities, processes | logging in as another user |
| **T** | Tampering | Integrity | data stores, flows | modifying a price in transit or in the DB |
| **R** | Repudiation | Non-repudiation | processes | denying an action with no logs to prove it |
| **I** | Information disclosure | Confidentiality | data stores, flows | leaking customer data |
| **D** | Denial of service | Availability | processes, data stores | flooding login to lock accounts |
| **E** | Elevation of privilege | Authorization | processes | a normal user gaining admin rights |

> **Tip:** walk each DFD element against the STRIDE letters that apply to its type. A *data flow* crossing a trust boundary is a prime spot for **T**ampering and **I**nformation disclosure; a *process* is where **E**levation of privilege and **R**epudiation live.
{: .prompt-tip }

---

## Worked Example: Threat Modeling a Bookstore

You're a **security architect** asked to threat model a web application. The brief — and the rule is *every word translates into something in the drawing*:

- *"A published bookstore web app"* → the **process**, internet-facing.
- *"Uses an AWS S3 bucket for storage"* → **data store #1**, in Amazon's cloud network.
- *"Stores customer data in an internal database"* → **data store #2**, on a protected internal network.
- *"Has registered users who register, view and purchase books, and upload profile images to S3"* → the **entity**, on the internet.

### Step 1 — Draw the DFD with trust boundaries

Each dashed box is a **trust boundary**; crossing one is where risk concentrates.

```mermaid
flowchart LR
    subgraph NET["Internet (untrusted)"]
      USER["Entity: Registered User"]
    end
    subgraph EDGE["Internet-facing"]
      APP["Process: Bookstore Web App"]
    end
    subgraph INT["Internal network (protected)"]
      DB["Data store: Customer Database"]
    end
    subgraph CLOUD["AWS cloud network"]
      S3["Data store: S3 Bucket"]
    end
    USER <-->|"browsing, ordering, login"| APP
    APP <-->|"queries, customer data"| DB
    APP <-->|"profile image upload / fetch"| S3
```

Notice the user and the app are *both* on the internet, but only the app is **internet-facing** (reachable by domain). The database sits behind an internal boundary; S3 in the cloud boundary. Those boundaries drive every later decision.

### Step 2 — Select the threats that actually apply

The skill here is **relevance**: you meet the owner/stakeholder, walk through *every function*, and map each to the vulnerability types that could realistically be abused — and you **skip the ones that can't**. For the bookstore app node:

| Threat selected | Why it applies here | STRIDE |
| --- | --- | --- |
| Authentication issues | there is user registration/login | S |
| Authorization / privilege escalation | users vs admin, order ownership | E |
| Clickjacking | relevant on the **payment** page | T |
| Cross-site scripting (XSS) | the app serves HTML pages | T / I |
| Denial of service on accounts | login lockout abuse | D |
| Insufficient / no logging | can't prove or investigate actions | R |
| File upload issues | users upload **profile images** to S3 | T / E |
| SQL injection | included **only because a database exists** | T / I |

Injection types that can't apply to this architecture are deliberately **excluded** — a threat model is only useful if it reflects reality, not a generic checklist.

### Step 3 — Decide mitigations and track status

Each threat goes back to the owner, developers or architect, who judge the control. Every entry carries a **description, a status, a rationale, the control meant to be applied, and notes**. The statuses:

- **Mitigated** — control implemented, risk closed.
- **In progress** — being worked on.
- **Open** — identified, not yet addressed.
- **Accepted (risk acceptance)** — the business *knowingly* accepts the risk with no current plan to fix it (a legitimate, documented decision — not the same as ignoring it).

A **risk threshold** sets what you act on: e.g. "fix only critical and high," so anything medium or below is accepted for now.

### Step 4 — Export the deliverable

"Generate summary" produces a report (PDF) containing:

- the **DFD** as drawn, in detail;
- the **identified risks**, numbered and ordered;
- **node analysis** for each node — e.g. the bookstore app with its details and the controls in place;
- the **risk threshold** you're operating under.

In the Pro version of Threat Canvas you can also **commit the model to Git** — which is how threat models become living documents that evolve with the code, not one-off PDFs.

---

## Good Practice and Common Pitfalls

- **Model early, model often.** The first model is at design; revisit it whenever the architecture changes. A model that doesn't track the system is worse than none.
- **Let relevance drive selection.** Don't paste a generic threat list onto every node — map threats to *real* functionality, and justify exclusions.
- **Trust boundaries first.** Most real-world findings cluster on flows that cross a boundary. Get those right before anything else.
- **End every threat with a decision.** An un-triaged threat is just noise; *mitigate / accept / defer* with a rationale is the deliverable.
- **Make it collaborative.** The model is built *with* developers, owners and PMs — it's a shared understanding, not a security-team artifact thrown over the wall.

---

## Hands-On Practice

- Install **[OWASP Threat Dragon](https://owasp.org/www-project-threat-dragon/)** (free, open-source, desktop or web) and rebuild the bookstore DFD yourself.
- Try **[OWASP Threat Canvas](https://threatcanvas.owasp.org/)** and the **[Microsoft Threat Modeling Tool](https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool)**.
- Model a real app you know, end to end: draw the DFD, run STRIDE per element, and produce a triaged risk list.
- Read the **[OWASP Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html)** and compare your model to its checklist.

Next up, **Part 3: Secure SDLC** — turning the threats you just found into security requirements and controls across the whole lifecycle.

---

## References

* [OWASP Threat Modeling](https://owasp.org/www-community/Threat_Modeling)
* [OWASP Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html)
* [OWASP Threat Dragon](https://owasp.org/www-project-threat-dragon/)
* [OWASP Threat Canvas](https://threatcanvas.owasp.org/)
* [Microsoft Threat Modeling Tool & STRIDE](https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-threats)
* [Microsoft: The STRIDE Threat Model](https://learn.microsoft.com/en-us/previous-versions/commerce-server/ee823878(v=cs.20))
* [PASTA: Process for Attack Simulation and Threat Analysis](https://owasp.org/www-pdf-archive/AppSecEU2012_PASTA.pdf)
* [NIST SP 800-154: Guide to Data-Centric System Threat Modeling](https://csrc.nist.gov/pubs/sp/800/154/ipd)
* Book: Adam Shostack, *Threat Modeling: Designing for Security* (the four-question framework)
