---
mermaid: true
title: "Bug Bounty Bootcamp: Part 5 - Web Hacking Reconnaissance"
date: 2026-12-19 09:00:00 +0200
categories: [Cyber Security, Web Security]
tags: [bug-bounty, bug-bounty-bootcamp, reconnaissance, recon, subdomain-enumeration, osint, web-security, amass, nuclei, vickie-li]
description: "You can't hack what you can't see. A study guide built from Chapter 5 of Vickie Li's Bug Bounty Bootcamp: mapping an organization's full attack surface — enumerating subdomains and IP ranges, discovering services and technologies, finding hidden directories and parameters, mining historical URLs and JavaScript, and turning raw recon into a prioritized target list. Expanded with diagrams, extra sources and a repeatable recon workflow."
image:
  path: /assets/images/posts/bug-bounty-bootcamp/part-5-cover.png
  alt: "Bug Bounty Bootcamp Part 5 - Web Hacking Reconnaissance"
series: "Bug Bounty Bootcamp"
toc: true
---

The hunters who find the most bugs are usually the ones who found the most **surface**. Reconnaissance is how you turn a single domain into a map of everything the organization runs — subdomains, IP ranges, APIs, forgotten staging servers, third-party integrations and the technologies behind them. This part builds a repeatable recon workflow: define the scope, enumerate assets, fingerprint what's alive, dig out hidden content and parameters, mine history and JavaScript, and distill it all into a prioritized list of things to actually test.

---

> **About this series.** I bought my own copy of *Bug Bounty Bootcamp* by Vickie Li (No Starch Press) and wrote these notes in my own words while studying it — a free, independent summary I'm sharing in the hope it helps someone getting into bug bounty. It is **not** a substitute for the book, which goes much deeper: if these notes help you, [buy a copy](https://nostarch.com/bug-bounty-bootcamp) and support the author. Everything here is for education and **authorized** testing only — test only systems you own or have explicit permission to test.
{: .prompt-info }

## Key Takeaways

- **Recon is leverage.** More assets discovered means more attack surface and fewer hunters competing on the same well-trodden paths.
- Start by **understanding the scope and the company**: acquisitions, tech stack, and how the business makes money all point at valuable targets.
- **Subdomain enumeration** (passive via certificate transparency and APIs, active via brute-force and permutation) is the single highest-value recon step.
- Probe which hosts are **alive** and fingerprint their **technologies** — frameworks, servers and versions tell you which bugs to expect.
- **Content discovery** (directories, files, parameters) and **historical URLs** surface the forgotten endpoints where bugs hide.
- **JavaScript files are a goldmine**: they leak API endpoints, parameters, secrets and client-side logic.
- Recon is **continuous**, not one-shot — monitor targets so you're first to test a newly deployed asset.

---

## What is reconnaissance, and why does it matter?

Reconnaissance is the process of gathering information about your target before and during a hunt. The goal is to build the most complete picture possible of the organization's internet-facing footprint, then use that picture to decide where to look for bugs.

```mermaid
flowchart LR
    S["Scope + company<br/>understanding"] --> A["Asset discovery<br/>(subdomains, IPs)"]
    A --> L["Liveness + tech<br/>fingerprinting"]
    L --> C["Content + parameter<br/>discovery"]
    C --> M["Mine history + JS"]
    M --> P["Prioritized<br/>target list"]
    P -.->|"continuous monitoring"| A
```

The payoff is simple: most hunters point their tools at the main domain and test the obvious features. The bugs that pay well are more often on the **asset nobody else found** — an old subdomain running an outdated CMS, a staging API with auth disabled, a third-party service misconfigured during onboarding. Good recon is how you get there first.

> **Stay in scope.** Recon tools happily enumerate assets you aren't allowed to test. Before you send a single active request, read the program's scope and only touch what's explicitly in it. An out-of-scope asset is not a finding — it's a policy violation.
{: .prompt-warning }

---

## How do you understand the scope and the company?

Before enumerating anything, learn what the organization actually is. Read the program policy for in-scope domains, wildcard entries (`*.example.com` means every subdomain is fair game), and excluded assets. Then research the company itself:

- **Acquisitions and subsidiaries** — newly acquired companies are often brought under the parent's scope but still run their own, less-hardened infrastructure.
- **Business model** — how does the company make money? The features closest to revenue (payments, subscriptions, data) are the ones where a bug has the most impact.
- **Tech stack** — job postings, engineering blogs and GitHub repositories reveal the frameworks, cloud providers and tools in use.

```mermaid
flowchart TD
    Q["Research the company"] --> ACQ["Acquisitions / subsidiaries"]
    Q --> BM["Business model + money flows"]
    Q --> TS["Tech stack (jobs, blogs, GitHub)"]
    ACQ --> SCOPE["Expanded, informed scope"]
    BM --> SCOPE
    TS --> SCOPE
```

---

## How do you enumerate subdomains?

Subdomain enumeration is where recon pays off most. There are two complementary approaches.

**Passive enumeration** pulls subdomains from third-party data sources without touching the target directly: **certificate transparency logs** (every TLS certificate the org requests is logged publicly), search engines, and passive-DNS databases. Tools like **Amass** (passive mode), **subfinder** and sites like **crt.sh** aggregate these.

**Active enumeration** generates candidate names and queries DNS directly: **brute-forcing** from a wordlist (`admin.example.com`, `dev.example.com`, …) and **permutation/alteration** (turning `api.example.com` into `api-staging.example.com`, `api2.example.com`). Tools: **Amass** (active), **puredns**, **dnsgen**/`gotator` for permutations.

| Technique | Tool examples | What it finds |
| --- | --- | --- |
| Certificate transparency | crt.sh, Amass, subfinder | Subdomains from logged TLS certs |
| Passive DNS / APIs | subfinder, Amass | Historically observed subdomains |
| DNS brute-force | puredns, ffuf, Amass | Guessable names from a wordlist |
| Permutation | gotator, dnsgen, altdns | Variations of known subdomains |

```mermaid
flowchart LR
    DOM["example.com"] --> PASS["Passive<br/>(CT logs, APIs)"]
    DOM --> ACT["Active<br/>(brute-force, permute)"]
    PASS --> LIST["Merged, deduped<br/>subdomain list"]
    ACT --> LIST
    LIST --> RES["Resolve to IPs<br/>(DNS)"]
```

> **Combine sources and dedupe.** No single tool finds everything. Run several, merge the output, sort and deduplicate (`sort -u`), then resolve the survivors to IPs. The union is always bigger than any one tool's result.
{: .prompt-tip }

---

## Which hosts are alive, and what are they running?

A list of a thousand subdomains is useless until you know which respond and what they serve. **Probe for liveness** with a tool like **httpx** or **httprobe**: it tells you which hosts answer on HTTP/HTTPS, their status codes, page titles and redirects. Then **fingerprint the technology** — web server, framework, CMS, language, CDN and versions — with **Wappalyzer**, **Nuclei**'s technology templates, or `whatweb`.

Technology fingerprints are a direct map to likely bugs: an old WordPress version suggests known plugin CVEs; a specific Java framework suggests deserialization; a verbose error page suggests information disclosure. Take **screenshots** of every live host at scale (**gowitness**, **EyeWitness**) so you can eyeball hundreds of apps quickly and spot login panels, dashboards and defaults.

```mermaid
flowchart LR
    SUBS["Resolved subdomains"] --> ALIVE["httpx<br/>(alive? title? code?)"]
    ALIVE --> TECH["Fingerprint tech<br/>(Wappalyzer, Nuclei)"]
    ALIVE --> SHOT["Screenshot<br/>(gowitness)"]
    TECH --> TRIAGE["Triage by interest"]
    SHOT --> TRIAGE
```

---

## How do you discover hidden content and parameters?

Applications expose far more than their navigation links. **Content discovery** brute-forces paths against a wordlist to surface directories, admin panels, backup files (`.bak`, `.old`, `.zip`), config files and API routes. Tools: **ffuf**, **feroxbuster**, **Gobuster**, with wordlists from **SecLists**.

**Parameter discovery** finds query/body parameters the app accepts but doesn't advertise — hidden parameters are frequent sources of IDOR, SSRF and injection. Tools: **Arjun**, **ParamSpider**, and `x8`.

| Goal | Tool | Wordlist / source |
| --- | --- | --- |
| Directories & files | ffuf, feroxbuster | SecLists `directory-list`, `raft` |
| Backup / config files | ffuf | extensions: `.bak .old .zip .sql .env` |
| Hidden parameters | Arjun, x8 | SecLists `burp-parameter-names` |
| API routes | ffuf | API-specific wordlists |

> **Mind the rate.** Content and parameter fuzzing fires thousands of requests. Throttle to respect the program's rules, avoid tripping WAFs, and never degrade a production service. Recon that takes a site down is a reportable incident, not a bug.
{: .prompt-warning }

---

## Why are historical URLs and JavaScript so valuable?

Two sources punch far above their weight.

**Historical URLs.** Archives like the **Wayback Machine** and tools **waybackurls**, **gau** and **katana** return URLs the site exposed in the past — including endpoints that were removed from the UI but still work, old parameters, and deprecated APIs. Forgotten code is unmaintained code, which is where bugs survive.

**JavaScript files.** Modern apps ship their client logic in JS bundles that quietly document the backend: **API endpoints**, **parameter names**, **hidden features**, hardcoded **secrets/keys**, and internal hostnames. Download every JS file, then grep and parse it (**LinkFinder**, **getJS**, `katana -jc`, or a secret scanner like **trufflehog**).

```mermaid
flowchart TD
    APP["Target app"] --> HIST["Historical URLs<br/>(wayback, gau, katana)"]
    APP --> JS["JavaScript bundles"]
    HIST --> EP["Forgotten endpoints<br/>& old parameters"]
    JS --> EP2["API routes, params,<br/>secrets, hidden features"]
    EP --> TEST["Targets to test"]
    EP2 --> TEST
```

> **Grep JS for secrets and endpoints.** Patterns worth hunting: `api_key`, `apikey`, `authorization`, `s3.amazonaws.com`, `firebaseio.com`, internal `.internal`/`.corp` hostnames, and full URL paths. A leaked key or an undocumented admin endpoint in a bundle can be a finding by itself.
{: .prompt-tip }

---

## How do you turn recon into a plan?

Recon only matters if it changes what you test next. Consolidate everything into one place — a notes system (Part 4) — and triage:

1. **Group assets** by application and technology.
2. **Flag the unusual**: non-production hostnames (`dev`, `staging`, `uat`, `internal`), odd ports, outdated versions, exposed panels, verbose errors.
3. **Rank by likely impact**: anything touching auth, money, user data or admin functions goes to the top.
4. **Pick entry points** and start hunting the specific bug classes those technologies invite.

```mermaid
flowchart LR
    DATA["All recon output"] --> GROUP["Group by app/tech"]
    GROUP --> FLAG["Flag unusual + outdated"]
    FLAG --> RANK["Rank by impact"]
    RANK --> HUNT["Pick targets, hunt<br/>(Parts 6-21)"]
```

---

## Tools of the Trade

Recon is the most tool-heavy phase in bug bounty. Here's a fuller arsenal, grouped by job, with the role each tool plays:

| Stage | Tools | What they add |
| --- | --- | --- |
| **Passive subdomains** | `subfinder`, `amass` (passive), `assetfinder`, `findomain`, `github-subdomains` | Pull names from CT logs, passive DNS, APIs, and GitHub |
| **Active / brute** | `puredns`, `shuffledns`, `massdns`, `gotator`, `dnsgen`, `altdns` | Resolve wordlists and permutations fast |
| **DNS resolution** | `dnsx`, `massdns` | Validate which names resolve, grab records |
| **Liveness / probing** | `httpx`, `httprobe` | Find live hosts, titles, status, tech, CDN |
| **Port scanning** | `naabu`, `nmap`, `masscan` | Non-web services and odd ports |
| **Screenshots** | `gowitness`, `aquatone`, `EyeWitness` | Eyeball hundreds of apps at once |
| **Crawling** | `katana`, `hakrawler`, `gospider` | Spider endpoints, extract JS links |
| **Historical URLs** | `gau`, `waybackurls`, `katana -passive` | Archived & forgotten endpoints |
| **Content discovery** | `ffuf`, `feroxbuster`, `gobuster`, `dirsearch` | Hidden dirs, files, backups |
| **Parameters** | `arjun`, `x8`, `paramspider` | Undocumented params |
| **JS analysis** | `subjs`, `LinkFinder`, `SecretFinder`, `getJS` | Endpoints & secrets in bundles |
| **Secret scanning** | `trufflehog`, `gitleaks`, `nuclei` (exposures) | Keys/tokens in code & responses |
| **Vuln templates** | `nuclei` | Fast known-issue + misconfig pass |
| **Cloud / OSINT** | `cloud_enum`, `shodan`, `censys`, Google dorks | Buckets, exposed services, metadata |
| **Glue** | `anew`, `unfurl`, `jq`, `gf` | Dedupe, parse, and pattern-match pipelines |

```mermaid
flowchart LR
    D["Domain"] --> P1["subfinder / amass / assetfinder"]
    D --> P2["puredns + gotator (brute/permute)"]
    P1 --> R["dnsx resolve + anew dedupe"]
    P2 --> R
    R --> L["httpx (live + tech)"]
    L --> N["naabu (ports)"]
    L --> W["katana + gau (urls)"]
    W --> J["subjs + SecretFinder (JS/secrets)"]
    L --> S["gowitness (screenshots)"]
    L --> V["nuclei (templates)"]
    J --> T["Triage -> targets"]
    V --> T
    S --> T
    N --> T
```

> **Pipe tools together with `anew`.** `anew` appends only new lines to a file, so you can re-run the whole pipeline and instantly see what changed since last time — the backbone of continuous recon monitoring.
{: .prompt-tip }

---

## Command & Payload Cheat Sheet

A runnable passive-to-active recon flow (adjust wordlist paths to your SecLists install):

```bash
# 1) Enumerate subdomains from many sources, dedupe as you go
subfinder -d example.com -all -silent | anew subs.txt
amass enum -passive -d example.com -silent | anew subs.txt
assetfinder --subs-only example.com | anew subs.txt

# 2) Brute + permute, then resolve everything
puredns bruteforce /usr/share/seclists/Discovery/DNS/subdomains-top1million-110000.txt \
  example.com -r resolvers.txt | anew subs.txt
cat subs.txt | dnsx -silent -a -resp | anew resolved.txt

# 3) Find live web hosts with tech + titles
cat subs.txt | httpx -silent -title -tech-detect -status-code -ip | tee live.txt

# 4) Ports + screenshots for triage
naabu -list resolved.txt -top-ports 1000 -silent | tee ports.txt
gowitness scan file -f live.txt

# 5) Crawl + pull historical URLs
katana -u https://example.com -jc -d 3 -silent | anew urls.txt
gau --subs example.com | anew urls.txt

# 6) Extract + scan JavaScript for endpoints and secrets
cat urls.txt | grep -Eo 'https?://[^ ]+\.js' | httpx -silent | tee jsfiles.txt
cat jsfiles.txt | while read u; do python3 LinkFinder.py -i "$u" -o cli; done
trufflehog filesystem ./jsdump --only-verified

# 7) Content discovery + a known-issue pass
ffuf -u https://target.example.com/FUZZ -mc all -fc 404 \
  -w /usr/share/seclists/Discovery/Web-Content/raft-medium-directories.txt
cat live.txt | nuclei -silent -severity low,medium,high,critical
```

Useful `gf` + `unfurl` one-liners for mining the URL corpus:

```bash
cat urls.txt | gf redirect | tee redirect-params.txt   # open-redirect candidates
cat urls.txt | gf ssrf    | tee ssrf-params.txt         # SSRF candidates
cat urls.txt | gf xss     | tee xss-params.txt           # reflected-param candidates
cat urls.txt | unfurl keys | sort -u                     # every parameter name seen
```

---

## Good Practice and Common Pitfalls

- **Automate the boring, think about the interesting.** Script the enumeration pipeline; spend your brain on triage and testing.
- **Deduplicate ruthlessly.** Merge tool outputs and `sort -u` everything, or you'll waste hours re-testing the same host.
- **Re-run recon on a schedule.** Scope and infrastructure change; monitoring for new subdomains means you test fresh assets before anyone else.
- **Don't confuse coverage with bugs.** A huge asset list is a starting point, not a result. The finding is in the request you send next.
- **Respect scope and rate limits at every step** — recon is the easiest place to accidentally stray out of bounds.
- **Keep raw output.** Save tool results per target so you can diff over time and build PoCs from original evidence.

---

## Hands-On Practice

- Pick a program with a **wildcard scope** and enumerate subdomains with **subfinder** and **Amass**; merge and dedupe the results.
- Pipe the list through **httpx** to find live hosts with titles and status codes, then screenshot them with **gowitness**.
- Run **ffuf** against one in-scope host with a SecLists directory wordlist (throttled) and note any interesting paths.
- Pull historical URLs for one host with **gau**/**waybackurls**, and grep them for parameters and old endpoints.
- Download the JavaScript from one app and run **LinkFinder** and **trufflehog** over it; record any endpoints or secrets you find.

---

## Frequently Asked Questions

**What's the difference between passive and active subdomain enumeration?**  
Passive enumeration collects subdomains from third-party sources — certificate transparency logs, passive-DNS databases, search engines — without sending traffic to the target, so it's stealthy and safe. Active enumeration queries the target's DNS directly by brute-forcing names from a wordlist and generating permutations of known subdomains. Passive gives you a free baseline; active finds names that aren't recorded anywhere. Use both and merge the results.

**Why do bug bounty hunters care so much about recon?**  
Because attack surface is leverage. Most hunters test the main site's visible features, so bugs there are found fast and duplicated often. The assets you discover that others miss — acquisitions, staging servers, forgotten subdomains, hidden APIs — are where unique, higher-paying bugs live. Recon is how you get to under-tested surface first.

**Are JavaScript files really worth analyzing?**  
Yes — JS bundles are one of the richest recon sources. They often contain the full list of API endpoints the frontend calls, parameter names, hidden or admin-only features, internal hostnames, and sometimes hardcoded API keys or tokens. Downloading, grepping and parsing JS regularly turns up both direct findings (leaked secrets) and the endpoints you'll test for other bugs.

**How do I avoid getting in trouble while doing recon?**  
Read the scope first and only touch in-scope assets; treat wildcard and exclusion rules literally. Throttle content and parameter fuzzing so you don't overload services or trip defenses. Never test an asset just because a tool found it — enumeration will happily surface things you aren't authorized to probe. Staying in scope and gentle on the target keeps recon a research activity, not an incident.

**Is recon a one-time step?**  
No. Infrastructure changes constantly — new subdomains appear, services get deployed, old ones get retired. The hunters who find the most bugs monitor their targets continuously and re-run enumeration on a schedule, so they're first to test anything newly exposed. Treat recon as an ongoing process you return to, not a box you tick once.

---

## Related

- **[Part 4: Environment Setup and Burp](/posts/bug-bounty-bootcamp-part-4-environment-and-burp/)** — the lab you'll route all this recon traffic through.
- **[Part 1: Picking a Bug Bounty Program](/posts/bug-bounty-bootcamp-part-1-picking-a-program/)** — how scope decides what you're allowed to enumerate.
- **[Part 6: Cross-Site Scripting](/posts/bug-bounty-bootcamp-part-6-cross-site-scripting-xss/)** — the first vulnerability class you'll hunt on the surface you just mapped.

---

## References

* [Bug Bounty Bootcamp — Vickie Li (No Starch Press)](https://nostarch.com/bug-bounty-bootcamp) — the book this series is built from.
* [The Bug Hunter's Methodology (jhaddix/tbhm)](https://github.com/jhaddix/tbhm) — the classic end-to-end recon methodology.
* [ProjectDiscovery — documentation](https://docs.projectdiscovery.io/) — docs for subfinder, dnsx, httpx, naabu, katana and nuclei.
* [HackTricks — external recon methodology](https://book.hacktricks.xyz/generic-methodologies-and-resources/external-recon-methodology)
* [Pentester Land — bug bounty writeups](https://pentester.land/writeups/) — recon-heavy real-world reports.
* [OWASP Web Security Testing Guide — Information Gathering](https://owasp.org/www-project-web-security-testing-guide/)
* [OWASP Amass](https://github.com/owasp-amass/amass) · [subfinder](https://github.com/projectdiscovery/subfinder) · [httpx](https://github.com/projectdiscovery/httpx) · [Nuclei](https://github.com/projectdiscovery/nuclei)
* [ffuf](https://github.com/ffuf/ffuf) · [feroxbuster](https://github.com/epi052/feroxbuster) · [Arjun](https://github.com/s0md3v/Arjun)
* [gau](https://github.com/lc/gau) · [waybackurls](https://github.com/tomnomnom/waybackurls) · [katana](https://github.com/projectdiscovery/katana) · [LinkFinder](https://github.com/GerbenJavado/LinkFinder)
* [SecLists wordlists](https://github.com/danielmiessler/SecLists) · [crt.sh certificate transparency search](https://crt.sh/) · [trufflehog](https://github.com/trufflesecurity/trufflehog)

---

With the surface mapped and a prioritized target list in hand, the series turns from *finding things to test* to *finding bugs in them*. Next up is the vulnerability that defines web hacking for most newcomers — **Cross-Site Scripting** — where a single reflected parameter can run your JavaScript in someone else's session.
