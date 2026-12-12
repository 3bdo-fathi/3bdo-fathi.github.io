---
mermaid: true
title: "Bug Bounty Bootcamp: Part 11 - SQL Injection"
date: 2026-12-25 09:00:00 +0200
categories: [Cyber Security, Web Security]
tags: [bug-bounty, bug-bounty-bootcamp, sql-injection, sqli, database, sqlmap, web-security, vickie-li]
description: "Turning input into database commands. A study guide built from Chapter 11 of Vickie Li's Bug Bounty Bootcamp: what SQL injection is, in-band (error and UNION), blind (boolean and time-based), and out-of-band techniques, how to find and confirm it, extract data, escalate impact, bypass filters and WAFs, use sqlmap responsibly, and the only real fix — parameterized queries. Expanded with diagrams, extra sources and hands-on practice."
image:
  path: /assets/images/posts/bug-bounty-bootcamp/part-11-cover.png
  alt: "Bug Bounty Bootcamp Part 11 - SQL Injection"
series: "Bug Bounty Bootcamp"
toc: true
---

**SQL injection (SQLi)** is one of the oldest and most damaging web vulnerabilities: when an application builds a database query by concatenating user input, an attacker can inject SQL that the database executes — reading entire tables, bypassing authentication, and sometimes reaching the underlying server. This part covers what SQLi is, the in-band, blind and out-of-band techniques for exploiting it, how to find and confirm it, how to extract data and escalate, how to bypass filters, how to use **sqlmap** responsibly, and the one real fix: **parameterized queries**.

---

> **About this series.** I bought my own copy of *Bug Bounty Bootcamp* by Vickie Li (No Starch Press) and wrote these notes in my own words while studying it — a free, independent summary I'm sharing in the hope it helps someone getting into bug bounty. It is **not** a substitute for the book, which goes much deeper: if these notes help you, [buy a copy](https://nostarch.com/bug-bounty-bootcamp) and support the author. Everything here is for education and **authorized** testing only — test only systems you own or have explicit permission to test.
{: .prompt-info }

## Key Takeaways

- **SQL injection** happens when user input is concatenated into a SQL query, letting an attacker change the query's logic.
- Three families: **in-band** (error-based, UNION-based — results come back directly), **blind** (boolean/time-based — infer data from behavior), and **out-of-band** (exfiltrate via DNS/HTTP when you can't see results).
- Confirm it by injecting a breaking character (`'`) and syntax that changes the result predictably — then prove data access.
- Impact ranges from **authentication bypass** and **full database dump** to **file read/write and RCE** depending on the DBMS and privileges.
- **Filters and WAFs are bypassable** — encoding, comments, case and alternative syntax — but the goal is a clean, minimal PoC.
- **sqlmap** automates detection and extraction; use it carefully, in scope, throttled.
- The definitive fix is **parameterized queries / prepared statements**, plus least-privilege DB accounts.

---

## What is SQL injection?

A vulnerable app builds a query like `"SELECT * FROM users WHERE name = '" + input + "'"`. Supply `input = ' OR '1'='1`, and the query becomes `... WHERE name = '' OR '1'='1'` — always true. Your input stopped being *data* and became part of the *command*.

```mermaid
flowchart LR
    IN["User input"] --> CAT["App concatenates into SQL"]
    CAT --> DB["Database executes combined string"]
    DB --> R["Attacker controls query logic:<br/>read, bypass, modify"]
```

> **The root cause is mixing code and data.** Any place input reaches a query unparameterized is a candidate — not just login forms: search, filters, sorting (`ORDER BY`), pagination, headers, cookies, and JSON fields all feed queries.
{: .prompt-info }

---

## What are the exploitation techniques?

```mermaid
flowchart TD
    SQLI["SQL injection"] --> INBAND["In-band<br/>(results visible)"]
    SQLI --> BLIND["Blind<br/>(no visible results)"]
    SQLI --> OOB["Out-of-band<br/>(no in-channel feedback)"]
    INBAND --> ERR["Error-based"]
    INBAND --> UNION["UNION-based"]
    BLIND --> BOOL["Boolean-based"]
    BLIND --> TIME["Time-based"]
    OOB --> DNS["DNS/HTTP exfiltration"]
```

| Family | Technique | How you get data |
| --- | --- | --- |
| **In-band** | Error-based | DBMS error messages leak query/data |
| **In-band** | UNION-based | Append `UNION SELECT ...` to pull extra columns into the response |
| **Blind** | Boolean-based | Response differs on true/false conditions; infer data bit by bit |
| **Blind** | Time-based | `SLEEP()`/`WAITFOR DELAY` makes true conditions slow; infer from timing |
| **Out-of-band** | DNS/HTTP | Force the DB to make a network callback carrying data you observe |

**In-band** is easiest: results appear in the response. **Blind** is used when the app shows no query output or errors — you ask yes/no questions and read the answer from the page's content (boolean) or response time (time-based). **Out-of-band** is the fallback when there's no in-channel signal at all: coax the database into an external request to a server you control.

---

## How do you find and confirm SQLi?

1. **Probe for a break.** Inject `'`, `"`, `)`, or a backslash into each parameter and watch for errors or changed behavior.
2. **Prove query control.** Submit a pair that *should* behave differently — e.g. `' AND '1'='1` (normal) vs `' AND '1'='2` (empty/false) — and confirm the responses diverge predictably.
3. **Determine context and DBMS.** Numeric vs string context, quote type, and which database (MySQL, PostgreSQL, MSSQL, Oracle) — syntax differs.
4. **Escalate to data** via UNION, boolean, or time-based depending on what feedback you have.

```mermaid
flowchart LR
    P["Inject ' into param"] --> E{"Error / changed behavior?"}
    E -->|"No"| NEXT["Try other params/contexts"]
    E -->|"Yes"| T["Test true vs false payloads"]
    T --> C{"Responses diverge predictably?"}
    C -->|"Yes"| CONF["SQLi confirmed"]
    C -->|"No"| OOB["Try time-based / OOB"]
```

> **Confirm safely.** Prove injection with read-only, logic-changing payloads. Never run destructive statements (`DROP`, `DELETE`, `UPDATE`) against a live target — you can demonstrate control with `SELECT`-side logic and small, targeted reads.
{: .prompt-warning }

---

## How do you extract data and escalate?

- **Enumerate the schema** — version, current user/database, then table and column names from information_schema (or DBMS equivalents).
- **Dump targeted data** via UNION (visible), boolean (one char at a time), or time-based (slowest). Pull only enough to prove access.
- **Authentication bypass** — `' OR 1=1 -- ` in a login that trusts the query result logs you in without credentials.
- **Escalate beyond the DB** where privileges allow: read files (`LOAD_FILE`, `OPENROWSET`), write files (web shell), execute commands (`xp_cmdshell` on MSSQL, `COPY ... PROGRAM` on Postgres) — this turns SQLi into **RCE**.

```mermaid
flowchart LR
    SQLI["Confirmed SQLi"] --> SCHEMA["Enumerate schema<br/>(tables, columns)"]
    SCHEMA --> DATA["Extract targeted data"]
    SQLI --> AUTH["Auth bypass (OR 1=1)"]
    DATA --> ESC["If privileged:"]
    ESC --> FILE["File read/write"]
    ESC --> RCE["Command execution -> RCE"]
```

---

## How do you bypass filters and WAFs?

Apps and WAFs often blocklist keywords or characters. Techniques to route around naive defenses:

| Obstacle | Bypass |
| --- | --- |
| Keyword blocked (`SELECT`) | Case/comment tricks: `SeLeCt`, `SEL/**/ECT` |
| Spaces stripped | Comments or whitespace alternates: `/**/`, `%09`, `%0a`, parentheses |
| Quotes filtered | Numeric context, `CHAR()`/hex encoding of strings |
| `OR`/`AND` blocked | `||`/`&&`, or logic via other operators |
| `=` blocked | `LIKE`, `IN`, `BETWEEN` |
| Comment marker stripped | Close the quote and balance the query instead |
| Generic WAF signature | Encode (URL/double-URL), inline comments, DBMS-specific syntax the WAF doesn't model |

The point isn't to collect tricks for their own sake — it's to find the one representation of your payload the filter doesn't recognize but the database still executes.

---

## How do you use sqlmap responsibly?

**sqlmap** automates detection and exploitation across DBMSes and techniques. Point it at a saved request (`-r request.txt`) or URL, and it will fingerprint, find injectable parameters, and extract data. Responsible use in bug bounty:

- **Stay in scope** and respect the program's automation rules — some forbid or restrict scanners.
- **Throttle** (`--delay`, `--threads` low) and avoid aggressive options that modify data.
- **Prefer enumeration over dumping** — `--banner`, `--current-user`, `--dbs`, `--tables`; pull only what proves the bug.
- **Never use `--os-shell`/`--file-write` on a target** unless the program explicitly permits demonstrating RCE, and even then with great care.
- **Verify by hand** — understand the injection sqlmap found so your report explains it, rather than pasting tool output.

> **Automation finds; you report.** A credible SQLi report shows the vulnerable request, the confirming payloads, and a minimal data-access proof — not a raw sqlmap log. Use the tool to accelerate, then reproduce the core manually.
{: .prompt-tip }

---

## How is SQL injection prevented?

```mermaid
flowchart TD
    IN["User input"] --> PARAM["Parameterized queries /<br/>prepared statements"]
    PARAM --> SAFE["Input is always data, never code"]
    IN --> ORM["Safe ORM / query builder<br/>(no raw concatenation)"]
    SAFE --> LP["Least-privilege DB account"]
    LP --> VAL["Input validation + allowlists<br/>(defense in depth)"]
```

- **Parameterized queries / prepared statements** are the real fix: the query structure is fixed and input is bound as data, so it can never change the command.
- **Use ORMs/query builders safely** — avoid raw string concatenation and "raw query" escape hatches with user input.
- **Least privilege** — the app's DB account should not be able to read system tables, write files, or run commands.
- **Input validation and allowlists** (e.g. for `ORDER BY` column names, which can't be parameterized) as defense in depth, never as the primary control.

---

## Tools of the Trade

| Tool | Role |
| --- | --- |
| **sqlmap** | Detection + exploitation across DBMSes and all techniques |
| **ghauri** | Fast modern SQLi detector/exploiter, strong on blind |
| **Burp Repeater / Intruder** | Manual confirmation, column counting, WAF-evasion tuning |
| **Burp Scanner / nuclei** | Broad first-pass detection |
| **SQLiPy / Burp + sqlmap integration** | Hand Burp requests straight to sqlmap |
| **Collaborator / interactsh** | Out-of-band (DNS/HTTP) confirmation for blind/OOB |
| **comment/encoding tampers** (`sqlmap --tamper`) | Filter/WAF bypass |

```mermaid
flowchart LR
    P["Inject ' into each param/header/cookie"] --> B{"Error / changed behavior?"}
    B -->|"Yes"| C["Confirm with true/false pair (manual)"]
    C --> D{"Output visible?"}
    D -->|"Yes"| U["UNION / error-based -> sqlmap --dump (targeted)"]
    D -->|"No"| BL["Blind: boolean / time / OOB"]
    BL --> OOB["interactsh callback confirms OOB"]
    U --> VERIFY["Reproduce core manually for the report"]
    OOB --> VERIFY
```

> **Feed sqlmap a saved request, not a URL.** Save the full request from Burp (`-r request.txt`) so sqlmap tests every header, cookie, and JSON field with the right context — far more coverage than a bare URL, and it keeps your authenticated session.
{: .prompt-tip }

---

## Command & Payload Cheat Sheet

Manual confirmation (safe, read-only logic):

```sql
-- break the query
'
-- true vs false (responses should diverge)
' AND '1'='1            -- normal
' AND '1'='2            -- empty/false
-- auth bypass on a trusting login
' OR 1=1-- -
-- time-based blind (MySQL / MSSQL)
' AND SLEEP(5)-- -
'; WAITFOR DELAY '0:0:5'-- -
-- UNION: find column count, then reflect
' ORDER BY 5-- -
' UNION SELECT NULL,@@version,NULL-- -
```

sqlmap, used responsibly (enumerate, don't bulk-dump; throttle; in scope):

```bash
# detect + fingerprint from a saved request
sqlmap -r request.txt --batch --banner --current-user --current-db

# enumerate structure, then a single targeted column
sqlmap -r request.txt --batch --dbs
sqlmap -r request.txt --batch -D app -T users --columns
sqlmap -r request.txt --batch -D app -T users -C email --where "id=1" --dump

# blind + out-of-band confirmation, throttled, with WAF tampers
sqlmap -r request.txt --technique=BT --delay 1 --level 3 --risk 2 \
  --tamper=space2comment,between,charencode
```

ghauri alternative (good on blind):

```bash
ghauri -r request.txt --dbs --batch --confirm
```

> Never run `--os-shell`, `--file-write`, or destructive `DROP/DELETE/UPDATE` against a live target unless the program explicitly allows demonstrating that level of impact.
{: .prompt-warning }

---

## Good Practice and Common Pitfalls

- **Test every input that reaches a query**, including `ORDER BY`/sort, filters, headers, cookies and JSON — not just login.
- **Match payloads to context and DBMS** — the right quote, the right comment syntax, numeric vs string.
- **Use blind techniques when there's no visible output**; don't conclude "not vulnerable" just because errors are hidden.
- **Keep PoCs read-only and minimal** — prove control and limited data access; never run destructive or mass-dump queries.
- **Don't lean on a WAF as proof of safety** — signatures are bypassable; the fix is parameterization.
- **Understand what sqlmap did** before reporting, and respect scope/automation rules.

---

## Hands-On Practice

- Work through PortSwigger Academy SQLi labs: **error-based**, **UNION**, **blind boolean**, **blind time-based**, and **auth bypass**.
- Confirm an injection manually with a true/false payload pair, then enumerate the DBMS version and one table name.
- Reproduce a **UNION-based** extraction, determining column count and a reflected column first.
- Run **sqlmap** against a lab (`-r` a saved request) with `--level`/`--risk` modest and `--delay`, and compare its findings to your manual analysis.
- Fix a vulnerable endpoint with a **parameterized query** and verify your payloads no longer change the result.

---

## Frequently Asked Questions

**What's the difference between in-band, blind, and out-of-band SQLi?**  
In-band injection returns results through the same channel — either in error messages (error-based) or by appending a `UNION SELECT` whose rows appear in the response (UNION-based). Blind injection gives no visible data, so you infer it one answer at a time from behavioral differences: boolean-based reads true/false from how the page changes, and time-based reads it from how long the response takes. Out-of-band is the last resort when there's no in-channel feedback at all — you make the database perform a DNS or HTTP callback to a server you control and read the data there.

**How do I confirm SQLi without breaking anything?**  
Use read-only, logic-changing payloads. Inject a single quote to see if you can break the query's syntax, then submit a true/false pair (for example `' AND '1'='1` versus `' AND '1'='2`) and confirm the responses diverge predictably. That proves you control the query logic. Never demonstrate with destructive statements like `DROP`, `DELETE`, or `UPDATE` against a live target — logic-based `SELECT` payloads and small, targeted reads are enough.

**When does SQL injection become remote code execution?**  
When the database account has enough privilege and the DBMS exposes OS-level features. Examples include MSSQL's `xp_cmdshell`, PostgreSQL's `COPY ... FROM PROGRAM`, and file-write primitives (`INTO OUTFILE`) that let you drop a web shell into a served directory. These are powerful and risky, so only demonstrate them when the program explicitly allows showing RCE, and with great care. Least-privilege DB accounts are what prevent this escalation.

**Is using an ORM enough to be safe from SQLi?**  
Mostly, if you stay on the parameterized path. ORMs and query builders bind parameters by default, which is exactly the right defense. But they all offer raw-query escape hatches, and developers reintroduce SQLi by concatenating user input into those, or into dynamic fragments the ORM can't parameterize (like `ORDER BY` column names). Audit any raw query and any place user input shapes query structure rather than just values.

**Can I just rely on sqlmap?**  
sqlmap is excellent for detecting and extracting, and it saves enormous time, but a good report doesn't end at tool output. Stay in scope and respect automation rules, throttle it, prefer enumeration over bulk dumping, and avoid data-modifying or OS-shell options unless explicitly permitted. Then reproduce the core injection manually so you understand and can clearly explain the vulnerable request, the payload, and the proof — that's what gets a report accepted.

---

## Related

- **[Part 10: Insecure Direct Object References](/posts/bug-bounty-bootcamp-part-10-insecure-direct-object-references-idor/)** — the previous data-access bug, about authorization rather than injection.
- **[Part 15: XML External Entity (XXE)](/posts/bug-bounty-bootcamp-part-15-xml-external-entity-xxe/)** — another injection class, this time into an XML parser.
- **[Part 18: Remote Code Execution](/posts/bug-bounty-bootcamp-part-18-remote-code-execution/)** — where a privileged SQLi can ultimately lead.

---

## References

* [Bug Bounty Bootcamp — Vickie Li (No Starch Press)](https://nostarch.com/bug-bounty-bootcamp) — the book this series is built from.
* [HackTricks — SQL Injection](https://book.hacktricks.xyz/pentesting-web/sql-injection) — per-DBMS syntax and WAF bypass.
* [PayloadsAllTheThings — SQL Injection](https://github.com/swisskyrepo/PayloadsAllTheThings/tree/master/SQL%20Injection)
* [PortSwigger — SQL injection labs](https://portswigger.net/web-security/all-labs#sql-injection) — every technique, hands-on.
* [HackerOne Hacktivity](https://hackerone.com/hacktivity) — disclosed SQLi reports across real targets.
* [OWASP — SQL Injection](https://owasp.org/www-community/attacks/SQL_Injection) · [SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
* [PortSwigger — SQL injection](https://portswigger.net/web-security/sql-injection) · [SQLi cheat sheet](https://portswigger.net/web-security/sql-injection/cheat-sheet)
* [sqlmap](https://sqlmap.org/) · [sqlmap usage wiki](https://github.com/sqlmapproject/sqlmap/wiki/Usage)
* [CWE-89: SQL Injection](https://cwe.mitre.org/data/definitions/89.html)

---

SQL injection turns input into a *database* command. The next bug turns *timing* into a weapon: **Race Conditions**, where sending requests at just the right moment makes an app do something once-per-user more than once.
