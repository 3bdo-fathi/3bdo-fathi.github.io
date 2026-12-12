---
mermaid: true
title: "Bug Bounty Bootcamp: Part 9 - Cross-Site Request Forgery (CSRF)"
date: 2026-12-23 09:00:00 +0200
categories: [Cyber Security, Web Security]
tags: [bug-bounty, bug-bounty-bootcamp, csrf, samesite, csrf-token, web-security, account-takeover, vickie-li]
description: "Making a victim's browser act against them. A study guide built from Chapter 9 of Vickie Li's Bug Bounty Bootcamp: what CSRF is and why cookies make it possible, how to find and build a PoC for GET and POST requests, how to bypass weak token and SameSite defenses, how to escalate to account takeover, and the defenses — anti-CSRF tokens, SameSite cookies and origin checks. Expanded with diagrams, extra sources and hands-on practice."
image:
  path: /assets/images/posts/bug-bounty-bootcamp/part-9-cover.png
  alt: "Bug Bounty Bootcamp Part 9 - Cross-Site Request Forgery (CSRF)"
series: "Bug Bounty Bootcamp"
toc: true
---

**Cross-Site Request Forgery (CSRF)** abuses a simple fact about browsers: they attach your cookies to a request automatically, no matter who triggered it. So if an attacker can get your browser to *send* a state-changing request to a site you're logged into, the server sees your session and does what it's told. This part explains why cookies make CSRF possible, how to find vulnerable actions and build a PoC, how to bypass weak token and `SameSite` defenses, how to escalate to account takeover, and the controls that stop it.

---

> **About this series.** I bought my own copy of *Bug Bounty Bootcamp* by Vickie Li (No Starch Press) and wrote these notes in my own words while studying it — a free, independent summary I'm sharing in the hope it helps someone getting into bug bounty. It is **not** a substitute for the book, which goes much deeper: if these notes help you, [buy a copy](https://nostarch.com/bug-bounty-bootcamp) and support the author. Everything here is for education and **authorized** testing only — test only systems you own or have explicit permission to test.
{: .prompt-info }

## Key Takeaways

- **CSRF** tricks a victim's browser into sending an **authenticated state-changing request** the victim never intended.
- It works because browsers attach **cookies automatically** to requests toward a site — regardless of which page initiated them.
- CSRF only matters for **state-changing** actions (change email, transfer money, add a user) relying solely on cookies for auth.
- Build a PoC with an **auto-submitting form** (POST) or a crafted URL/`img` (GET); confirm the action happens in the victim's session.
- **Weak defenses are bypassable** — tokens not tied to the session, tokens accepted when removed, method-switching, and `SameSite=Lax` sibling-subdomain or GET-method gaps.
- **Escalate**: a CSRF on an email-change or password flow with no re-auth is **account takeover**.
- Defenses: **anti-CSRF tokens**, **`SameSite` cookies**, and **origin/referer validation**.

---

## Why do cookies make CSRF possible?

When your browser sends a request to `bank.com`, it includes your `bank.com` cookies — **even if the request was triggered by a page on `evil.com`**. The server authenticates the session from the cookie and can't tell the request wasn't intended. If the only thing proving "the user meant to do this" is the cookie, any site can forge the action on the user's behalf.

```mermaid
flowchart LR
    V["Victim (logged into bank.com)"] --> E["Visits evil.com"]
    E --> R["evil.com auto-submits a request<br/>to bank.com/transfer"]
    R --> B["Browser attaches bank.com cookies"]
    B --> S["bank.com sees valid session -> transfers money"]
```

> **The vulnerable pattern:** a state-changing endpoint that authenticates *only* via an automatically-sent cookie, with no unpredictable token the attacker's page couldn't know. Read-only endpoints aren't CSRF targets — there's nothing to change.
{: .prompt-info }

---

## How do you find CSRF?

1. **List state-changing actions.** Email/password change, add-member, delete, purchase, settings toggles, OAuth linking.
2. **Inspect the request.** Does it rely only on cookies? Is there an **anti-CSRF token**, and if so, is it actually validated and tied to the session?
3. **Test the token.** Remove it, blank it, reuse another user's token, swap the HTTP method — if the action still succeeds, the protection is broken.

```mermaid
flowchart TD
    A["Find state-changing request"] --> T{"Anti-CSRF token present?"}
    T -->|"No"| VULN["Likely CSRF - build PoC"]
    T -->|"Yes"| CHK["Remove / blank / reuse / swap method"]
    CHK -->|"Still works"| VULN
    CHK -->|"Rejected"| SS{"SameSite protecting it?"}
    SS -->|"Lax + GET-able or sibling subdomain"| VULN
    SS -->|"Strict, enforced"| SAFE["Not exploitable"]
```

---

## How do you build a PoC?

**GET-based** (if the action is reachable via GET — a red flag in itself):

```html
<img src="https://bank.com/transfer?to=attacker&amount=1000">
```

**POST-based** — an auto-submitting form:

```html
<form action="https://bank.com/account/email" method="POST">
  <input type="hidden" name="email" value="attacker@evil.com">
</form>
<script>document.forms[0].submit();</script>
```

The victim only has to open the attacker's page while logged in. Burp Suite can generate a CSRF PoC for any request (right-click → **Engagement tools → Generate CSRF PoC**), which handles form encoding for you.

> **Prove it in the victim's session.** Host the PoC, open it in a browser logged into *your own* second test account, and verify the action actually took effect (the email changed, the transfer posted). A PoC that doesn't demonstrably change state isn't a confirmed CSRF.
{: .prompt-tip }

---

## How do you bypass weak CSRF defenses?

Many apps add a token or rely on `SameSite` but implement it loosely. Classic gaps:

| Weak defense | Bypass |
| --- | --- |
| Token present but **not validated** | Remove the token parameter entirely — action still succeeds |
| Token **not tied to the session** | Use your own valid token in the victim's forged request |
| Token only checked on **POST** | Switch to GET (or vice-versa) — method-dependent validation |
| Token in a **custom header** only | If a non-JSON form submission is accepted, the header may be omittable |
| Validation tied to **request body**, not integrity | Send empty/duplicate token values |
| **`SameSite=Lax`** | Top-level **GET** navigations still send the cookie — host a GET-able action; also sibling-subdomain and some redirect gaps |
| **Double-submit cookie** done wrong | If the attacker can set a cookie (subdomain), they control both halves |
| Content-type gating | Switch to `text/plain`/`application/x-www-form-urlencoded` to send JSON-ish bodies without preflight |

The recurring lesson: a token only protects you if it's **unpredictable, session-bound, and strictly validated on every state-changing method**. `SameSite=Lax` — now a common browser default — blocks cross-site POSTs but **not** top-level GET navigations, so a state-changing GET endpoint remains exploitable.

---

## How do you escalate CSRF to account takeover?

CSRF's severity is dictated by the action you can forge.

```mermaid
flowchart LR
    CSRF["CSRF primitive"] --> EMAIL["Force email change<br/>(no re-auth)"]
    EMAIL --> RESET["Trigger password reset<br/>to attacker inbox"]
    RESET --> ATO["Full account takeover"]
    CSRF --> LINK["Force-link attacker OAuth/social account"]
    LINK --> ATO
    CSRF --> ADMIN["Add attacker as admin / change role"]
    ADMIN --> ATO
```

The highest-impact chain: CSRF the **email-change** endpoint (when it doesn't require the current password), then run the normal **forgot-password** flow — the reset link now goes to the attacker's inbox. Similarly, forcing a **social-account link** or an **admin role change** via CSRF leads to takeover. Always check whether a forgeable action feeds an authentication or privilege path.

---

## How is CSRF prevented?

```mermaid
flowchart TD
    REQ["State-changing request"] --> TOK["Anti-CSRF token<br/>(unpredictable, session-bound, validated)"]
    REQ --> SS["SameSite=Lax/Strict cookies"]
    REQ --> ORIG["Validate Origin / Referer"]
    TOK --> SAFE["Request accepted only if intended"]
    SS --> SAFE
    ORIG --> SAFE
    REQ --> REAUTH["Re-auth for sensitive actions<br/>(email/password change)"]
```

- **Anti-CSRF tokens** — a per-session (or per-request) unpredictable value the attacker's page can't know, validated server-side on every state-changing request.
- **`SameSite` cookies** — `Lax` (good default) or `Strict` keep session cookies off cross-site requests; combine with tokens, since `Lax` still allows top-level GETs.
- **Origin/Referer validation** — reject state-changing requests whose `Origin`/`Referer` isn't your own site.
- **Re-authentication** for the most sensitive actions (email/password change) so a single forged request can't complete them.

---

## Tools of the Trade

| Tool | Role |
| --- | --- |
| **Burp — Generate CSRF PoC** | Builds an auto-submitting form from any request |
| **Burp Repeater** | Test token removal/reuse and method switching |
| **XSRFProbe** | Automated CSRF scanner + token-entropy analysis |
| **DevTools / Burp (cookie flags)** | Inspect `SameSite`, `Secure`, `HttpOnly` on session cookies |
| **A second browser profile / account** | Verify the PoC fires in the *victim's* session |
| **Collaborator / your own server** | Host the PoC and catch the resulting callback |

```mermaid
flowchart LR
    REQ["State-changing request"] --> COOK["Check cookie SameSite flag"]
    COOK --> TOK["Token present? remove/reuse/method-swap"]
    TOK -->|"still works"| POC["Burp: Generate CSRF PoC"]
    POC --> HOST["Host it; open in victim session"]
    HOST --> FIRE{"Action executed?"}
    FIRE -->|"Yes"| ESC["Chain: email change -> reset -> ATO"]
    FIRE -->|"No"| GET["Try GET-able action (SameSite=Lax)"]
    GET --> HOST
```

> **Decode the token before assuming it's safe.** Paste the anti-CSRF token into Burp Decoder or check its entropy with XSRFProbe. Tokens that are static, time-based, or shared across users are effectively no protection, and you confirm that by reusing one account's token in another's request.
{: .prompt-tip }

---

## Command & Payload Cheat Sheet

POST CSRF (auto-submitting form — what Burp generates):

```html
<form action="https://target/account/email" method="POST">
  <input type="hidden" name="email" value="attacker@yourdomain.test">
  <input type="hidden" name="csrf" value="">   <!-- try blank / removed / reused -->
</form>
<script>document.forms[0].submit();</script>
```

GET CSRF (works even under `SameSite=Lax` top-level navigation):

```html
<img src="https://target/transfer?to=attacker&amount=1000">
<!-- or force a top-level nav: -->
<script>location="https://target/transfer?to=attacker&amount=1000"</script>
```

JSON-endpoint CSRF without preflight (if the API accepts non-JSON content types):

```html
<form action="https://target/api/profile" method="POST"
      enctype="text/plain">
  <input name='{"email":"attacker@yourdomain.test","ignore":"' value='"}'>
</form>
<script>document.forms[0].submit()</script>
```

Bypass checks to run in Repeater: remove the token param entirely; send an empty token; reuse account A's token in account B's request; change `POST`→`GET`; strip the `Origin`/`Referer` header; move the token from body to a header (or vice-versa).

---

## Good Practice and Common Pitfalls

- **Only chase state-changing endpoints** — read-only requests aren't CSRF.
- **Test the token's three properties**: present, unpredictable, and *validated* against the session — many apps fail the third.
- **Remember `SameSite=Lax` is now a default** — reframe CSRF hunting toward GET-able actions, sibling subdomains, and redirect/method gaps rather than plain cross-site POST.
- **Escalate before reporting** — a settings-toggle CSRF is minor; an email-change-to-ATO CSRF is critical.
- **Use Burp's CSRF PoC generator** but verify the PoC actually fires in a logged-in session.
- **Watch JSON endpoints** — they feel "safe," but if they accept form or `text/plain` bodies and rely only on cookies, they can be CSRF-able without preflight.

---

## Hands-On Practice

- Complete PortSwigger Academy CSRF labs covering **no token**, **token not tied to session**, **method bypass**, and **SameSite** scenarios.
- Generate a POST CSRF PoC with Burp and confirm it changes a setting in a second test account you're logged into.
- Demonstrate the **email-change → password-reset** account-takeover chain end to end against your own test accounts.
- Set a target action's cookie to `SameSite=Lax` and show which of your PoCs (GET vs POST) still work.
- Add a session-bound anti-CSRF token and `Origin` validation to a test endpoint and verify your PoCs now fail.

---

## Frequently Asked Questions

**What exactly makes CSRF possible?**  
Browsers automatically attach a site's cookies to any request directed at that site, regardless of which page triggered the request. If a state-changing endpoint authenticates the user solely from that cookie — with no unpredictable, session-bound token — then a page on another origin can cause the victim's browser to send the request, and the server will honor it as if the victim intended it.

**Does CSRF work on read-only pages?**  
No. CSRF forces an action, so it only matters for state-changing requests: changing an email or password, transferring funds, adding a user, toggling a setting, linking an account. Reading data cross-site is blocked by the same-origin policy anyway, and even if a read "succeeded," the attacker's page couldn't see the response. Always target endpoints that *change* something.

**Doesn't `SameSite=Lax` (now a browser default) kill CSRF?**  
It blocks the classic cross-site POST, but not everything. `SameSite=Lax` still sends the cookie on top-level GET navigations, so any state-changing action reachable via GET remains exploitable. Sibling subdomains, certain redirect flows, and apps that downgrade or don't set `SameSite` also leave gaps. Treat `Lax` as raising the bar, not closing the class.

**My target has a CSRF token. Is it safe?**  
Not necessarily. Test whether the token is actually enforced: remove it, blank it, or submit another user's token. Check whether validation only happens on POST (then try GET), whether the token is tied to the session, and whether a double-submit implementation can be undermined by setting a cookie from a subdomain. A token that's present but not strictly validated and session-bound provides no protection.

**How do I turn a CSRF into something severe?**  
Chain it to authentication or privilege. The canonical escalation is forcing an email change (when it doesn't require the current password), then using the normal password-reset flow so the reset link reaches the attacker. Forcing a social/OAuth account link or an admin role change via CSRF similarly leads to takeover. Report the chain and its impact, not just the forged setting.

---

## Related

- **[Part 8: Clickjacking](/posts/bug-bounty-bootcamp-part-8-clickjacking/)** — the sibling attack that forges a click rather than the request.
- **[Part 7: Open Redirects](/posts/bug-bounty-bootcamp-part-7-open-redirects/)** — often chained with CSRF in OAuth account-takeover flows.
- **[Part 10: Insecure Direct Object References](/posts/bug-bounty-bootcamp-part-10-insecure-direct-object-references-idor/)** — the next access-control bug, this time about *whose* data you can reach.

---

## References

* [Bug Bounty Bootcamp — Vickie Li (No Starch Press)](https://nostarch.com/bug-bounty-bootcamp) — the book this series is built from.
* [HackTricks — CSRF](https://book.hacktricks.xyz/pentesting-web/csrf-cross-site-request-forgery) — bypasses and chains.
* [PayloadsAllTheThings — CSRF Injection](https://github.com/swisskyrepo/PayloadsAllTheThings/tree/master/CSRF%20Injection)
* [PortSwigger research — Bypassing SameSite cookie restrictions](https://portswigger.net/research/bypassing-samesite-cookie-restrictions)
* [HackerOne Hacktivity](https://hackerone.com/hacktivity) — disclosed CSRF-to-ATO reports.
* [OWASP — Cross-Site Request Forgery (CSRF)](https://owasp.org/www-community/attacks/csrf) · [CSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)
* [PortSwigger — CSRF](https://portswigger.net/web-security/csrf) · [SameSite cookie bypasses](https://portswigger.net/web-security/csrf/bypassing-samesite-restrictions)
* [MDN — SameSite cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Set-Cookie/SameSite)
* [CWE-352: Cross-Site Request Forgery](https://cwe.mitre.org/data/definitions/352.html)

---

CSRF abuses *who the server thinks you are*. The next bug abuses *which object you ask for*: **Insecure Direct Object References**, where the app checks that you're logged in but forgets to check that the data you requested is actually yours.
