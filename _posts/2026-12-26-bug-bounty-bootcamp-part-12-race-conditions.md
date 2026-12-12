---
mermaid: true
title: "Bug Bounty Bootcamp: Part 12 - Race Conditions"
date: 2026-12-26 09:00:00 +0200
categories: [Cyber Security, Web Security]
tags: [bug-bounty, bug-bounty-bootcamp, race-condition, toctou, concurrency, business-logic, web-security, vickie-li]
description: "Doing a once-only action more than once. A study guide built from Chapter 12 of Vickie Li's Bug Bounty Bootcamp: what race conditions and TOCTOU bugs are, how to spot limit-check and balance-update endpoints, how to exploit them with parallel requests (including single-packet timing), how to measure and confirm the effect, real impacts like double-spend and coupon stacking, and the fixes — locking, atomic operations and idempotency. Expanded with diagrams and hands-on practice."
image:
  path: /assets/images/posts/bug-bounty-bootcamp/part-12-cover.png
  alt: "Bug Bounty Bootcamp Part 12 - Race Conditions"
series: "Bug Bounty Bootcamp"
toc: true
---

A **race condition** is a bug in *timing*: the application checks something and then acts on it, assuming nothing changed in between — but if two requests arrive close enough together, both pass the check before either finishes acting. That gap (a **TOCTOU**, time-of-check to time-of-use window) lets an attacker redeem a one-time coupon twice, withdraw more than a balance allows, or bypass a limit meant to be enforced once. This part covers how to spot race-prone endpoints, exploit them with parallel requests, confirm the effect, and the fixes that close the window.

---

> **About this series.** I bought my own copy of *Bug Bounty Bootcamp* by Vickie Li (No Starch Press) and wrote these notes in my own words while studying it — a free, independent summary I'm sharing in the hope it helps someone getting into bug bounty. It is **not** a substitute for the book, which goes much deeper: if these notes help you, [buy a copy](https://nostarch.com/bug-bounty-bootcamp) and support the author. Everything here is for education and **authorized** testing only — test only systems you own or have explicit permission to test.
{: .prompt-info }

## Key Takeaways

- A **race condition** occurs when concurrent operations interleave in a way the developer didn't anticipate, breaking an assumption that a check and its action are atomic.
- The core pattern is **TOCTOU** — the state is checked, then used, with a window between where it can change.
- Prime targets: anything meant to happen **once** or be **limited** — coupon/gift-card redemption, balance/withdrawal, vote/like, follow, invite, rate limits, one-time tokens.
- Exploit by sending **many requests in parallel** so several pass the check before any updates state; modern tooling (Burp's parallel/single-packet attack) minimizes timing jitter.
- Confirm by measuring the **end state** (redeemed N times, balance went negative, limit exceeded) — not just response codes.
- Impact: **double-spend**, **coupon/credit stacking**, **limit bypass**, sometimes **privilege or quota abuse**.
- Fixes: **locking**, **atomic DB operations**, **idempotency keys**, and enforcing limits at the data layer.

---

## What is a race condition?

Consider "redeem this coupon once." The code reads *is the coupon unused?* (check), then marks it used and credits the account (use). If two requests both read "unused" before either writes "used," both proceed — the coupon is redeemed twice.

```mermaid
flowchart TD
    R1["Request A: check 'unused?' -> yes"] --> R2["Request B: check 'unused?' -> yes"]
    R2 --> U1["A: mark used + credit"]
    U1 --> U2["B: mark used + credit (again!)"]
    U2 --> BUG["Coupon redeemed twice"]
```

The developer assumed the check and the update were a single indivisible step. Under concurrency they aren't, and that gap is the vulnerability.

---

## Which endpoints are race-prone?

Look for actions whose correctness depends on a **limit** or a **once-only** rule enforced in application code rather than the database:

- **Financial** — withdraw/transfer against a balance, redeem gift cards or store credit, apply discounts.
- **Coupons/promos** — single-use codes, referral bonuses, "one per account" rewards.
- **Quotas/limits** — daily send caps, free-trial activations, rate-limited actions, vote/like/follow once.
- **One-time tokens** — invites, password-reset or email-verification links meant to be consumed once.
- **State transitions** — approve/cancel, claim/assign, upgrade/downgrade.

```mermaid
flowchart LR
    SCAN["Scan features for<br/>'once' / 'limited' rules"] --> FIN["Balances, credits, payouts"]
    SCAN --> PROMO["Single-use coupons/referrals"]
    SCAN --> QUOTA["Quotas, rate limits, votes"]
    SCAN --> TOK["One-time tokens"]
    FIN --> TEST["Candidate for parallel-request test"]
    PROMO --> TEST
    QUOTA --> TEST
    TOK --> TEST
```

---

## How do you exploit a race condition?

The technique is to fire the same request **many times concurrently**, so multiple copies reach the check before any reaches the write.

1. **Capture the request** (e.g. the coupon-redeem POST) in Burp.
2. **Send it in parallel.** Use Burp Repeater's **"Send group in parallel"** (which uses the single-packet attack for HTTP/2 to remove network-timing differences), or Intruder with many threads, or a script with concurrent requests.
3. **Reduce jitter.** The tighter the requests arrive, the wider the effective window — single-packet/last-byte-sync techniques matter for small windows.
4. **Measure the end state**, not individual responses.

```mermaid
flowchart LR
    CAP["Capture the once-only request"] --> DUP["Duplicate it N times"]
    DUP --> PAR["Send all in parallel<br/>(single-packet / last-byte sync)"]
    PAR --> OBS["Observe final state"]
    OBS --> WIN{"Action happened > once?"}
    WIN -->|"Yes"| CONF["Race condition confirmed"]
    WIN -->|"No"| TUNE["Tighten timing / add requests / find smaller window"]
    TUNE --> PAR
```

> **The single-packet attack matters.** Over HTTP/2 you can send the final bytes of many requests in one TCP packet, so the server processes them almost simultaneously — defeating defenses that assumed requests arrive milliseconds apart. If sequential sending shows nothing, try true parallel sync before concluding the endpoint is safe.
{: .prompt-tip }

---

## How do you confirm and measure the effect?

Response codes lie here — several requests may all return `200 OK` while only one "should" have. Confirm by checking the **persistent result**:

- The coupon shows **two redemptions**, or two credits landed.
- The **balance went negative** or exceeded what the limit allowed.
- You hold **more of the limited resource** than the rule permits (e.g. votes, invites, trial activations).

> **Prove it on your own accounts, minimally.** Demonstrate the limit was broken once or a few times (coupon redeemed twice, one extra withdrawal) — enough to show the flaw. Don't repeatedly drain real value or stack a bug into large financial impact on a live system; describe the scalable impact instead.
{: .prompt-warning }

---

## What's the real-world impact?

```mermaid
flowchart LR
    RACE["Race condition"] --> DS["Double-spend / over-withdraw"]
    RACE --> STACK["Coupon / credit stacking"]
    RACE --> LIMIT["Rate-limit / quota bypass"]
    RACE --> MULTI["Multiple one-time rewards / invites"]
    DS --> MONEY["Direct financial loss"]
    STACK --> MONEY
```

- **Double-spend / over-withdrawal** — withdraw or transfer more than the balance; the classic high-severity case.
- **Coupon and credit stacking** — apply a single-use discount or bonus multiple times.
- **Limit bypass** — exceed send caps, trial activations, or voting limits.
- **Duplicate state** — claim the same once-only reward, invite, or resource repeatedly.

Financial endpoints make race conditions some of the better-paying business-logic bugs.

---

## How are race conditions prevented?

```mermaid
flowchart TD
    OP["Concurrent operation"] --> LOCK["Locking (row/record mutex)"]
    OP --> ATOMIC["Atomic DB ops<br/>(conditional UPDATE, counters)"]
    OP --> IDEM["Idempotency keys<br/>(dedupe retries)"]
    OP --> CONSTRAINT["DB constraints<br/>(unique, CHECK balance >= 0)"]
    LOCK --> SAFE["Check + use are indivisible"]
    ATOMIC --> SAFE
    IDEM --> SAFE
    CONSTRAINT --> SAFE
```

- **Make check-and-act atomic** — use a single conditional update (`UPDATE ... WHERE balance >= :amount`) or database-level counters so the check and the change can't be split.
- **Locking** — acquire a lock on the record (row-level or distributed) for the duration of the operation.
- **Idempotency keys** — require a client-supplied key so retries/duplicates of the same logical action are collapsed into one.
- **Database constraints** — unique constraints on "one per user" rows and `CHECK` constraints (e.g. balance can't go negative) catch what app logic misses.

---

## Tools of the Trade

| Tool | Role |
| --- | --- |
| **Burp Repeater — "Send group in parallel"** | Single-packet attack (HTTP/2) / last-byte sync — the gold standard |
| **Turbo Intruder** (Burp extension) | Scriptable high-concurrency races; `race-single-packet-attack.py` template |
| **`race-the-web` / custom scripts** | Fire N identical requests concurrently |
| **`asyncio`+`aiohttp` / Go goroutines** | Roll your own tight parallel client |
| **DevTools / DB view / account UI** | Measure the end state (the real confirmation) |

```mermaid
flowchart LR
    CAP["Capture the once-only request"] --> TI["Turbo Intruder: queue N copies"]
    TI --> SP["engine.openGate / last-byte sync"]
    SP --> FIRE["Release all at once"]
    FIRE --> STATE["Inspect end state (balance/redemptions)"]
    STATE --> WIN{"Happened > once?"}
    WIN -->|"Yes"| CONF["Confirmed"]
    WIN -->|"No"| TUNE["More requests / tighter sync / smaller window"]
    TUNE --> FIRE
```

> **Use the single-packet attack, not raw threads.** Over HTTP/2, Burp's parallel send and Turbo Intruder's `race-single-packet-attack` template deliver the final bytes of many requests in one packet, collapsing network jitter. This is often the difference between "not vulnerable" and a confirmed double-spend.
{: .prompt-tip }

---

## Command & Payload Cheat Sheet

Turbo Intruder script (single-packet race on a coupon-redeem request):

```python
def queueRequests(target, wordlists):
    engine = RequestEngine(endpoint=target.endpoint, concurrentConnections=1,
                           engine=Engine.BURP2)          # HTTP/2 single-packet
    for i in range(30):
        engine.queue(target.req, gate='race1')
    engine.openGate('race1')                              # release all together

def handleResponse(req, interesting):
    table.add(req)
```

Minimal async racer (your own test lab):

```python
import asyncio, aiohttp
URL="https://target/api/coupon/redeem"; COOKIES={"session":"<A>"}
BODY={"code":"WELCOME50"}
async def hit(s): 
    async with s.post(URL,json=BODY,cookies=COOKIES) as r: return r.status
async def main():
    async with aiohttp.ClientSession() as s:
        print(await asyncio.gather(*[hit(s) for _ in range(30)]))
asyncio.run(main())
```

Confirmation is **state-based**, not status-code based:

```bash
# after the burst, check the real effect
curl -s -H "Cookie: session=<A>" https://target/api/wallet | jq '.balance, .coupons'
# balance went negative / coupon shows 2+ redemptions / limit exceeded = confirmed
```

Prime targets to point this at: `redeem`, `withdraw`, `transfer`, `vote`, `like`, `follow`, `invite`, `apply-coupon`, `activate-trial`, one-time-token consumption.

---

## Good Practice and Common Pitfalls

- **Target "once/limited" logic specifically** — race conditions hide behind any rule enforced in app code instead of the data layer.
- **Use true parallelism** (single-packet/last-byte sync) before deciding an endpoint is safe; sequential testing misses small windows.
- **Judge by end state, not status codes** — several `200`s can hide a single over-redemption.
- **Vary the number of concurrent requests** — some windows need just 2, others dozens.
- **Keep impact demonstrations small and ethical** — prove the limit broke; don't maximize real financial damage.
- **Look for multi-step races too** — TOCTOU across two endpoints (e.g. check in one request, consume in another).

---

## Hands-On Practice

- Complete PortSwigger Academy **race condition** labs, including limit-overrun and single-use-code scenarios.
- Use Burp Repeater's **"Send group in parallel"** to redeem a single-use coupon twice in a lab.
- Script a concurrent client (e.g. `asyncio`/`aiohttp` or Go goroutines) that fires N identical withdrawal requests and inspect the resulting balance.
- Measure how the success rate changes as you tighten request timing and increase concurrency.
- Fix a lab endpoint with a conditional atomic `UPDATE` (or a unique constraint) and confirm the double-redemption no longer works.

---

## Frequently Asked Questions

**What is a race condition, in plain terms?**  
It's a timing bug. The application checks some state and then acts on it, assuming nothing changed in between — but when two requests arrive close enough together, both can pass the check before either finishes acting. That interleaving breaks a rule the developer assumed was enforced once, like "this coupon can only be redeemed a single time." The gap between the check and the use is called a TOCTOU window.

**How is a race condition different from a normal business-logic bug?**  
A business-logic bug is usually about flawed rules you can trigger with a single, ordinary request. A race condition only appears under concurrency: the logic may be correct for one request at a time but breaks when identical requests overlap. You exploit it not by crafting clever input but by controlling *timing* — sending many copies in parallel so several slip through before state updates.

**Why do my requests all return success but nothing seems exploited?**  
Because response codes don't reflect the race outcome — multiple requests can each return `200` while the persistent state is what actually matters. Confirm by inspecting the end result: was the coupon redeemed more than once, did the balance go negative, did you exceed the limit? Also make sure you're sending requests with true parallelism (single-packet/last-byte sync); sequential sending often misses the window entirely.

**What's the single-packet attack and why does it matter?**  
It's a technique that sends the final bytes of many HTTP/2 requests within a single TCP packet so the server begins processing them virtually simultaneously, eliminating the network-timing jitter that normally spreads requests out by milliseconds. That dramatically widens the effective race window and defeats defenses that assumed requests couldn't truly coincide. Burp's parallel send uses it, and it's often the difference between "not vulnerable" and a confirmed bug.

**How do developers fix race conditions?**  
By making the check-and-act step indivisible. The cleanest fix is an atomic conditional update at the database — for example `UPDATE accounts SET balance = balance - :amt WHERE balance >= :amt` — so the condition and the change happen as one operation. Record locking, idempotency keys that collapse duplicate requests, and database constraints (unique "one per user" rows, `CHECK balance >= 0`) are the other standard tools. Enforcing the limit in application code alone is what leaves the window open.

---

## Related

- **[Part 11: SQL Injection](/posts/bug-bounty-bootcamp-part-11-sql-injection/)** — the previous part; the database layer is also where race fixes belong.
- **[Part 17: Application Logic Errors and Broken Access Control](/posts/bug-bounty-bootcamp-part-17-application-logic-errors-and-broken-access-control/)** — the broader business-logic family races belong to.
- **[Part 13: Server-Side Request Forgery](/posts/bug-bounty-bootcamp-part-13-server-side-request-forgery-ssrf/)** — the next bug, where the server is tricked into making requests for you.

---

## References

* [Bug Bounty Bootcamp — Vickie Li (No Starch Press)](https://nostarch.com/bug-bounty-bootcamp) — the book this series is built from.
* [HackTricks — Race Condition](https://book.hacktricks.xyz/pentesting-web/race-condition) — attack patterns and tooling.
* [Turbo Intruder (Burp extension)](https://github.com/PortSwigger/turbo-intruder) — scriptable single-packet races.
* [James Kettle — Turbo Intruder: embracing the billion-request attack](https://portswigger.net/research/turbo-intruder-embracing-the-billion-request-attack)
* [HackerOne Hacktivity](https://hackerone.com/hacktivity) — disclosed race-condition / limit-bypass reports.
* [PortSwigger — Race conditions](https://portswigger.net/web-security/race-conditions) · [Smashing the state machine (single-packet attack)](https://portswigger.net/research/smashing-the-state-machine)
* [OWASP — Testing for Race Conditions](https://owasp.org/www-project-web-security-testing-guide/)
* [CWE-362: Concurrent Execution using Shared Resource (Race Condition)](https://cwe.mitre.org/data/definitions/362.html)
* [CWE-367: Time-of-check Time-of-use (TOCTOU)](https://cwe.mitre.org/data/definitions/367.html)

---

Race conditions abuse *when* requests arrive. The next bug abuses *who* makes them: **Server-Side Request Forgery**, where you make the server itself send requests to places you shouldn't be able to reach.
