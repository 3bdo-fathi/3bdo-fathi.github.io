---
mermaid: true
title: "Bug Bounty Bootcamp: Part 3 - How the Internet Works (for Hackers)"
date: 2026-12-17 09:00:00 +0200
categories: [Cyber Security, Web Security]
tags: [bug-bounty, bug-bounty-bootcamp, http, dns, cookies, sessions, jwt, same-origin-policy, web-security, vickie-li]
description: "You can't break what you don't understand. A study guide built from Chapter 3 of Vickie Li's Bug Bounty Bootcamp: the client-server model, DNS and ports, the anatomy of HTTP requests and responses (and what status codes tell a hacker), content encoding (base64, hex, URL), session cookies versus token-based auth, JSON Web Tokens and the classic ways they're forged (alg:none, HMAC/RSA key confusion, weak-key brute force), and the Same-Origin Policy that holds the web together — expanded with diagrams, extra sources and hands-on practice."
image:
  path: /assets/images/posts/bug-bounty-bootcamp/part-3-cover.png
  alt: "Bug Bounty Bootcamp Part 3 - How the Internet Works for Hackers"
series: "Bug Bounty Bootcamp"
toc: true
---

Finding web vulnerabilities is the art of exploiting weaknesses in how the web is built — so every good hacker needs the fundamentals in their bones. This part walks the whole path a request takes: from typing `google.com` to the page rendering, through **DNS, ports, HTTP requests and responses**, into the **security controls** that protect it — **content encoding, sessions and cookies, tokens and JWTs**, and the **Same-Origin Policy**. Along the way we flag the places a hacker pokes: status codes that leak structure, JWTs that can be forged, and the SOP that stands between a malicious tab and your bank session.

---

> **About this series.** I bought my own copy of *Bug Bounty Bootcamp* by Vickie Li (No Starch Press) and wrote these notes in my own words while studying it — a free, independent summary I'm sharing in the hope it helps someone getting into bug bounty. It is **not** a substitute for the book, which goes much deeper: if these notes help you, [buy a copy](https://nostarch.com/bug-bounty-bootcamp) and support the author. Everything here is for education and **authorized** testing only — test only systems you own or have explicit permission to test.
{: .prompt-info }

## Key Takeaways

- The web is **clients and servers**: clients request resources (HTML, CSS, JS, media), servers provide them. A web page is just a bundle of files.
- **DNS** translates a domain to an IP; a **port** picks the service (80 = HTTP, 443 = HTTPS) on that IP.
- **HTTP** is request/response: a request line + headers (+ optional body); a response with a **status code**, headers and body. Status codes (401/403/500) are recon gold.
- **Encoding is not encryption.** Base64, hex and URL-encoding make data travel safely but hide nothing — always decode what you see.
- **Session auth** stores identity server-side behind an unguessable **session ID** (sent as a cookie); **token auth** (e.g. **JWT**) carries identity *in* the token, signed so it can't be tampered with.
- **JWTs are forged** when the implementation slips: `alg:none`, HMAC/RSA key confusion, weak-key brute force, or secret-key leaks — and an unencrypted JWT leaks its payload to anyone.
- The **Same-Origin Policy** stops a script on one origin (scheme + host + port) from reading another origin's data — the rule that keeps a malicious site out of your logged-in sessions.

---

## What happens when you visit a URL? (the client-server model)

The internet is two kinds of devices: **clients** that request, and **servers** that provide. Your browser (a client) asks a web server for a page, and the server returns the files that make it up — HTML (structure), CSS (style), JavaScript (behavior), plus images and media. Servers also expose **APIs** so applications can request each other's data in a controlled way.

```mermaid
flowchart LR
    B["Browser (client)"] -->|"request resources"| S["Web server"]
    S -->|"HTML, CSS, JS, media"| B
```

---

## How does a name become a connection? (DNS and ports)

Every device online has an **IP address** (IPv4 like `123.45.67.89`, or IPv6). Humans can't remember those, so **DNS** acts as the internet's phone book, translating a domain into an IP. Then your browser connects to that IP on a **port** — a numbered slot (0–65535) that selects a service.

```mermaid
sequenceDiagram
    participant Browser
    participant DNS as DNS server
    participant Server as Web server
    Browser->>DNS: Where is www.example.com?
    DNS-->>Browser: It is at 93.184.216.34
    Browser->>Server: Connect to 93.184.216.34 on port 443
    Server-->>Browser: Here is the page
```

Conventions let the server route traffic instantly: **port 80** for HTTP, **port 443** for HTTPS (encrypted HTTP), 25 for email, 21 for FTP, and so on. One server offers many services at once because each listens on its own port.

---

## What's inside an HTTP request and response?

Once connected, client and server speak **HTTP** — a set of rules for structuring messages. The two most common methods are **GET** (retrieve data) and **POST** (submit data); others include PUT (update), DELETE (remove) and OPTIONS (ask which methods are allowed).

A request is a **request line** + **headers** (+ optional **body**):

```http
GET / HTTP/1.1
Host: www.example.com
User-Agent: Mozilla/5.0
Accept: text/html
Accept-Language: en-US
Cookie: session=@yJT$U4lx6F2QZx
Connection: close
```

Headers worth knowing as a hunter: `Host` (which site), `User-Agent` (client software), `Cookie` (your session), `Referer` (previous page), and `Authorization` (credentials).

A response carries a **status code**, headers, and the body (the actual content):

```http
HTTP/1.1 200 OK
Content-Type: text/html; charset=UTF-8
Set-Cookie: session=...; HttpOnly; Secure
Content-Security-Policy: default-src 'self'
X-Frame-Options: DENY

<!doctype html> ... <title>Example</title> ...
```

### What status codes tell a hacker

| Range | Meaning | Why a hunter cares |
| --- | --- | --- |
| **2xx** | Success | The request worked |
| **3xx** | Redirect | Open-redirect and auth-flow surface |
| **4xx** | Client error | **401/403** hint at hidden, access-controlled resources worth bypassing; **404** maps what exists |
| **5xx** | Server error | A **500** can leak stack traces and internal structure |

Response headers also shape the attack surface: `Set-Cookie`, `Location` (redirect target), `Access-Control-Allow-Origin` (CORS), `Content-Security-Policy` (resource origins), and `X-Frame-Options` (clickjacking defense).

---

## Encoding is not encryption

HTTP messages often carry **encoded** data so it survives transit uncorrupted — but encoding is **reversible by anyone**. Always decode what you see; it's one of the fastest ways to understand what an app is doing.

| Scheme | Example of `"Content Encoding"` | Notes |
| --- | --- | --- |
| **Base64** | `Q29udGVudCBFbmNvZGluZw==` | `A–Z a–z 0–9 + /`, `=` padding; **base64url** swaps `+ /` and drops padding (used in JWTs) |
| **Hex** | `436f6e74656e7420456e636f64696e67` | Base-16, more readable, larger |
| **URL** | `%43%6f%6e%74%65%6e%74...` | Each char as `%` + hex; used in URLs |

> **Decode everything.** Use **CyberChef** or Burp's Decoder on any opaque blob. Encryption (which *does* hide content) is different — servers sometimes encrypt payloads so interceptors can't read them, but a base64 string is not a secret.
{: .prompt-tip }

---

## How does a site remember you? (sessions vs tokens)

HTTP is stateless, so apps need a way to remember a logged-in user across requests. Two models dominate.

**Session-based auth:** on login the server creates a session, stores your identity server-side, and hands your browser an unguessable **session ID** as a **cookie**. Your browser attaches that cookie to every request; the server looks up the session to know it's you.

```mermaid
sequenceDiagram
    participant Browser
    participant Server
    Browser->>Server: Login as vickieli
    Server-->>Browser: Set-Cookie session = @yJT$U4lx6F2QZx
    Browser->>Server: Show my messages (Cookie: session = ...)
    Server-->>Browser: Sure, you are vickieli
```

**Token-based auth:** instead of storing state server-side, the server packs your identity *into* a **token** and signs it. Each request carries the token; the server validates the signature and reads your identity straight from it — no server-side session store needed.

```mermaid
flowchart LR
    L["User logs in"] --> SIGN["Server returns a signed token"]
    SIGN --> SEND["Client sends token on every request"]
    SEND --> VERIFY["Server verifies signature, reads identity, responds"]
```

The risk in token auth: if identity lives *in* the token, could a user edit it and become someone else? That's what the **signature** prevents — and what attackers go after.

---

## JSON Web Tokens — structure and how they're forged

A **JWT** has three base64url parts joined by dots: **header.payload.signature**.

```text
header:    { "alg": "HS256", "typ": "JWT" }
payload:   { "user_name": "admin" }
signature: HMAC/RSA over header + "." + payload, using a secret key

eyBhbGc...fQ . eyB1c2V...9 . 4Hb6ibbViPOzq9SJflsNGPWSk6B8F6EqVrkNjpXh7M
```

The header names the signing algorithm, the payload holds identity claims, and the signature proves the token wasn't tampered with — because only the server knows the secret key. Done right, that's secure. Done wrong, it's forgeable:

```mermaid
flowchart TD
    JWT["Attacking a JWT"] --> NONE["alg: none -> empty signature accepted"]
    JWT --> CONF["HMAC/RSA confusion -> sign with the public RSA key as HMAC secret"]
    JWT --> BF["Weak secret -> brute-force the key offline"]
    JWT --> LEAK["Secret key leaked via LFI / XXE / SSRF -> sign any token"]
    JWT --> READ["Unencrypted payload -> base64-decode and read sensitive claims"]
```

- **`alg: none`** — if the server honors it, a token with an **empty signature** is accepted. Originally a debugging feature; deadly if left on in production.
- **HMAC/RSA key confusion** — an app built for RSA (sign with private key, verify with the *public* key) may be tricked by switching `alg` to HMAC and signing with the **public key**, which the server then uses to verify.
- **Weak-key brute force** — you have the algorithm, the signed payload and the signature; a weak secret can be cracked offline.
- **Key leak** — another bug (directory traversal, **XXE**, **SSRF**) that reads the key file lets you sign arbitrary tokens.
- **Reading claims** — a JWT signature gives **integrity, not confidentiality**. If it isn't encrypted, anyone can base64-decode the payload and read whatever sensitive data it holds.

> **The takeaway:** a JWT is only as secure as its implementation. Always try to decode the token, test `alg:none` and algorithm confusion, and check whether the payload leaks sensitive information.
{: .prompt-warning }

### A JWT quick-test checklist

When you spot a JWT (three base64url blobs split by dots, often in an `Authorization: Bearer` header or a cookie), run through this before moving on:

```text
[ ] Decode all three parts (jwt.io / CyberChef). Note alg and every claim.
[ ] Sensitive data in the payload? (email, role, internal IDs) -> info leak.
[ ] Set "alg":"none", strip the signature -> still accepted? -> full forgery.
[ ] Flip a claim (role:user -> role:admin), keep the old signature -> accepted?
    -> signature not verified.
[ ] RS256 token? Try HS256 signed with the public key -> key-confusion forgery.
[ ] Short/guessable secret? Crack offline (hashcat -m 16500) -> sign any token.
[ ] Expired or reused token still works? -> no exp / replay checks.
[ ] Can another bug (LFI/XXE/SSRF) read the signing key file? -> sign anything.
```

Each "yes" is a finding on its own, and several chain straight into **account takeover** — forging a token with `role:admin` or another user's ID is as impactful as it gets.

---

## What stops a malicious tab from reading your bank? (the Same-Origin Policy)

The **Same-Origin Policy (SOP)** restricts how a script from one **origin** can interact with another origin's resources. Two URLs share an origin only if they match on **scheme + host + port**.

| URL vs `https://example.com/a` | Same origin? | Why |
| --- | --- | --- |
| `https://example.com/` | ✅ | Same scheme, host, port |
| `http://example.com/` | ❌ | Different scheme (http vs https) |
| `https://sub.example.com/` | ❌ | Different host |
| `https://example.com:8080/` | ❌ | Different port |

Why it matters: imagine you're logged into `onlinebank.com` and then open `attacker.com` in the same browser. A script on `attacker.com` can *send* a request to the bank (your cookies ride along automatically), but the **SOP blocks it from reading the response**. Without the SOP, any malicious tab could silently scrape every site you're logged into.

```mermaid
flowchart LR
    A["Script on attacker.com"] -->|"GET (cookies auto-attached)"| BANK["onlinebank.com"]
    BANK -->|"response with your data"| SOP{"Same-Origin Policy"}
    SOP -->|"blocks the read"| A
```

Many web vulnerabilities are, at heart, ways to *bend* the SOP — CORS misconfigurations, XSS (which runs *inside* the origin), and more.

---

## A note on learning to program

You don't have to be a master coder, but two skills pay off fast: a scripting language (**Python** or shell) to automate the repetitive parts of hunting, and the ability to **read JavaScript** — the language most sites ship. Reading a site's JS reveals hidden endpoints, client-side logic flaws, and leaked keys. Many top hunters say that's their edge.

---

## Good Practice and Common Pitfalls

- **Watch the status codes.** 401/403 mark access-controlled resources; 500s leak internals. They map the app for you.
- **Decode first, assume nothing.** A base64 or hex blob is not a secret — read it before theorizing.
- **Treat every JWT as suspect.** Decode it; test `alg:none` and HMAC/RSA confusion; check for sensitive claims.
- **Remember encoding ≠ encryption ≠ hashing.** Mixing these up leads to wrong conclusions about what's protected.
- **Learn the SOP cold.** Most client-side bugs (CORS, XSS, postMessage) are SOP-adjacent — you can't judge their impact without it.
- **Read the JavaScript.** Hidden endpoints and secret keys hide there in plain sight.

---

## Hands-On Practice

- Capture a real request/response pair in your proxy and **label every line** — request method, each header, status code, each response header.
- Grab a JWT (from a test app or [jwt.io](https://jwt.io)'s sample), **decode all three parts** by hand, and identify the algorithm and claims.
- In **CyberChef**, round-trip a string through base64, hex and URL-encoding so the three become second nature.
- Work the **DNS and HTTP** map from memory: domain → DNS → IP → port → request → response.
- Open two tabs and reason through which pairs of URLs are **same-origin** and which aren't, using the scheme/host/port rule.

---

## Frequently Asked Questions

**What's the difference between a client and a server?**  
A client (like your browser) requests resources; a server provides them. When you visit a site, your browser asks a web server for the page, and the server returns the files — HTML, CSS, JavaScript, images — that your browser assembles into what you see.

**Is base64 a form of encryption?**  
No. Base64 (and hex, and URL-encoding) is *encoding* — a reversible way to move data safely across the web. Anyone can decode it, so it hides nothing. Encryption, which actually protects confidentiality, is a separate mechanism. Always decode encoded data rather than treating it as secret.

**What is a JWT and how is it attacked?**  
A JSON Web Token is a signed token with three base64url parts — header, payload, signature — that carries a user's identity. Attacks exploit weak implementations: accepting `alg:none` (empty signature), HMAC/RSA key confusion, brute-forcing a weak secret, leaking the key via another bug, or reading sensitive data straight from an unencrypted payload.

**What's the difference between session-based and token-based authentication?**  
Session auth stores your identity server-side and gives your browser an unguessable session ID as a cookie; the server looks it up each request. Token auth packs your identity into a signed token (like a JWT) that the server verifies and reads directly, with no server-side session store. One keeps state on the server; the other keeps it in the token.

**What does the Same-Origin Policy actually protect against?**  
It stops a script on one origin (scheme + host + port) from reading another origin's data. So a malicious site can't read the responses from a bank you're logged into, even though your cookies are auto-attached to requests. It's the rule that isolates your logged-in sessions from hostile tabs, and bending it underlies CORS, XSS and related bugs.

---

## Related

- **[Part 2: Writing Reports That Get Paid](/posts/bug-bounty-bootcamp-part-2-writing-reports/)** — how to document the HTTP/session/token issues you find here.
- **[Part 4: Environment Setup and Burp](/posts/bug-bounty-bootcamp-part-4-environment-and-burp/)** — the proxy you'll use to intercept and tamper with these requests.
- **[OWASP WSTG v4.2 Explained — Part 1](/posts/owasp-wstg-part-1-introduction-and-methodology/)** — the structured testing methodology that builds on these fundamentals.

---

## References

* [Bug Bounty Bootcamp — Vickie Li (No Starch Press)](https://nostarch.com/bug-bounty-bootcamp) — the book this series is built from.
* [MDN — HTTP overview](https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview) · [HTTP cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Cookies) — the canonical reference.
* [RFC 9110 — HTTP Semantics](https://datatracker.ietf.org/doc/html/rfc9110) — the spec itself.
* [PortSwigger Web Security Academy](https://portswigger.net/web-security) — free, hands-on web fundamentals and labs.
* [HackTricks — pentesting web methodology](https://book.hacktricks.xyz/pentesting-web) — practical mapping of the web stack to attacks.
* [MDN: An overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview) · [HTTP response status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)
* [MDN: Same-Origin Policy](https://developer.mozilla.org/en-US/docs/Web/Security/Same-origin_policy) · [HTTP cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Cookies)
* [jwt.io — decode and inspect JSON Web Tokens](https://jwt.io/) · [RFC 7519: JSON Web Token](https://datatracker.ietf.org/doc/html/rfc7519)
* [OWASP JWT for Java Cheat Sheet (attacks and defenses)](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_for_Java_Cheat_Sheet.html)
* [CyberChef — encode/decode toolkit](https://gchq.github.io/CyberChef/) · [Percent-encoding (Wikipedia)](https://en.wikipedia.org/wiki/Percent-encoding)
* [Eloquent JavaScript, 3rd ed. — Marijn Haverbeke (free online)](https://eloquentjavascript.net/)

---

Next up, **Part 4** gets your hands dirty: building a hacking lab — operating system, browser and proxy, installing **Burp Suite** (including the CA certificate for HTTPS), and learning its core modules (Proxy, Intruder, Repeater, Decoder, Comparer) — plus how to take notes that actually help you find bugs.
