---
mermaid: true
title: "Application Security & DevSecOps: Part 3 - Hands-On Threat Modeling with Threat Dragon"
date: 2026-11-25 10:00:00 +0200
categories: [Cyber Security, Application Security]
tags: [appsec, devsecops, threat-modeling, stride, threat-dragon, dfd, dmz, owasp, application-security]
description: "STRIDE from the attacker's side, letter by letter, then a full hands-on model of a multi-tier internet-facing app in OWASP Threat Dragon: a DMZ data flow diagram, trust boundaries, per-STRIDE threats with mitigations and priority, threat-model-as-code in JSON, and defence in depth."
image:
  path: /assets/images/posts/appsec-devsecops/part-3-cover.png
  alt: "Application Security & DevSecOps Part 3 - Hands-On Threat Modeling with Threat Dragon"
series: "Application Security & DevSecOps"
toc: true
---

Part 2 built the *concepts* of threat modeling and modeled a bookstore in Threat Canvas. This part is the **hands-on counterpart**: we go deeper on **STRIDE from the attacker's point of view** — each letter as a category of real attacks — and then build a complete model of a **multi-tier, internet-facing application** in **OWASP Threat Dragon**, the free tool many practitioners prefer. Same discipline, a second tool, and a more realistic architecture with a DMZ.

> **About this series:** this is my complete, self-contained study guide to **Application Security & DevSecOps** — written to teach the *subject*, not to transcribe a video. It grows from the Arabic *"AppSec & DevOps بالعربي"* course by **Mohamed Talaat** (AppSec Academy), re-explained in English, corrected where the captions slipped, and expanded with diagrams, worked code and authoritative sources (OWASP, NIST, Microsoft) so each part stands on its own as a reference.
{: .prompt-info }

---

## Key Takeaways

- **STRIDE** is six categories of attack. Read defensively (Part 2) *and* from the attacker's side (this part) — both views make you faster at finding threats.
- **OWASP Threat Dragon** is a free, open-source STRIDE tool; its model is **JSON you can commit to Git** — threat-model-as-code.
- A realistic app is **multi-tier**: users never touch the app server directly; a **web server in a DMZ** fronts the internal tiers.
- The **most-exposed component carries the most threats** — in our model, the web server. Attack surface concentrates at the edge.
- Every threat ends as a **mitigation with a priority** (High/Medium/Low), derived from likelihood × impact.

---

## STRIDE From the Attacker's Side

In Part 2 we mapped each STRIDE letter to the **security property** it violates. Here's the complementary view — each letter as a **category of attack**, with the paths an attacker actually takes. Carrying both views in your head is what makes threat selection fast.

```mermaid
flowchart LR
    S["S — Spoofing"] --> Sx["Steal a token or credentials,<br/>brute force → act as someone else"]
    T["T — Tampering"] --> Tx["Intercept a request in transit,<br/>alter the payload, forward it"]
    R["R — Repudiation"] --> Rx["Deny an action happened —<br/>do you have logs to prove it?"]
    I["I — Information Disclosure"] --> Ix["Expose org or user data<br/>via unauthorised access"]
    D["D — Denial of Service"] --> Dx["Take the app offline<br/>(DoS / DDoS) → availability"]
    E["E — Elevation of Privilege"] --> Ex["Gain rights beyond your own<br/>→ horizontal or admin access"]
```

- **Spoofing — impersonation.** The attacker bypasses authentication: steals a session token or credentials, or brute-forces a login. However they get there, the outcome is identical — *they are now acting as someone else.* Defence: strong authentication (MFA, password policy, rate limiting).
- **Tampering — malicious modification of data.** The classic path: intercept a request in transit, change the payload, forward the modified request to the server. Defence: integrity and transport protection (TLS, signatures, server-side validation).
- **Repudiation — denying an action.** A user does something, you ask about it, they say *"wasn't me."* Do you hold proof? This maps directly to **logging**: did you capture enough evidence to attribute the action conclusively?
- **Information Disclosure — data exposed.** Sensitive org or user data surfacing through unauthorised access: leaked records, passwords appearing online, internal accounts compromised. Defence: encryption, least privilege, access control.
- **Denial of Service — availability.** Anything that takes the app offline, from a single-source DoS to a distributed DDoS. Defence: rate limiting, WAF, autoscaling, upstream DDoS protection.
- **Elevation of Privilege — authorization.** Manipulating your own permissions, or reaching privileges you're not entitled to: horizontal access-control failures (reaching another user's data) or gaining admin on a server or app. Defence: enforce authorization on every action.

### Tampering, concretely

"Modify a request in transit" sounds abstract until you see it. An attacker on the path (open Wi-Fi, a malicious proxy) intercepts an unprotected request and rewrites it:

```http
# Original request the user sent
POST /api/transfer HTTP/1.1
Content-Type: application/json

{"to": "alice", "amount": 100}
```

```http
# What the attacker forwards to the server
POST /api/transfer HTTP/1.1
Content-Type: application/json

{"to": "attacker", "amount": 10000}
```

Two defences stop this. **TLS** removes the ability to read or rewrite traffic on the wire. For messages between services (where you want to detect tampering even past the edge), **sign the payload** and verify it:

```python
import hmac, hashlib

def verify(body: bytes, signature: str, secret: bytes) -> bool:
    expected = hmac.new(secret, body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, signature)   # reject any tampered payload
```

And, always, the server re-checks **authorization**: can *this* user move money *from that* account at all? Transport, integrity, and authorization — three layers for one threat.

---

## What Is Threat Dragon

**[OWASP Threat Dragon](https://owasp.org/www-project-threat-dragon/)** is a free, open-source threat-modeling tool that implements **STRIDE**. The workflow is the same loop as any model: drop the DFD components, define trust boundaries and flows, identify threats per asset, attach mitigations — then export.

```mermaid
flowchart LR
    M["Model the DFD<br/>(drag and drop)"] --> ID["Identify threats<br/>per STRIDE category"]
    ID --> MIT["Attach mitigations<br/>and set priority"]
    MIT --> EXP["Export JSON report"]
    EXP --> GIT["Commit JSON to Git<br/>(version the model)"]
    GIT -. "next change" .-> M
```

Part 2 used **Threat Canvas** (by SecureFlag); many practitioners prefer **Threat Dragon**. They do the same job — the differences are workflow and storage:

| | Threat Canvas | Threat Dragon |
| --- | --- | --- |
| Project | SecureFlag / OWASP-listed | OWASP |
| Cost | free | free, open-source |
| Login | account | GitHub **or** local session |
| Model stored as | its own store / PDF | **JSON file** (easy to commit to Git) |
| Frameworks | STRIDE and others | STRIDE (and LINDDUN/CIA) |

That JSON output is the important part: the model becomes **text in your repo**, versioned alongside the code — the threat-model-as-code idea from Part 2, built in.

### Setting it up

1. Go to **ThreatDragon.com**, and either sign in with **GitHub** or start a **local session** (no account).
2. Choose: open the sample model, resume one, or **create new**.
3. Name it — e.g. *"Our New Web Application"* — and add an **owner, reviewers** and optional collaborators.
4. **Save** → it downloads a **JSON** file you store (or it commits to your GitHub repo).
5. In the diagram editor, pick the framework — **STRIDE** for this model.

---

## Worked Example: A Multi-Tier Web Application

Real applications are rarely one box. Here we model a typical **internet-facing, multi-tier** site — exactly the shape Threat Dragon is built for.

### Step 1 — Components and flows

Five components: two **actors** (a normal user and an admin), two **processes** (a web server and an application server) and one **data store** (the internal database).

The flows matter, and so does their *order*:

- **User → Web server** — a normal user **never reaches the app server directly**; they hit the web server sitting in the company's **DMZ**.
- **Admin → Web server** — admins come in the same front door.
- **Web server → Application server** — the web server proxies requests inward.
- **Application server → Database** — only the app tier talks to the data.

```mermaid
flowchart TD
    subgraph INET["Internet (untrusted)"]
      U["Actor: User"]
      AD["Actor: Admin"]
    end
    subgraph TRUST["DMZ and internal network (trusted)"]
      WS["Process: Web Server"]
      AS["Process: Application Server"]
      DB[("Data store: Internal Database")]
    end
    U -->|"HTTP request"| WS
    AD -->|"admin HTTP request"| WS
    WS -->|"proxied request"| AS
    AS -->|"SQL query"| DB
```

### Step 2 — Trust boundaries

Two boundaries, each the line where trust changes:

- **Boundary 1 — Internet.** Separates the user and admin (untrusted, on the internet) from the web server.
- **Boundary 2 — DMZ / internal network.** Wraps the web server and the internal tiers, separating them from the public.

This layering *is* the security design. A mature deployment pushes it further into **defence in depth** — independent controls at each tier, so one failure doesn't collapse the whole system:

```mermaid
flowchart LR
    U["User / Admin"] --> EDGE["Edge<br/>WAF · TLS · rate limiting"]
    EDGE --> WS["DMZ<br/>Web server / reverse proxy"]
    WS --> AS["Internal<br/>Application server"]
    AS --> DB[("Internal<br/>Database (encrypted)")]
```

### Step 3 — The web server carries the most threats

When you run STRIDE across every element, one result is realistic and worth internalising: **the web server ends up with most of the threats.** That's not a quirk — it's the **exposed, internet-facing** component, so nearly every STRIDE category applies to it. Attack surface concentrates at the edge, which is also why the heaviest controls (WAF, TLS, rate limiting, hardening) live there.

### Step 4 — Threats and mitigations, per STRIDE

Each threat is filed under its STRIDE category, with a mitigation and a **priority**. Two worked entries, as built in the tool:

**Spoofing — user impersonation via credential theft** *(Priority: High)*
Attack paths: brute force, credential stuffing, token theft.

- Enable **MFA**.
- Enforce a **complex password policy**.
- Apply **rate limiting** on login.

```nginx
# Rate-limit the login endpoint: 5 requests/minute per client IP
limit_req_zone $binary_remote_addr zone=login:10m rate=5r/m;

location /login {
    limit_req zone=login burst=5 nodelay;   # slows brute force to a crawl
    proxy_pass http://app_server;
}
```

**Tampering — data modified in transit** *(Priority: Medium)*

- Enable **TLS/SSL** everywhere.
- Apply **certificate pinning** for first-party clients.
- Use **integrity checks** (hash / HMAC) on service-to-service messages (the `verify()` function above).

The full model also carries the rest of the categories; here's the summary a reviewer would see:

| STRIDE | Threat on this app | Mitigation | Priority |
| --- | --- | --- | --- |
| Spoofing | login impersonation | MFA, password policy, rate limiting | High |
| Tampering | request modified in transit | TLS, cert pinning, HMAC integrity | Medium |
| Repudiation | user denies an action | signed, tamper-evident audit logs | Medium |
| Information disclosure | DB / traffic data leak | TLS, encryption at rest, least privilege | High |
| Denial of service | login or site flooded | rate limiting, WAF, autoscaling | Medium |
| Elevation of privilege | user reaches admin functions | server-side authorization on every action | High |

### Step 5 — Export the report (as code)

**Save** writes the model to **JSON** (overwrite to update). The report renders the DFD as drawn, the listed assets, every threat with its status, and the actors and components — and you can print it to PDF. But the JSON is the real artifact. Its shape, simplified:

```json
{
  "summary": { "title": "Our New Web Application", "owner": "AppSec" },
  "detail": {
    "diagrams": [
      { "title": "Main Request Flow", "cells": [ /* actors, processes, store, flows, boundaries */ ] }
    ],
    "threats": [
      {
        "title": "User impersonation via credential theft",
        "type": "Spoofing",
        "status": "Open",
        "severity": "High",
        "description": "Attacker brute-forces or steals credentials to act as the user",
        "mitigation": "Enable MFA; enforce complex password policy; rate-limit login"
      }
    ]
  }
}
```

Because it's JSON in Git, the model is **diffable and reviewable** in pull requests: when the architecture changes, the threat model changes in the same commit, and reviewers see exactly what moved.

---

## Good Practice and Common Pitfalls

- **Pick one tool and learn it well.** Threat Dragon or Threat Canvas both work — the value is in the *thinking*, not the tool. Threat Dragon's JSON wins if you want the model in Git.
- **Model the tiers, not a single box.** Drawing the web/app/DB split and the DMZ is what surfaces the edge-concentration of threats.
- **Set a priority on every threat.** "High/Medium/Low" from likelihood × impact (Part 2) is what turns the model into a work plan.
- **Keep the model alive.** A JSON model committed to the repo and reviewed on every change beats a one-off PDF that rots.
- **Both STRIDE views.** Attacker-side (this part) for *finding*, property-side (Part 2) for *checking coverage*.

---

## Hands-On Practice

- Install or open **[OWASP Threat Dragon](https://owasp.org/www-project-threat-dragon/)** and rebuild the multi-tier model above from scratch — actors, processes, store, two boundaries.
- Run all six STRIDE categories against the **web server** and watch the threat count climb; justify each mitigation and priority.
- Commit the resulting **JSON** to a Git repo and change one component — see how the diff reads.
- Compare the experience to **[Threat Canvas](https://threatcanvas.owasp.org/)** from Part 2 and keep whichever fits your workflow.

Next up, **Part 4: Secure SDLC** — turning the threats you've now found (across two tools) into security requirements and controls woven through the whole development lifecycle.

---

## References

* [OWASP Threat Dragon](https://owasp.org/www-project-threat-dragon/)
* [OWASP Threat Dragon — documentation](https://www.threatdragon.com/docs/)
* [OWASP Threat Modeling](https://owasp.org/www-community/Threat_Modeling)
* [Microsoft: The STRIDE Threat Model](https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-threats)
* [OWASP Cheat Sheet: Transport Layer Security](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html)
* [OWASP Cheat Sheet: Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
* [OWASP Cheat Sheet: Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
* [NIST SP 800-41: Guidelines on Firewalls (DMZ design)](https://csrc.nist.gov/pubs/sp/800/41/r1/final)
