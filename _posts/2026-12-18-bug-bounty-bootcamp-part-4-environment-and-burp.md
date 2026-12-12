---
mermaid: true
title: "Bug Bounty Bootcamp: Part 4 - Environment Setup and Traffic Interception with Burp"
date: 2026-12-18 09:00:00 +0200
categories: [Cyber Security, Web Security]
tags: [bug-bounty, bug-bounty-bootcamp, burp-suite, proxy, kali-linux, web-security, tooling, note-taking, vickie-li]
description: "A hunter is only as good as their lab. A study guide built from Chapter 4 of Vickie Li's Bug Bounty Bootcamp: choosing an operating system, how a web proxy intercepts traffic, installing and configuring Burp Suite with Firefox (including the CA certificate so you can read HTTPS), and the core Burp modules every hunter lives in — Proxy, Intruder, Repeater, Decoder and Comparer — plus a note-taking system that turns scattered findings into reportable bugs. Expanded with diagrams, extra sources and hands-on practice."
image:
  path: /assets/images/posts/bug-bounty-bootcamp/part-4-cover.png
  alt: "Bug Bounty Bootcamp Part 4 - Environment Setup and Traffic Interception with Burp"
series: "Bug Bounty Bootcamp"
toc: true
---

You'll save yourself endless headaches by hunting inside a well-oiled lab. This part builds that lab: pick an **operating system**, understand what a **web proxy** does and why it's non-negotiable, install and wire up **Burp Suite** with your browser (including the **CA certificate** that lets you read HTTPS), and get comfortable in Burp's core modules — **Proxy, Intruder, Repeater, Decoder, Comparer**. We finish with the least glamorous, most underrated skill in bug bounty: **taking notes** that turn a mess of weird behaviors into a reportable bug.

---

> **About this series.** I bought my own copy of *Bug Bounty Bootcamp* by Vickie Li (No Starch Press) and wrote these notes in my own words while studying it — a free, independent summary I'm sharing in the hope it helps someone getting into bug bounty. It is **not** a substitute for the book, which goes much deeper: if these notes help you, [buy a copy](https://nostarch.com/bug-bounty-bootcamp) and support the author. Everything here is for education and **authorized** testing only — test only systems you own or have explicit permission to test.
{: .prompt-info }

## Key Takeaways

- A **Unix-based OS** (Kali Linux or macOS) is easiest — most open-source hacking tools target it, and **Kali** ships Burp, recon tools and fuzzers preinstalled.
- A **proxy** sits between your browser and the server, letting you **see and modify** every request and response — the heart of web hacking.
- **Burp Suite** (Community is free) is the standard; use its **embedded browser** for zero setup, or configure **Firefox** to route through `127.0.0.1:8080`.
- To read **HTTPS**, install Burp's **CA certificate** in the browser — otherwise encrypted traffic stays opaque.
- Learn the five core modules: **Proxy** (intercept/modify), **Intruder** (automate/brute-force), **Repeater** (hand-tune one request), **Decoder** (encode/decode), **Comparer** (diff two messages).
- **Notes win bounties.** Track weird behaviors, tested features, and vuln knowledge in an organized, backed-up system — many bugs are *chains* you only spot from good notes.

---

## Which operating system should you use?

Your OS decides which tools are available. A **Unix-based system** — **Kali Linux** or **macOS** — is the path of least resistance, because most open-source hacking tools are written for it. **Kali** is purpose-built: it ships with Burp Suite, recon tools (DirBuster, Gobuster), and fuzzers (Wfuzz) ready to go. If you're on Windows, you can still hunt, but expect to learn different tools or run Kali in a VM/WSL.

---

## Why is a proxy the heart of web hacking?

A **proxy** is software that sits between your browser and the web servers you talk to. It intercepts your requests before they reach the server, and the server's responses before they reach you.

```mermaid
flowchart LR
    B["Browser"] <-->|"intercept + modify"| P["Proxy (Burp on 127.0.0.1:8080)"]
    P <-->|"forward"| S["Web server"]
```

Without a proxy, your browser and the server exchange messages automatically and you only ever see the final page. With one, you can **pause, read, and tamper with** every message — perform recon on the traffic, hunt for interesting requests, and exploit bugs by editing requests before they go out.

> **A concrete example.** You intercept the request that loads your inbox: `GET /emails/USER_ID` with a `Cookie: user_id=USER_ID`. Change `USER_ID` to someone else's and resend — if you can read their email, you've found an **IDOR**. That whole test only exists because a proxy let you see and edit the request.
{: .prompt-info }

The two popular proxies are **Burp Suite** and **OWASP ZAP**. This part uses Burp.

---

## How do you set up Burp Suite?

Burp comes in **Community** (free) and **Professional** (paid, adds a scanner, saved sessions and the full Intruder). Community is enough to learn and hunt.

```mermaid
flowchart TD
    DL["Install Burp Suite"] --> CHOICE{"Which browser?"}
    CHOICE -->|"Easiest"| EMB["Use Burp's embedded browser (traffic auto-routed)"]
    CHOICE -->|"Your own"| FF["Configure Firefox proxy to 127.0.0.1:8080"]
    FF --> CERT["Visit http://burp, install the CA certificate"]
    EMB --> GO["Intercept is On -> start hunting"]
    CERT --> GO
```

**Option A — the embedded browser.** Burp ships with a built-in Chromium. Click **Open Browser** in the Proxy tab and its traffic is routed through Burp with zero configuration. Perfect to start.

**Option B — your own Firefox.** Set Firefox's network proxy to **Manual**, pointing all protocols at **`127.0.0.1` port `8080`** (where Burp listens by default). Now every Firefox request flows through Burp.

### Reading HTTPS: install Burp's CA certificate

HTTPS encrypts traffic so only the browser and server can read it — which also blocks your proxy. The fix: tell the browser to **trust Burp as a certificate authority**. With Burp running and the proxy set, browse to **`http://burp`**, download the **CA Certificate**, then import it in Firefox under **Privacy and Security → Certificates → Authorities** and check **"Trust this CA to identify websites."** Restart the browser and you can now intercept both HTTP and HTTPS.

> **If requests don't appear in Burp,** the usual culprits are a missing or wrongly-imported CA certificate, or the browser proxy not pointing at `127.0.0.1:8080`. Re-check both.
{: .prompt-warning }

To confirm it works, turn **Intercept Is On** in the Proxy tab, visit a site, and click **Forward** — you should see the raw request, and the page should load after forwarding.

---

## Which Burp modules do you actually live in?

Five modules do the heavy lifting. Send a request to any of them by right-clicking it in the Proxy and choosing **Send to ...**.

```mermaid
flowchart LR
    PROX["Proxy (intercept, view, modify, forward)"] --> REP["Repeater (hand-tune one request)"]
    PROX --> INT["Intruder (automate / brute-force)"]
    PROX --> DEC["Decoder (encode / decode)"]
    PROX --> CMP["Comparer (diff two messages)"]
```

| Module | What it's for | Classic use |
| --- | --- | --- |
| **Proxy** | Intercept, read, modify and forward live traffic | Change `Accept-Language` to `de` and watch Google return German — proof you can tamper with requests |
| **Intruder** | Automate many requests with **payloads** at chosen **positions** | Brute-force a password field, or enumerate IDs in a request |
| **Repeater** | Manually modify and resend a **single** request, inspecting each response | Bypass a filter, test variations against one endpoint |
| **Decoder** | Encode/decode data (base64, hex, URL) with **Smart Decode** | Decode a token, tweak it, re-encode before forwarding |
| **Comparer** | Highlight the **differences** between two requests or responses | See how one changed parameter alters the response |

**Repeater vs Intruder** is the common confusion: Repeater is for *careful manual* edits to one request; Intruder is for *automated* volume (brute-forcing, enumeration). You save requests for your notes with right-click → **Copy URL**, **Copy as curl command**, or **Copy to file**.

---

## Your first bug, end to end: an IDOR

Everything so far — picking a program (Part 1), the HTTP and session model (Part 3), and this lab — pays off the first time you tamper with a request and see another user's data. Here's the whole loop on a deliberately vulnerable target (use a legal practice lab such as **PortSwigger Web Security Academy** or **OWASP Juice Shop** — never a live program out of scope).

```mermaid
flowchart LR
    A["Create two accounts A and B"] --> B["Browse as A through Burp"]
    B --> C["Intercept a request that returns A's data"]
    C --> D["Spot an ID you control (user_id, order, doc)"]
    D --> E["Send to Repeater, swap A's ID for B's"]
    E --> F{"Did you get B's data?"}
    F -->|Yes| G["IDOR confirmed - document and report"]
    F -->|No| H["Try other IDs/endpoints, or move on"]
```

1. **Set up two accounts, A and B.** You need a second identity to *prove* cross-user access — this is the detail weak reports forget.
2. **Browse as A with Intercept on.** Find a request that returns something private, for example:

   ```http
   GET /api/orders/1024 HTTP/1.1
   Host: shop.example.com
   Cookie: session=<A's session>
   ```

3. **Find the object reference you control** — here the order ID `1024`. Note B's own order ID (say `2048`) from B's account.
4. **Send the request to Repeater** and change the ID to B's:

   ```http
   GET /api/orders/2048 HTTP/1.1
   Host: shop.example.com
   Cookie: session=<A's session>
   ```

5. **Read the response.** If A's session gets back **B's order** (address, items, totals), the server never checked that the object belongs to the caller — that's an **Insecure Direct Object Reference (IDOR)**, a broken-access-control bug.
6. **Document it** straight into the Part 2 template: title ("IDOR on `/api/orders/{id}` exposes any user's order"), the two requests as PoC, and an impact line ("any authenticated user can read every order by enumerating sequential IDs").

> **Escalate before you report.** A single IDOR read is good; an IDOR you can **enumerate** (`2048`, `2049`, `2050`…) to dump *all* users' data is far more severe. Sequential, guessable IDs turn one finding into a mass data-exposure — note that in your impact section.
{: .prompt-tip }

That six-step loop — intercept, spot a reference, tamper, compare, confirm, document — is the core motion of web hunting. Most bug classes are a variation on it.

---

## What should you install next? (a recon starter kit)

Burp is your workbench; these fill out the lab for the recon and testing to come. All are free and standard on Kali.

| Tool | Does | Why it matters |
| --- | --- | --- |
| **subfinder / amass** | Subdomain enumeration | More subdomains = more attack surface, fewer duplicates |
| **httpx** | Probe which hosts are alive, grab titles/tech | Turns a huge subdomain list into live targets |
| **ffuf / Gobuster** | Content and directory fuzzing | Finds hidden endpoints, backups, admin panels |
| **nuclei** | Template-based vuln scanning | Fast pass for known issues and misconfigurations |
| **waybackurls / gau** | Pull historical URLs from archives | Surfaces old, forgotten, often-vulnerable endpoints |
| **FoxyProxy** | One-click browser proxy switching | Flip Burp on/off without digging through settings |

> **Tools find surface; you find bugs.** Automation is for *coverage* — enumerating assets and flagging the obvious. The bugs that pay come from understanding the app and chaining behavior by hand. Don't let a scanner become your whole methodology.
{: .prompt-warning }

---

## How should you take notes?

When you work large scopes or juggle targets, the information balloons fast. You rarely find a bug immediately — instead you spot weird behaviors and misconfigurations that aren't exploitable *yet* but combine into an attack later. Good notes are how you remember and chain them.

```mermaid
flowchart TD
    N["Notes system (plaintext / Markdown)"] --> T["Per-target folders"]
    T --> E["Interesting endpoints"]
    T --> F["New / hidden features"]
    T --> R["Recon results"]
    T --> B["Weird behaviors and minor bugs (chain fuel)"]
    T --> D["Draft reports and PoCs"]
    N --> K["Vuln knowledge: concept, impact, steps, sample PoC"]
```

Take notes on three things: **potential vulnerabilities** (weird behaviors, misconfigs, suspicious endpoints), your **hacking progress** (what you've tested, what's left — so you don't re-test the same feature), and **vuln knowledge** you're learning (concept, impact, exploitation steps, sample PoC). Keep them organized from day one — per-target folders with files for endpoints, features, recon, drafts and PoCs — in a tool you like (Sublime Text, **Obsidian** for Markdown, **XMind** for mind maps). Store them centrally (external drive or cloud) and **back them up**.

---

## Good Practice and Common Pitfalls

- **Start on Kali or macOS** so the book's tools "just work"; fight the OS later, not while learning.
- **Keep Intercept off by default**, flip it on when you want to catch a specific request — a wall of intercepts is paralyzing.
- **Install the CA certificate early.** Most "Burp sees nothing" problems are missing HTTPS trust or a wrong proxy setting.
- **Use Repeater for thinking, Intruder for volume.** Don't brute-force in Repeater or hand-edit in Intruder.
- **Isolate your target's traffic** — hunt in one browser, research in another — so your proxy history stays clean.
- **Write notes as you go, not after.** The chain you'll report next week lives in the "weird behavior" you jotted today.

---

## Hands-On Practice

- Install **Burp Suite Community**, open the **embedded browser**, and confirm **Intercept Is On** catches a request to any site.
- Configure **Firefox** to `127.0.0.1:8080`, install the **CA certificate**, and intercept an **HTTPS** site successfully.
- Reproduce the book's demo: intercept a request to Google, change **`Accept-Language`** to `de`, forward it, and see the page in German.
- Send a login request to **Intruder**, mark the password as a payload position, and run a small wordlist against a **lab** target (e.g. PortSwigger Academy).
- Set up a **notes folder** for one target with files for endpoints, features, recon and PoCs — and write your first three entries.

---

## Frequently Asked Questions

**What operating system is best for bug bounty hunting?**  
A Unix-based system — Kali Linux or macOS — because most open-source hacking tools target it. Kali is purpose-built and ships with Burp Suite, recon tools and fuzzers preinstalled. Windows works too, but you'll either learn different tools or run Kali in a VM or WSL.

**What does a proxy do, and why do I need one?**  
A proxy sits between your browser and the server, intercepting every request and response so you can read and modify them. Without it you only see the final rendered page; with it you can inspect traffic, find interesting requests, and exploit bugs by tampering with requests before they're sent. It's the core of web hacking.

**Why can't Burp see my HTTPS traffic?**  
HTTPS is encrypted, so by default Burp can't read it. You have to install Burp's CA certificate in your browser and trust it to identify websites — browse to `http://burp`, download the certificate, import it under the browser's certificate authorities, and restart. If requests still don't appear, double-check the proxy is set to `127.0.0.1:8080`.

**What's the difference between Burp's Repeater and Intruder?**  
Repeater is for manual, careful edits to a single request — you tweak it, resend, and study the response, ideal for bypassing filters or testing one endpoint. Intruder automates sending many requests with payloads at chosen positions, ideal for brute-forcing a password or enumerating IDs. Repeater is precision; Intruder is volume.

**Do I really need to take notes?**  
Yes — it's one of the highest-leverage habits in bug bounty. You rarely find a bug instantly; you accumulate weird behaviors and misconfigurations that only become a bug when chained. Organized, backed-up notes (per-target folders for endpoints, features, recon, PoCs, plus vuln knowledge) let you track progress, avoid re-testing, and assemble those chains.

---

## Related

- **[Part 3: How the Internet Works](/posts/bug-bounty-bootcamp-part-3-how-the-internet-works/)** — the HTTP, cookie and encoding fundamentals you'll watch flow through Burp.
- **[Part 1: Picking a Bug Bounty Program](/posts/bug-bounty-bootcamp-part-1-picking-a-program/)** — choose the target you'll point this lab at.
- **[OWASP WSTG v4.2 Explained — Part 1](/posts/owasp-wstg-part-1-introduction-and-methodology/)** — the methodology that turns a working lab into a repeatable test process.

---

## References

* [Bug Bounty Bootcamp — Vickie Li (No Starch Press)](https://nostarch.com/bug-bounty-bootcamp) — the book this series is built from.
* [Burp Suite — full documentation](https://portswigger.net/burp/documentation) — every module, in depth.
* [BApp Store — Burp extensions](https://portswigger.net/bappstore) — Autorize, Param Miner, Turbo Intruder, Logger++ and more.
* [OWASP ZAP — getting started](https://www.zaproxy.org/getting-started/) — the free proxy alternative.
* [Kali Linux — tools listing](https://www.kali.org/tools/) — what ships in the hunting distro.
* [Burp Suite Community Edition](https://portswigger.net/burp/communitydownload) · [Getting started with Burp Proxy](https://portswigger.net/burp/documentation/desktop/getting-started)
* [Installing Burp's CA certificate](https://portswigger.net/burp/documentation/desktop/external-browser-config/certificate) · [Repeater](https://portswigger.net/burp/documentation/desktop/tools/repeater) · [Intruder](https://portswigger.net/burp/documentation/desktop/tools/intruder)
* [OWASP ZAP — free alternative proxy](https://www.zaproxy.org/)
* [Kali Linux downloads](https://www.kali.org/get-kali/) · [FoxyProxy (manage browser proxies)](https://getfoxyproxy.org/)
* [PortSwigger Web Security Academy — free labs](https://portswigger.net/web-security)
* [Obsidian](https://obsidian.md/) · [XMind](https://www.xmind.net/) — note-taking and mind-mapping tools

---

That closes the four early-access chapters of **Bug Bounty Bootcamp**: you can now pick a program, write a report that pays, explain how the web works, and run a Burp-driven lab. From here the book heads into reconnaissance and the individual web vulnerabilities — XSS, open redirects, CSRF, IDOR, SQLi, SSRF and the rest — which this series will continue as those chapters land.
