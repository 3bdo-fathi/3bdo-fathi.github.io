---
mermaid: true
title: "Application Security & DevSecOps: Part 8 - Secure Coding: Five Mistakes a Developer Must Not Make"
date: 2026-10-14 09:00:00 +0200
categories: [Cyber Security, Application Security]
tags: [appsec, devsecops, secure-coding, input-validation, sql-injection, idor, broken-access-control, secret-management, error-handling, security-misconfiguration, owasp-top-10, application-security]
description: "The five secure-coding mistakes a developer must not make, each as a vulnerable snippet and a real fix: missing input validation (and why front-end checks are never enough), the authentication-vs-authorization gap that produces IDOR, hardcoded secrets and how secret managers plus key rotation stop account takeover, verbose error handling that leaks your stack to attackers, and insecure defaults like admin/admin — mapped to the OWASP Top 10 so you know exactly which risk each one is."
image:
  path: /assets/images/posts/appsec-devsecops/part-8-cover.png
  alt: "Application Security & DevSecOps Part 8 - Secure Coding: Five Mistakes a Developer Must Not Make"
series: "Application Security & DevSecOps"
part: 8
toc: true
---

The tools in Part 7 catch a lot — but most vulnerabilities start as a **choice the developer made at the keyboard**. This part is the other side of secure code review: the **five mistakes** that account for a huge share of real-world breaches, each shown as a **vulnerable snippet** and a **working fix**. We cover **input validation**, the **authentication-vs-authorization** gap that creates **IDOR**, **secret management**, **error handling and logging**, and **insecure defaults** — and map each one to the **OWASP Top 10** so you always know which named risk you're defending against.

---

## Key Takeaways

- **Five recurring secure-coding mistakes** cause a disproportionate share of breaches: missing **input validation**, broken **authN/authZ**, **hardcoded secrets**, leaky **error handling**, and **insecure defaults**.
- **Never trust input.** Any data crossing a **trust boundary** — browser, mobile app, API, even another internal service — is untrusted until validated. **Front-end validation is not security**; the back end must validate too.
- **Authentication ≠ authorization.** AuthN proves *who you are*; authZ decides *what you may do*. Skipping the per-object authZ check produces **IDOR** (horizontal and vertical).
- **Secrets never belong in code.** A leaked credential isn't a "hack" — the attacker just *logs in*. Use a **secret manager**, environment config, and **key rotation**.
- **Errors help you, not the attacker.** A raw **stack trace** in a production response leaks your framework, server and internals. Return a generic message + code to the user; log the detail securely (no secrets/PII, use correlation IDs).
- **Change the defaults.** `admin/admin`, public read buckets, permissive CORS — insecure out-of-the-box settings are free wins for an attacker. Disable what you don't use; harden what you keep.
- Each maps to a named **OWASP Top 10 (2021)** risk — so these aren't abstract "best practices", they're the most-exploited categories on the internet.

---

## The Five Mistakes at a Glance

Every one of these is something a developer *does* (or forgets) while writing a feature — and every one has a name in the **OWASP Top 10 2021**:

| # | Mistake | Classic result | OWASP Top 10 (2021) |
| :-: | --- | --- | --- |
| 1 | No / weak **input validation** | SQLi, command injection, XSS | **A03: Injection** |
| 2 | **AuthN/authZ** confusion | IDOR, privilege escalation | **A01: Broken Access Control** |
| 3 | **Hardcoded secrets** | Account takeover, cloud/API abuse | **A02: Cryptographic Failures** / **A07** |
| 4 | Leaky **error handling / logging** | Info disclosure, no forensic trail | **A09: Logging & Monitoring Failures** |
| 5 | **Insecure defaults** | Default creds, public access | **A05: Security Misconfiguration** |

```mermaid
flowchart TD
    DEV["A developer writing a feature"] --> M1["1 - Input validation"]
    DEV --> M2["2 - AuthN vs AuthZ"]
    DEV --> M3["3 - Secret management"]
    DEV --> M4["4 - Error handling and logging"]
    DEV --> M5["5 - Insecure defaults"]
    M1 --> A03["A03 Injection"]
    M2 --> A01["A01 Broken Access Control"]
    M3 --> A02["A02 Cryptographic Failures"]
    M4 --> A09["A09 Logging and Monitoring"]
    M5 --> A05["A05 Security Misconfiguration"]
```

---

## Mistake 1 — Missing Input Validation

The single entry point an attacker loves most is **your input**. Any value that reaches the back end — a form field, a URL parameter, an HTTP header, an uploaded file, a JSON body, an API call from another service — is the **front door** to every injection class. The rule is absolute:

> **Treat all input as untrusted until you've validated it** — no matter where it came from.
{: .prompt-warning }

### Trust boundaries

A **trust boundary** is the line between a component you control and anything you don't. The mistake developers make is assuming that *because the caller is "internal", its data is safe*. It isn't. If two web services talk to each other, there is a trust boundary between them — and if one gets compromised (a breached host, a poisoned dependency, a confused-deputy call), it will send your endpoint hostile data. **Validate at every boundary**, not just the public edge.

```mermaid
flowchart LR
    U["Browser / Mobile / API / other service"] -->|crosses trust boundary| V{"Validate on<br/>the server?"}
    V -->|"no"| SINK["SQL / shell / file / template"]
    SINK --> VULN["SQLi, command injection,<br/>path traversal, SSTI, RCE"]
    V -->|"yes - whitelist + parameterise"| OK["Request handled safely"]
```

### Why front-end validation is *not* security

A huge, common error: the developer adds JavaScript so the field "only accepts numbers", and calls it validated. But client-side checks run **in the attacker's browser**, which they fully control. With an intercepting proxy like **Burp Suite**, they talk to your back end directly and the front-end rule is simply **not there**.

Front-end validation is still worth doing — it gives honest users instant feedback and stops accidental errors — but it is a **UX feature, not a security control**. Security validation **must** happen server-side, on **every layer**.

### Attack scenarios

Missing input validation is the root of a whole family: **SQL injection**, **command injection** (run commands on the host), **path traversal / arbitrary file read**, **unrestricted file upload** (drop a web-shell / malware loader), **SSTI** and **XSS**. One missing check, many doors.

### Vulnerable code

A simple search feature concatenates user input straight into a SQL query:

```python
# VULNERABLE: user input flows straight into the SQL string
@app.route("/search")
def search():
    query = request.args["name"]        # e.g. ?name=John  (untrusted)
    sql = "SELECT * FROM users WHERE name = '" + query + "'"
    return db.execute(sql).fetchall()   # ?name=' OR '1'='1  -> dumps the table
```

Send `?name=' OR '1'='1` and the `WHERE` clause is always true — the whole table comes back. That's **SQL injection**, straight out of **A03**.

### The fix — and a correction

The lecture fixes this with a **whitelist / allow-list**: only accept input that matches an expected character range, else return `400`. That input validation is good defence-in-depth — but on its own it is **not** the strongest fix, and a clever payload can sometimes live inside an "allowed" character set.

**The real fix for injection is a parameterised query (prepared statement)**: the data never becomes part of the SQL text, so it can't change the query's structure — no matter what characters it contains. Do **both**: validate *and* parameterise.

```python
# FIXED: validate (allow-list) AND parameterise (the real defence)
import re

def search():
    name = request.args.get("name", "")
    if not re.fullmatch(r"[A-Za-z0-9 ._-]{1,40}", name):   # 1) allow-list
        return "Invalid input", 400
    # 2) parameterised query: `name` is DATA, never part of the SQL text
    return db.execute(
        "SELECT * FROM users WHERE name = ?", (name,)
    ).fetchall()
```

> **Order of defence:** parameterise/encode at the sink (prevents the vulnerability class), then validate at the edge (shrinks the attack surface and catches nonsense early). Validation alone, without safe sink handling, is the mistake that keeps injection alive.
{: .prompt-tip }

---

## Mistake 2 — Authentication vs Authorization (and IDOR)

These two words get blurred constantly, and the blur *is* the bug.

- **Authentication (authN)** — *who are you?* Proving identity: you logged in, your session/token is valid, you exist in the user store.
- **Authorization (authZ)** — *what are you allowed to do?* Given that you're a known user, may you read **this** record, call **this** admin function, touch **this** object?

The classic failure: the app authenticates you correctly, then **forgets to authorize the specific action**. You're a valid user — so the server hands you whatever you ask for, including things that belong to **someone else**.

```mermaid
flowchart LR
    REQ["Request with valid session"] --> AUTHN{"AuthN:<br/>are you logged in?"}
    AUTHN -->|"no"| L["401 - log in"]
    AUTHN -->|"yes"| AUTHZ{"AuthZ:<br/>may YOU touch THIS object?"}
    AUTHZ -->|"no"| F["403 - forbidden"]
    AUTHZ -->|"yes"| OK["Return the object"]
```

### IDOR: the signature flaw

**IDOR — Insecure Direct Object Reference** is broken access control in its purest form. The app exposes a direct handle to an object (an ID in the URL), and lets you swap it for one you shouldn't reach:

- **Horizontal escalation** — reach another *user's* data at your own privilege level (read user `2`'s profile while logged in as user `1`).
- **Vertical escalation** — reach *higher-privilege* actions (call an admin-only function as a normal user), leading to **data leakage** or worse.

### Vulnerable code

```python
# VULNERABLE: fetches whatever id is in the URL, no ownership check
@app.route("/api/users/<int:user_id>")
def get_user(user_id):
    return db.users.find_one(id=user_id)   # /api/users/2 returns user 2 to anyone
```

Change `1` to `2`, `3`, `4`… and you walk the entire user table. Nothing checks that the **logged-in** user is allowed to see **that** record.

### The fix — and the stronger pattern

The lecture adds an **authorization check**: compare the authenticated user's ID with the requested ID, and allow it only if they match **or** the caller is an admin — otherwise `403`.

```python
# FIXED (lecture): explicit authorization check after authentication
@app.route("/api/users/<int:user_id>")
@login_required
def get_user(user_id):
    if current_user.id != user_id and not current_user.is_admin:
        return "Forbidden", 403          # not your record, not an admin
    return db.users.find_one(id=user_id)
```

That works. The **even safer pattern** is to never trust the client-supplied ID for ownership at all — **scope the query to the authenticated identity** so an unauthorised object is simply unreachable:

```python
# STRONGER: the query itself can only ever return the caller's data
@app.route("/api/me")
@login_required
def get_me():
    return db.users.find_one(id=current_user.id)   # id comes from the session, not the URL
```

> **Rule of thumb:** derive *who* from the **session/token**, never from a request parameter. Enforce authorization **server-side, on every object, every time** — centralise it so no new endpoint can forget it. (This is OWASP **A01: Broken Access Control**, the #1 risk for a reason.)
{: .prompt-tip }

![Terminal: curl requesting /api/users/1 returns the attacker's own record, then /api/users/2 leaks another user's full profile and password hash; after the authorization fix the same request returns 403 Forbidden](/assets/images/posts/appsec-devsecops/part-8-idor.png)
_IDOR in one screen: before the fix, incrementing the ID from `1` to `2` hands back another user's email and password hash. After scoping the query to the authenticated session, the same request returns **403 Forbidden**._

---

## Mistake 3 — Secret Management

A **secret** is not configuration. Config is the port you listen on; a **secret** is a credential that must never be seen by a user: a database password, an API key, a signing key, a cloud access token. The mistake is putting those **in the code** (or a committed `.env`, or a config file in the repo).

Why it's so dangerous: a leaked secret isn't an "application hack" at all — the attacker doesn't exploit a bug, they **just log in** with your credentials and are indistinguishable from a legitimate client.

### Attack scenarios

- **Account / system takeover** — hardcoded admin credentials found by reading the source (a public repo, a leaked build, a decompiled app).
- **Cloud abuse** — a leaked cloud key lets the attacker spin up resources, read storage, pivot across the account.
- **API abuse** — a leaked third-party token (payments, email, an LLM/GPT key) gets used — and billed — as you.
- **Supply-chain compromise** — a leaked package-registry or CI token lets an attacker publish a malicious version that *everyone downstream* installs.

```mermaid
flowchart LR
    CODE["Secret hardcoded in source"] --> LEAK["Source leaks:<br/>public repo, build, decompiled app"]
    LEAK --> USE["Attacker simply authenticates"]
    USE --> ATO["Account takeover"]
    USE --> CLOUD["Cloud resource abuse"]
    USE --> API["Third-party API abuse (billed to you)"]
    USE --> SUPPLY["Supply-chain: publish malicious package"]
```

### Vulnerable code

```python
# VULNERABLE: credentials baked into the source
DB_PASSWORD = "S3cr3t-prod-pw!"                     # anyone who reads the code owns the DB
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG..."  # anyone who reads it owns the cloud account
```

### The fix

1. **Use a secret manager** — a dedicated, access-controlled store your app reads at runtime over a secure channel. **AWS Secrets Manager**, **Azure Key Vault**, **HashiCorp Vault**, **GCP Secret Manager**. Secrets live there, not in Git.
2. **Inject via environment / config at deploy time** — the app reads from the environment, which is populated from the secret manager. Keep **separate credentials per environment** (dev, UAT, prod) so a leak in one doesn't unlock production.
3. **Rotate keys** — have a mechanism that periodically changes secrets. If one leaks, the next rotation makes the stolen value useless. Rotation turns a permanent compromise into a time-boxed one.

```python
# FIXED: read the secret at runtime from the environment / secret manager
import os
DB_PASSWORD = os.environ["DB_PASSWORD"]        # populated by Vault / Secrets Manager at deploy
# never committed, different per environment, rotated on a schedule
```

> **Defence in depth:** add **secret scanning** to the pipeline (Gitleaks, TruffleHog) so a hardcoded key is caught *before* it merges — exactly the trap covered in **[Part 5](/posts/appsec-devsecops-part-5-pipeline-version-control/#the-secret-in-history-trap)**. And remember: once a secret has been committed, **rotate it** — deleting it in a later commit does **not** remove it from history.
{: .prompt-warning }

![Terminal: a secret scanner flagging a hardcoded AWS secret key and a production database password in the source, with file names and line numbers, failing the pipeline](/assets/images/posts/appsec-devsecops/part-8-secret-scan.png)
_A pipeline secret scan catches what a code review might miss: a hardcoded AWS key and a production DB password, pinned to file and line. The build fails before the secret ever reaches `main` — and the leaked values still have to be **rotated**._

---

## Mistake 4 — Error Handling and Logging

Errors are a gift to **you** — and, handled carelessly, a gift to the **attacker**. A raw **stack trace** returned in an HTTP response tells an attacker exactly what they need for the next move: your **framework and version**, your **web/app server**, file paths, library versions, even fragments of queries. Fingerprint complete, they now pick **version-specific exploits**.

The underlying mistake is shipping **debug-mode behaviour to production**. Returning the full trace is fine (and useful) in UAT; in production it's **information disclosure** — OWASP **A09**, and a feeder for every other attack.

### Vulnerable code

```python
# VULNERABLE: hands the full stack trace to the user
@app.errorhandler(Exception)
def on_error(e):
    return traceback.format_exc(), 500     # framework, paths, versions, query fragments... all leaked
```

### The fix

Split what the **user** sees from what **you** record:

- **To the user:** a generic message and a **status code** (and optionally a **correlation ID** they can quote to support). Nothing about internals.
- **To your logs:** the full detail — server-side, in a store only authorised people can read.

```python
# FIXED: generic response out, rich detail in a secure server-side log
@app.errorhandler(Exception)
def on_error(e):
    correlation_id = uuid4().hex
    log.error("unhandled error", exc_info=e, extra={"cid": correlation_id})  # full detail, server-side
    return {"error": "Something went wrong", "id": correlation_id}, 500       # safe for the user
```

### Logging done right

Logging is half the control. Do it — but **never log secrets or PII**:

- **No passwords, tokens, API keys, or PII** in logs (they become a second breach when the logs leak).
- **Mask / redact** sensitive fields before they're written.
- Use **correlation IDs** to trace a request across services without logging the sensitive payload.
- **Restrict log access** — only authorised people/systems read them.

> **Two failures hide here.** Logging *too much* (secrets/PII in the log) is a data-exposure bug. Logging *too little* (no record of auth failures, access-control denials, admin actions) is the **A09** monitoring failure — you can't detect or investigate an attack you never recorded. Aim for the middle: rich, structured, secret-free logs.
{: .prompt-tip }

---

## Mistake 5 — Insecure Defaults

Software ships with **default settings**, and attackers know every one of them. Leaving them as-is — because "it's an internal app" or "I'll change it later" — is **A05: Security Misconfiguration**, one of the most common ways systems fall.

### What it looks like

- **Default credentials** — the installer created `admin / admin` (or a vendor default) and nobody changed it. This is the first thing any scanner tries.
- **Permissive access settings** — a storage bucket left at `public-read: true`, a database with no auth, a `CORS: *` that trusts every origin, a debug endpoint left enabled.
- **Unneeded features on** — sample apps, admin consoles, directory listing, verbose banners — every one is extra attack surface.

### Attack scenarios

**Data exposure** (read a public bucket), **unauthorised write** (a world-writable store lets an attacker plant content), **resource takeover**, and **cross-origin attacks** from an over-broad CORS policy. All of it from settings that came *in the box*.

```mermaid
flowchart TD
    INSTALL["Ship with defaults"] --> D1["admin / admin"]
    INSTALL --> D2["bucket public-read = true"]
    INSTALL --> D3["CORS: * (any origin)"]
    INSTALL --> D4["debug / sample apps enabled"]
    D1 --> OWN["Trivial admin login"]
    D2 --> LEAK["Data exposure / unauthorised write"]
    D3 --> XORIGIN["Cross-origin data theft"]
    D4 --> SURFACE["Extra attack surface"]
```

### The fix

- **Change every default credential** before anything is reachable — no exceptions for "internal".
- **Harden configuration:** least privilege on storage and services, explicit CORS allow-lists (never `*` with credentials), auth required everywhere.
- **Disable what you don't use** — turn off sample apps, admin consoles, directory listing, debug flags, unused ports and features.
- **Make it repeatable:** bake the hardened configuration into your **infrastructure-as-code** and verify it with an **IaC scanner** in the pipeline, so a secure baseline is applied every time instead of by memory.

> **Minimise, then harden.** Every feature you don't need is attack surface you don't have to defend. Start from "off and locked down", enable only what the app requires, and keep the hardened baseline in code — not in a runbook someone forgets.
{: .prompt-tip }

---

## Putting It Together: a Secure-Coding Checklist

A quick pass to run on any feature — or any **code review** (the Part 7 hand-off into reviewing code by hand):

- **Input:** every value from outside is validated server-side (allow-list) **and** handled safely at the sink (parameterised queries, output encoding, safe file handling). Front-end checks don't count.
- **AuthN/authZ:** identity comes from the session/token; **every object access is authorised** server-side; try to IDOR your own endpoints by swapping IDs.
- **Secrets:** nothing sensitive in code or the repo; secret manager + per-environment config + rotation; secret scanning in CI.
- **Errors/logs:** generic errors to users, rich detail to secure logs, **no secrets/PII logged**, security-relevant events *are* logged.
- **Defaults:** no default credentials, least-privilege config, unused features off, hardened baseline in IaC and scanned.

```mermaid
flowchart LR
    F["New feature / PR"] --> C1["Input validated + sink safe?"]
    C1 --> C2["Every object access authorised?"]
    C2 --> C3["No secrets in code?"]
    C3 --> C4["Errors safe, security events logged?"]
    C4 --> C5["Defaults changed + hardened?"]
    C5 --> SHIP["Ship"]
```

---

## Hands-On Practice

- Take a deliberately vulnerable app (**OWASP Juice Shop** or **DVWA**) and find one instance of **each** of the five mistakes above; then write the fix.
- **IDOR drill:** log in as one user, capture a request with an object ID, and increment it. If you see someone else's data, you've reproduced **A01** — now scope the query to the session and watch it turn into `403`.
- Run **Gitleaks** or **TruffleHog** over a repo (yours or a sample) and see what hardcoded secrets fall out — then move one into an environment variable.
- Flip a framework from **debug** to **production** mode, trigger an exception, and compare the two responses — the stack trace vs. the generic message.
- Map your findings to the **OWASP Top 10 2021** categories in the table above, so each bug has a name.

---

## Frequently Asked Questions

**Isn't front-end validation enough if it already blocks bad input?**  
No. Client-side checks run in the attacker's browser, which they fully control — with a proxy like Burp they talk to your back end directly and the front-end rule simply isn't there. Front-end validation is a UX feature; security validation must happen server-side, on every layer.

**What actually stops SQL injection — a whitelist or a prepared statement?**  
The parameterised query (prepared statement) is the real fix: the data never becomes part of the SQL text, so it can't change the query's structure whatever characters it contains. An allow-list is good defence-in-depth that shrinks the attack surface, but on its own it isn't enough. Do both — parameterise at the sink, validate at the edge.

**What's the difference between authentication and authorization?**  
Authentication proves *who you are* (you logged in, your token is valid); authorization decides *what you may do* (may you read this specific record?). The classic bug is authenticating correctly then forgetting to authorize the specific action — which produces IDOR. Derive identity from the session, and authorize every object access server-side.

**If I delete a hardcoded secret in a later commit, am I safe?**  
No — Git keeps it in history, so you must **rotate** the secret (change the password / revoke the key), not just delete it. A leaked secret isn't an exploit; the attacker simply logs in with it. Use a secret manager, per-environment config, rotation, and secret scanning in CI. See [Part 5](/posts/appsec-devsecops-part-5-pipeline-version-control/#the-secret-in-history-trap).

**Why is returning a stack trace to the user a vulnerability?**  
A raw stack trace leaks your framework and version, server, file paths and library versions — a complete fingerprint that lets an attacker pick version-specific exploits. That's information disclosure (A09). Return a generic message plus a correlation ID to the user, and log the full detail server-side where only authorized people can read it.

---

## Related

- **[Part 7: Testing and Security Testing](/posts/appsec-devsecops-part-7-testing-security-testing/)** — the tools (SAST/DAST/IAST) that catch these mistakes automatically before review.
- **[Part 9: Secure SDLC](/posts/appsec-devsecops-part-9-secure-sdlc/)** — turning these per-feature habits into an organisation-wide process across every lifecycle phase.
- **[Part 5: Version Control and Secret Scanning](/posts/appsec-devsecops-part-5-pipeline-version-control/#the-secret-in-history-trap)** — why a deleted secret is still in history, and how to purge and rotate it.
- **[OWASP Top 10 (2021)](https://owasp.org/Top10/)** — the named risk categories each of these five mistakes maps to.

---

## References

* [OWASP Top 10 (2021)](https://owasp.org/Top10/)
* [OWASP A03:2021 — Injection](https://owasp.org/Top10/A03_2021-Injection/)
* [OWASP A01:2021 — Broken Access Control](https://owasp.org/Top10/A01_2021-Broken_Access_Control/)
* [OWASP A05:2021 — Security Misconfiguration](https://owasp.org/Top10/A05_2021-Security_Misconfiguration/)
* [OWASP A09:2021 — Security Logging and Monitoring Failures](https://owasp.org/Top10/A09_2021-Security_Logging_and_Monitoring_Failures/)
* [OWASP Cheat Sheet: Input Validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)
* [OWASP Cheat Sheet: SQL Injection Prevention (parameterised queries)](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
* [OWASP Cheat Sheet: Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
* [OWASP Cheat Sheet: Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
* [OWASP Cheat Sheet: Error Handling](https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html)
* [OWASP Cheat Sheet: Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
* [NIST SP 800-218 (SSDF): Produce Well-Secured Software](https://csrc.nist.gov/pubs/sp/800/218/final)

---

Next up, **[Part 9: Secure SDLC](/posts/appsec-devsecops-part-9-secure-sdlc/)** turns these per-feature habits into an organisation-wide process — injecting security into *every* phase of the software life cycle: secure requirements and data classification, secure design and threat modeling, secure coding and code review, secure testing, and secure deployment.
