---
mermaid: true
title: "Bug Bounty Bootcamp: Part 24 - API Hacking"
date: 2027-01-07 09:00:00 +0200
categories: [Cyber Security, Web Security]
tags: [bug-bounty, bug-bounty-bootcamp, api-security, rest, graphql, bola, owasp-api-top-10, vickie-li]
description: "Testing the layer behind every app. A study guide built from Chapter 24 of Vickie Li's Bug Bounty Bootcamp: what APIs are, REST vs GraphQL, discovering endpoints and documentation, API authentication (keys, JWT, OAuth), the OWASP API Top 10 with BOLA/BFLA at the center, GraphQL-specific attacks (introspection, batching, nested queries), mass assignment and excessive data exposure, and the defenses. Expanded with diagrams, extra sources and hands-on practice."
image:
  path: /assets/images/posts/bug-bounty-bootcamp/part-24-cover.png
  alt: "Bug Bounty Bootcamp Part 24 - API Hacking"
series: "Bug Bounty Bootcamp"
toc: true
---

Behind every modern web and mobile app is an **API** — the HTTP interface the frontend actually talks to. APIs are where the data lives and where access control is (or isn't) enforced, which makes them some of the richest bug-bounty territory. This part covers what APIs are, REST versus GraphQL, how to discover endpoints and docs, API authentication, the **OWASP API Security Top 10** with **BOLA/BFLA** at its center, GraphQL-specific attacks, and the defenses — building on IDOR (Part 10), access control (Part 17), and SSO (Part 20).

---

> **About this series.** I bought my own copy of *Bug Bounty Bootcamp* by Vickie Li (No Starch Press) and wrote these notes in my own words while studying it — a free, independent summary I'm sharing in the hope it helps someone getting into bug bounty. It is **not** a substitute for the book, which goes much deeper: if these notes help you, [buy a copy](https://nostarch.com/bug-bounty-bootcamp) and support the author. Everything here is for education and **authorized** testing only — test only systems you own or have explicit permission to test.
{: .prompt-info }

## Key Takeaways

- An **API** is the machine-to-machine HTTP interface behind the UI; the frontend is just one client of it.
- **REST** (resource endpoints + verbs) and **GraphQL** (one endpoint, client-specified queries) are the two dominant styles, each with distinct bugs.
- **Discover endpoints** from JS bundles, mobile apps (Part 23), docs (Swagger/OpenAPI), and historical URLs — the UI shows only a fraction.
- **Access control dominates API risk**: **BOLA** (object-level — IDOR by another name) and **BFLA** (function-level — calling privileged operations) are the top two OWASP API risks.
- Other heavy hitters: **broken authentication**, **excessive data exposure**, **mass assignment**, **lack of rate limiting**, and **unsafe consumption/SSRF**.
- **GraphQL** adds introspection, query batching, nested-query DoS, and field-level authorization gaps.
- Defenses: enforce **object- and function-level authz** on every request, return only needed fields, allowlist writable fields, rate-limit, and validate inputs.

---

## What is an API, and REST vs GraphQL?

An API exposes operations over HTTP that clients call directly. The browser UI, the mobile app (Part 23), and third-party integrations are all just clients — so testing the API tests the real logic, unmediated by the frontend.

```mermaid
flowchart TD
    API["Backend API"] --> WEB["Web UI (one client)"]
    API --> MOB["Mobile app (another client)"]
    API --> INT["3rd-party integrations"]
    API --> ATK["Your requests (direct)"]
    subgraph STYLES["Styles"]
        REST["REST: /users/42, verbs, many endpoints"]
        GQL["GraphQL: one endpoint, client picks fields"]
    end
```

- **REST** — resources at URLs (`/api/users/42`) acted on with HTTP verbs (`GET/POST/PUT/DELETE`); many endpoints, predictable structure.
- **GraphQL** — a single endpoint (`/graphql`) where the client sends a query specifying exactly which objects and fields it wants; flexible, and a different attack surface.

---

## How do you discover API endpoints?

The UI exercises a fraction of the API. Find the rest:

```mermaid
flowchart LR
    SRC2["Sources"] --> JS2["JS bundles + source maps (endpoints/params)"]
    SRC2 --> MOB2["Mobile APK (Part 23)"]
    SRC2 --> DOCS["Swagger/OpenAPI, /docs, /graphql schema"]
    SRC2 --> HIST["Historical URLs (wayback/gau)"]
    SRC2 --> GUESS["Pattern guessing: /v1,/v2, /internal, /admin"]
    JS2 --> MAP["Endpoint + parameter inventory"]
    MOB2 --> MAP
    DOCS --> MAP
    HIST --> MAP
    GUESS --> MAP
```

- **JavaScript and mobile apps** reveal endpoints and parameters directly (Parts 5, 23).
- **Documentation** — Swagger/OpenAPI specs, `/docs`, `/redoc`, `.well-known`, and GraphQL **introspection** describe the whole API.
- **Historical URLs** and **version/ pattern guessing** (`/api/v1` vs `/v2`, `/internal`, `/admin`) surface deprecated and hidden routes.

> **Old and hidden endpoints are gold.** Deprecated API versions and internal routes often lag the current one's access controls. An action protected in `/v2` may be wide open in `/v1`. Always enumerate versions and test the same operation across each.
{: .prompt-tip }

---

## API authentication

APIs authenticate with **API keys**, **bearer tokens / JWT**, **OAuth** (Part 20), or session cookies. Test:

- **Missing/weak auth** — endpoints reachable unauthenticated; tokens not validated; guessable keys.
- **JWT flaws** — `alg:none`, key confusion, unverified claims (Part 20).
- **Token scope/expiry** — tokens that don't expire, aren't bound to a user, or over-scope.
- **Key leakage** — keys in JS, repos, APKs (Parts 21, 23) — then test what they unlock.

---

## The OWASP API Top 10: access control at the center

API access-control bugs are so dominant that the two top OWASP API risks are both about authorization.

```mermaid
flowchart TD
    AUTHZ["API access control"] --> BOLA["BOLA (API1):<br/>object-level — access others' objects<br/>= IDOR (Part 10)"]
    AUTHZ --> BFLA["BFLA (API5):<br/>function-level — call privileged ops<br/>as a low-priv user"]
    OTHER["Other top risks"] --> AUTH2["API2: Broken authentication"]
    OTHER --> EXPOSE["API3: Excessive data exposure /<br/>broken object property-level authz"]
    OTHER --> RATE["API4: Unrestricted resource consumption"]
    OTHER --> MASS4["Mass assignment (property-level)"]
    OTHER --> SSRF5["API7: SSRF / unsafe consumption"]
```

| Risk | What it is | Test |
| --- | --- | --- |
| **BOLA** (API1) | Accessing another user's object by changing an ID — IDOR | Swap IDs across two accounts (Part 10) |
| **BFLA** (API5) | Calling a privileged *function* as a lower-privilege user | Hit admin/other-role endpoints and verbs directly |
| **Broken auth** (API2) | Weak token/credential handling | JWT attacks, missing auth, token reuse |
| **Excessive data exposure** | Response returns more fields than the UI shows (PII, internal flags) | Read raw JSON, not the rendered page |
| **Mass assignment** | Writing fields you shouldn't (`role`, `balance`) | Add fields to create/update bodies (Part 17) |
| **No rate limiting** (API4) | Brute force / enumeration / DoS | Automate; check for throttling |
| **SSRF** (API7) | Server fetches attacker URLs | Part 13 |

> **Read the raw response, not the UI.** APIs commonly return more than the frontend displays — hidden fields like `isAdmin`, `ssn`, internal IDs, or tokens. **Excessive data exposure** is found by inspecting the JSON directly in Burp, where the extra fields are sitting in plain sight.
{: .prompt-info }

---

## GraphQL-specific attacks

GraphQL's flexibility creates its own surface:

- **Introspection** — if enabled, `__schema` queries dump the entire API (all types, fields, mutations) — instant documentation for an attacker. Even when disabled, field suggestions can leak schema.
- **Object/field-level authz gaps (BOLA/BFLA)** — a query can request objects/fields the user shouldn't see; authorization must be enforced per-resolver, not per-endpoint.
- **Query batching** — sending many operations in one request can **bypass rate limits** (e.g. brute-forcing OTP/login) and amplify abuse.
- **Nested / recursive queries** — deeply nested queries can cause **DoS** by forcing expensive resolution.
- **Mutations** — the write operations; test them for authorization and mass-assignment just like REST writes.

```mermaid
flowchart TD
    GQL2["GraphQL endpoint"] --> INTRO["Introspection -> full schema"]
    GQL2 --> BATCH["Batching -> bypass rate limits"]
    GQL2 --> NEST["Deep nesting -> DoS"]
    GQL2 --> FIELD["Field-level authz gaps -> data leak"]
    GQL2 --> MUT["Mutations -> authz / mass assignment"]
```

> **Try introspection first.** A single introspection query can hand you the entire schema — every type, field, and mutation — turning blind testing into a targeted hunt. If it's disabled, tools like clairvoyance can still infer the schema from suggestion errors.
{: .prompt-tip }

---

## How are APIs secured?

```mermaid
flowchart TD
    REQ2["Every API request"] --> OBJ2["Object-level authz<br/>(owns this object?) — stops BOLA"]
    REQ2 --> FUNC["Function-level authz<br/>(allowed this op/role?) — stops BFLA"]
    REQ2 --> FIELDS2["Return only needed fields;<br/>field-level authz — stops data exposure"]
    REQ2 --> BIND2["Allowlist writable fields — stops mass assignment"]
    REQ2 --> RATE2["Rate limiting + query cost limits (GraphQL)"]
    REQ2 --> AUTH3["Strong token validation (Part 20)"]
```

- **Enforce object- and function-level authorization on every request**, server-side — the fix for BOLA and BFLA.
- **Return only the fields the client needs** and apply field-level authorization — kills excessive data exposure.
- **Allowlist writable fields** to prevent mass assignment.
- **Rate-limit** (and for GraphQL, add **query-cost/depth limits** and disable introspection in prod).
- **Validate tokens strictly** (Part 20) and validate all inputs.

---

## Tools of the Trade

| Tool | Role |
| --- | --- |
| **Burp — Autorize** | Catch BOLA/BFLA by replaying every call as a 2nd user |
| **Postman / Insomnia** | Drive an API from an OpenAPI/Swagger spec |
| **kiterunner** | Content-discovery built for API routes (not just dirs) |
| **arjun / Param Miner** | Hidden parameters & mass-assignment fields |
| **mitmproxy2swagger / Swagger/OpenAPI import** | Turn captured traffic into a spec to fuzz |
| **InQL / GraphQL Voyager / graphql-cop** | GraphQL introspection, schema mapping, misconfig checks |
| **clairvoyance** | Recover a GraphQL schema when introspection is disabled |
| **nuclei** (`http/` API templates) | Known API misconfig/exposure pass |

```mermaid
flowchart LR
    DISC["Discover: JS + APK + swagger + kiterunner"] --> SPEC["Build endpoint/param inventory"]
    SPEC --> AZ["Burp Autorize: BOLA + BFLA"]
    SPEC --> MASS["Param Miner: mass assignment"]
    SPEC --> DATA["Read raw JSON: excessive data exposure"]
    GQL["GraphQL?"] --> INQL["InQL/clairvoyance: schema"]
    INQL --> BATCH["Batching -> rate-limit bypass"]
    AZ --> IMPACT["Cross-user / privileged access"]
    MASS --> IMPACT
    DATA --> IMPACT
    BATCH --> IMPACT
```

> **kiterunner beats dirsearch on APIs.** Directory brute-forcers miss API routes because those need the right method, path template, and content type. `kiterunner` ships API-aware wordlists and replays realistic requests, surfacing endpoints the UI and generic fuzzers never reveal.
{: .prompt-tip }

---

## Command & Payload Cheat Sheet

Discover and inventory API routes:

```bash
kr scan https://target -w routes-large.kite -x 20            # kiterunner
nuclei -u https://target -tags exposure,api -silent
# import a found spec into Postman/Insomnia to drive every operation
```

BOLA / BFLA (object- and function-level authz) — swap IDs and call privileged ops as a low-priv user:

```http
GET /api/v1/users/2048/cards HTTP/1.1      # A reading B's objects (BOLA)
Authorization: Bearer <A-token>

POST /api/v1/admin/users HTTP/1.1          # low-priv user calling an admin fn (BFLA)
Authorization: Bearer <user-token>
```

Excessive data exposure & mass assignment:

```bash
# read RAW json, not the UI - look for isAdmin, ssn, internal ids, tokens
curl -s -H 'Authorization: Bearer <t>' https://target/api/users/me | jq

# add fields the form never sends
curl -s -X PATCH https://target/api/users/me -H 'Authorization: Bearer <t>' \
  -H 'Content-Type: application/json' \
  -d '{"name":"x","role":"admin","is_verified":true,"balance":999999}'
```

GraphQL — introspect, then abuse batching to bypass rate limits:

```bash
# full schema in one query (if introspection is on)
curl -s https://target/graphql -H 'Content-Type: application/json' \
  -d '{"query":"query{__schema{types{name fields{name}}}}"}' | jq
# if disabled, infer it:
clairvoyance https://target/graphql -o schema.json
```

```json
// query batching: 100 login attempts in ONE request -> skips per-request throttling
[{"query":"mutation{login(user:\"a\",pass:\"1\"){token}}"},
 {"query":"mutation{login(user:\"a\",pass:\"2\"){token}}"},
 {"query":"mutation{login(user:\"a\",pass:\"3\"){token}}"}]
```

Always enumerate versions (`/v1` vs `/v2`) and internal prefixes (`/internal`, `/admin`) — older routes often miss the current access checks.

---

## Good Practice and Common Pitfalls

- **Test the API, not the UI** — go direct, inspect raw JSON, and try operations the frontend never issues.
- **Enumerate endpoints and versions** from JS, APKs, docs, and history — most surface is hidden.
- **Lead with BOLA/BFLA** — object- and function-level authz are where the payouts concentrate.
- **Diff responses vs UI** for excessive data exposure, and bodies for extra writable fields (mass assignment).
- **For GraphQL, introspect first**, then test batching for rate-limit bypass and nesting for DoS (carefully).
- **Carry web bug classes over** — injection, SSRF, SSTI and auth bugs all live behind APIs too.

---

## Hands-On Practice

- Complete PortSwigger Academy **API testing** and **GraphQL** labs (endpoint discovery, BOLA, mass assignment, introspection, batching).
- Build an endpoint inventory for one target from its **JS bundles** and (if available) **mobile APK**.
- With two accounts, find a **BOLA** (object IDOR) and a **BFLA** (privileged function) on a REST API.
- Inspect raw JSON responses for **excessive data exposure** and add fields to a write request to test **mass assignment**.
- Run an **introspection** query against a GraphQL lab, map the schema, then abuse **query batching** to bypass a rate limit.

---

## Frequently Asked Questions

**Why test the API directly instead of the app's UI?**  
Because the UI is just one client of the API and exercises only a slice of it. The API is where the data and the real authorization logic live, and it often exposes endpoints, fields, and operations the frontend never uses — including deprecated versions and internal routes with weaker controls. Going direct lets you inspect raw responses (which frequently contain more than the UI shows), issue operations the app would never send, and test the actual access-control enforcement rather than whatever the client happens to display.

**What are BOLA and BFLA, and why do they dominate API security?**  
BOLA (Broken Object Level Authorization) is IDOR in API terms: you change an object identifier and access another user's object because the server authenticates you but doesn't check you own that object. BFLA (Broken Function Level Authorization) is about operations: a lower-privilege user calls a privileged function — an admin endpoint, a different HTTP verb, a management mutation — that should be off-limits. They dominate because APIs expose many objects and functions directly, and developers often enforce "is logged in" without enforcing "is allowed this specific object/function," so the checks are missing in exactly the places attackers probe.

**How do I find API endpoints the UI doesn't reveal?**  
Mine every available source. JavaScript bundles and source maps list endpoints and parameters; a mobile APK (decompiled as in Part 23) reveals backend routes the web app never calls; API documentation like Swagger/OpenAPI specs, `/docs`, and GraphQL introspection describe the whole surface; historical URL archives surface deprecated routes; and pattern guessing across versions (`/v1`, `/v2`), plus `/internal` and `/admin` prefixes, finds hidden ones. Old and internal endpoints are especially valuable because their access controls often lag the current version's.

**What is excessive data exposure and how do I spot it?**  
It's when an API returns more data than the client needs or displays — extra fields like `isAdmin`, internal flags, other users' PII, tokens, or object IDs — relying on the frontend to hide them. You spot it by reading the raw JSON response in Burp rather than the rendered page, where those extra fields sit in plain sight. The proper fix is server-side: return only the fields required and apply field-level authorization, instead of sending everything and trusting the client to filter.

**What's different about hacking GraphQL?**  
GraphQL uses a single endpoint where the client specifies exactly which objects and fields it wants, which shifts the attack surface. Introspection, if enabled, dumps the entire schema in one query — every type, field, and mutation — giving you a complete map; even disabled, suggestion errors can leak it. Authorization must be enforced per-resolver (per object and field), so BOLA/BFLA appear at the field level. Query batching lets you send many operations in one request to bypass rate limits (useful against OTP/login throttling), and deeply nested or recursive queries can cause denial of service. Mutations are the write operations and need the same authorization and mass-assignment testing as REST writes.

---

## Related

- **[Part 23: Hacking Android Apps](/posts/bug-bounty-bootcamp-part-23-hacking-android-apps/)** — the previous part; a prime way to discover API endpoints.
- **[Part 10: Insecure Direct Object References](/posts/bug-bounty-bootcamp-part-10-insecure-direct-object-references-idor/)** — BOLA is IDOR, the top API risk.
- **[Part 17: Application Logic Errors and Broken Access Control](/posts/bug-bounty-bootcamp-part-17-application-logic-errors-and-broken-access-control/)** — the access-control and mass-assignment foundations APIs rest on.

---

## References

* [Bug Bounty Bootcamp — Vickie Li (No Starch Press)](https://nostarch.com/bug-bounty-bootcamp) — the book this series is built from.
* [OWASP API Security Project](https://owasp.org/www-project-api-security/) — the API Top 10 and testing guidance.
* [HackTricks — GraphQL](https://book.hacktricks.xyz/network-services-pentesting/pentesting-web/graphql) — introspection, batching, injection.
* [PortSwigger — API testing & GraphQL labs](https://portswigger.net/web-security/all-labs) — hands-on BOLA/BFLA and GraphQL.
* [HackerOne Hacktivity](https://hackerone.com/hacktivity) — disclosed API/BOLA reports.
* [OWASP API Security Top 10 (2023)](https://owasp.org/API-Security/editions/2023/en/0x11-t10/)
* [PortSwigger — API testing](https://portswigger.net/web-security/api-testing) · [GraphQL API vulnerabilities](https://portswigger.net/web-security/graphql)
* [OWASP — GraphQL Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/GraphQL_Cheat_Sheet.html)
* [OpenAPI Specification](https://spec.openapis.org/) · [clairvoyance (GraphQL schema recovery)](https://github.com/nikitastupin/clairvoyance)

---

The whole series so far is manual craft. The final part scales it: **Automated Vulnerability Discovery with Fuzzers** — how to write and run fuzzers that throw unexpected input at a target to surface the bugs you'd never think to test by hand.
