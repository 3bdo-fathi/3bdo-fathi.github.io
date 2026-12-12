---
mermaid: true
title: "Bug Bounty Bootcamp: Part 17 - Application Logic Errors and Broken Access Control"
date: 2026-12-31 09:00:00 +0200
categories: [Cyber Security, Web Security]
tags: [bug-bounty, bug-bounty-bootcamp, business-logic, broken-access-control, privilege-escalation, web-security, vickie-li]
description: "The bugs no scanner finds. A study guide built from Chapter 17 of Vickie Li's Bug Bounty Bootcamp: what application logic errors and broken access control are, why automation misses them, mapping intended workflows and roles, hunting price/quantity tampering, step-skipping, horizontal and vertical privilege escalation, forced browsing and parameter-based access, escalating impact, and the fixes — enforce state and authorization server-side. Expanded with diagrams and hands-on practice."
image:
  path: /assets/images/posts/bug-bounty-bootcamp/part-17-cover.png
  alt: "Bug Bounty Bootcamp Part 17 - Application Logic Errors and Broken Access Control"
series: "Bug Bounty Bootcamp"
toc: true
---

Most bug classes have a signature a scanner can match. **Application logic errors** and **broken access control** don't — they're flaws in what the app *decides to allow*: a checkout that trusts a client-set price, a multi-step flow you can skip to the end of, an admin function reachable by just knowing its URL, a role you can grant yourself by editing a parameter. These require understanding the application like a developer and then doing exactly what they didn't expect. This part is about finding them, escalating them, and fixing them.

---

> **About this series.** I bought my own copy of *Bug Bounty Bootcamp* by Vickie Li (No Starch Press) and wrote these notes in my own words while studying it — a free, independent summary I'm sharing in the hope it helps someone getting into bug bounty. It is **not** a substitute for the book, which goes much deeper: if these notes help you, [buy a copy](https://nostarch.com/bug-bounty-bootcamp) and support the author. Everything here is for education and **authorized** testing only — test only systems you own or have explicit permission to test.
{: .prompt-info }

## Key Takeaways

- **Logic errors** break the app's intended rules (price tampering, step-skipping, negative quantities); **broken access control** lets users do or reach what they shouldn't.
- **Scanners miss them** — there's no payload signature. You find them by understanding the workflow and roles, then violating assumptions.
- **Access control has two axes**: **horizontal** (access *another user's* same-level resources — IDOR is a case) and **vertical** (gain *higher-privilege* functions).
- Classic techniques: **parameter tampering**, **forced browsing** to hidden/admin URLs, **method/flow manipulation**, **mass assignment**, and **trusting client-side controls**.
- **Map intended behavior first** (roles, states, money flows), then test each assumption: "what if I skip this / change that / do it as a lower role?"
- Impact ranges from **free purchases** and **data access** to **full admin takeover**.
- Fixes: **enforce state transitions and authorization server-side**, deny by default, and never trust client-supplied prices, roles, or steps.

---

## Why do scanners miss these bugs?

Injection bugs have tells — a quote breaks a query, `{{7*7}}` evaluates. Logic and access-control bugs have none: the request is perfectly well-formed; it's just one the app *shouldn't* honor. A scanner can't know that "this user shouldn't be able to approve their own refund" because that rule lives only in the business, not in any pattern. That's exactly why these bugs survive to production and pay well — you have to *understand* to find them.

```mermaid
flowchart LR
    SCAN["Automated scanner"] -->|"matches payload signatures"| INJ["Finds injection/misconfig"]
    SCAN -.->|"no signature for intent"| LOGIC["Misses logic + access-control bugs"]
    HUMAN["Human who understands the app"] --> LOGIC
```

---

## How do you map intended behavior?

Before testing, reconstruct how the app is *supposed* to work:

- **Roles and permissions** — anonymous, user, premium, staff, admin. Who can do what?
- **State machines / workflows** — multi-step flows (checkout, KYC, onboarding, approvals): what's the intended order, and what guards each step?
- **Money and value flows** — prices, discounts, balances, quantities, currencies, refunds.
- **Trust boundaries** — which values come from the client and are *trusted* by the server?

```mermaid
flowchart TD
    M["Map the app"] --> ROLES["Roles + permissions matrix"]
    M --> STATES["Workflow state machine"]
    M --> MONEY["Value/price/quantity flows"]
    M --> TRUST["Client-controlled vs server-enforced"]
    ROLES --> HYP["Form hypotheses: what's assumed?"]
    STATES --> HYP
    MONEY --> HYP
    TRUST --> HYP
    HYP --> TEST["Violate each assumption"]
```

Then, for each assumption, ask the hunter's question: *what if I don't do what they expect?*

---

## What are the common logic-error techniques?

| Technique | Example |
| --- | --- |
| **Price/amount tampering** | Change `price`/`amount`/`currency` in the checkout request; pay what you set |
| **Quantity abuse** | Negative or fractional quantities to invert totals or get credit |
| **Coupon/discount stacking** | Apply a single-use or combined discount more than intended |
| **Step-skipping** | Jump straight to the "confirm" endpoint, bypassing payment/validation steps |
| **Replay / re-use** | Reuse a one-time token, receipt, or confirmation |
| **Trusting client-side checks** | Server accepts values the UI "validated" (e.g. `is_verified=true`) |
| **Mass assignment** | Add fields the form doesn't show (`role=admin`, `balance`, `owner_id`) to a create/update request |

```mermaid
flowchart LR
    FLOW["Intended flow: cart -> pay -> confirm"] --> SKIP["Call /confirm directly"]
    PRICE["price=100 in request"] --> TAMPER["price=1 -> server trusts it"]
    FORM["Profile form (name, email)"] --> MASS["Add role=admin -> server binds it"]
    SKIP --> IMPACT["Free goods / bypassed validation"]
    TAMPER --> IMPACT
    MASS --> IMPACT
```

> **Follow the money and the trust boundary.** The most valuable logic bugs cluster where value changes hands and where the server trusts a client-supplied value it shouldn't — prices, balances, roles, and verification flags. Tamper with those first.
{: .prompt-tip }

---

## Horizontal vs vertical access control

```mermaid
flowchart TD
    AC["Broken access control"] --> H["Horizontal:<br/>reach another user's<br/>same-level resource"]
    AC --> V["Vertical:<br/>gain higher-privilege<br/>functions"]
    H --> HEX["IDOR, cross-tenant data,<br/>other users' actions"]
    V --> VEX["Admin panels, user management,<br/>config, impersonation"]
```

- **Horizontal** — doing user-level things to *another user's* account/data. IDOR (Part 10) is the canonical case; also performing actions on someone else's behalf.
- **Vertical** — reaching *higher-privilege* functionality: admin dashboards, user management, settings, or impersonation.

Test both by acting as a **low-privilege (or anonymous) user** and attempting higher-privilege or cross-user operations.

---

## How do you hunt broken access control?

- **Forced browsing** — request admin/internal URLs directly (`/admin`, `/api/internal/...`) as a low-privilege user; many apps hide links but don't enforce the check.
- **Parameter-based access** — flip `role`, `is_admin`, `account_type`, `debug`, or add them where absent (mass assignment).
- **Method/verb and version gaps** — a protected `GET` with an unprotected `POST`/`PUT`, or `/v1/` lacking `/v2/`'s check.
- **Referer/UI-only gating** — access controls that rely on the client hiding a button.
- **Multi-tenant boundaries** — change `org_id`/`tenant_id` to reach another tenant's data.

```mermaid
flowchart LR
    LOW["Act as low-priv / anonymous"] --> FB["Forced-browse admin URLs"]
    LOW --> PARAM["Tamper role/tenant params"]
    LOW --> VERB["Try other methods / API versions"]
    FB --> CONF{"Allowed?"}
    PARAM --> CONF
    VERB --> CONF
    CONF -->|"Yes"| BAC["Broken access control confirmed"]
```

> **"Hidden" is not "protected."** A link the UI doesn't render, a parameter the form doesn't send, or a button disabled client-side is not an access control. If the server performs the action when you craft the request directly, it's broken access control.
{: .prompt-info }

---

## How do you escalate impact?

```mermaid
flowchart LR
    LOGIC["Logic / access-control bug"] --> FREE["Free or underpriced purchases"]
    LOGIC --> DATA["Read/modify other users' or tenants' data"]
    LOGIC --> ADMIN["Reach admin functions"]
    ADMIN --> TAKE["Create admins, impersonate, change config"]
    DATA --> MASS2["Mass data exposure (cross-tenant)"]
```

Tie the finding to concrete harm: money lost (free/underpriced orders), data exposed (how much, whose), or control gained (what an attacker can now do as admin). The same bug is "informational" or "critical" depending on what it ultimately lets someone do — so push the chain to its real conclusion, safely, on your own/test accounts.

---

## How are these bugs prevented?

```mermaid
flowchart TD
    REQ["Every request"] --> AUTHZ["Server-side authorization,<br/>deny by default"]
    REQ --> STATE["Enforce workflow state<br/>server-side (can't skip steps)"]
    REQ --> VALUES["Recompute prices/totals server-side;<br/>never trust client values"]
    REQ --> BIND["Explicit field allowlists<br/>(no mass assignment)"]
    AUTHZ --> SAFE["Only intended actions succeed"]
    STATE --> SAFE
    VALUES --> SAFE
    BIND --> SAFE
```

- **Authorize every request server-side**, deny by default, and check it centrally so new endpoints inherit it.
- **Enforce workflow state server-side** — the server must verify each step's prerequisites, not trust that the client followed the flow.
- **Never trust client-supplied value** — recompute prices, totals, and permissions on the server; treat roles/flags from the client as untrusted.
- **Bind inputs explicitly** — allowlist which fields a request may set to prevent mass assignment.

---

## Tools of the Trade

Logic and access-control bugs are human work, but tooling scales the mechanical parts:

| Tool | Role |
| --- | --- |
| **Burp — Autorize / Auth Analyzer** | Replay every request as a lower-priv user → catch missing authz |
| **Burp Repeater / Proxy** | Tamper prices, roles, steps; replay out-of-order requests |
| **Burp — Param Miner** | Discover hidden/unlinked parameters (mass-assignment candidates) |
| **ffuf / dirsearch** | Forced-browse admin & internal routes |
| **Autswagger / swagger parsing** | Enumerate every documented function to test BFLA |
| **arjun / x8** | Find fields a form doesn't expose |
| **A roles matrix (your notes)** | The real "tool" — who should do what |

```mermaid
flowchart LR
    MAP["Build roles + workflow map"] --> SESS["Collect sessions: anon / user / admin"]
    SESS --> AZ["Autorize: low-priv replays high-priv reqs"]
    AZ --> FB["ffuf: forced-browse /admin, /internal"]
    MAP --> PARAM["Param Miner: hidden fields -> mass assignment"]
    AZ --> VERT["Vertical escalation?"]
    FB --> VERT
    PARAM --> MASS["role=admin / owner_id swap"]
    VERT --> IMPACT["Prove concrete harm"]
    MASS --> IMPACT
```

> **Autorize is as useful here as for IDOR.** Load it with the low-privilege session, then browse as admin: every admin request gets replayed as the normal user and flagged if it still succeeds — surfacing vertical (BFLA) access-control gaps passively.
{: .prompt-tip }

---

## Command & Payload Cheat Sheet

Price / quantity / currency tampering (recompute must happen server-side):

```http
POST /api/checkout HTTP/1.1
Content-Type: application/json
Cookie: session=<user>

{"item":"PRO-PLAN","price":1,"quantity":-1,"currency":"XXX","discount":100}
```

Mass assignment — add fields the UI never sends:

```http
PATCH /api/users/me HTTP/1.1
Content-Type: application/json

{"name":"x","role":"admin","is_admin":true,"email_verified":true,"balance":999999,"owner_id":42}
```

Forced browsing & verb/version probing for access control:

```bash
# unlinked admin routes as a low-priv user
ffuf -u https://target/FUZZ -H 'Cookie: session=<user>' -mc 200,302 \
  -w /usr/share/seclists/Discovery/Web-Content/AdminPanels.txt

# same object, different verbs/versions
for v in v1 v2 internal; do curl -s -H 'Cookie: session=<user>' \
  https://target/api/$v/admin/users -o /dev/null -w "$v %{http_code}\n"; done
```

Step-skipping — call the final state directly, skipping payment/validation:

```http
POST /api/order/confirm HTTP/1.1
Cookie: session=<user>

{"order_id":"<created-but-unpaid>"}
```

Multi-tenant boundary — swap the tenant/org id:

```http
GET /api/org/<OTHER-ORG-ID>/invoices HTTP/1.1
Cookie: session=<user-in-different-org>
```

---

## Good Practice and Common Pitfalls

- **Understand before you test** — map roles, states, and money flows; the bug is a violated assumption you can only see once you know the rule.
- **Keep accounts at multiple privilege levels** (anonymous, user, admin) to test horizontal and vertical access.
- **Forced-browse and tamper parameters** — "hidden" controls are often unenforced.
- **Chase mass assignment** on every create/update endpoint — a single extra field can mean admin.
- **Recompute, don't trust** — any price/role/flag that round-trips through the client is suspect.
- **Escalate to real impact** before reporting; and demonstrate on your own/test accounts, never on real users or real money.

---

## Hands-On Practice

- Complete PortSwigger Academy **access control** and **business logic** labs (price manipulation, step-skipping, privilege escalation, mass assignment).
- Map a test app's roles and checkout state machine, then find one **vertical** and one **horizontal** access-control bug.
- Tamper a checkout request's **price/quantity** and confirm the server honors your value.
- Add a `role`/`is_admin` field to a profile-update request and test for **mass assignment**.
- Patch a lab endpoint with server-side authorization and price recomputation, and verify your exploits fail.

---

## Frequently Asked Questions

**Why can't scanners find logic and access-control bugs?**  
Because there's no malicious payload to match. The request is perfectly valid HTTP and valid input; what's wrong is that the application shouldn't honor it for this user, in this state, at this price. That rule exists in the business logic, not in any detectable pattern, so automated tools — which look for signatures like a broken SQL query or an evaluated template expression — have nothing to flag. Finding these bugs requires a human who understands how the app is supposed to behave and then deliberately violates those assumptions.

**What's the difference between horizontal and vertical access control bugs?**  
Horizontal bugs let you access resources or perform actions belonging to another user at the same privilege level — reading someone else's order, editing another user's profile, crossing into a different tenant. IDOR is the classic horizontal case. Vertical bugs let you gain higher-privilege capabilities than your role should have — reaching admin dashboards, user management, configuration, or impersonation as an ordinary user. Test both by operating as a low-privilege or anonymous user and attempting cross-user and higher-privilege operations.

**What is mass assignment and why is it dangerous?**  
Mass assignment is when a framework automatically binds all fields in a request body to an object's properties. If a create or update endpoint binds blindly, an attacker can add fields the form never exposes — `role=admin`, `is_verified=true`, `balance=9999`, `owner_id=<someone else>` — and the server applies them. It turns an innocuous profile update into privilege escalation or data tampering. The fix is to explicitly allowlist which fields a request may set rather than binding everything.

**The admin page isn't linked anywhere — is reaching it really a bug?**  
If you can reach it and the server performs privileged actions without checking your role, yes. Hiding a link, not rendering a button, or omitting a parameter from a form are user-interface conveniences, not security controls. Access control must be enforced on the server for every request. Forced browsing to unlinked admin or internal URLs as a low-privilege user is one of the most common ways broken access control is discovered.

**How do I know how severe a logic bug is?**  
By pushing it to its real-world consequence. The same flaw can be informational or critical depending on what it ultimately enables: a price-tampering bug that lets you buy a product for one cent is financial loss; a mass-assignment bug that makes you an admin is full compromise; a cross-tenant access bug is mass data exposure. Map the chain from the flaw to concrete harm — money lost, data exposed, control gained — and demonstrate it safely on your own or test accounts before reporting.

---

## Related

- **[Part 16: Template Injection](/posts/bug-bounty-bootcamp-part-16-template-injection/)** — the previous part.
- **[Part 10: Insecure Direct Object References](/posts/bug-bounty-bootcamp-part-10-insecure-direct-object-references-idor/)** — the canonical horizontal access-control bug.
- **[Part 12: Race Conditions](/posts/bug-bounty-bootcamp-part-12-race-conditions/)** — logic bugs that only appear under concurrency.

---

## References

* [Bug Bounty Bootcamp — Vickie Li (No Starch Press)](https://nostarch.com/bug-bounty-bootcamp) — the book this series is built from.
* [OWASP WSTG — Business Logic Testing](https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/10-Business_Logic_Testing/)
* [PortSwigger — access-control & business-logic labs](https://portswigger.net/web-security/all-labs) — practice both axes.
* [HackTricks — web pentesting methodology](https://book.hacktricks.xyz/pentesting-web) — where logic/authz checks slot in.
* [HackerOne Hacktivity](https://hackerone.com/hacktivity) — disclosed logic and access-control reports.
* [OWASP — Business Logic Vulnerability](https://owasp.org/www-community/vulnerabilities/Business_logic_vulnerability) · [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
* [PortSwigger — Access control](https://portswigger.net/web-security/access-control) · [Business logic vulnerabilities](https://portswigger.net/web-security/logic-flaws)
* [OWASP Top 10 — A01:2021 Broken Access Control](https://owasp.org/Top10/A01_2021-Broken_Access_Control/)
* [CWE-840: Business Logic Errors](https://cwe.mitre.org/data/definitions/840.html) · [CWE-915: Mass Assignment](https://cwe.mitre.org/data/definitions/915.html)

---

Logic bugs break what the app *allows*. The next part reaches the most severe outcome of all — **Remote Code Execution** — and the many roads that lead there, from injection and uploads to deserialization and template bugs.
