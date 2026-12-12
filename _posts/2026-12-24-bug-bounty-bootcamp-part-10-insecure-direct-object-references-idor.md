---
mermaid: true
title: "Bug Bounty Bootcamp: Part 10 - Insecure Direct Object References (IDOR)"
date: 2026-12-24 09:00:00 +0200
categories: [Cyber Security, Web Security]
tags: [bug-bounty, bug-bounty-bootcamp, idor, broken-access-control, bola, api-security, web-security, vickie-li]
description: "The access-control bug that reads anyone's data. A study guide built from Chapter 10 of Vickie Li's Bug Bounty Bootcamp: what IDOR is, how to find it by tampering with object IDs, testing reads and writes, defeating unpredictable IDs, hunting IDOR in APIs and across HTTP methods, escalating to mass data exposure, and the fix — enforce object-level authorization server-side. Expanded with diagrams, extra sources and hands-on practice."
image:
  path: /assets/images/posts/bug-bounty-bootcamp/part-10-cover.png
  alt: "Bug Bounty Bootcamp Part 10 - Insecure Direct Object References (IDOR)"
series: "Bug Bounty Bootcamp"
toc: true
---

**Insecure Direct Object Reference (IDOR)** is deceptively simple and reliably lucrative: the app checks that you're *logged in*, but forgets to check that the record you asked for is *yours*. Change an ID in a request and you read — or modify — someone else's data. It's a form of broken access control (the API world calls it **BOLA**, Broken Object Level Authorization), and it tops real-world bug bounty payouts. This part covers how to find IDOR, defeat unpredictable IDs, hunt it in APIs and across HTTP methods, escalate to mass exposure, and fix it properly.

---

> **About this series.** I bought my own copy of *Bug Bounty Bootcamp* by Vickie Li (No Starch Press) and wrote these notes in my own words while studying it — a free, independent summary I'm sharing in the hope it helps someone getting into bug bounty. It is **not** a substitute for the book, which goes much deeper: if these notes help you, [buy a copy](https://nostarch.com/bug-bounty-bootcamp) and support the author. Everything here is for education and **authorized** testing only — test only systems you own or have explicit permission to test.
{: .prompt-info }

## Key Takeaways

- **IDOR** occurs when an app exposes a reference to an object (an ID) and performs the requested action **without verifying the caller owns or may access that object**.
- It's **broken access control** — the server authenticates the user but skips **object-level authorization**.
- Find it by **tampering with identifiers** (user IDs, order IDs, document IDs, filenames) and checking whether you receive another user's data.
- Test **reads and writes**: an IDOR that *edits* or *deletes* another user's object is more severe than one that only reads.
- **Unpredictable IDs (UUIDs) aren't a fix** — they're obscurity; look for leaks of those IDs elsewhere, and test anyway.
- Hunt across **HTTP methods and API versions**, and in nested/secondary parameters.
- **Escalate** sequential-ID IDOR to **mass data exposure** by enumeration.
- The fix: **enforce authorization on every object access, server-side**, keyed to the session — never trust the client-supplied ID alone.

---

## What is IDOR?

Applications reference objects — a user, an invoice, a message — by an identifier that often appears right in the request (`/api/orders/1024`, `?doc=55`, `user_id=42`). IDOR is when the server fetches and returns (or modifies) that object based on the identifier **without checking that the authenticated caller is allowed to touch it**.

```mermaid
flowchart LR
    U["Logged-in user A"] --> REQ["GET /api/invoice/1024<br/>(A's own invoice)"]
    REQ --> SW["Swap 1024 -> 1025"]
    SW --> SRV["Server: authenticated? yes.<br/>Owns 1025? (never checks)"]
    SRV --> LEAK["Returns B's invoice"]
```

The authentication check passes (you *are* a valid user); the **authorization** check — "is this object yours?" — is missing. That single omission is the whole bug.

---

## How do you find IDOR?

1. **Catalog object references.** With two test accounts (A and B), browse as A through Burp and note every request carrying an ID: path segments, query params, body fields, headers, cookies.
2. **Swap the reference.** Replace A's ID with B's (or increment/decrement a numeric one) while keeping A's session.
3. **Check the response.** If A's session returns B's data, it's an IDOR read. If it *modifies* B's object, it's an IDOR write — more severe.

```mermaid
flowchart TD
    A["Create accounts A and B"] --> N["Record B's object IDs"]
    N --> R["As A, request/modify B's ID"]
    R --> Q{"Did it work?"}
    Q -->|"Read B's data"| IDORR["IDOR (read) confirmed"]
    Q -->|"Changed B's object"| IDORW["IDOR (write) - higher severity"]
    Q -->|"403/empty"| M["Try other IDs, methods, params"]
    M --> R
```

> **Two accounts are mandatory.** The proof of IDOR is cross-user access: account A touching account B's object. A single-account "I changed the ID and still saw my own data" proves nothing. Set up A and B before you start.
{: .prompt-info }

---

## What if the IDs are unpredictable?

Some apps use UUIDs or long random tokens instead of sequential integers. That's **obscurity, not authorization** — the object is still unprotected; you just need to learn its ID. Ways to get it:

- **Leaks elsewhere** — other API responses, search results, autocomplete, exported files, emails, or shared links often expose other users' object IDs.
- **Lower-privilege endpoints** that return IDs you can then target on a higher-privilege one.
- **Predictable "random"** — timestamps, incrementing GUID fragments, or weak generators.
- **Reference via a different attribute** — username, email, or slug the app also accepts.

```mermaid
flowchart LR
    UUID["Object uses UUID"] --> SRC["Find the UUID: search,<br/>listings, exports, other APIs"]
    SRC --> USE["Use the leaked UUID in the<br/>target request as another user"]
    USE --> CONF["Access granted -> IDOR despite 'random' IDs"]
```

> **Don't skip UUID endpoints.** A UUID only slows enumeration; if the server still doesn't check ownership, a single leaked ID is a full IDOR. Programs that treat "unguessable ID" as the only control are exactly where this pays.
{: .prompt-tip }

---

## Where else does IDOR hide?

- **HTTP methods.** A `GET /resource/1` might be protected while `PUT`/`DELETE /resource/1`, or a different verb, isn't. Try them all.
- **API versions / parallel endpoints.** `/api/v1/` may lack a check present in `/api/v2/` (or vice-versa); mobile and web backends can differ.
- **Nested and secondary parameters.** IDs buried in JSON (`{"account":{"id":7}}`), in arrays, in a second parameter, or base64/encoded.
- **Blind / write-only IDOR.** You may not see the response, but the action still happens (deleting or editing another user's object). Confirm via side effects.
- **Mass assignment overlap.** Adding an `owner_id`/`user_id` field to a create/update request to assign objects to others.

---

## How do you escalate IDOR?

Severity scales with **breadth** and **action**.

```mermaid
flowchart LR
    ONE["Single-object read"] --> ENUM["Enumerate sequential IDs"]
    ENUM --> MASS["Mass data exposure (all users)"]
    ONE --> WRITE["Write/delete another user's object"]
    WRITE --> TAKE["Modify auth fields -> takeover"]
    MASS --> PII["PII / financial / health records"]
```

- **Enumerate** sequential IDs to turn one record into *every* record — mass exposure of PII, financial or health data is critical.
- **Prefer write over read** where possible: editing another user's email/password-reset fields, roles, or payment details can mean takeover.
- **Quantify impact** in the report: what data, how many users, and whether it's read or write.

> **Enumerate responsibly.** To prove mass exposure you only need a small, clearly non-exhaustive sample (a handful of IDs that aren't yours), not a full dump of real users' data. Pull the minimum to demonstrate the pattern, then stop.
{: .prompt-warning }

---

## How is IDOR prevented?

```mermaid
flowchart TD
    REQ["Request for object by ID"] --> AUTHN["Authenticate user (session)"]
    AUTHN --> AUTHZ["Authorize: does THIS user<br/>own / may access THIS object?"]
    AUTHZ -->|"No"| DENY["404 / 403 - no action"]
    AUTHZ -->|"Yes"| OK["Perform action"]
```

- **Enforce object-level authorization on every access**, server-side, keyed to the authenticated session — not just "is logged in."
- **Scope queries to the user** — `WHERE owner_id = :current_user` — so a foreign ID simply returns nothing.
- **Don't rely on unpredictable IDs** as the control; treat them as a minor defense-in-depth measure only.
- **Centralize access checks** so new endpoints inherit them, and cover **every method and API version** consistently.

---

## Tools of the Trade

| Tool | Role |
| --- | --- |
| **Burp — Autorize** | The IDOR workhorse: replays every request as a 2nd user and flags where access isn't enforced |
| **Burp — Auth Analyzer** | Same idea; multi-session comparison |
| **Burp Repeater / Intruder** | Swap and enumerate IDs; number payloads for sequential IDs |
| **ffuf** | Enumerate numeric/known IDs against an endpoint |
| **arjun / x8** | Find hidden ID-bearing parameters |
| **jq / grep** | Pull object IDs that leak in other responses (for UUID cases) |

```mermaid
flowchart LR
    A["Log 2 sessions: A (low) + B (victim)"] --> AZ["Burp Autorize: A replays B's requests"]
    AZ --> FLAG{"Autorize: 'Bypassed!'?"}
    FLAG -->|"Yes"| VERIFY["Manually confirm cross-user read/write"]
    FLAG -->|"No"| HUNT["Try methods/versions, nested IDs, leaked UUIDs"]
    HUNT --> AZ
    VERIFY --> SCALE["ffuf enumerate IDs (small sample) -> mass exposure"]
```

> **Set up Autorize once, catch IDOR everywhere.** Give Burp Autorize the low-privilege session's cookies, then browse the app normally as the victim. Every request is silently replayed with the attacker's session and marked *Bypassed / Enforced / Is enforced???* — turning IDOR hunting from manual ID-swapping into passive coverage.
{: .prompt-tip }

---

## Command & Payload Cheat Sheet

Manual swap in Repeater (keep A's session, request B's object):

```http
GET /api/orders/2048 HTTP/1.1
Host: target.com
Cookie: session=<A's session>        # A asking for B's order 2048
```

Enumerate sequential IDs with ffuf (small, non-destructive sample to prove scale):

```bash
ffuf -u 'https://target.com/api/orders/FUZZ' \
  -H 'Cookie: session=<A session>' \
  -w <(seq 2040 2060) -mc 200 -o idor.json
```

Check the non-obvious hiding spots:

```bash
# Try other verbs on a "protected" object
for m in GET POST PUT PATCH DELETE; do
  curl -s -X $m -H "Cookie: session=<A>" https://target.com/api/orders/2048 -o /dev/null -w "$m %{http_code}\n"
done

# Legacy/parallel API versions often lack the check
curl -s -H "Cookie: session=<A>" https://target.com/api/v1/orders/2048
```

For UUID-based objects, harvest the IDs that leak elsewhere, then reuse cross-user:

```bash
# IDs often appear in listings, search, exports, notifications
curl -s -H "Cookie: session=<A>" https://target.com/api/search?q=a | jq -r '..|.id? // empty' | sort -u
```

Mass-assignment cousin — assign an object to another user on create/update:

```http
POST /api/documents HTTP/1.1
Content-Type: application/json
Cookie: session=<A>

{"title":"x","owner_id":<victim-user-id>}
```

---

## Good Practice and Common Pitfalls

- **Always use two accounts** and keep their IDs noted — cross-user proof is the finding.
- **Test writes, not just reads** — a modify/delete IDOR is far more severe and more likely to pay.
- **Don't dismiss UUID endpoints** — hunt for where those IDs leak, then test ownership.
- **Sweep methods and versions** — the same object often has an unprotected verb or legacy route.
- **Watch for blind IDOR** — confirm via side effects when you can't see the response.
- **Sample, don't dump** — prove mass exposure with a few non-owned IDs; never exfiltrate real users' data wholesale.

---

## Hands-On Practice

- Complete PortSwigger Academy **access control / IDOR** labs covering direct references, user-ID tampering, and unpredictable IDs.
- With two accounts, find a read IDOR on an invoice/order endpoint and a write IDOR on a profile-update endpoint.
- Take a UUID-based endpoint and locate where the UUID leaks (listing, export, another API), then use it cross-user.
- Demonstrate (with a tiny sample) how sequential IDs allow enumeration toward mass exposure.
- Patch a lab endpoint to scope the query to the current user and verify foreign IDs now return 404.

---

## Frequently Asked Questions

**What's the difference between IDOR and broken access control?**  
IDOR is a specific, common form of broken access control. Broken access control is the umbrella — any case where the app fails to enforce what an authenticated (or anonymous) user is allowed to do. IDOR narrows that to object access: the app exposes an object reference (an ID) and acts on it without checking the caller owns or may access that object. In API terms it's called BOLA, Broken Object Level Authorization.

**Does using UUIDs or random IDs prevent IDOR?**  
No — it only makes guessing harder. If the server still doesn't verify ownership, the object is unprotected; you just need the ID, which these apps routinely leak in listings, exports, other API responses, shared links, or emails. Treat unpredictable IDs as weak defense-in-depth at most. The real fix is a server-side authorization check on every object access.

**Why do I need two accounts to test IDOR?**  
Because the finding is cross-user access. Changing an ID and still seeing *your own* data proves nothing. You need a second identity (account B) whose object IDs you know, so you can show account A reading or modifying account B's objects. That demonstration — A touching B's data with A's session — is what makes the report credible and reproducible.

**Where do people miss IDOR?**  
In non-obvious places: alternate HTTP methods (a protected GET but an open PUT/DELETE), legacy or parallel API versions, mobile backends, IDs nested deep in JSON or arrays, encoded identifiers, and "blind" write actions where you don't see a response but the change still happens. Mass-assignment fields like `owner_id` on create/update endpoints are a close cousin worth testing too.

**How do I prove impact without harming real users?**  
Demonstrate the pattern with the minimum evidence: access a small number of objects that clearly aren't yours (ideally your own second account plus a couple of adjacent IDs), and describe how sequential or leaked IDs would scale to all users. Never dump the full dataset or exfiltrate real PII. A clear, small proof plus an impact description is both safer and more persuasive than a mass download.

---

## Related

- **[Part 9: Cross-Site Request Forgery](/posts/bug-bounty-bootcamp-part-9-cross-site-request-forgery-csrf/)** — the previous access-control bug, about forging requests.
- **[Part 17: Application Logic Errors and Broken Access Control](/posts/bug-bounty-bootcamp-part-17-application-logic-errors-and-broken-access-control/)** — the broader access-control and logic family IDOR belongs to.
- **[Part 24: API Hacking](/posts/bug-bounty-bootcamp-part-24-api-hacking/)** — where IDOR/BOLA is the number-one API risk.

---

## References

* [Bug Bounty Bootcamp — Vickie Li (No Starch Press)](https://nostarch.com/bug-bounty-bootcamp) — the book this series is built from.
* [OWASP WSTG — Testing for IDOR](https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/05-Authorization_Testing/04-Testing_for_Insecure_Direct_Object_References)
* [PayloadsAllTheThings — Insecure Direct Object References](https://github.com/swisskyrepo/PayloadsAllTheThings/tree/master/Insecure%20Direct%20Object%20References)
* [PortSwigger — access control labs](https://portswigger.net/web-security/all-labs#access-control-vulnerabilities) — practice IDOR/BOLA.
* [HackerOne Hacktivity](https://hackerone.com/hacktivity) — IDOR is one of the most-reported, best-paying classes here.
* [OWASP — Insecure Direct Object Reference Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html)
* [OWASP API Security Top 10 — API1:2023 Broken Object Level Authorization](https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/)
* [PortSwigger — Access control vulnerabilities and IDOR](https://portswigger.net/web-security/access-control/idor)
* [CWE-639: Authorization Bypass Through User-Controlled Key](https://cwe.mitre.org/data/definitions/639.html)

---

IDOR abuses missing checks on *data you reference*. The next bug injects into the *query* that fetches it: **SQL Injection**, where attacker input becomes part of the database command itself.
