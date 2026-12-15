---
mermaid: true
title: "Application Security & DevSecOps: Part 2 - Threat Modeling with STRIDE and Threat Canvas"
date: 2026-09-12 09:00:00 +0200
categories: [Cyber Security, Application Security]
tags: [appsec, devsecops, threat-modeling, stride, dfd, owasp, threat-canvas, secure-design, application-security]
description: "What threat modeling is and why it belongs in the design phase: the four questions, attack-surface mapping, data flow diagrams, trust boundaries, the STRIDE/PASTA/OCTAVE/VAST frameworks, and a full worked model of a bookstore app in OWASP Threat Canvas with STRIDE mapping and mitigations."
image:
  path: /assets/images/posts/appsec-devsecops/part-2-cover.png
  alt: "Application Security & DevSecOps Part 2 - Threat Modeling with STRIDE and Threat Canvas"
series: "Application Security & DevSecOps"
part: 2
toc: true
---

The cheapest vulnerability to fix is the one you never write. **Threat modeling** is how you get there: a structured look at a system *while it's still a design*, so you can find what could go wrong and decide what to do about it **before a single line of code exists.** It's the first real discipline of Application Security, and the one every later activity depends on.

This is Part 2. We'll define threat modeling properly, see exactly where it sits in the lifecycle, learn the building blocks (data flow diagrams, trust boundaries), compare the major frameworks, and then **build a complete model for a bookstore web app** — a worked scenario carried all the way to code — mapping each component to concrete threats and mitigations.

---

## Key Takeaways

- **Threat modeling finds threats before attackers do** — by reasoning about the design, not by scanning a finished app.
- It answers **four questions**: *What are we building? What can go wrong? What are we going to do about it? Did we do a good job?*
- It lives in the **design phase** of the SDLC, whatever methodology you use.
- The core artifact is a **Data Flow Diagram (DFD)**: entities, processes and data stores connected by labelled flows, divided by **trust boundaries**.
- **STRIDE** gives you a repeatable checklist of *what can go wrong* per element: Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege.
- Every threat ends with a **decision**: mitigate, accept, or treat later — tracked with a status and a rationale.

---

## What is threat modeling?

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

## Why bother? The business case

Threat modeling is not box-ticking. It pays for itself:

- **Cost reduction.** Finding an issue at *design* time and adding the right control is dramatically cheaper than fixing it after release — no rework, no incident, no breach. Time is money, and late fixes cost the most.
- **A holistic view.** In one artifact you capture: who the app talks to, where the **trust boundaries** are, which components it's built from, how data flows, which threats exist, and whether each one is controlled.
- **It feeds other tooling.** SAST, DAST and similar tools need baseline information about the application to be effective — the endpoints, the data flows, the sensitive assets. A good threat model *is* that baseline.
- **It makes conversations concrete.** Instead of hand-waving about "security," you discuss *specific, named risks* with developers, owners and project managers — each with a status you can track: **mitigated, accepted, in progress, open.**

---

## Where does it sit in the SDLC?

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

## What are the building blocks (and the DFD)?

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

### DFD notation at a glance

Different shapes mean different things. You'll see the same vocabulary in every tool (Threat Dragon, Threat Canvas, the Microsoft tool), so it's worth memorising once:

```mermaid
flowchart LR
    E(["Entity / actor<br/>(a user or external system)"])
    P["Process<br/>(code that does something)"]
    DS[("Data store<br/>(a place data rests)")]
    subgraph TB["Trust boundary — trust changes here"]
      C["any component inside a zone"]
    end
    E -->|"labelled data flow"| P
    P -->|"query"| DS
```

- **Entity** — a rounded/stadium shape: a person or external system you don't control.
- **Process** — a rectangle: your running code (a service, an API, a worker).
- **Data store** — a cylinder: anything data rests in (DB, bucket, queue, file).
- **Trust boundary** — a dashed container: the exact line where the level of trust changes. **Threats concentrate on the flows that cross these lines.**

A practical habit: before hunting threats, mark every place a flow crosses a boundary. Those crossings are where you'll spend most of your analysis.

Here are those same four shapes as a real tool draws them — the component palette in **OWASP Threat Dragon**:

![The component palette in OWASP Threat Dragon: Process (circle), Store (open-sided box), Actor (rectangle) and Data Flow (curved line)](/assets/images/posts/appsec-devsecops/td-components.png)
_The DFD building blocks in OWASP Threat Dragon — Process, Store, Actor and Data Flow. Screenshot: OWASP Threat Dragon, Apache-2.0._

---

## Which frameworks can you use?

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

In a tool, a finished model looks like this — components, flows and boundaries on one canvas, ready to attach threats to:

![Two example threat-model diagrams built in OWASP Threat Dragon, each showing components and flows](/assets/images/posts/appsec-devsecops/td-example-models.png)
_Example threat models in OWASP Threat Dragon. Screenshot: OWASP Threat Dragon, Apache-2.0._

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

### Step 2b — Run STRIDE against every element

Selecting threats "for the app" is a good start, but the rigorous way is to take **each DFD element** and ask the STRIDE letters that apply to its *type*. That's how you catch the threats intuition misses:

| Element | S | T | R | I | D | E | Concrete threat on the bookstore |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | --- |
| **User (entity)** | ✓ | | ✓ | | | | account spoofing; denying an order was placed |
| **Web app (process)** | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | the full surface — auth, XSS, logging, privesc |
| **User ↔ App (flow)** | | ✓ | | ✓ | ✓ | | MITM / tampering, token theft over the wire |
| **App ↔ DB (flow)** | | ✓ | | ✓ | | | SQL injection, reading other customers' rows |
| **App ↔ S3 (flow)** | | ✓ | | ✓ | | ✓ | malicious upload, public-bucket leak |
| **Customer DB (store)** | | ✓ | | ✓ | ✓ | | data tampering, PII disclosure |
| **S3 bucket (store)** | | ✓ | | ✓ | | | world-readable objects, overwrite |

The matrix turns a blank page into a finite checklist: every ✓ is one threat to write down and decide on.

### Step 2c — Three threats in depth

A model is more convincing when a few threats are followed all the way to code. Here are three from the table above, each shown **vulnerable → fixed**.

**1 · File upload → stored XSS (the profile-image flow).** Users upload images that are served back to other users. If the app trusts the filename and content type, an attacker uploads an SVG containing script, and every viewer runs it.

```js
// VULNERABLE — trusts whatever the client sends
app.post("/profile/avatar", upload.single("img"), (req, res) => {
  const key = req.file.originalname;                 // attacker-controlled name
  s3.putObject({ Bucket, Key: key, Body: req.file.buffer,
                 ContentType: req.file.mimetype });  // e.g. image/svg+xml with <script>
  res.redirect("/profile");
});
```

```js
// FIXED — validate, re-encode, randomise, and neutralise the content type
const ok = ["image/png", "image/jpeg", "image/webp"];
if (!ok.includes(req.file.mimetype)) return res.status(400).send("bad type");
const safe = await sharp(req.file.buffer).rotate().png().toBuffer();   // re-encode, strips SVG/scripts
const key = `avatars/${crypto.randomUUID()}.png`;                      // random name, fixed ext
await s3.putObject({ Bucket, Key: key, Body: safe,
                     ContentType: "image/png",
                     ContentDisposition: "attachment" });              // never render inline
```

**2 · SQL injection (the app ↔ DB flow).** The database only exists because we store customer data — which is exactly why SQLi made the list.

```python
# VULNERABLE — string-built query
q = f"SELECT * FROM books WHERE title LIKE '%{term}%'"
cur.execute(q)                      #  term = "' UNION SELECT password,2,3 FROM users -- "
```

```python
# FIXED — parameterised query; the driver separates code from data
cur.execute("SELECT * FROM books WHERE title LIKE %s", (f"%{term}%",))
```

**3 · Clickjacking (the payment page).** The brief flagged clickjacking on checkout — an attacker frames the real payment page invisibly over their own site and hijacks the click.

```nginx
# FIXED — forbid framing at the response-header level
add_header Content-Security-Policy "frame-ancestors 'self';" always;
add_header X-Frame-Options "SAMEORIGIN" always;
```

This is the payoff of threat modeling: each abstract threat on the diagram becomes a **specific, testable control** the team can implement and verify.

### Step 2d — Think in attack trees

Some threats are reached by *chains*, not single bugs. An **attack tree** makes the attacker's options explicit — here, the goal of taking over a user's account:

```mermaid
flowchart TD
    G["GOAL: Take over a registered user's account"]
    G --> A["Steal an active session"]
    G --> B["Reset the victim's password"]
    G --> C["Guess credentials"]
    A --> A1["Stored XSS via profile image<br/>exfiltrates the session cookie"]
    A --> A2["Token stolen over the wire<br/>(no HTTPS / weak cookie flags)"]
    B --> B1["Password-reset flow with<br/>no rate limit or weak token"]
    B --> B2["Host-header poisoning<br/>sends the reset link to attacker"]
    C --> C1["No lockout plus leaked<br/>password list (credential stuffing)"]
    style G fill:#312e81,stroke:#818cf8,color:#e7e9ea
```

Read it as "to reach the goal, do A **or** B **or** C." Each leaf is a threat you've already seen in the DFD (XSS, weak session flags, no rate limit) — the tree just shows how they combine. Cut one branch and that whole path closes.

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

## How do you score and prioritise threats?

You will always find more threats than you can fix at once, so each one needs a **priority**. The simplest, most durable model is:

> **Risk = Likelihood × Impact**

- **Likelihood** — how easy and probable is this attack? (exposure, skill required, is it internet-facing, does an exploit exist?)
- **Impact** — how bad is the outcome? (data loss, money, safety, reputation, regulatory).

Plot the two and you get a **risk matrix** that turns a flat list into an ordered one:

```mermaid
flowchart TD
    subgraph M["Likelihood (→) vs Impact (↑)"]
      direction TB
      H1["HIGH impact / LOW likelihood<br/>→ plan a fix"]:::med
      H2["HIGH impact / HIGH likelihood<br/>→ fix now"]:::crit
      L1["LOW impact / LOW likelihood<br/>→ accept / defer"]:::low
      L2["LOW impact / HIGH likelihood<br/>→ fix when cheap"]:::med
    end
    classDef crit fill:#7f1d1d,stroke:#f87171,color:#fff
    classDef med fill:#78350f,stroke:#fbbf24,color:#fff
    classDef low fill:#14532d,stroke:#4ade80,color:#fff
```

The **risk threshold** is just a line drawn on this matrix: "we fix critical and high now, accept the rest for this release." SQL injection on a PII database is high/high — **fix now**. Clickjacking on a page with no sensitive action might be low/low — **accept**.

> **Tip:** Microsoft's **DREAD** (Damage, Reproducibility, Exploitability, Affected users, Discoverability) is an older way to score each threat 1–10 and rank them. It's subjective, but useful when a team needs numbers to argue from. Likelihood × Impact is the modern default.
{: .prompt-tip }

---

## Which threat libraries can you reuse?

You don't have to invent threats from memory. Mature programs map their models onto **public libraries**, which also makes findings comparable across teams:

- **[OWASP Top 10](https://owasp.org/www-project-top-ten/)** — the ten most common web risk categories; the shared language for *what* goes wrong.
- **[MITRE ATT&CK](https://attack.mitre.org/)** — real-world adversary **tactics and techniques**; great for "how would an attacker actually chain this?"
- **[MITRE CAPEC](https://capec.mitre.org/)** — a catalogue of **attack patterns** you can attach directly to DFD elements.
- **[CWE](https://cwe.mitre.org/)** — the weakness taxonomy your SAST tool already speaks; links a threat to the exact code flaw.

Mapping our bookstore threats makes this concrete:

| Bookstore threat | OWASP Top 10 | CWE |
| --- | --- | --- |
| SQL injection | A03: Injection | CWE-89 |
| Broken authorization / IDOR | A01: Broken Access Control | CWE-639 |
| Stored XSS via avatar | A03: Injection | CWE-79 |
| Unrestricted file upload | A04/A05 | CWE-434 |
| Insufficient logging | A09: Logging & Monitoring Failures | CWE-778 |

---

## How do you threat model at DevOps speed?

A whiteboard model that is drawn once and never touched again rots as the code changes. In a DevOps world the fix is **continuous, lightweight threat modeling** — a small model updated on every meaningful change, and where possible, **threat-model-as-code**: the model lives in the repo as text, is reviewed in pull requests, and can even run in CI.

```mermaid
flowchart LR
    DESIGN["Design / change"] --> MODEL["Update threat model<br/>(text in the repo)"]
    MODEL --> PR["Pull request review<br/>security + dev"]
    PR --> CI["CI runs the model<br/>generates DFD + report"]
    CI --> BUILD["Build / test<br/>(SAST, DAST from Part 1)"]
    BUILD -. "new threats found" .-> MODEL
```

Tools like **[pytm](https://github.com/izar/pytm)** (OWASP) and **[Threagile](https://threagile.io/)** let you *write* the model and *generate* the diagram and report:

```python
# pytm — the bookstore model as code (excerpt)
from pytm import TM, Server, Datastore, Actor, Boundary, Dataflow

tm = TM("Bookstore")
inet, internal = Boundary("Internet"), Boundary("Internal network")

user = Actor("Registered User");  user.inBoundary = inet
app  = Server("Bookstore Web App")
db   = Datastore("Customer DB");  db.inBoundary = internal

Dataflow(user, app, "browse / order / login")
Dataflow(app, db, "SQL query")          # pytm auto-flags SQLi, tampering, disclosure here
tm.process()                            # emits the DFD + a STRIDE report
```

Because it's code, the model is diffable, reviewable, and version-controlled — exactly the "commit the model to Git" idea, taken to its conclusion.

---

## How do threats become security requirements?

A threat model's real output isn't a diagram — it's a set of **requirements** the team now has to meet. Each threat becomes a testable "the system shall…" statement, ideally pinned to a line in the **[OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/)**:

| Threat found | Derived security requirement | ASVS area |
| --- | --- | --- |
| Account spoofing | Enforce MFA and a strong password policy | V2 Authentication |
| Broken authorization | Verify object ownership on every request | V4 Access Control |
| SQL injection | Use parameterised queries everywhere | V5 Validation |
| Session theft | `Secure`, `HttpOnly`, `SameSite` cookies over HTTPS | V3 Session Management |
| No logging | Log security events with no sensitive data | V7 Logging |

Those requirements are the hand-off into **Part 3 (Secure SDLC)**, where they become acceptance criteria, code-review checklist items, and automated tests. A threat found at design and written as a requirement is a vulnerability that never ships.

> **Real-world reminder:** the 2019 **Capital One** breach — ~100 million records — came down to a server-side request forgery reaching cloud metadata and over-permissioned credentials. Both the SSRF flow across a trust boundary and the excessive privilege are exactly the kinds of things a trust-boundary-first threat model surfaces *on the diagram*, before any code runs.
{: .prompt-warning }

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

---

## Frequently Asked Questions

**What four questions does threat modeling answer?**  
Adam Shostack's canonical set: *What are we building?* (draw the DFD), *What can go wrong?* (find threats with STRIDE), *What are we going to do about it?* (mitigate, accept or defer), and *Did we do a good job?* (review and iterate). Every method is just these four questions made concrete.

**What does STRIDE stand for?**  
Spoofing (breaks authentication), Tampering (integrity), Repudiation (non-repudiation), Information disclosure (confidentiality), Denial of service (availability), and Elevation of privilege (authorization). Each letter maps to a security property it violates and to the DFD elements it usually applies to, turning "what can go wrong?" into a per-element checklist.

**When in the lifecycle should I threat model?**  
In the **design phase**, while the architecture is still on the whiteboard — before code is written. That's exactly what "shift left" means in practice. And it's not one-and-done: revisit the model whenever the architecture changes, because a model that no longer tracks the system is worse than none.

**Why do trust boundaries matter so much?**  
A trust boundary is the edge where the level of trust changes — internet vs internal, cloud vs on-prem. Threats concentrate on the flows that *cross* these lines, so marking every crossing before hunting threats is where you'll spend most of your analysis and find most of your real findings.

**How do I decide which threats to fix first?**  
Score each with **Risk = Likelihood × Impact**, plot them on a risk matrix, and draw a threshold line (e.g. "fix critical and high now, accept the rest this release"). SQL injection on a PII database is high/high — fix now; clickjacking on a page with no sensitive action may be low/low — accept and document.

---

## Related

- **[Part 1: Introduction and Roadmap](/posts/appsec-devsecops-part-1-introduction-and-roadmap/)** — where threat modeling sits in the wider AppSec picture and the "shift left" argument behind it.
- **[Part 3: Hands-On Threat Modeling with Threat Dragon](/posts/appsec-devsecops-part-3-threat-dragon/)** — the next part: rebuilding a model in a second open-source tool and modeling a multi-tier architecture.
- **[Part 11: Secure Design Principles](/posts/appsec-devsecops-part-11-secure-design-principles/)** — the design rules (least privilege, defense in depth) that turn threat-model findings into durable controls.
- **[OWASP Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html)** — the authoritative checklist to compare your model against.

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

> **Image credits:** the Threat Dragon screenshots are from the [OWASP Threat Dragon](https://github.com/OWASP/threat-dragon) project documentation (Apache-2.0 licence).
{: .prompt-info }

---

Next up, **[Part 3: Hands-On Threat Modeling with Threat Dragon](/posts/appsec-devsecops-part-3-threat-dragon/)** — we rebuild a model in a second, open-source tool, go deeper on STRIDE from the attacker's side, and model a realistic multi-tier (DMZ) architecture.
