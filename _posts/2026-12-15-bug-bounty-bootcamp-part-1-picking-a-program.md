---
mermaid: true
title: "Bug Bounty Bootcamp: Part 1 - Picking a Bug Bounty Program"
date: 2026-10-28 09:00:00 +0200
categories: [Cyber Security, Web Security]
tags: [bug-bounty, bug-bounty-bootcamp, hackerone, bugcrowd, vdp, program-scope, reconnaissance, web-security, appsec, vickie-li]
description: "The first decision in bug bounty hunting isn't which payload to fire — it's which program to attack. A study guide built from Chapter 1 of Vickie Li's Bug Bounty Bootcamp: the asset types you can hack (web, mobile, API, source, IoT), platforms versus self-hosted programs, how to read scope / payout / response-time metrics, public versus private programs and how to earn invites, and a concrete beginner strategy for picking a program you can actually succeed in — expanded with extra sources, diagrams and hands-on practice."
image:
  path: /assets/images/posts/bug-bounty-bootcamp/part-1-cover.png
  alt: "Bug Bounty Bootcamp Part 1 - Picking a Bug Bounty Program"
series: "Bug Bounty Bootcamp"
part: 1
toc: true
---

This series is a study guide built from **Vickie Li's _Bug Bounty Bootcamp_** (No Starch Press), reworked into standalone notes and **expanded with extra sources, diagrams and hands-on practice**. Part 1 covers the very first skill — **picking a program**. Before any recon or payloads, you choose a target, and that choice quietly decides how fast you learn, how much you earn, and whether you find anything at all. A **bug bounty program** is an initiative where a company *invites* hackers to attack its products and rewards valid findings. The question this part answers: given hundreds of programs, how do you pick one you can actually **succeed in**, especially as a beginner?

---

> **About this series:** I bought my own copy of *Bug Bounty Bootcamp* by Vickie Li (No Starch Press) and wrote these notes in my own words while studying it — a free, independent summary I'm sharing in the hope it helps someone getting into bug bounty. It is **not** a substitute for the book, which goes much deeper: if these notes help you, [buy a copy](https://nostarch.com/bug-bounty-bootcamp) and support the author. Everything here is for education and **authorized** testing only — test only systems you own or have explicit permission to test.
{: .about-series }

## Key Takeaways

- A **bug bounty program** is a company inviting hackers to find and report vulnerabilities, usually for money, reputation, or both — authorized, legal hacking inside a defined **scope**.
- **Asset type** is your first filter: social sites, general web apps, mobile apps, APIs, source code, and hardware/IoT each demand a different skill set and have different competition levels.
- **Platforms** (HackerOne, Bugcrowd, Intigriti, Synack, Cobalt) add transparency, logistics and mediation; **self-hosted** programs (Google, Apple, Meta, GitHub) cut out the middleman but offer less recourse.
- Read a program's **metrics** before you commit: **scope** (what and which vulns are in bounds), **payout amounts**, and **response time**.
- **Scope is law.** In-scope assets are fair game; **hacking an out-of-scope asset is illegal**, no matter how interesting the bug.
- **Private programs** are less crowded and faster-responding — you earn invites by submitting valid, high-impact bugs to public programs and behaving professionally.
- **Beginner strategy:** favor **large-scope** and **unpaid (VDP)** programs with **fast response times** to dodge competition and get feedback quickly.

---

## What is a bug bounty program, and why do they exist?

A **bug bounty program** is a standing invitation: a company says "attack these assets, within these rules, and we'll reward valid vulnerability reports." It is **crowdsourced security testing** — thousands of independent researchers probing an app around the clock, far more than any in-house team could staff.

It wasn't always like this. Reporting a bug to a company once risked a lawsuit more than a reward. **Netscape** launched the first program in **1995**; **Mozilla** followed in **2004**; but the practice only went mainstream when **Google (2010)** and **Facebook (2011)** launched theirs. In **2012**, **HackerOne** and **Bugcrowd** launched as dedicated platforms, and bug-bounty-as-a-service was born. Today everyone from startups to the **US Department of Defense** runs one.

```mermaid
flowchart LR
    C["Company (defines scope and rewards)"] -->|invites| H["Hundreds of hackers"]
    H -->|submit report| P["Program / platform"]
    P -->|triage and validate| C
    C -->|bounty plus fix| H
```

> One term to keep straight: in the wider industry, a **security program** means an organization's policies, standards and procedures. In this series, **program** always means a company's **bug bounty operation**.
{: .prompt-info }

---

## Which asset types can you actually hack?

In a bug bounty program, an **asset** is any application, website, or product you're allowed to attack. Asset type is the single biggest factor in **which skills you need** and **how crowded the program is**. Match the asset to your strengths.

| Asset type | What it is | Skills you need | Competition |
| --- | --- | --- | --- |
| **Social sites** | Apps where users interact (HackerOne, Meta, GitHub, X) | Proxy use, XSS, IDOR, some JS/web-dev | **High** — low barrier, huge attack surface |
| **General web apps** | No user-to-user interaction (Google, DoD, banking) | Client- **and** server-side web vulns, proxy | Medium — smaller attack surface |
| **Mobile apps** | Android / iOS / Windows apps | Web skills **plus** cert-pinning bypass, mobile reversing, crypto | Lower — needs a device lab |
| **APIs** | Specs for machine-to-machine access (JSON/XML over HTTP) | Web/mobile skills, focus on data leaks and injection | Varies — heightened when a new API version ships |
| **Source code / executables** | Open-sourced code or binaries (Internet Bug Bounty, PHP, WordPress) | Code review, fuzzing, the project's tech stack | **Low** — more skill required |
| **Hardware / IoT** | Cars, TVs, thermostats (Tesla, Ford) | Deep device familiarity, IoT vulns, reverse engineering, wireless | **Lowest** — needs the physical device |

The pattern is clear: **the higher the barrier to entry, the less competition** — and less competition means fewer duplicates and easier finds for those who do participate.

```mermaid
flowchart TD
    A["Pick by your skill set"] --> B{"What can you hack?"}
    B -->|"Beginner, web"| S["Social sites and general web apps"]
    B -->|"Web plus device lab"| M["Mobile apps"]
    B -->|"Can read code"| SC["Source code and APIs"]
    B -->|"Own the hardware"| IOT["Hardware and IoT"]
    S --> R["Match asset to strengths"]
    M --> R
    SC --> R
    IOT --> R
```

If you're new, **start with social sites**: there are many programs, a vast attack surface, and a diverse range of bugs (IDOR, info leaks, account takeover, XSS) that will teach you web security fast. The trade-off is that they're the **most competitive**.

---

## Platform or self-hosted: where should you hunt?

Companies run programs in two ways: on a **bug bounty platform**, or **independently** on their own site. Each has real trade-offs.

**Bug bounty platforms** (HackerOne, Bugcrowd, Intigriti, Synack, Cobalt) sit between you and the security team. They handle payment, communication, triage, deduplication, and reputation scoring — and they can **invite experienced hackers to private programs** based on your stats.

```mermaid
flowchart LR
    H["Hacker"] -->|one report format| PF["Platform"]
    PF -->|triage, dedupe, pay| T1["Company A security team"]
    PF --> T2["Company B security team"]
    PF --> T3["Company C security team"]
    PF -->|reputation and private invites| H
```

| | Platforms | Self-hosted programs |
| --- | --- | --- |
| **Transparency** | High — disclosed reports, triage rates, payout and response stats | Often low |
| **Logistics** | Handled (payment, tax, follow-up) | You email the team and chase it yourself |
| **Reputation / invites** | Points unlock invite-only private programs | None |
| **Conflict resolution** | Platform can **mediate** disputes | No recourse on the final decision |
| **Downside** | Third-party **triagers** may not know the product; public programs are **crowded** | No middleman at all — you handle everything |

Many big names — **Google, Apple, Meta, Medium** — run self-hosted programs you find by searching "`Company_Name` bug bounty program". There's no universally right answer: platforms are friendlier to start, but a self-hosted program often means **talking directly to the engineers** who built the feature, which is a great way to learn.

---

## How do you read a program's metrics?

Every program page lists metrics that predict how easy it'll be to find bugs, how much you'll earn, and how painlessly the program runs. Three matter most.

### Scope — what and how you're allowed to hack

Scope has two halves. **Asset scope** lists which domains, products and apps are in or out of bounds. **Vulnerability scope** lists which bug classes count.

```text
In-scope assets            Out-of-scope assets
  a.example.com              dev.example.com
  b.example.com              test.example.com
  users.example.com

Out-of-scope vulnerabilities (typical)
  Self-XSS
  Clickjacking
  Missing HTTP headers / best-practice-only issues
  Denial-of-service
  Known-vulnerable libraries without a working exploit
  Automated-scanner output without proof of exploitability
```

> **Scope is not a suggestion — it's the law.** In-scope assets are authorized; **attacking an out-of-scope asset is illegal**, full stop. Read the policy carefully and repeatedly. The most common reason reports get marked **N/A** is that they're out of scope.
{: .prompt-danger }

For a beginner, a **large scope is a gift**: more target apps and pages means more obscure, overlooked surface, which means **less competition and fewer duplicates**. A large *vulnerability* scope means more bug classes are welcome, so you can play to your strengths.

### Payout amounts — VDP versus paid

Programs split into two kinds by reward. **Vulnerability Disclosure Programs (VDPs)** pay no money — only reputation and swag. **Bug bounty programs** pay cash, scaled by severity.

```mermaid
flowchart TD
    P["A program"] --> Q{"Does it pay money?"}
    Q -->|No| VDP["VDP (reputation-only): less crowded, great for learning and invites"]
    Q -->|Yes| BB["Bug bounty: pays by severity (low ~ 50 to 500 USD, critical 10k USD plus)"]
```

Low-impact issues typically pay **\$50–\$500**; critical issues can run **\$10,000+**, and the ceiling keeps rising — Apple advertises up to **\$1,000,000** for the most severe bugs. You'll find a program's numbers in its **payout table**.

### Response time — how fast the team moves

Finally, check **average response and triage times**. Slow programs are frustrating and kill your momentum — especially early, when fast feedback is how you turn mistakes into skill. **Prioritize programs with fast response times.**

---

## Public or private: how do you get into private programs?

Most platforms split programs into **public** (anyone may hack) and **private** (invite-only). Private programs are **less crowded, respond faster, and produce fewer duplicates** — many top hunters say most of their findings come from private programs.

```mermaid
flowchart LR
    START["Start on public programs"] --> V["Submit valid, high-impact bugs"]
    V --> REP["Earn reputation points"]
    REP --> INV["Private invites unlock"]
    INV --> EASY["Less competition, faster responses, fewer dupes"]
    SPAM["Spam / rude conduct"] -.->|reputation drops, bans| X["No invites"]
```

How to earn invites:

- **Submit valid bugs to public programs first** — reputation points are the currency, and high-impact bugs earn them fastest.
- On some platforms (e.g. HackerOne) you can also unlock invites by **completing tutorials or CTF challenges**.
- **Don't spam.** Submitting non-issues *lowers* your reputation; most platforms gate invites on a points threshold.
- **Be polite and professional.** Rudeness gets you banned and kills invites from other companies too.

---

## A quick comparison of popular programs

After shortlisting a few programs, line up their properties side by side. Here's the kind of comparison the book uses — adapted; always read the live policy, since scopes and payouts change.

| Program | Asset type | In scope (sample) | Payout | Response time |
| --- | --- | --- | --- | --- |
| **HackerOne** | Social site | `hackerone.com`, `api.hackerone.com`, `*.vpn.hackerone.net` — any vuln except exclusions | ~\$500–\$15,000+ | Fast (≈5h to respond, ≈15h to triage) |
| **Meta (Facebook)** | Social, non-social, mobile, IoT, source | Instagram, WhatsApp, Oculus, Workplace, FB open source — any vuln except exclusions | \$500 minimum | Generally fast |
| **GitHub** | Social site | `blog.github.com`, `community.github.com`, `resources.github.com` and more | ~\$617–\$30,000 | Fast (≈11h to respond, ≈23h to triage) |

---

## How should a beginner pick a program?

The industry is more competitive every year, so pick a program you can **win in from day one**. Before you've built a hunter's intuition, you'll lean on low-hanging fruit and known techniques — and so will everyone else, often faster than you. The counter is to pick targets experienced hunters **skip**.

| Strategy | Why it works |
| --- | --- |
| **Go for VDPs first** | Unpaid programs are ignored by money-focused hunters, so they're less crowded — and the reputation you earn unlocks paid private invites. |
| **Pick large-scope programs** | More assets and pages dilute the competition; fewer hunters touch any single asset. |
| **Favor fast response times** | Rapid feedback keeps you motivated and turns mistakes into skill faster. |
| **Check the program's reputation** | Read disclosed reports — does the team treat reporters well, pay fairly, and help you learn? |

> **Avoid programs that waste your time.** Signs to steer clear: long response times, consistently low bounties, scopes so narrow the program exists only for PR, or teams that downplay severity to avoid paying. You can spot these from disclosed reports and platform stats.
{: .prompt-warning }

---

## Good Practice and Common Pitfalls

- **Read the policy before you touch anything.** Scope, exclusions, and rules of engagement first — every time.
- **Never stray out of scope.** It's illegal and it's the top reason reports get rejected as N/A.
- **Match the asset to your skills.** Don't start on hardware if you've never intercepted an HTTP request; start on web and grow outward.
- **Don't program-hop.** Jumping targets every few hours is why many beginners find nothing — pick one and dig in.
- **Prefer less-crowded programs** (private, VDP, large-scope) to cut duplicates.
- **Behave professionally from report one** — your reputation is the asset that unlocks everything else.

---

## Hands-On Practice

- Make a free account on **HackerOne** and **Bugcrowd**, open the program directory, and **read five full policy pages** — note each program's asset scope, out-of-scope vulns, payout range and response times.
- Pick one social-site program and **write down three asset types** in its scope and three vulnerabilities that are explicitly **out of scope**.
- Find a **VDP (reputation-only) program** with a large scope and bookmark it as your practice target.
- Read **three disclosed reports** on a program you like; note how the hunter demonstrated impact and how the team responded.
- Build a simple **target shortlist** (a notes file): program, asset type, scope size, pays/VDP, response time, why you picked it.

---

## Frequently Asked Questions

**What exactly is a bug bounty program?**  
A standing invitation from a company for hackers to find and report security vulnerabilities in its products, usually for monetary rewards, reputation, or both. It's authorized, legal hacking inside a clearly defined scope and set of rules — crowdsourced security testing at scale.

**Is bug bounty hunting legal?**  
Yes, *within the program's scope and rules*. The program is your authorization. Attacking assets or using techniques the policy marks out of scope is **not** authorized and can be illegal, so read the policy carefully and stay inside the lines.

**What's the difference between a VDP and a bug bounty program?**  
A Vulnerability Disclosure Program (VDP) accepts reports but pays **no money** — only reputation and sometimes swag. A bug bounty program pays **cash**, scaled to severity. VDPs are less crowded, making them great for learning and for earning the reputation that unlocks paid private invites.

**Should I hack on a platform like HackerOne or on a self-hosted program?**  
Platforms are easier to start with: they handle payment and communication, show transparency stats, and can mediate disputes and send private invites. Self-hosted programs cut out the middleman and often let you talk directly to the engineers, but give you less recourse. Many hunters do both.

**How do I get invited to private programs?**  
Submit valid, high-impact bugs to public programs to build reputation points, avoid spamming (it lowers your score), and stay professional in every interaction. On some platforms you can also earn invites by completing tutorials or CTF challenges.

---

## Related

- **[OWASP WSTG v4.2 Explained — Part 1](/posts/owasp-wstg-part-1-introduction-and-methodology/)** — the testing methodology behind the web vulnerabilities you'll hunt for in these programs.
- **[Application Security & DevSecOps — Part 1](/posts/appsec-devsecops-part-1-introduction-and-roadmap/)** — the defender's view of the same bugs: how teams build security in and triage what you report.
- **[HackerOne Hacktivity](https://hackerone.com/hacktivity)** — a live feed of disclosed reports to learn what real, paid bugs look like.

---

## References

* [Bug Bounty Bootcamp — Vickie Li (No Starch Press)](https://nostarch.com/bug-bounty-bootcamp) — the book this series is built from.
* [HackerOne — program directory](https://hackerone.com/directory/programs) · [Bugcrowd](https://www.bugcrowd.com/bug-bounty-list/) · [Intigriti](https://www.intigriti.com/programs) — where to find programs and read their scope.
* [Google Bug Hunter University](https://bughunters.google.com/) — how a top VRP thinks about scope and impact.
* [disclose.io](https://disclose.io/) — safe-harbor and standardized disclosure policy terms.
* [Real-World Bug Hunting — Peter Yaworski (No Starch)](https://nostarch.com/bughunting) — a companion full of real disclosed bugs.
* [HackerOne](https://www.hackerone.com/) · [Hacktivity (disclosed reports)](https://hackerone.com/hacktivity) · [Severity / CVSS calculator](https://docs.hackerone.com/en/articles/8368457-severity)
* [Bugcrowd](https://www.bugcrowd.com/) · [Vulnerability Rating Taxonomy (VRT)](https://bugcrowd.com/vulnerability-rating-taxonomy)
* [Intigriti](https://www.intigriti.com/) · [Synack](https://www.synack.com/) · [Cobalt](https://www.cobalt.io/)
* [Internet Bug Bounty](https://www.hackerone.com/internet-bug-bounty)
* [Google Bug Hunters / VRP](https://bughunters.google.com/) · [Apple Security Bounty](https://security.apple.com/bounty/) · [Meta Bug Bounty](https://bugbounty.meta.com/) · [GitHub Security Bug Bounty](https://bounty.github.com/)
* [CVSS v3.1 Specification (FIRST)](https://www.first.org/cvss/v3.1/specification-document) · [CVSS Calculator](https://www.first.org/cvss/calculator/3.1)
* [disclose.io — standardized safe-harbor / disclosure terms](https://disclose.io/)
* [US DoD Vulnerability Disclosure Program (HackerOne)](https://hackerone.com/deptofdefense)
* [History of bug bounty programs (Wikipedia)](https://en.wikipedia.org/wiki/Bug_bounty_program)

---

Next up, **Part 2** moves from *picking* a program to *succeeding* in one: how to write a vulnerability report that actually gets paid, how to work with a security team through every report state, and what to do when you hit the inevitable bug slump.
