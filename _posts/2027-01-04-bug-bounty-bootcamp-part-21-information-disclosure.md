---
mermaid: true
title: "Bug Bounty Bootcamp: Part 21 - Information Disclosure"
date: 2027-01-04 09:00:00 +0200
categories: [Cyber Security, Web Security]
tags: [bug-bounty, bug-bounty-bootcamp, information-disclosure, secrets, git-exposure, recon, web-security, vickie-li]
description: "The leaks that arm every other attack. A study guide built from Chapter 21 of Vickie Li's Bug Bounty Bootcamp: what information disclosure is, where it hides — error messages and stack traces, debug endpoints, source and version-control exposure, backup and config files, secrets in JavaScript and repos, metadata and headers — how to find it, how to judge and escalate impact, and how to prevent it. Expanded with diagrams, extra sources and hands-on practice."
image:
  path: /assets/images/posts/bug-bounty-bootcamp/part-21-cover.png
  alt: "Bug Bounty Bootcamp Part 21 - Information Disclosure"
series: "Bug Bounty Bootcamp"
toc: true
---

**Information disclosure** is the quiet vulnerability class: the app tells you things it shouldn't — a stack trace naming its framework and file paths, a `.git` folder serving its entire source, an API key hardcoded in a JavaScript bundle, a backup file one guess away. Alone a leak may be low severity; as fuel, it sharpens every other attack in this series. This part covers where information leaks, how to find it, how to judge impact honestly, and how to escalate the leaks that matter.

---

> **About this series.** I bought my own copy of *Bug Bounty Bootcamp* by Vickie Li (No Starch Press) and wrote these notes in my own words while studying it — a free, independent summary I'm sharing in the hope it helps someone getting into bug bounty. It is **not** a substitute for the book, which goes much deeper: if these notes help you, [buy a copy](https://nostarch.com/bug-bounty-bootcamp) and support the author. Everything here is for education and **authorized** testing only — test only systems you own or have explicit permission to test.
{: .prompt-info }

## Key Takeaways

- **Information disclosure** is any unintended exposure of sensitive data — technical details, secrets, source, or user data.
- Impact is **contextual**: a verbose error is minor; a leaked private key, credential, or customer-PII dump is critical. Judge by *what the data enables*.
- Common sources: **error messages/stack traces**, **debug endpoints**, **version-control exposure (`.git`)**, **backup/config files**, **secrets in JS/repos**, **directory listings**, **metadata and headers**.
- Leaks are **recon multipliers** — paths, versions, and internal names feed targeted attacks (IDOR IDs, SSRF hosts, RCE CVEs).
- Find it by probing error conditions, requesting known-sensitive paths, grepping JS and public repos, and reviewing responses/headers.
- **Escalate**: turn a leaked secret into access, a leaked source into found bugs, a leaked ID into IDOR.
- Prevent it with generic errors, no debug in prod, blocked sensitive paths, secret management, and secret scanning in CI.

---

## What counts as information disclosure?

Anything the application reveals that helps an attacker or exposes private data:

```mermaid
flowchart TD
    ID["Information disclosure"] --> TECH["Technical details<br/>(versions, paths, stack traces)"]
    ID --> SECRET["Secrets<br/>(keys, tokens, credentials)"]
    ID --> SRC["Source code<br/>(.git, backups, maps)"]
    ID --> DATA["User/business data<br/>(PII, internal docs)"]
    TECH --> FUEL["Fuels targeted attacks"]
    SECRET --> ACCESS["Direct access / takeover"]
    SRC --> BUGS["Find more bugs offline"]
    DATA --> PRIV["Privacy / compliance impact"]
```

> **Severity lives in the data, not the leak.** "The server returns a stack trace" is a finding only as strong as what the trace contains or enables. Always answer: *what can an attacker now do that they couldn't before?* That sentence is your impact section.
{: .prompt-info }

---

## Where does information leak?

| Source | What leaks | Why it matters |
| --- | --- | --- |
| **Error messages / stack traces** | Framework, versions, file paths, SQL, internal IPs | Fingerprints the stack; sometimes leaks data/queries |
| **Debug endpoints / modes** | `/debug`, `/actuator`, `phpinfo`, profilers, verbose logs | Config, env vars, sometimes secrets or RCE |
| **Version control exposure** | `.git/`, `.svn/`, `.hg/` served publicly | Full source + history (including removed secrets) |
| **Backup / config files** | `.bak`, `.old`, `.zip`, `.env`, `web.config`, `settings.py` | Credentials, keys, DB strings |
| **Source maps / JS** | `.map` files, API endpoints, keys in bundles | Reconstructs source; leaks secrets/endpoints |
| **Directory listing** | Browsable directories | Exposes files not meant to be found |
| **Metadata** | EXIF in images, document properties, author names | Internal usernames, paths, locations |
| **Headers / responses** | `Server`, `X-Powered-By`, verbose cookies, internal IDs | Versions (→ CVEs), object IDs (→ IDOR) |
| **Public repos / artifacts** | GitHub leaks, CI logs, Docker layers, S3 buckets | Secrets and source outside the app entirely |

```mermaid
flowchart LR
    APP["Target"] --> ERR["Trigger errors"]
    APP --> PATHS["Request sensitive paths (.git/.env/backups)"]
    APP --> JS["Grep JS bundles + source maps"]
    APP --> HEAD["Inspect headers + responses"]
    OUT["Outside the app"] --> REPO["Search public repos / CI / buckets"]
    ERR --> TRIAGE["Collect + triage leaks"]
    PATHS --> TRIAGE
    JS --> TRIAGE
    HEAD --> TRIAGE
    REPO --> TRIAGE
```

---

## How do you find it?

- **Provoke errors.** Send malformed input, wrong types, missing parameters, and unexpected methods; watch for stack traces and verbose messages (overlaps with "mishandling exceptional conditions").
- **Request known-sensitive paths.** `.git/config`, `.git/HEAD`, `.env`, `backup.zip`, `config.php.bak`, `/actuator/env`, `/debug`, `phpinfo.php`, `.DS_Store` — content discovery (Part 5) with a secrets-focused wordlist.
- **Dump `.git` if exposed.** Tools like `git-dumper` reconstruct the repository (and its history) from an exposed `.git/` directory — then grep the history for secrets.
- **Grep JavaScript and source maps.** Pull every bundle and `.map`, search for keys, tokens, internal hosts, and endpoints (Part 5).
- **Search outside the app.** Public GitHub/GitLab, CI logs, exposed S3/GCS buckets, Docker image layers, and paste sites often hold the organization's secrets.
- **Review headers and bodies.** Version banners, debug headers, and internal identifiers.

> **History holds removed secrets.** A key "deleted" in a later commit still sits in git history. If you recover a `.git` directory or a public repo, scan the *full history* (`git log -p`, trufflehog) — the live files may look clean while an old commit leaks a working credential.
{: .prompt-tip }

---

## How do you judge and escalate impact?

```mermaid
flowchart LR
    LEAK["A leak"] --> Q{"What does it enable?"}
    Q -->|"working secret"| ACCESS["Use it (in scope) -> access/takeover = Critical"]
    Q -->|"source code"| OFFLINE["Audit offline -> find real bugs (Part 22)"]
    Q -->|"version/tech"| CVE["Map to known CVE -> targeted exploit"]
    Q -->|"object IDs"| IDOR2["Feed IDOR/enumeration (Part 10)"]
    Q -->|"PII"| PRIV2["Privacy impact; quantify scope"]
    Q -->|"nothing actionable"| LOW["Low/informational - report honestly"]
```

- **Leaked secret** → validate it's live and demonstrate the access it grants *within program scope* (then stop). This is the common path from "leak" to "critical."
- **Leaked source** → review it offline for logic/auth bugs you can then prove against production (leads into Part 22).
- **Leaked version/tech** → map to known CVEs and test the specific issue.
- **Leaked IDs/hostnames** → feed IDOR/enumeration (Part 10) and SSRF (Part 13).
- **Leaked PII/business data** → quantify how much and whose; privacy and compliance impact.
- If a leak truly enables nothing, **report it honestly as low/informational** rather than inflating it.

> **Validate leaked credentials carefully.** Confirm a key works with the least intrusive call possible, do not access third parties' data, and never pivot beyond what the program permits. A leaked AWS key is proven with a benign identity call — not by enumerating buckets of customer data.
{: .prompt-warning }

---

## How is information disclosure prevented?

```mermaid
flowchart TD
    APP2["Application"] --> ERRS["Generic error pages;<br/>no stack traces in prod"]
    APP2 --> NODEBUG["Disable debug endpoints/modes in prod"]
    APP2 --> BLOCK["Block sensitive paths (.git/.env/backups);<br/>disable directory listing"]
    APP2 --> SECRETS["Secret management (vault/env),<br/>not in code or client"]
    SECRETS --> CI["Secret scanning in CI + history;<br/>rotate on exposure"]
    APP2 --> HEADERS["Strip version/debug headers; strip metadata"]
```

- **Return generic errors** to users; log details server-side only — no stack traces or SQL in responses.
- **Disable debug endpoints and modes in production** (profilers, `actuator`, `phpinfo`).
- **Block access to sensitive files** (`.git`, `.env`, backups) and **disable directory listing**.
- **Manage secrets properly** — vault/environment, never in source or client-side code; **scan commits and history** in CI and **rotate** anything exposed.
- **Strip identifying headers and file metadata** to reduce fingerprinting.

---

## Tools of the Trade

| Tool | Role |
| --- | --- |
| **git-dumper** | Reconstruct a full repo from an exposed `.git/` |
| **trufflehog / gitleaks** | Scan code + git history for verified secrets |
| **nuclei** (`exposures/`, `misconfiguration/`) | Templated detection of `.git`, `.env`, backups, debug endpoints |
| **SecretFinder / LinkFinder** | Keys and endpoints inside JS bundles |
| **ffuf / dirsearch** | Brute sensitive paths (`.git`, `.env`, `.bak`, `.DS_Store`) |
| **gau / waybackurls** | Historical URLs that still leak |
| **exiftool** | Metadata (usernames, paths) in images/docs |
| **github-dorks / trufflehog github** | Org-wide secret leaks outside the app |
| **Key-validators** (`enumerate-iam`, provider CLIs) | Confirm a leaked key is live (minimally) |

```mermaid
flowchart LR
    SCAN["nuclei exposures + ffuf sensitive paths"] --> GIT{".git exposed?"}
    GIT -->|"Yes"| DUMP["git-dumper -> source + history"]
    DUMP --> TH["trufflehog/gitleaks on history"]
    SCAN --> JS["SecretFinder on JS bundles"]
    OUT["Outside app"] --> GH["GitHub dorks / trufflehog github"]
    TH --> VAL["Validate key minimally (in scope)"]
    JS --> VAL
    GH --> VAL
    VAL --> IMPACT["Access/takeover OR fuel other bugs"]
```

> **A live `.git` is two findings in one.** `git-dumper` gives you the source (review it as in Part 22) *and* the history — run `trufflehog`/`gitleaks` over past commits, where "removed" but still-valid credentials love to hide.
{: .prompt-tip }

---

## Command & Payload Cheat Sheet

Find and dump an exposed repository, then mine history:

```bash
# detect
curl -s https://target/.git/HEAD                 # "ref: refs/heads/main" = exposed
cat live.txt | nuclei -t http/exposures/ -silent

# dump + scan
git-dumper https://target/.git ./loot
trufflehog filesystem ./loot --only-verified
gitleaks detect -s ./loot --no-banner
cd loot && git log -p | grep -iE 'api[_-]?key|secret|password|token|BEGIN .*PRIVATE'
```

Brute sensitive files & grep JS for secrets:

```bash
ffuf -u https://target/FUZZ -mc 200 -w - <<'EOF'
.git/config
.env
.env.bak
config.php.bak
backup.zip
database.sql
.DS_Store
server-status
actuator/env
phpinfo.php
EOF

cat jsfiles.txt | while read u; do python3 SecretFinder.py -i "$u" -o cli; done
```

Look outside the app, and validate a leaked key the gentle way:

```bash
# org-wide secret hunting
trufflehog github --org=target-org --only-verified

# confirm an AWS key is live WITHOUT touching customer data
AWS_ACCESS_KEY_ID=... AWS_SECRET_ACCESS_KEY=... aws sts get-caller-identity
```

Common high-value grep patterns: `AKIA[0-9A-Z]{16}` (AWS), `AIza[0-9A-Za-z_\-]{35}` (Google), `xox[baprs]-` (Slack), `ghp_` / `github_pat_` (GitHub), `-----BEGIN .* PRIVATE KEY-----`.

---

## Good Practice and Common Pitfalls

- **Lead with impact.** Tie every leak to what it enables; don't report a `Server` banner as if it were critical.
- **Always dump an exposed `.git`** and scan its history — the richest leaks hide in old commits.
- **Grep JS and source maps** on every target; secrets and endpoints hide in plain sight.
- **Look outside the app** — public repos, CI logs, and buckets are part of the organization's surface.
- **Validate secrets minimally and in scope** — prove access without touching third-party data.
- **Chain leaks into findings** — a leak's best report is often "and here's the real bug it let me find."

---

## Hands-On Practice

- Complete PortSwigger Academy **information disclosure** labs (error messages, debug pages, backup files, source maps).
- Find an exposed `.git/` on a lab target and reconstruct the source with **git-dumper**, then grep history for secrets.
- Pull a web app's JavaScript and source maps and search for API keys, tokens, and internal endpoints.
- Provoke a verbose error and document exactly what technical detail it leaks and how it would aid another attack.
- Harden a test app: generic errors, blocked `.git`/`.env`, disabled directory listing — and verify the leaks close.

---

## Frequently Asked Questions

**Is information disclosure actually a serious vulnerability?**  
It depends entirely on what's disclosed. Many leaks — a version banner, a generic stack trace — are low severity on their own. But the class also includes exposed private keys, working credentials, full source code via an open `.git` directory, and dumps of customer PII, any of which can be critical. The right way to assess it is to ask what an attacker can do with the leaked information that they couldn't before; the answer is both your severity and your impact statement.

**Why is an exposed `.git` directory such a big deal?**  
Because it's not just the current files — it's the entire repository, including history. Tools can reconstruct the whole source from a served `.git/` folder, and then you can read the application's logic offline to find auth and access-control bugs, and grep every past commit for secrets. Credentials that developers "removed" in a later commit still live in history and are frequently still valid, so an exposed `.git` often yields both source and working secrets.

**Where should I look for leaked secrets?**  
Inside the app: JavaScript bundles and their source maps, verbose error messages, debug endpoints, and backup/config files like `.env`, `.bak`, and `web.config`. Outside the app, which people forget: public GitHub/GitLab repositories belonging to the organization or its employees, CI/CD logs, exposed cloud storage buckets, Docker image layers, and paste sites. The organization's secret-exposure surface extends well beyond the web application itself.

**How do I prove a leaked credential without crossing a line?**  
Validate it with the least intrusive action that confirms it's live — for a cloud key, a benign identity call; for an API token, a read-only self-scoped request. Do not use it to access other users' or customers' data, and do not pivot further than the program's rules allow. The goal is to demonstrate the credential works and what level of access it implies, then stop and report, including a recommendation to rotate it immediately.

**How do teams prevent information disclosure?**  
Return generic error messages to users and keep detailed diagnostics in server-side logs; disable debug modes and endpoints (profilers, framework actuators, `phpinfo`) in production; block web access to sensitive files like `.git` and `.env` and turn off directory listing; manage secrets in a vault or environment rather than in source or client code, with automated secret scanning across commits and history in CI and immediate rotation on any exposure; and strip version-revealing headers and file metadata to reduce fingerprinting.

---

## Related

- **[Part 20: Single-Sign-On Security](/posts/bug-bounty-bootcamp-part-20-single-sign-on-security/)** — the previous part.
- **[Part 5: Web Hacking Reconnaissance](/posts/bug-bounty-bootcamp-part-5-web-hacking-reconnaissance/)** — where JS grepping and content discovery surface many of these leaks.
- **[Part 22: Conducting Code Reviews](/posts/bug-bounty-bootcamp-part-22-conducting-code-reviews/)** — what to do with leaked source once you have it.

---

## References

* [Bug Bounty Bootcamp — Vickie Li (No Starch Press)](https://nostarch.com/bug-bounty-bootcamp) — the book this series is built from.
* [HackTricks — web pentesting (exposure checks)](https://book.hacktricks.xyz/pentesting-web) — common leak paths.
* [GitTools](https://github.com/internetwache/GitTools) · [git-dumper](https://github.com/arthaud/git-dumper) — reconstruct exposed repos.
* [truffleHog](https://github.com/trufflesecurity/trufflehog) · [gitleaks](https://github.com/gitleaks/gitleaks) — scan code & history for secrets.
* [HackerOne Hacktivity](https://hackerone.com/hacktivity) — disclosed exposure/secret-leak reports.
* [OWASP — Information exposure](https://owasp.org/www-project-web-security-testing-guide/) · [OWASP Top 10 — A01/A05 (misconfiguration & exposure)](https://owasp.org/Top10/)
* [PortSwigger — Information disclosure](https://portswigger.net/web-security/information-disclosure)
* [git-dumper](https://github.com/arthaud/git-dumper) · [trufflehog](https://github.com/trufflesecurity/trufflehog) · [gitleaks](https://github.com/gitleaks/gitleaks)
* [CWE-200: Exposure of Sensitive Information](https://cwe.mitre.org/data/definitions/200.html)

---

That completes the web-vulnerability chapters. The series now turns to **expert techniques** — starting with the skill that turns a leaked (or open-source) codebase into a steady stream of findings: **Conducting Code Reviews**.
