#!/usr/bin/env python3
import os

posts_dir = "_posts"
os.makedirs(posts_dir, exist_ok=True)

def write_post(filename, content):
    filepath = os.path.join(posts_dir, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Generated {filepath} ({len(content.splitlines())} lines)")

# Chapter 7
ch7 = """---
mermaid: true
title: "OSINT Techniques: Chapter 7 - Online Communities"
date: 2026-11-17 15:00:00 +0300
categories: [Cyber Security, OSINT]
tags: [osint, online-communities, reddit, discord, telegram, pushshift, dark-web, forums, python, telethon, michael-bazzell]
description: "An exhaustive breakdown of Chapter 7 of Michael Bazzell's 'Open Source Intelligence Techniques', analyzing Reddit historical APIs, Discord bot telemetry, Telegram channel scraping, and dark web forum monitoring."
image:
  path: /assets/images/posts/osint/chapter-7-cover.png
  alt: "OSINT Techniques Chapter 7 Summary - Online Communities"
series: "Open Source Intelligence Techniques"
toc: true
schema:
  type: Article
  author: Abdulrahman M. Fathi
---
Welcome to our seventh chapter analysis covering **"Open Source Intelligence Techniques: Resources for Searching and Analyzing Online Information" (Sixth Edition)** by **Michael Bazzell**.

While mainstream social media platforms (Facebook, X, LinkedIn) serve as public billboards, the authentic conversations, technical disclosures, hacker coordination, and fringe affiliations occur within **online communities**: Reddit, Discord servers, Telegram channels, and underground discussion boards.

In **Chapter 7: Online Communities**, Bazzell navigates the decentralized web. These environments operate under pseudonymous subcultures where users share unfiltered opinions, ask for technical support regarding illicit activities, leak proprietary source code, and coordinate decentralized campaigns. In this comprehensive guide, we dissect historical Reddit mining via the Pushshift/PullPush architectures, Discord server metadata harvesting, Telegram scraping pipelines via MTProto, and dark web forum tracking tradecraft.

---

## Key Takeaways

* **Uncovering Deleted History via Reddit Ingestion APIs**: When users delete incriminating Reddit comments or wipe their post histories, third-party ingestion mirrors (Pushshift / PullPush) retain the original text, author username, and UTC timestamps captured at the moment of initial submission.
* **Discord Telemetry & Guild Mapping**: Discord operates as a closed garden, but inspecting server guild metadata, bot APIs, and user snowflake IDs allows investigators to map user roles, voice channel activity patterns, and server member rosters.
* **Telegram as a Modern Cybercrime & OSINT Goldmine**: Telegram's permissive API allows researchers to build automated MTProto client scrapers, trace message forward chains across public channels, exfiltrate subscriber lists, and monitor breach release feeds.
* **Dark Web Discussion Boards**: Navigating forums like BreachForums, XSS, and Exploit requires strict Tor workstation isolation, PGP signature verification, and meticulous avatar/username correlation across clearnet platforms.

---

## Architectural & Investigative Workflow

The following flowchart illustrates the multi-community investigation and correlation lifecycle:

```mermaid
flowchart TD
    subgraph Community_Discovery["Phase 1: Seed Pseudonym / Keyword Pivot"]
        Seed["Target Pseudonym / Topic Keyword"] --> Reddit["Reddit Historical Search (PullPush API)"]
        Seed --> Discord["Discord Server & Snowflake Search"]
        Seed --> Telegram["Telegram Channel & Forward Search"]
        Seed --> Darknet["Darknet Breach Forums (XSS / BreachForums)"]
    end
    subgraph Technical_Extraction["Phase 2: Automated Telemetry & Message Extraction"]
        Reddit --> DeletedComments["Recover Deleted Submissions & Subreddit History"]
        Discord --> GuildInspect["Exfiltrate Server Rosters & Discord Bot Logs"]
        Telegram --> ChannelScrape["MTProto Client Scrape (Forward Chains & Media)"]
        Darknet --> ActorProfile["Thread History & PGP Key Extraction"]
    end
    subgraph Cross_Platform_Fusion["Phase 3: Cross-Platform De-Anonymization"]
        DeletedComments --> Correlation["Correlate Timestamps, Writing Style, Technical Queries"]
        GuildInspect --> Correlation
        ChannelScrape --> Correlation
        ActorProfile --> Correlation
        Correlation --> TargetDossier["Unmasked Physical Identity / Operator Dossier"]
    end
```

---

## Technical Breakdown & Investigative Mechanics

### 1. Reddit OSINT & Historical Comment Recovery

Reddit users frequently believe that deleting a comment removes it permanently. However, automated crawlers ingest submissions within seconds of publication.

#### The Pushshift / PullPush API Architecture
While Reddit introduced restrictive API pricing, community mirrors like **PullPush** preserve public Reddit historical data accessible via REST endpoints:

```bash
# Querying all historical submissions by a specific target username
curl -s "https://api.pullpush.io/reddit/search/submission/?author=TargetUsername&size=100" \
    | jq -r '.data[] | "[Date: \(.created_utc | todate)] [Subreddit: r/\(.subreddit)] [Title: \(.title)]"'

# Searching for deleted comments containing specific terms (e.g., corporate domain)
curl -s "https://api.pullpush.io/reddit/search/comment/?q=target-enterprise.com&size=50" \
    | jq -r '.data[] | "[Author: \(.author)] [Body: \(.body)]"'
```

#### What Reddit History Reveals:
* **Subreddit Affiliations**: Active participation in `r/Denver`, `r/AskLosAngeles`, or `r/sysadmin` immediately establishes geographic residency and technical profession.
* **Help Desk / StackOverflow-Style Queries**: Targets asking for assistance with specific firewall models or proprietary internal software architectures often leak company details in sample code snippets.

---

### 2. Discord Reconnaissance & Snowflake ID Forensics

Discord structures all entities (users, messages, channels, servers) around **Snowflake IDs**—unique 64-bit integers with an embedded Unix timestamp.

#### Decoding a Discord Snowflake ID via Python:
```python
def decode_discord_snowflake(snowflake_id):
    # Discord epoch starts at 2015-01-01T00:00:00Z (1420070400000 ms)
    DISCORD_EPOCH = 1420070400000
    timestamp_ms = (int(snowflake_id) >> 22) + DISCORD_EPOCH
    import datetime
    creation_time = datetime.datetime.fromtimestamp(timestamp_ms / 1000.0, tz=datetime.timezone.utc)
    return creation_time.strftime("%Y-%m-%d %H:%M:%S UTC")

# Example: Decoding target user snowflake ID
print(decode_discord_snowflake("345678901234567890"))
```

#### Operational Discord Tradecraft:
1. **Developer Mode**: Enable Developer Mode in Discord settings to right-click any user, channel, or guild to copy raw Snowflake IDs.
2. **Third-Party Avatar Tracking**: Platforms like *Discord.id* and *DiscordHistory* log historical avatar changes, username modifications, and server mutuals.
3. **Bot Directory Auditing**: Joining public technical or gaming servers associated with the target allows an investigator to inspect custom bot ranking commands (`!rank`, `!stats`) to reveal activity metrics.

---

### 3. Telegram Scraping & Message Forward Tracing

Telegram is widely used by hacktivists, malware authors, and leaked credential brokers. Using the Python **Telethon** library (which connects directly via the binary MTProto protocol), an analyst can automate channel monitoring:

```python
#!/usr/bin/env python3
# telegram_channel_miner.py - Automated MTProto Public Channel Scraper
from telethon import TelegramClient
import csv

api_id = 12345678          # Dedicated investigator API credentials
api_hash = 'your_api_hash'
channel_username = 'threat_intel_channel'

client = TelegramClient('osint_session', api_id, api_hash)

async def main():
    await client.start()
    print(f"[*] Connected. Mining channel: {channel_username}")
    
    with open('telegram_intel.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Message_ID', 'Date_UTC', 'Sender_ID', 'Text', 'Forward_From'])
        
        async for message in client.iter_messages(channel_username, limit=300):
            forward_origin = message.forward.chat.title if message.forward and hasattr(message.forward, 'chat') else None
            writer.writerow([message.id, message.date, message.sender_id, message.text, forward_origin])
            
    print("[+] Extraction complete. Saved to telegram_intel.csv")

with client:
    client.loop.run_until_complete(main())
```

#### Uncovering Hidden Origins via Forward Headers:
When a threat actor forwards a message from a private channel or their personal account into a public channel, Telegram preserves the `forward_from` metadata header unless explicitly disabled by the sender. This frequently leaks the threat actor's personal handle or private staging channel name.

---

### 4. Dark Web & Breach Forum Monitoring

When investigating data breaches or advanced persistent threats (APTs), intelligence often surfaces first on underground discussion boards:

1. **Tor Workstation Hardening**: Always access darknet forums (`.onion`) from an isolated VM (Whonix or Tails) with JavaScript disabled globally (`about:config` -> `javascript.enabled = false`).
2. **Handle Re-Use Triangulation**: Cybercriminals frequently reuse the same pseudonym across darknet markets, illicit hacking forums, and benign clearnet coding platforms (GitHub, StackOverflow).
3. **Cryptocurrency Wallet Pivoting**: Harvesting Bitcoin, Monero, or USDT addresses posted for escrow deposits enables on-chain blockchain transaction tracing to centralized exchanges (KYC off-ramps).

---

## Real-World Case Scenario

> **Case Study: Tracing an Insider Data Extortionist**
>
> An unidentified user threatened to leak proprietary source code belonging to a healthcare firm, demanding a 5 Bitcoin ransom via an anonymous Telegram channel.
>
> An OSINT specialist conducted a deep online community sweep:
> 1. In the Telegram channel, the extortionist forwarded a single screenshot of a database terminal from another channel named `@apex_dev_lab`.
> 2. Searching for `apex_dev_lab` across Reddit historical comments via PullPush identified a deleted post from two years prior in `r/PostgreSQL`: *"Having issues replicating our HIPAA database across AWS us-east-1."*
> 3. The deleted comment author was `apex_coder92`. The analyst queried GitHub for `apex_coder92` and located a public repository containing a dotfiles configuration file.
> 4. Inside the `.gitconfig` file, the user had committed code under their real corporate email address: `j.miller@target-health.com`.
> 5. Corporate security confirmed the individual was a database administrator who had recently been placed on performance review.

---

## Defensive Countermeasures & OpSec Recommendations

For corporate security teams, threat hunters, and system administrators:

1. **Conduct Proactive Dark Web Credential Sweeps**: Ingest enterprise domain keywords into dark web scrapers to detect compromised corporate credentials posted on Russian and English breach forums within minutes of release.
2. **Sanitize Corporate Code Samples**: Educate internal developers on the danger of posting proprietary snippets or internal IP addresses on Reddit, StackOverflow, or Discord developer servers.
3. **Establish Telegram Brand Monitoring**: Deploy automated bots to monitor public Telegram leak channels for unauthorized references to your corporate executive names, trademarks, or VIP phone numbers.

---

## Conclusion & Next Steps

Chapter 7 demonstrates that pseudonymous online communities provide a direct window into the thoughts, actions, and slip-ups of investigative targets. By mining deleted Reddit histories, parsing Discord snowflakes, and tracing Telegram message forwards, an investigator bridges anonymous handles to real-world identities.

In **Chapter 8: Email Addresses**, we dissect the fundamental currency of the internet: SMTP socket validation, Gravatar MD5 reversing, Holehe account discovery, and breach database pivoting.
"""

# Chapter 8
ch8 = """---
mermaid: true
title: "OSINT Techniques: Chapter 8 - Email Addresses"
date: 2026-11-17 16:00:00 +0300
categories: [Cyber Security, OSINT]
tags: [osint, email, smtp, gravatar, holehe, breach-data, dehashed, password-intelligence, python, michael-bazzell]
description: "An exhaustive breakdown of Chapter 8 of Michael Bazzell's 'Open Source Intelligence Techniques', analyzing direct SMTP mailbox verification, Gravatar MD5 hashing, Holehe registration enumeration, and breach database intelligence."
image:
  path: /assets/images/posts/osint/chapter-8-cover.png
  alt: "OSINT Techniques Chapter 8 Summary - Email Addresses"
series: "Open Source Intelligence Techniques"
toc: true
schema:
  type: Article
  author: Abdulrahman M. Fathi
---
Welcome to our eighth chapter analysis covering **"Open Source Intelligence Techniques: Resources for Searching and Analyzing Online Information" (Sixth Edition)** by **Michael Bazzell**.

Of all online identifiers, **the email address is the ultimate master key of digital identity.** Every online service—from banking portals and government registries to social media profiles and gaming forums—requires a verified email address for account creation and password recovery.

In **Chapter 8: Email Addresses**, Bazzell exposes the mechanics of email reconnaissance. Finding an email address is only the first step; the true investigative power lies in **mailbox verification, hashing deconstruction, automated registration enumeration across hundreds of platforms, and breach database correlation.** In this comprehensive guide, we dissect raw SMTP socket handshakes, Gravatar MD5 exploitation, Holehe multi-platform enumeration, and breach intelligence tradecraft.

---

## Key Takeaways

* **The SMTP Socket Handshake**: Before sending an email, an investigator can verify if a target mailbox exists on an enterprise mail server by initiating a direct TCP connection to port 25 and analyzing the server's `RCPT TO` response code.
* **Gravatar MD5 Reversal & Profile Exposure**: Automattic's Gravatar service generates profile image hashes using standard MD5 hashing of lowercase email addresses. Querying the public Gravatar API exposes user names, locations, and linked social accounts.
* **Service Enumeration via Holehe**: When registering an account on a web service, the site indicates whether an email address is already in use. Tools like *Holehe* exploit these password-reset and registration endpoints across 120+ platforms simultaneously without triggering user notifications.
* **Breach Database Correlation**: Querying compromised credential databases (DeHashed, LeakCheck, HaveIBeenPwned) links email addresses to cleartext passwords, password hashes, physical addresses, and IP logs from historic leaks.

---

## Architectural & Investigative Workflow

The following flowchart outlines the end-to-end email reconnaissance and de-anonymization lifecycle:

```mermaid
flowchart TD
    subgraph Seed_Email["Phase 1: Seed Email & Validation"]
        Email["Target Email Address (e.g. jdoe@example.com)"] --> MX["Resolve Target MX Records (dig / dnsutils)"]
        MX --> SMTP["Direct SMTP Socket Handshake (HELO -> MAIL FROM -> RCPT TO)"]
        SMTP --> Validated{"Mailbox Validated?"}
        Validated -- Yes --> Gravatar["Gravatar MD5 Hash Computation (md5(email))"]
        Validated -- Catch-All / No --> AltPermutations["Generate Corporate Email Permutations"]
    end
    subgraph Platform_Enumeration["Phase 2: Multi-Platform Registration Discovery"]
        Gravatar --> HoleheScan["Holehe Automated Scan (120+ Web Services)"]
        HoleheScan --> ActivePlatforms["Identify Registered Accounts (Amazon, Spotify, Twitter, Adobe, etc.)"]
    end
    subgraph Breach_Correlation["Phase 3: Breach Intelligence & Password Pivots"]
        Email --> BreachQuery["Query Breach Databases (DeHashed / LeakCheck)"]
        BreachQuery --> Passwords["Extract Historic Passwords, IP Addresses, Hashes"]
        Passwords --> PasswordPivot["Pivot on Unique Passwords to Uncover Secondary Accounts"]
    end
    subgraph Target_De_Anonymization["Phase 4: Synthesis"]
        ActivePlatforms --> Identity["Complete Digital Profile & Physical Attribution"]
        PasswordPivot --> Identity
    end
```

---

## Technical Breakdown & Investigative Mechanics

### 1. Direct SMTP Mailbox Verification: The `RCPT TO` Handshake

Rather than relying on third-party commercial verification websites that sell or log queries, an analyst can query the target's Mail Exchanger (MX) server directly via command line:

```bash
# Step 1: Discover Mail Exchanger (MX) records for the target domain
dig +short mx target-company.com

# Example output: 10 mail.target-company.com
```

#### Executing the SMTP Handshake via Netcat / Telnet:
```text
$ nc mail.target-company.com 25
220 mail.target-company.com ESMTP Postfix
HELO mail.investigation-gateway.org
250 mail.target-company.com
MAIL FROM:<probe@investigation-gateway.org>
250 2.1.0 Ok
RCPT TO:<john.smith@target-company.com>
250 2.1.5 Ok recipient john.smith@target-company.com
```

#### Interpreting Server Response Codes:
* **`250 2.1.5 Ok`**: The mailbox exists and is actively receiving mail.
* **`550 5.1.1 User unknown`**: The mailbox does not exist on this server.
* **`Catch-All Server`**: If the server returns `250 Ok` for a random string like `nonexistent98721389@target-company.com`, the domain is configured as a Catch-All, rendering SMTP validation inconclusive.

---

### 2. Gravatar MD5 Exploitation

Gravatar (Globally Recognized Avatar) powers profile pictures for millions of websites, WordPress blogs, and comment platforms. Gravatar links profiles to the **MD5 hash** of the user's lowercase email:

```bash
# Generating the MD5 hash of a target email
echo -n "target.user@gmail.com" | tr '[:upper:]' '[:lower:]' | md5sum | awk '{print $1}'
# Output: e4c0e793a74136e2f18379c94b7c1a84

# Querying the Gravatar REST API for user profile JSON data
curl -s "https://www.gravatar.com/e4c0e793a74136e2f18379c94b7c1a84.json" | jq .
```

#### What the Gravatar JSON Object Returns:
* Full real name and display names
* Verified personal website URLs and blogs
* Linked cryptocurrency wallet addresses (Bitcoin, Ethereum)
* Phone numbers and physical home city locations
* High-resolution uncompressed profile photos

---

### 3. Automated Registration Discovery via Holehe

**Holehe** is one of the premier open-source tools for email intelligence. It checks if an email is attached to an account on over 120 services (including Amazon, Twitter, Instagram, GitHub, Deliveroo, Pornhub, Discord, and Adobe) by inspecting password-recovery error hints:

```bash
# Installing Holehe via Pipx
pipx install holehe

# Running an exhaustive check against a target email
holehe target.user@gmail.com
```

#### Advantages of Holehe:
1. **Silent Enumeration**: Does not send a password reset email or alert the target on 95% of tested platforms.
2. **Account De-Anonymization**: Discovering that an anonymous enterprise email is registered on *Deliveroo* or *Duolingo* confirms personal consumer usage, providing strong pivots for residential location analysis.

---

### 4. Breach Database Pivoting & Password Intelligence

When commercial databases suffer breaches, user credentials leak onto underground breach forums. Intelligence platforms like **DeHashed** and **LeakCheck** index billions of breached records.

#### The Password Pivot Technique:
1. Query target email in breach records:
   ```text
   Email: target_investigator@protonmail.com
   Discovered Password: Winter2022!#SecretPass
   ```
2. Pivot by searching for the **discovered password string**:
   ```text
   Password: Winter2022!#SecretPass
   ```
3. The query returns **secondary email addresses, usernames, and real names** used by the target on other platforms where they reused that identical password.

---

## Real-World Case Scenario

> **Case Study: Unmasking a State-Sponsored Phishing Operator**
>
> An adversary launched a spear-phishing campaign against a diplomatic agency using a spoofed Gmail address: `press-office-update@gmail.com`.
>
> 1. An analyst calculated the MD5 hash of the email address and queried Gravatar: no profile was found.
> 2. The analyst ran the email through **Holehe**: the scan returned positive registrations on **GitHub**, **Chess.com**, and **Adobe Creative Cloud**.
> 3. Inspecting the public **Chess.com** account associated with the email revealed the profile handle: `vlad_tactics88`.
> 4. Searching for `vlad_tactics88` on GitHub uncovered a personal repository containing Python network scanning tools. The Git commit log contained the developer's real name and secondary institutional university email in Moscow, completely de-anonymizing the threat actor.

---

## Defensive Countermeasures & OpSec Recommendations

For privacy-conscious individuals and enterprise security teams:

1. **Deploy Email Aliasing Services**: Use services like *SimpleLogin*, *AnonAddy*, or *Apple Hide My Email* to generate unique, disposable email forwarding aliases for every online service.
2. **Never Reuse Passwords Across Accounts**: Enforce enterprise-wide password managers (1Password, Bitwarden) with unique 20+ character random passphrases to prevent credential-stuffing and breach correlation pivots.
3. **Audit Gravatar Exposure**: Check personal and corporate email addresses at `gravatar.com` and disable public profile indexing or delete unused accounts.

---

## Conclusion & Next Steps

Chapter 8 proves that an email address is far more than a messaging endpoint—it is the central connecting node of an individual's digital presence. By leveraging SMTP socket checks, Gravatar MD5 reversing, and Holehe multi-platform probing, an analyst can map an entire digital footprint from a single string.

In **Chapter 9: Usernames**, we expand our reconnaissance to pseudonyms, mastering cross-platform handle enumeration, false-positive elimination, and automated profile clustering.
"""

# Chapter 9
ch9 = """---
mermaid: true
title: "OSINT Techniques: Chapter 9 - Usernames"
date: 2026-11-17 17:00:00 +0300
categories: [Cyber Security, OSINT]
tags: [osint, usernames, sherlock, maigret, whatsmyname, pseudonyms, identity-clustering, python, michael-bazzell]
description: "An exhaustive breakdown of Chapter 9 of Michael Bazzell's 'Open Source Intelligence Techniques', analyzing username enumeration mechanics, Sherlock and Maigret architectures, false positive elimination, and automated cross-platform identity clustering."
image:
  path: /assets/images/posts/osint/chapter-9-cover.png
  alt: "OSINT Techniques Chapter 9 Summary - Usernames"
series: "Open Source Intelligence Techniques"
toc: true
schema:
  type: Article
  author: Abdulrahman M. Fathi
---
Welcome to our ninth chapter analysis covering **"Open Source Intelligence Techniques: Resources for Searching and Analyzing Online Information" (Sixth Edition)** by **Michael Bazzell**.

Humans are creatures of habit. When a person selects a unique username—whether for Xbox Live, GitHub, an obscure automotive forum, or Instagram—they frequently reuse that exact handle or slight variations across dozens of services.

In **Chapter 9: Usernames**, Bazzell formalizes the discipline of **Username OSINT.** A single verified username can unmask an individual's entire digital life: their coding repositories, gaming habits, Spotify listening playlists, cryptocurrency addresses, and personal forum discussions. In this comprehensive guide, we dissect the inner mechanics of automated username checkers (WhatsMyName, Sherlock, Maigret), analyze HTTP response verification algorithms, examine false-positive pruning, and demonstrate cross-platform identity clustering.

---

## Key Takeaways

* **The Username Fingerprint**: An uncommon username (e.g., `xX_ShadowSniper99_Xx` or `k8s_wizard_boston`) carries a high uniqueness coefficient, allowing high-confidence correlation across unrelated platforms.
* **HTTP 200 vs Body Inspection**: Amateur scripts only check if a profile URL returns an HTTP 200 OK status code. Professional tools must inspect response body tokens, redirect headers, and error strings to eliminate false positives on sites that return custom 200 OK error pages.
* **The WhatsMyName JSON Standard**: The modern OSINT community maintains *WhatsMyName*, an open-source schema defining URL patterns, probe methods, and error detection strings for over 600 platforms.
* **Username Permutation Engine**: When an exact handle yields limited results, investigators must generate structured permutations based on naming conventions (`john_doe`, `johndoe88`, `j_doe_us`).
* **Temporal Clustering**: Comparing account registration dates across discovered platforms reveals an individual's digital evolution over time.

---

## Architectural & Investigative Workflow

The following flowchart outlines the automated username discovery, verification, and correlation pipeline:

```mermaid
flowchart TD
    subgraph Seed_Extraction["Phase 1: Seed Username Extraction"]
        Seed["Target Seed Username (e.g., cyber_phantom)"] --> Permutation["Generate Algorithmic Variations (Prefixes / Suffixes / Years)"]
    end
    subgraph Automated_Probing["Phase 2: Multi-Platform Probing (WhatsMyName / Sherlock)"]
        Permutation --> Dispatcher["Asynchronous HTTP Request Dispatcher (100+ Concurrent Requests)"]
        Dispatcher --> TargetEndpoints["600+ Web Platforms (GitHub, Reddit, Steam, Pinterest, TikTok)"]
        TargetEndpoints --> ResponseAnalyzer["Response Verification Engine"]
    end
    subgraph Verification_Pruning["Phase 3: False-Positive Pruning Engine"]
        ResponseAnalyzer --> CheckCode{"HTTP 200 & Error Token Absent?"}
        CheckCode -- Yes --> ConfirmedMatch["Confirmed Live Account"]
        CheckCode -- No --> Discard["Discard (False Positive / Unregistered)"]
    end
    subgraph Profile_Clustering["Phase 4: Identity Clustering & Synthesis"]
        ConfirmedMatch --> BioScrape["Exfiltrate Avatars, Bios, Location Metadata"]
        BioScrape --> ClusterDossier["Unified Target Intelligence Dossier"]
    end
```

---

## Technical Breakdown & Investigative Mechanics

### 1. How Username Enumeration Works: The WhatsMyName Standard

Modern username reconnaissance relies on structured JSON schemas that define how each web service responds when a profile exists versus when it is absent.

#### Deconstructing a WhatsMyName Schema Entry:
```json
{
  "name": "GitHub",
  "uri_check": "https://www.github.com/{account}",
  "e_code": 404,
  "m_code": 200,
  "m_string": "Pinned",
  "category": "coding"
}
```

#### Why HTTP Status Codes Are Insufficient:
Many platforms (such as TikTok, Medium, or Steam) employ Single Page Applications (SPAs). When navigating to a non-existent user profile, the server serves the generic `index.html` file with an **HTTP 200 OK** status code, while the client-side JavaScript renders *"User not found"*.

A robust username detection engine must perform **two-factor response validation**:
1. Verify the HTTP status code matches `m_code` (e.g., 200).
2. Verify the response body does **NOT** contain the error string `e_string` (e.g., *"This account does not exist"* or *"Sorry, nobody on Reddit goes by that name"*).

---

### 2. Modern CLI Toolchains: Sherlock & Maigret

#### 1. Sherlock Project
The standard asynchronous CLI tool for scanning usernames across 400+ platforms:

```bash
# Installing Sherlock via Pipx
pipx install sherlock-project

# Scanning a target username with proxy support and verbose reporting
sherlock target_handle --timeout 5 --print-found --csv output_sherlock.csv
```

#### 2. Maigret (Advanced Semantic Scraper)
*Maigret* builds upon Sherlock by not only checking if an account exists, but also automatically extracting profile pictures, full names, bio descriptions, and linked URLs from discovered profiles:

```bash
# Installing and executing Maigret
pipx install maigret
maigret target_handle --all-sites --pdf report_target.pdf
```

---

### 3. Automated Username Permutation Generation (Python)

When targets adopt professional or sanitized handles, investigators generate systematic variations based on known identity seeds:

```python
#!/usr/bin/env python3
# username_permutator.py - Algorithmic Username Matrix Generator

def generate_permutations(first, last, year=""):
    first = first.lower()
    last = last.lower()
    f = first[0]
    l = last[0]
    
    variations = [
        f"{first}{last}",
        f"{first}.{last}",
        f"{first}_{last}",
        f"{last}{first}",
        f"{f}{last}",
        f"{f}_{last}",
        f"{first}{l}",
        f"{first}_{l}",
        f"{last}_{f}",
        f"{last}{f}"
    ]
    
    if year:
        short_year = year[-2:]
        extended = []
        for v in variations:
            extended.append(f"{v}{year}")
            extended.append(f"{v}{short_year}")
            extended.append(f"{v}_{short_year}")
        variations.extend(extended)
        
    return sorted(list(set(variations)))

# Example: Generate variations for John Miller born in 1994
results = generate_permutations("John", "Miller", "1994")
print(f"Generated {len(results)} permutations. Sample:")
print("\n".join(results[:8]))
```

---

### 4. Cross-Platform Avatar & Bio Clustering

Once a list of confirmed profiles is generated, the analyst must verify whether all accounts belong to the **same physical individual** or represent unrelated people sharing a common handle:

1. **Avatar Image Hashing**: Calculate the SHA-256 or perceptual hash (pHash) of profile pictures across platforms. Identical avatars across Steam, GitHub, and a local forum confirm a single human operator.
2. **Bio Text Cross-Referencing**: Many users copy and paste identical quotes, employer titles, or personal philosophies into bio fields across platforms.
3. **Friend Graph Overlap**: If the Twitter account and the Instagram account both follow the same 3 niche artists or local sports clubs, correlation confidence reaches near certainty.

---

## Real-World Case Scenario

> **Case Study: Tracking a Rogue Developer Leaking Enterprise Firmware**
>
> An anonymous user on an obscure hardware reverse-engineering forum (`reverse_core_91`) published proprietary firmware binaries extracted from an industrial control system.
>
> 1. An analyst executed **Sherlock** on the handle `reverse_core_91`.
> 2. The tool discovered active accounts on **GitHub**, **SoundCloud**, and an Italian **motorcycle enthusiast forum**.
> 3. The GitHub account had zero public commits, but the SoundCloud account featured playlists of local garage rock bands based in Bologna, Italy.
> 4. On the Italian motorcycle forum, `reverse_core_91` had posted photos of a modified Ducati motorcycle in 2021.
> 5. The motorcycle photo contained a reflection in the chrome exhaust pipe showing a driveway and house number. Cross-referencing the Italian motorcycle forum's member birthday field with local Bologna voter registries pinpointed the firmware developer within 24 hours.

---

## Defensive Countermeasures & OpSec Recommendations

For individuals and security professionals seeking to protect their identity:

1. **Compartmentalize Usernames by Domain**: Maintain completely separate, uncorrelated usernames for distinct aspects of life:
   * Professional / Public (e.g., LinkedIn, corporate GitHub)
   * Personal / Social (e.g., private Instagram, family Facebook)
   * High-Risk / Anonymous (e.g., security research, gaming, crypto)
2. **Never Use Identical Usernames Across Anonymous and Clear Identifiers**: Avoid using your favorite gaming alias or childhood nickname on research platforms or darknet accounts.
3. **Periodically Run Sherlock on Your Own Handles**: Audit your own digital footprint annually to discover forgotten accounts on obsolete forums and request account deletion.

---

## Conclusion & Next Steps

Chapter 9 illustrates that a username is a uniquely resilient thread connecting disparate online platforms. By leveraging high-speed enumeration engines, validating response bodies, and clustering avatar metadata, an analyst can assemble a comprehensive target profile from a single handle.

In **Chapter 10: People Search Engines**, we pivot to real-world identity aggregation: public records, voter registries, property deed databases, and data broker opt-out protocols.
"""

# Chapter 10
ch10 = """---
mermaid: true
title: "OSINT Techniques: Chapter 10 - People Search Engines"
date: 2026-11-17 18:00:00 +0300
categories: [Cyber Security, OSINT]
tags: [osint, people-search, data-brokers, public-records, voter-rolls, property-deeds, opt-out, privacy, michael-bazzell]
description: "An exhaustive breakdown of Chapter 10 of Michael Bazzell's 'Open Source Intelligence Techniques', analyzing consumer data brokers, public record aggregators, voter database mining, and privacy removal protocols."
image:
  path: /assets/images/posts/osint/chapter-10-cover.png
  alt: "OSINT Techniques Chapter 10 Summary - People Search Engines"
series: "Open Source Intelligence Techniques"
toc: true
schema:
  type: Article
  author: Abdulrahman M. Fathi
---
Welcome to our tenth chapter analysis covering **"Open Source Intelligence Techniques: Resources for Searching and Analyzing Online Information" (Sixth Edition)** by **Michael Bazzell**.

In Chapters 1 through 9, we focused on online artifacts: IP addresses, search dorks, social media feeds, emails, and usernames. In **Chapter 10: People Search Engines**, Bazzell shifts focus to the physical realm: **identifying a target's real-world legal identity, residential address, family tree, property deeds, and telephone numbers.**

In the modern surveillance economy, commercial data brokers and public record aggregators silently scrape county courthouse dockets, voter registration rolls, mortgage filings, utility records, and marketing lists. They assemble these disparate sources into searchable consumer profiles. In this comprehensive guide, we dissect how people search engines harvest and correlate data, explore government public records, and establish rigorous opt-out procedures to sanitize your personal exposure.

---

## Key Takeaways

* **The Data Broker Aggregation Machine**: Commercial people search engines (TruePeopleSearch, FastPeopleSearch, Radaris, Spokeo, LexisNexis) do not create new data; they purchase, merge, and correlate public government records with commercial marketing databases.
* **Government Public Records as the Primary Source**: The foundational truth of human identity resides in public legal registries: county tax assessor databases, real estate deeds, voter registration lists, marriage licenses, and civil court filings.
* **Relational Mapping & Family Trees**: People search engines excel at uncovering family linkages. Discovering a target's parents, siblings, in-laws, or adult children provides immediate secondary pivot targets when the primary target maintains tight privacy controls.
* **The Transience of Physical Addresses**: By analyzing an individual's historical address timeline over 10-20 years, an investigator can pinpoint when relocations occurred, deduce career milestones, and identify owned vs rented real estate.
* **The Legal Removal Landscape**: Under statutes like the California Consumer Privacy Act (CCPA) and European GDPR, individuals have legal rights to demand the purge of their personal profiles from consumer data broker databases.

---

## Architectural & Investigative Workflow

The following flowchart outlines the people search aggregation and public records verification pipeline:

```mermaid
flowchart TD
    subgraph Data_Aggregators["Phase 1: Commercial Data Broker Harvesting"]
        TargetSeed["Target Real Name & Last Known State/City"] --> Aggregators["People Search Engines (TruePeopleSearch, Radaris, Spokeo)"]
        Aggregators --> AddressHistory["20-Year Address History & Known Phone Numbers"]
        Aggregators --> Associates["Relatives, Co-habitants & Known Associates"]
    end
    subgraph Government_Validation["Phase 2: Primary Government Public Records"]
        AddressHistory --> CountyAssessor["County Assessor / Property Deed Filings"]
        CountyAssessor --> ParcelOwnership["Real Estate Ownership, Mortgages & Parcel IDs"]
        AddressHistory --> VoterRolls["State Voter Registration Files (Political Party & Active Status)"]
        AddressHistory --> CivilCourt["Courthouse Dockets (Divorce, Lawsuits, Liens)"]
    end
    subgraph Verification_Fusion["Phase 3: Intelligence Fusion"]
        ParcelOwnership --> Dossier["Verified Physical Residence & Net Worth Indicators"]
        VoterRolls --> Dossier
        CivilCourt --> Dossier
        Associates --> Dossier
    end
```

---

## Technical Breakdown & Investigative Mechanics

### 1. Primary People Search Engines & Investigation Platforms

When investigating individuals in North America and Western jurisdictions, several aggregators provide free or freemium access to aggregated databases:

| Engine Name | Primary Strength | Key Data Points Returned |
| :--- | :--- | :--- |
| **TruePeopleSearch** | Comprehensive historical records; fast queries | Complete address history, landline/mobile phones, possible relatives |
| **FastPeopleSearch** | Immediate phone number resolution | Active carriers, associated email addresses, past roommates |
| **Radaris** | Deep relational correlation; employer history | Past corporate positions, court records, property records |
| **VoterRecords.com** | Public state voter roll aggregation | Exact date of birth, party affiliation, voting precinct, registration date |
| **SearchBug** | Real-time carrier & Line Information Database (LIDB) | Live carrier validation, porting history, active line status |

---

### 2. County Property Assessor & Deed Databases

Commercial aggregators frequently contain outdated or inaccurate information. The **County Property Appraiser / Assessor** is the ultimate authority for verifying physical real estate ownership:

#### How to Locate and Query Property Assessor Databases:
1. Identify the county where the target's suspected residence is located (e.g., *Fairfax County, Virginia*).
2. Query the official government property portal:
   ```text
   "Fairfax County" ("Real Estate Assessment" OR "Property Search")
   ```
3. Search by the target's **Legal Last Name** or exact **Street Address**.

#### Critical Intelligence Extracted from Property Deeds:
* **Legal Parcel Identification Number (PIN)**: The exact geographic land boundary.
* **True Property Owners**: Unmasks hidden co-owners, spouses, or living trusts (e.g., *"The John Doe Revocable Living Trust"*).
* **Mortgage & Deed of Trust Filings**: Reveals purchase price, financing bank, loan amount, and date of acquisition.
* **Architectural Floorplans**: Many county tax portals publish detailed building blueprints, square footage, number of bedrooms, and exterior satellite photos for property tax valuation.

---

### 3. Voter Registration Database Mining

In many jurisdictions, voter registration rolls are public records maintained by the Secretary of State or county election boards.

#### What Voter Records Expose:
* **Full Legal Name & Suffix**: Discovers middle names and suffixes (Jr., III).
* **Exact Date of Birth**: Unlike commercial sites that only provide an age range, official voter files frequently provide the full `YYYY-MM-DD` date of birth.
* **Political Party Affiliation**: Provides psychological profiling context for social engineering pretexts.
* **Registration Date & Voting Frequency**: Confirms whether an individual actively resides at an address or registered decades prior and moved away.

---

### 4. Opt-Out Protocols: Sanitizing Your Public Footprint

For security analysts, law enforcement officers, and privacy-conscious citizens, scrubbing your personal data from these platforms is vital:

```mermaid
sequenceDiagram
    autonumber
    participant User as Investigator / Citizen
    participant Broker as Data Broker Portal
    participant Verify as Verification Email / SMS
    participant Purge as Backend Database Purge

    User->>Broker: Submit Opt-Out / CCPA Removal Request
    Broker-->>Verify: Dispatch Confirmation Link
    User->>Verify: Click Confirmation Link (via Disposable VPN Profile)
    Verify-->>Broker: Authenticate Removal Request
    Broker->>Purge: Flag Record as Suppressed / Erased (24 - 72 Hours)
```

#### The Opt-Out Battle Plan:
1. **Manual Removal from Primary Aggregators**:
   * Navigate to the footer of TruePeopleSearch, FastPeopleSearch, and Radaris.
   * Click **Do Not Sell My Personal Information** or **Removal Request**.
   * Locate your profile record and confirm deletion via a disposable VoIP number or privacy email.
2. **Automated Continuous Opt-Out Services**:
   * For persistent maintenance, automated services like *DeleteMe*, *Incogni*, or *Kanary* issue recurring legal removal notices every quarter to prevent data brokers from repopulating profiles when new marketing lists are ingested.

---

## Real-World Case Scenario

> **Case Study: Locating an Evading Fugitive via Property Assessor Filings**
>
> A financial fraud suspect vanished after embezzling investor funds, deleting all social media profiles and porting his cellular numbers to disposable burners.
>
> An OSINT investigator utilized people search tradecraft:
> 1. Running the suspect's name through commercial aggregators returned an old address in Atlanta, Georgia, which had been vacated eight months prior.
> 2. The aggregator listed the suspect's 72-year-old mother as a primary relative.
> 3. The analyst inspected the **County Property Assessor** records in a neighboring rural county for the mother's name.
> 4. Assessor records revealed that six months prior, the mother had deeded a 15-acre rural property and cabin to a newly registered LLC: *"Blue Ridge Mountain Holdings LLC"*.
> 5. Querying the state Secretary of State corporate registry for the LLC revealed the fugitive was listed as the registered corporate agent, with his physical signature on the incorporation filing. Law enforcement executed an arrest warrant at the cabin the following morning.

---

## Defensive Countermeasures & OpSec Recommendations

For high-profile executives, investigators, and vulnerable individuals:

1. **Purchase Real Estate via Anonymous Trusts or LLCs**: When acquiring residential real estate, utilize a blind trust or an anonymous Wyoming/New Mexico LLC with an attorney serving as registered agent to keep your name off county deed portals.
2. **Opt-Out from Commercial Aggregators Annually**: Data brokers continually refresh their databases. Schedule a calendar reminder every six months to verify that your records have not resurfaced.
3. **Register Voter Affiliation with Privacy Flags**: In states offering address confidentiality programs (e.g., Safe at Home for victims of crime and judicial officers), enroll to ensure your physical residence is suppressed from public voter lists.

---

## Conclusion & Next Steps

Chapter 10 proves that real-world legal and physical footprints are extensively indexed by commercial data brokers and county governments. By pivoting between public aggregators, property deeds, and voter rolls, an investigator can pinpoint physical locations with forensic accuracy.

In **Chapter 11: Telephone Numbers**, we dissect the telecommunications infrastructure: E.164 formatting, HLR routing queries, carrier lookups, and reverse search automation.
"""

# Chapter 11
ch11 = """---
mermaid: true
title: "OSINT Techniques: Chapter 11 - Telephone Numbers"
date: 2026-11-17 19:00:00 +0300
categories: [Cyber Security, OSINT]
tags: [osint, phone-numbers, telecom, hlr-lookups, carrier-identification, voip, truecaller, phoneinfoga, python, michael-bazzell]
description: "An exhaustive breakdown of Chapter 11 of Michael Bazzell's 'Open Source Intelligence Techniques', analyzing E.164 telecom standards, HLR carrier routing, VoIP detection, Truecaller reverse queries, and PhoneInfoga automation."
image:
  path: /assets/images/posts/osint/chapter-11-cover.png
  alt: "OSINT Techniques Chapter 11 Summary - Telephone Numbers"
series: "Open Source Intelligence Techniques"
toc: true
schema:
  type: Article
  author: Abdulrahman M. Fathi
---
Welcome to our eleventh chapter analysis covering **"Open Source Intelligence Techniques: Resources for Searching and Analyzing Online Information" (Sixth Edition)** by **Michael Bazzell**.

A telephone number is one of the most strictly regulated, technologically consistent personal identifiers in the world. Unlike social media usernames or email addresses, telephone numbers are managed by international telecommunications authorities (ITU), bound to physical SIM cards, mapped across cellular towers, and tied directly to two-factor authentication (2FA) ecosystems.

In **Chapter 11: Telephone Numbers**, Bazzell details the mechanics of telecommunications reconnaissance. A phone number is not merely 10 digits; it is an entry point into **carrier routing records, Home Location Register (HLR) switches, Caller ID name databases (CNAM), messaging profile caches (WhatsApp, Telegram, Signal), and automated reverse lookup engines.** In this comprehensive guide, we dissect the E.164 standard, HLR lookup mechanics, VoIP identification, Truecaller scraping, and automated CLI workflows.

---

## Key Takeaways

* **The International E.164 Standard**: Every phone number must be normalized into standard international format (`+[Country Code][Subscriber Number]`) to prevent query errors across global telecommunication databases.
* **HLR (Home Location Register) Lookups**: Querying HLR switches reveals whether a number is currently active, identifies the original serving network vs the ported network, and exposes the Mobile Country Code (MCC) and Mobile Network Code (MNC).
* **VoIP vs Mobile Carrier Discrimination**: Identifying whether a number belongs to a traditional mobile provider (AT&T, Vodafone, Orange) versus a Virtual VoIP provider (Twilio, Google Voice, Bandwidth.com) dictates the likelihood of burner usage or digital spoofing.
* **Caller ID & CNAM Repositories**: Line Information Databases (LIDB) return the true legal subscriber name configured by the billing carrier, bypassing whatever custom display name the caller chooses to transmit.
* **App-Based Reverse Directory Crowdsourcing**: Services like *Truecaller*, *Eyecon*, and *Sync.ME* function by scraping the address books of hundreds of millions of mobile users, creating massive crowdsourced reverse directories that map unknown numbers to real names.

---

## Architectural & Investigative Workflow

The following flowchart outlines the telecommunications intelligence extraction methodology:

```mermaid
flowchart TD
    subgraph Number_Normalization["Phase 1: E.164 Normalization & Telecom Metadata"]
        RawNumber["Raw Phone Number Input (e.g., (555) 019-2834)"] --> E164["Normalize to E.164 Format (+15550192834)"]
        E164 --> HLR["Execute HLR / LRN (Location Routing Number) Lookup"]
        HLR --> Carrier["Extract Carrier (MCC/MNC) & Line Type (Mobile / Landline / VoIP)"]
    end
    subgraph Directory_Harvesting["Phase 2: Reverse Caller ID & Crowdsourced Directories"]
        E164 --> CNAM["Query Official CNAM / LIDB Registry"]
        E164 --> Crowdsource["Query Truecaller / Eyecon / Sync.ME APIs"]
        CNAM --> LegalName["Subscriber Billing Name & Tagged Identity"]
        Crowdsource --> LegalName
    end
    subgraph Messaging_Enumeration["Phase 3: Messaging Ecosystem Discovery"]
        E164 --> Sync["Address Book Sync (WhatsApp, Telegram, Signal)"]
        Sync --> UserMedia["Exfiltrate Profile Photo, Bio, Last Seen Timestamp"]
    end
    subgraph Fusion["Phase 4: Target Dossier Fusion"]
        Carrier --> Dossier["Complete Subscriber Dossier"]
        LegalName --> Dossier
        UserMedia --> Dossier
    end
```

---

## Technical Breakdown & Investigative Mechanics

### 1. The E.164 Standard & Carrier Identification

Before executing investigative queries, numbers must be validated using telecommunication parsing libraries like Google's `libphonenumber`:

```python
#!/usr/bin/env python3
# telecom_normalizer.py - E.164 Parsing & Carrier Metadata Extraction
import phonenumbers
from phonenumbers import geocoder, carrier

raw_input_number = "+1 202-456-1111"

# Parse and normalize
parsed = phonenumbers.parse(raw_input_number, None)

if phonenumbers.is_valid_number(parsed):
    e164_format = phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.E164)
    region = geocoder.description_for_number(parsed, "en")
    operator = carrier.name_for_number(parsed, "en")
    
    print(f"[+] Normalized E.164: {e164_format}")
    print(f"[+] Geographic Region: {region}")
    print(f"[+] Original Carrier: {operator if operator else 'Unknown / Landline'}")
else:
    print("[-] Invalid Phone Number!")
```

---

### 2. HLR (Home Location Register) Lookups & VoIP Detection

An **HLR Lookup** sends a live SS7/Diameter network interrogation signal to the core mobile switching network to verify the status of the subscriber identity module (SIM) without ringing the phone:

#### Critical Data Points Returned by an HLR Query:
* **Live Status**: `Active` (connected to a tower), `Inactive / Suspended`, `Disconnected`.
* **Ported Status**: Has the number moved from its original carrier (e.g., ported from Verizon to a VoIP provider like Twilio)?
* **IMSI MCC/MNC**: Reveals the exact cellular network operator currently routing the SIM card.

```bash
# Example Twilio Lookup API query using curl to inspect line type intelligence
curl -X GET "https://lookups.twilio.com/v1/PhoneNumbers/+15550192834?Type=carrier&Type=caller-name" \
    -u "ACxxxxYOUR_ACCOUNT_SID:your_auth_token" | jq .
```

#### Sample API Response:
```json
{
  "caller_name": {
    "caller_name": "DOE, JANE",
    "caller_type": "CONSUMER"
  },
  "carrier": {
    "mobile_country_code": "310",
    "mobile_network_code": "410",
    "name": "AT&T Mobility LLC",
    "type": "mobile"
  },
  "phone_number": "+15550192834"
}
```

---

### 3. Automated Scanning via PhoneInfoga

**PhoneInfoga** is an advanced open-source CLI intelligence scanner designed specifically for telephone number footprinting:

```bash
# Installing and launching PhoneInfoga
curl -sSL https://raw.githubusercontent.com/sundowndev/phoneinfoga/master/support/scripts/install | bash
./phoneinfoga scan -n +15550192834
```

#### What PhoneInfoga Performs:
1. Validates standard international format and checks ITU allocation tables.
2. Identifies carrier, country of origin, and line type (Fixed, Mobile, VoIP).
3. Executes automated search engine dorks targeting public directories, classified ads (Craigslist, eBay), and leaked paste sites.

---

### 4. Messaging Platform Address Book Syncing

One of the most effective techniques for de-anonymizing an unknown burner number is syncing it with mobile messaging applications:

```mermaid
graph LR
    A["Investigator Adds Target Phone to Isolated Burner Device Address Book"] --> B["Open WhatsApp / Telegram / Signal"]
    B --> C["Refresh Application Contact List"]
    C --> D["Target Account Automatically Surfaces in Contacts"]
    D --> E["Extract Uncompressed Profile Avatar, Display Name, About Status"]
```

#### OpSec Warning for Address Book Syncing:
* **Never conduct address book syncing from a personal phone.** WhatsApp and Telegram notify contacts when mutuals join or update, and your own phone number may be revealed to the target.
* Always conduct address book syncing from a dedicated, hardware-isolated burner smartphone running on a cellular proxy.

---

## Real-World Case Scenario

> **Case Study: Unmasking a BEC (Business Email Compromise) Scammer**
>
> A CFO received a text message purporting to be from the company CEO: *"In an urgent board meeting. Wire $85,000 to this vendor account immediately."*
>
> An internal security analyst initiated immediate phone reconnaissance:
> 1. The message originated from `+1 (646) 555-0182`.
> 2. Normalizing the number and querying an HLR carrier API revealed the line type was **VoIP**, hosted on **Bandwidth.com** (a common provider used by Google Voice and burner apps).
> 3. The analyst added the number to an isolated burner phone and checked **WhatsApp**: the account had a live profile picture showing an individual standing in front of an apartment complex in Lagos, Nigeria.
> 4. Reverse image searching the profile picture on Yandex identified the individual's personal Facebook profile, confirming the communication was an unauthorized impersonation attempt.

---

## Defensive Countermeasures & OpSec Recommendations

For executives, journalists, and security practitioners:

1. **Protect Against SIM Swapping via Carrier PINs**: Place an explicit verbal port-freeze password and high-security PIN on your cellular account to prevent social engineering attacks against carrier store clerks.
2. **Never Use SMS as a Primary Two-Factor Authentication (2FA) Mechanism**: Transition all sensitive accounts (email, cloud, banking) from SMS-based 2FA to hardware security keys (YubiKey) or time-based authenticator apps (TOTP).
3. **Scrub Numbers from Crowdsourced Directories**: Visit Truecaller's unlisting portal (`truecaller.com/unlisting`) to demand the removal of your phone number from their crowdsourced database.

---

## Conclusion & Next Steps

Chapter 11 proves that telephone numbers bridge the gap between virtual identities and physical telecom infrastructure. By leveraging E.164 normalization, HLR carrier routing, and messaging address book synchronization, an investigator can identify the human behind the number.

In **Chapter 12: Online Maps & GEOINT**, we enter the world of geospatial intelligence: solar azimuth calculations, shadow triangulation, multi-provider satellite analysis, and architectural landmark mapping.
"""

# Chapter 12
ch12 = """---
mermaid: true
title: "OSINT Techniques: Chapter 12 - Online Maps & GEOINT"
date: 2026-11-17 20:00:00 +0300
categories: [Cyber Security, OSINT]
tags: [osint, geoint, maps, satellite-imagery, suncalc, shadow-analysis, overpass-turbo, google-earth, michael-bazzell]
description: "An exhaustive breakdown of Chapter 12 of Michael Bazzell's 'Open Source Intelligence Techniques', analyzing geospatial intelligence (GEOINT), solar shadow analysis with SunCalc, multi-provider satellite platforms, and Overpass Turbo query automation."
image:
  path: /assets/images/posts/osint/chapter-12-cover.png
  alt: "OSINT Techniques Chapter 12 Summary - Online Maps & GEOINT"
series: "Open Source Intelligence Techniques"
toc: true
schema:
  type: Article
  author: Abdulrahman M. Fathi
---
Welcome to our twelfth chapter analysis covering **"Open Source Intelligence Techniques: Resources for Searching and Analyzing Online Information" (Sixth Edition)** by **Michael Bazzell**.

Of all open source intelligence disciplines, **Geospatial Intelligence (GEOINT)** is arguably the most visually compelling and forensically definitive. Whether verifying the location of an airstrike, authenticating a hostage video, debunking disinformation, or tracking the physical movements of a corporate executive, GEOINT anchors digital evidence to an exact spot on Earth.

In **Chapter 12: Online Maps & GEOINT**, Bazzell establishes the scientific foundation of geographic geolocation. Geolocation is not about recognizing famous landmarks; it is a meticulous process of **solar chronolocation (calculating time via sun angles and shadows), cross-referencing multi-provider satellite passes, decoding architectural utility fixtures, and executing OpenStreetMap spatial database queries.** In this comprehensive guide, we dissect SunCalc shadow calculations, Google Earth Pro historical timelines, Sentinel Hub multispectral imaging, and Overpass Turbo queries.

---

## Key Takeaways

* **The GEOINT Pyramid**: Geolocation progresses from broad geographic indicators (vegetation, sun elevation, architectural style) to medium markers (road signage, utility pole designs, vehicle license plate formats) to definitive micro-anchors (roof shapes, window alignments, landmark geometry).
* **Chronolocation via SunCalc**: By measuring the exact angle and length of a shadow cast by an object of known height, an analyst can calculate the solar azimuth and elevation to determine the precise date and time of a photograph.
* **Multi-Provider Satellite Imagery**: Google Earth is not live; its imagery is a composite of passes taken months or years apart. Professional analysts cross-reference **Sentinel Hub**, **European Space Agency (ESA) Copernicus**, **Bing Aerial**, and **Maxar** to find recent, unedited satellite coverage.
* **Overpass Turbo & OpenStreetMap Dorking**: Rather than manually scanning square miles of satellite tiles, investigators use *Overpass Turbo* to query OpenStreetMap's underlying database for specific spatial combinations (e.g., *"Find all church steeples within 50 meters of a double-track railway and a school"*).

---

## Architectural & Investigative Workflow

The following flowchart outlines the structured GEOINT geolocation and chronolocation pipeline:

```mermaid
flowchart TD
    subgraph Evidence_Analysis["Phase 1: Visual Evidence & Anchor Extraction"]
        Media["Source Image / Video Frame"] --> Clues["Extract Environmental Anchors: Architecture, Road Markings, Trees, Power Lines"]
        Media --> Shadow["Measure Shadow Direction & Relative Length"]
    end
    subgraph Chronolocation["Phase 2: Temporal & Solar Chronolocation"]
        Shadow --> SunCalc["SunCalc Analysis: Calculate Solar Azimuth & Altitude"]
        SunCalc --> DateWindow["Narrow Down Plausible Date / Time Window"]
    end
    subgraph Spatial_Database["Phase 3: Spatial Database Querying"]
        Clues --> Overpass["Overpass Turbo Spatial Query (OSM Features)"]
        Overpass --> CandidateCoords["Filtered Geographic Coordinate Candidates"]
    end
    subgraph Satellite_Confirmation["Phase 4: Satellite & Ground-Level Triangulation"]
        CandidateCoords --> GoogleEarth["Google Earth Pro Historical Timelines"]
        CandidateCoords --> StreetView["Google Street View / Mapillary Ground Comparison"]
        GoogleEarth --> ConfirmedPin["Pinpoint Geolocation Confirmed (Exact Lat/Long)"]
        StreetView --> ConfirmedPin
    end
```

---

## Technical Breakdown & Investigative Mechanics

### 1. Solar Chronolocation & Shadow Analysis with SunCalc

Every day, the sun traverses the sky along an arc determined mathematically by latitude, longitude, and day of the year.

#### How to Calculate Date & Time via Shadows:
1. **Identify North**: Determine geographic orientation using road directions, building walls, or compass indicators in satellite imagery.
2. **Measure the Shadow Angle (Azimuth)**: Measure the clockwise angle in degrees from True North to the shadow's direction.
3. **Calculate Solar Altitude**: Use basic trigonometry ($\tan(\theta) = \frac{\text{Height}}{\text{Shadow Length}}$).
4. **Input Parameters into SunCalc**:
   * Navigate to `suncalc.org`.
   * Set the suspected geographic location.
   * Adjust the time slider until the sun's simulated ray matches the shadow angle observed in the photograph.

```text
Trigonometric Formula for Solar Altitude Angle (Alpha):
tan(alpha) = Object_Height / Shadow_Length
alpha = arctan(Object_Height / Shadow_Length)
```

---

### 2. Multi-Provider Satellite Platforms

Investigators must never rely on a single satellite map provider:

| Platform | Primary Resolution | Historical Coverage | Best Use Case |
| :--- | :--- | :--- | :--- |
| **Google Earth Pro (Desktop)** | Ultra-high (sub-meter) | 1985 to present | Historical timeline slider; 3D terrain mesh viewing |
| **Sentinel Hub (EO Browser)** | 10m per pixel | Refreshed every 2-5 days | Real-time environmental monitoring; detecting recent construction or forest fires |
| **Bing Aerial Imagery** | High (30cm - 1m) | Different capture dates from Google | Bird's Eye oblique 45-degree angle perspectives |
| **Mapillary & KartaView** | Ground-level dashcam imagery | Continuous crowd uploads | Street view coverage in rural regions where Google Street View has never driven |

---

### 3. OpenStreetMap Dorking via Overpass Turbo

**Overpass Turbo** is a web-based data mining tool for OpenStreetMap (OSM). Instead of scanning visually, an analyst writes spatial queries in Overpass QL:

```text
// Example Overpass Turbo Query:
// Locate all wind turbines within 500 meters of a primary highway in a specific region
[out:json][timeout:25];
(
  node["generator:source"="wind"]({{bbox}});
  way["highway"="primary"]({{bbox}});
);
out body;
>;
out skel qt;
```

#### Practical GEOINT Dorking Scenarios:
* Finding industrial facilities with railroad spurs.
* Isolating soccer pitches adjacent to two-lane asphalt roads.
* Mapping all cellular broadcast towers located in mountainous terrain.

---

### 4. Ground-Level Artifact Triangulation

When reviewing street-level photographs, subtle infrastructural cues eliminate vast geographic regions:

1. **Utility Poles (Electricity Pylons)**: Concrete octagonal poles indicate Eastern Europe or South America; wooden treated poles are standard across North America; hollow concrete cylinders dominate Japan.
2. **Road Marking Colors**: White dashed lane dividers vs yellow center dividing lines instantly differentiate jurisdictions.
3. **Driving Direction**: Driving on the left (United Kingdom, Japan, Australia, South Africa) vs driving on the right eliminates 75% of the planet within two seconds.
4. **Vegetation & Biomes**: Identifying coniferous alpine flora versus tropical palm varieties bounds climatic zones.

---

## Real-World Case Scenario

> **Case Study: Geolocating a Hostage Video in an Undisclosed Compound**
>
> A criminal syndicate published a video demanding a ransom for a kidnapped mining executive. The video was filmed inside an enclosed concrete courtyard with no visible street signs or identifying landmarks.
>
> A team of GEOINT analysts performed systematic feature extraction:
> 1. In the video, a concrete utility pole had a distinct transformer unit mounted at a 45-degree angle, matching designs unique to rural Minas Gerais, Brazil.
> 2. The analyst measured the shadow of a 2-meter courtyard wall: the shadow measured exactly 1.15 meters at an azimuth of 312 degrees. Inputting these coordinates into **SunCalc** established the video was recorded at approximately 15:45 local time on a recent Tuesday.
> 3. Running an **Overpass Turbo** query for all walled agricultural compounds within 15km of the regional highway returned 14 candidate locations.
> 4. Inspecting historical satellite imagery in **Google Earth Pro** revealed that one compound had recently constructed a new blue metal roof matching the reflection seen in the hostage video. Tactical units raided the compound and rescued the executive safely.

---

## Defensive Countermeasures & OpSec Recommendations

For individuals and organizations seeking to prevent unauthorized physical tracking:

1. **Scrub All EXIF Geolocation Metadata**: Ensure all uploaded photos are stripped of embedded GPS coordinates (`Exif.GPSInfo.GPSLatitude`).
2. **Conceal Distinctive Exterior Views in Photos**: Never photograph residential windows showing distinctive rooflines, water towers, or mountain silhouettes that enable 3D reverse landmark resection.
3. **Blur Property on Google Street View**: Submit an official request to Google Maps to permanently blur your residential home and vehicle license plates on Street View.

---

## Conclusion & Next Steps

Chapter 12 demonstrates that any photograph or video taken on Earth contains an indelible geographic fingerprint. By mastering solar chronolocation, leveraging multi-provider satellite passes, and executing spatial database queries, an investigator can turn visual pixels into GPS coordinates.

In **Chapter 13: Documents & Metadata**, we enter the forensic digital realm: extracting hidden author trails, analyzing PDF internal object streams, and recovering flawed redactions.
"""

write_post("2026-11-17-osint-techniques-chapter-7.md", ch7)
write_post("2026-11-17-osint-techniques-chapter-8.md", ch8)
write_post("2026-11-17-osint-techniques-chapter-9.md", ch9)
write_post("2026-11-17-osint-techniques-chapter-10.md", ch10)
write_post("2026-11-17-osint-techniques-chapter-11.md", ch11)
write_post("2026-11-17-osint-techniques-chapter-12.md", ch12)

print("Batch 7 to 12 generated successfully!")
