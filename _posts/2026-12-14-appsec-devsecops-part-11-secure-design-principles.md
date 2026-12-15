---
mermaid: true
title: "Application Security & DevSecOps: Part 11 - Secure Design Principles: Least Privilege, Defense in Depth and Fail-Safe Defaults"
date: 2026-10-26 09:00:00 +0200
categories: [Cyber Security, Application Security]
tags: [appsec, devsecops, secure-design, design-principles, least-privilege, separation-of-duties, defense-in-depth, fail-safe-defaults, open-design, saltzer-schroeder, application-security]
description: "Five timeless secure-design principles that make a system safe by construction — not bolted on afterwards: least privilege (grant only what a user or service needs), separation of duties (maker/checker, no single all-powerful role), defense in depth (layered controls so one bypass isn't game over), fail-safe defaults (deny by default on any error or unknown state), and open design (never rely on the secrecy of your design). Each shown as a vulnerable snippet and its fix, rooted in the classic Saltzer and Schroeder principles."
image:
  path: /assets/images/posts/appsec-devsecops/part-11-cover.png
  alt: "Application Security & DevSecOps Part 11 - Secure Design Principles: Least Privilege, Defense in Depth and Fail-Safe Defaults"
series: "Application Security & DevSecOps"
part: 11
toc: true
---

Part 9 put **secure design** in the SDLC as a phase; this part fills in *what secure design actually means*. These are the **principles that make a system safe by construction** — apply them together and whole classes of vulnerability simply have nowhere to live. We walk **five**: **least privilege, separation of duties, defense in depth, fail-safe defaults** and **open design** — each as a **vulnerable snippet** and its **fix**, and each traceable to the classic **Saltzer and Schroeder** design principles that have held up for fifty years. Miss them and you hand an attacker the exact gaps they're looking for.

---

## Key Takeaways

- **Secure design is a set of principles applied together**, not a single control — they reinforce each other, and a safe design uses all of them at once.
- **Least privilege:** every user and service runs with the **minimum** access it needs. Assume it *will* be breached, and make sure a breach can do as little as possible.
- **Separation of duties:** split powerful actions across roles — a **maker and a checker** — so no single identity can both make and approve a dangerous change.
- **Defense in depth:** **layer** controls (network firewall → WAF → in-app authN *and* authZ) so one bypass isn't a total compromise.
- **Fail-safe defaults:** on **any error or unknown state, deny by default**. Never fail *open* — an auth service that's down must block, not wave requests through.
- **Open design:** **never rely on the secrecy of your design**. Assume the attacker knows exactly how your system works; security must come from keys and controls, not obscurity.
- These are the **Saltzer and Schroeder (1975)** principles, still the backbone of OWASP and NIST secure-design guidance today.

---

## Is secure design one control or many?

No single principle makes a design secure. Each one closes a different gap, and they **interlock** — least privilege limits what a breach reaches, defense in depth adds the layer that stops the breach in the first place, fail-safe defaults catch the case nobody coded for. A secure design applies **all of them together**.

```mermaid
flowchart TD
    SD["Secure design"] --> LP["Least privilege"]
    SD --> SOD["Separation of duties"]
    SD --> DID["Defense in depth"]
    SD --> FSD["Fail-safe defaults"]
    SD --> OD["Open design"]
    LP --> GOAL["A system safe by construction"]
    SOD --> GOAL
    DID --> GOAL
    FSD --> GOAL
    OD --> GOAL
```

These aren't new ideas — they come from **Saltzer and Schroeder's 1975 paper** "The Protection of Information in Computer Systems", and they still underpin **OWASP** and **NIST** design guidance today. Let's take them one at a time.

---

## Principle 1 — Least Privilege

Every **user, service or process** should run with the **least privilege** it needs to do its job — nothing more. The mindset behind it: **assume this identity will be compromised**. If a service only ever reads from the database, it should hold **read-only** rights, so that a breach of it *cannot* write, drop or delete. You're not protecting the account because you expect it to behave — you're limiting the **blast radius** for when it doesn't.

### Vulnerable: a database user with full rights

```sql
-- VULNERABLE: the app's DB user can do anything
CREATE USER app_user WITH PASSWORD '...';
GRANT ALL PRIVILEGES ON DATABASE shop TO app_user;   -- read, write, DROP, everything
```

Now add an **SQL injection** anywhere in the app: the attacker inherits **all** of `app_user`'s power — `DROP TABLE`, data exfiltration, tampering. The injection is bad; the **over-privileged account is what makes it catastrophic**.

### Fixed: grant only what the function needs

```sql
-- FIXED: the app reads, so it gets SELECT and nothing else
CREATE USER app_user WITH PASSWORD '...';
GRANT SELECT ON orders, products TO app_user;        -- no INSERT/UPDATE/DELETE/DROP
```

![Terminal: an SQL-injection payload attempts DROP TABLE and UPDATE through the app's database user, but because that user was granted SELECT only, PostgreSQL rejects both with 'permission denied' — the injection is contained to read-only](/assets/images/posts/appsec-devsecops/part-11-least-privilege.png)
_Least privilege containing an injection: the app's DB user holds **SELECT only**, so when an injection tries `DROP TABLE` and `UPDATE`, the database answers **permission denied**. The flaw is still there — but its blast radius is read-only instead of total._

> **Everywhere, not just databases.** The same rule governs cloud IAM roles, service accounts, container capabilities, API scopes and OS users. Default to the narrowest grant and widen only when a real need appears.
{: .prompt-tip }

---

## Principle 2 — Separation of Duties

Any real system has **multiple roles** — and they must not all share the same power. The classic pattern is **maker and checker**: the person (or process) that **performs** an action is **not** the one that **approves** it. A developer writes code; a reviewer approves it. No single identity should be able to both **make** a dangerous change and **wave it through**.

### Vulnerable: code that deploys itself to production

```yaml
# VULNERABLE: one script builds AND ships straight to prod — no second pair of eyes
build:
  script:
    - docker build -t shop:$CI_COMMIT_SHA .
    - kubectl apply -f k8s/prod/      # deploys to production immediately, unreviewed
```

Creating a commit **is** a production deployment. Whoever can push can ship — no review, no approval, no checker.

### Fixed: insert a maker/checker boundary

Split it so a **different** identity must approve before production:

- **PR approvals** — code is merged only after **someone else reviews** it (the checker to the author's maker).
- **A manual production-approval gate** — even an approved PR doesn't auto-deploy; a separate **release approval** is required before anything reaches prod.

```mermaid
flowchart LR
    DEV["Developer (maker):<br/>writes code, opens PR"] --> REV["Reviewer (checker):<br/>approves the PR"]
    REV --> GATE{"Separate production<br/>approval"}
    GATE -->|"approved by release owner"| PROD["Deploy to production"]
    GATE -->|"not approved"| HOLD["Held"]
```

> **Ties into Secure CI/CD.** This is exactly the **protected-branch + mandatory-review** control from **[Part 10](/posts/appsec-devsecops-part-10-secure-cicd/#component-1--securing-scm-source-code-management)**, viewed as a *design* principle: the pipeline must encode a maker/checker split, not just automate a single person end to end. (Its stricter cousin, **separation of privilege**, requires *two* keys to perform one action — think dual-control on a wire transfer.)
{: .prompt-tip }

---

## Principle 3 — Defense in Depth

Never trust a **single** control to save you. **Defense in depth** means **layering** independent controls so that if an attacker bypasses one, the next still stops them. At the infrastructure level that's a **network firewall** *and* a **web application firewall (WAF)** *and* **in-application controls**. At the code level it means not relying on one check where two belong.

### Vulnerable: authentication without authorization

```js
// VULNERABLE: authenticated, but never authorized for THIS object
app.get("/api/users/:id", requireLogin, (req, res) => {
  const user = db.users.find(req.params.id);
  if (user) return res.json(user);     // any logged-in user reads any id -> IDOR
});
```

The app checks you're **logged in** (authentication) but never that you're **allowed to see this record** (authorization). Change the `:id` and you read everyone's profile — the **IDOR** from **[Part 8](/posts/appsec-devsecops-part-8-secure-coding-pitfalls/#mistake-2--authentication-vs-authorization-and-idor)**.

### Fixed: add the second layer

```js
// FIXED: authentication AND authorization — two layers, not one
app.get("/api/users/:id", requireLogin, (req, res) => {
  if (req.user.id !== req.params.id && !req.user.isAdmin)
    return res.status(403).send("Forbidden");   // the second gate
  return res.json(db.users.find(req.params.id));
});
```

```mermaid
flowchart LR
    REQ["Request"] --> L1["Layer 1: network firewall"]
    L1 --> L2["Layer 2: WAF"]
    L2 --> L3["Layer 3: authentication"]
    L3 --> L4["Layer 4: authorization (per object)"]
    L4 --> OK["Serve"]
    L1 -.->|"bypassed?"| L2
    L2 -.->|"bypassed?"| L3
    L3 -.->|"bypassed?"| L4
```

Defense in depth is why a single mistake shouldn't be fatal: authentication alone was one layer; authorization is the second that actually stops the IDOR.

---

## Principle 4 — Fail-Safe Defaults

When something goes wrong — an error, an exception, a state your logic never anticipated — the system must **default to denying** the request. This is **fail-safe defaults** (and its runtime sibling, *fail securely*): the **safe** outcome is the default, and access is granted only on an **explicit, successful** check. The opposite — **failing open** — is where bypasses are born, because a developer can't anticipate every path.

### Vulnerable: failing open

```python
# VULNERABLE: if the auth check errors, the code falls through to "allow"
def can_access(user, resource):
    try:
        return auth_service.check(user, resource)   # returns True/False
    except Exception:
        return True      # auth service down? -> let everyone in (fail OPEN)
```

If the auth service is down or throws, **everyone is admitted**. An attacker who can *cause* that error (or just waits for an outage) walks straight in.

### Fixed: deny by default

```python
# FIXED: any error or unknown state -> deny (fail SAFE)
def can_access(user, resource):
    try:
        return auth_service.check(user, resource)
    except Exception:
        log.error("auth check failed - denying by default")
        return False     # unknown state -> DENY
```

![Terminal: two requests to a protected endpoint while the auth service is unreachable — the fail-open build returns 200 OK and serves the data, while the fail-safe build logs the error and returns 403 Forbidden, denying by default](/assets/images/posts/appsec-devsecops/part-11-fail-safe.png)
_Same outage, two designs: the **fail-open** build serves the data with `200 OK` when the auth service is unreachable; the **fail-safe** build logs the failure and returns `403` — denying by default. The unknown state must resolve to "no", never "yes"._

> **Access denied is the default; access granted is the exception.** Build your checks so that *only* an explicit success opens the door — every other outcome (error, timeout, null, unexpected value) closes it.
{: .prompt-tip }

---

## Principle 5 — Open Design

**Never rely on the secrecy of your design** for security. Assume an attacker knows **exactly** how your system works — which auth scheme you use, how tokens are structured, where things live. Your security must survive that knowledge, resting on **secret keys and sound controls**, not on "they'll never figure it out". This is the opposite of **security through obscurity**: the secret is the *key*, never the *mechanism*.

### Vulnerable: a secret baked into the client

```js
// VULNERABLE: the "secret" ships to every visitor's browser
const API_KEY = "sk_live_9f2c1ae7b4d8";   // hardcoded in frontend JS, immutable
fetch("https://api.shop.local/pricing", { headers: { "x-api-key": API_KEY } });
```

The whole design leans on nobody looking at the frontend. But the frontend is **public** — anyone opens dev-tools, lifts the key, and uses it. The design's safety depended on a secret that was never actually secret.

### Fixed: assume it's known, defend anyway

Design so that **even if a secret leaks or the mechanism is known**, the damage is bounded:

- **Secret rotation** — keys change continuously, so a leaked value expires fast (also **[Part 8](/posts/appsec-devsecops-part-8-secure-coding-pitfalls/#mistake-3--secret-management)**).
- **Rate limiting** — cap requests per key/IP so an abused key or coupon can't be exploited at scale.
- **Extra gateway controls** — additional checks at the API gateway to blunt abuse, independent of any one secret.
- And keep secrets **server-side** in the first place — never shipped to the client.

```mermaid
flowchart LR
    ASSUME["Assume the attacker knows the design"] --> R["Rotate secrets"]
    ASSUME --> RL["Rate-limit per key/IP"]
    ASSUME --> GW["Gateway controls"]
    ASSUME --> SS["Keep secrets server-side"]
    R --> SAFE["Breach of one secret stays bounded"]
    RL --> SAFE
    GW --> SAFE
    SS --> SAFE
```

---

## The Five Principles at a Glance

| Principle | Rule | Vulnerable → Fixed |
| --- | --- | --- |
| **Least privilege** | grant only what's needed | `GRANT ALL` → `GRANT SELECT` |
| **Separation of duties** | maker ≠ checker | auto-deploy → PR + prod approval |
| **Defense in depth** | layer independent controls | authN only → authN **and** authZ |
| **Fail-safe defaults** | deny on error/unknown | fail open → fail **safe** (deny) |
| **Open design** | no security by obscurity | hardcoded key → rotation + rate-limit |

> **The fuller set.** Saltzer and Schroeder list more — **economy of mechanism** (keep it simple), **complete mediation** (check *every* access), **least common mechanism**, and **psychological acceptability** (security users will actually follow). The five above are the highest-leverage ones for application design, but the whole list is worth knowing.
{: .prompt-tip }

---

## Good Practice and Common Pitfalls

- **Design with breach assumed.** Least privilege and fail-safe defaults both start from "when this is compromised, what then?" — ask it for every component.
- **One mistake shouldn't be fatal.** That's the whole point of defense in depth — no single control carries the system.
- **Encode maker/checker in the pipeline**, not in a wiki. If one identity can ship to prod unreviewed, you don't have separation of duties.
- **Fail closed, always.** Audit every `try/except`, every default branch, every timeout path — make sure the failure case denies.
- **Never ship a secret to the client**, and assume every mechanism is public. Design so a known mechanism + a leaked key is survivable.
- **Apply them together.** These principles are multiplicative — the IDOR fix (defense in depth) plus least-privilege DB rights plus fail-safe defaults is far stronger than any one alone.

---

## Hands-On Practice

- Take a service you run and **tighten its privileges** to the minimum (DB grants, IAM role, API scopes); confirm it still works, then try an action it *shouldn't* be able to do and watch it get denied.
- Add a **maker/checker** gate to a repo: require review + a separate production approval, then try to self-approve and self-deploy.
- Find a place in your code that relies on **one** control and add a second independent layer (e.g. authZ behind authN).
- Audit a `try/except` or error path and make it **fail closed**; simulate the dependency being down and confirm you get a deny.
- Grep your frontend bundle for **secrets** (`grep -rE "sk_|api[_-]?key|token"`); if you find one, rotate it and move it server-side.

---

## Frequently Asked Questions

**What is the principle of least privilege?**  
Every user, service or process runs with the minimum access it needs — nothing more. The mindset is "assume this identity will be compromised": if a service only reads from the database, give it read-only rights so a breach of it can't write, drop or delete. You're limiting the blast radius, not trusting the account to behave.

**What does "fail-safe defaults" mean in code?**  
On any error, exception or unknown state, the system defaults to *denying* the request. Access is granted only on an explicit, successful check — every other outcome (error, timeout, null, unexpected value) closes the door. The opposite, failing *open* (e.g. "auth service down → let everyone in"), is where bypasses are born.

**How is defense in depth different from just adding more checks?**  
Defense in depth layers *independent* controls so a bypass of one still leaves another standing — network firewall, then WAF, then authentication, then per-object authorization. The point isn't volume of checks; it's that no single control carries the system, so one mistake isn't fatal.

**What is separation of duties?**  
Splitting a powerful action across roles so no single identity can both perform and approve it — the maker/checker pattern. A developer writes code (maker); a different reviewer approves it (checker); and even an approved change needs a separate production-release approval. Its stricter cousin, separation of privilege, requires two keys for one action.

**Isn't hiding how my system works a valid security layer?**  
No — that's security through obscurity, and open design rejects it. Assume the attacker knows exactly how your system works; security must rest on secret *keys* and sound controls, never on a secret *mechanism*. Design so that a known mechanism plus a leaked key is still survivable (rotation, rate limiting, server-side secrets).

---

## Related

- **[Part 9: Secure SDLC](/posts/appsec-devsecops-part-9-secure-sdlc/)** — where secure design sits as a lifecycle phase; this part fills in what it means.
- **[Part 8: Secure Coding — Five Mistakes](/posts/appsec-devsecops-part-8-secure-coding-pitfalls/#mistake-2--authentication-vs-authorization-and-idor)** — the IDOR that defense in depth and least privilege contain.
- **[Part 10: Secure CI/CD](/posts/appsec-devsecops-part-10-secure-cicd/#component-1--securing-scm-source-code-management)** — the protected-branch control that encodes separation of duties in the pipeline.
- **[Saltzer & Schroeder (1975)](https://www.cs.virginia.edu/~evans/cs551/saltzer/)** — the original paper these five principles come from.

---

## References

* [Saltzer & Schroeder (1975): The Protection of Information in Computer Systems](https://www.cs.virginia.edu/~evans/cs551/saltzer/)
* [OWASP: Security by Design Principles](https://owasp.org/www-project-developer-guide/draft/design/security_by_design_principles/)
* [OWASP Cheat Sheet: Secure Product Design](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Product_Design_Cheat_Sheet.html)
* [NIST SP 800-160 Vol. 1 — Systems Security Engineering (design principles)](https://csrc.nist.gov/pubs/sp/800/160/v1/r1/final)
* [OWASP: Least Privilege](https://owasp.org/www-community/Access_Control)
* [OWASP: Defense in Depth](https://owasp.org/www-community/controls/Defense_in_Depth)
* [OWASP: Fail Securely](https://owasp.org/www-community/Fail_securely)
* [CWE-636: Not Failing Securely ('Failing Open')](https://cwe.mitre.org/data/definitions/636.html)
* [OWASP A04:2021 — Insecure Design](https://owasp.org/Top10/A04_2021-Insecure_Design/)

---

Next up, the series moves from *designing* securely to *operating* securely — **security operations and monitoring**: detecting, responding to and learning from what happens once the software is live.
