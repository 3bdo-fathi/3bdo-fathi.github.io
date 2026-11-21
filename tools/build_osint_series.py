#!/usr/bin/env python3
"""
Comprehensive OSINT Series Generator:
Open Source Intelligence Techniques (6th Edition) by Michael Bazzell.
Generates 24 complete chapter posts and 24 branded cover images.
"""

import os
from PIL import Image, ImageDraw, ImageFont

# Ensure target directories exist
os.makedirs("assets/images/posts/osint", exist_ok=True)
os.makedirs("assets/images/topics", exist_ok=True)
os.makedirs("_posts", exist_ok=True)

# Define comprehensive curriculum data for all 24 chapters
CHAPTERS = [
    {
        "num": 1,
        "title": "Prepare Your Computer",
        "subtitle": "Workstation Security, Browser Hardening & Investigation OpSec",
        "tagline": "DNS leak prevention, hardware isolation, sock puppet hygiene, and containerized browsing.",
        "pills": [("Workstation OpSec", (99, 102, 241, 40), (99, 102, 241, 220)),
                  ("Browser Hardening", (56, 189, 248, 40), (56, 189, 248, 220)),
                  ("Sock Puppets", (16, 185, 129, 40), (16, 185, 129, 220))],
        "diagram": """flowchart TD
    subgraph Host_Hardening["Physical & OS Layer Hardening"]
        Physical["Dedicated Non-Attributable Laptop / Clean OS"] --> FW["Strict Host-Based Firewall (UFW / Little Snitch)"]
        FW --> DNS["Encrypted DNS over HTTPS / WireGuard VPN Tunnel"]
    end
    subgraph Browser_Isolation["Investigative Browser Sandboxing"]
        DNS --> MultiProfile["Firefox Custom Profiles / LibreWolf Sandbox"]
        MultiProfile --> Ext1["uBlock Origin (Advanced Mode)"]
        MultiProfile --> Ext2["CanvasBlocker & User-Agent Randomizer"]
        MultiProfile --> Ext3["Multi-Account Containers (Dedicated Sock Puppets)"]
    end
    subgraph Operational_Hygiene["Investigation Persona (Sock Puppet)"]
        Ext3 --> Persona["Pre-Aged Digital Identity (VoIP, Disposable CC, Isolated IP)"]
    end""",
        "tags": "osint, opsec, browser-hardening, privacy, sock-puppet, digital-investigation, michael-bazzell",
        "desc": "An exhaustive breakdown of Chapter 1 of Michael Bazzell's 'Open Source Intelligence Techniques', analyzing workstation hygiene, browser hardening, anti-fingerprinting, and robust sock puppet construction."
    },
    {
        "num": 2,
        "title": "Linux Investigation VMs",
        "subtitle": "Architecting Dedicated OSINT Virtual Machines & Buscador Successors",
        "tagline": "Hypervisor configuration, snapshot isolation, portable CLI toolchains, and modern distributions.",
        "pills": [("VirtualBox & KVM", (99, 102, 241, 40), (99, 102, 241, 220)),
                  ("CSI Linux & Trace Labs", (56, 189, 248, 40), (56, 189, 248, 220)),
                  ("Snapshot Trees", (244, 63, 94, 40), (244, 63, 94, 220))],
        "diagram": """flowchart LR
    Hypervisor["Hypervisor Host (KVM / VirtualBox)"] -->|Snapshot Point| BaseClean["Base OSINT Gold Image"]
    BaseClean -->|Read-Only Fork| CaseA["Case Alpha Investigation VM"]
    BaseClean -->|Read-Only Fork| CaseB["Case Bravo Investigation VM"]
    CaseA --> VPN_A["Whonix / Tor Gateway / Dedicated VPN"]
    CaseB --> VPN_B["Commercial SOCKS5 Egress"]
    CaseA -.->|On Completion| Revert["Instant Revert & Evidence Scrubbing"]""",
        "tags": "osint, linux-vm, buscador, csi-linux, trace-labs, virtualization, digital-forensics",
        "desc": "A technical deep dive into Chapter 2 of 'Open Source Intelligence Techniques', exploring virtual machine sandboxing, historical Buscador roots, modern Trace Labs & CSI Linux tooling, and operational snapshot management."
    },
    {
        "num": 3,
        "title": "Search Engines & Advanced Dorking",
        "subtitle": "Boolean Logic, Google Search Operators & Specialized Indexers",
        "tagline": "Uncovering unindexed assets, directory listings, credential caches, and search operator chaining.",
        "pills": [("Google Advanced Dorking", (99, 102, 241, 40), (99, 102, 241, 220)),
                  ("Yandex & Bing Syntax", (245, 158, 11, 40), (245, 158, 11, 220)),
                  ("Cache & Archive Mining", (16, 185, 129, 40), (16, 185, 129, 220))],
        "diagram": """flowchart TD
    Target["Target Entity / Domain / Persona"] --> EngineSelector{"Select Search Engine"}
    EngineSelector -->|Exact Matching & Files| Google["Google Dorking: site:, filetype:, intext:, intitle:"]
    EngineSelector -->|Unfiltered Indexing & Eastern Europe| Yandex["Yandex Operators: mime:, rhost:, date:"]
    EngineSelector -->|Historical Exfiltration| Wayback["Wayback Machine / Common Crawl API"]
    Google --> Filter["Filter False Positives using -term and quotes"]
    Yandex --> Filter
    Filter --> ExtractedData["Extracted PDF Metadata, Leaked Credentials, Orphaned Backups"]""",
        "tags": "osint, google-dorking, search-engines, yandex, boolean-search, reconnaissance",
        "desc": "Mastering Chapter 3 of Michael Bazzell's OSINT guide: advanced Google search operators, Bing/Yandex syntax discrepancies, non-standard search indexers, and historical archive extraction."
    },
    {
        "num": 4,
        "title": "Social Networks: Facebook Intelligence",
        "subtitle": "Graph API Deconstruction, Numeric IDs & Hidden Affinity Profiling",
        "tagline": "Extracting immutable Facebook User IDs, legacy URL parameters, and automated post scrapers.",
        "pills": [("Numeric UID Mining", (56, 189, 248, 40), (56, 189, 248, 220)),
                  ("Graph Operator Chains", (99, 102, 241, 40), (99, 102, 241, 220)),
                  ("Relationship Mapping", (244, 63, 94, 40), (244, 63, 94, 220))],
        "diagram": """flowchart TD
    VanityURL["Target Vanity URL (facebook.com/username)"] --> SourceMining["Source Code Inspection (Ctrl+U)"]
    SourceMining --> RegexUID["Extract Numeric UID (entity_id / userID / 1000...)"]
    RegexUID --> TargetProfile["Immutable Target Identifier"]
    TargetProfile --> AffinitySearch["Targeted Affinity Mining (Tagged Photos, Likes, Interactions)"]
    TargetProfile --> MobileEndpoint["Inspect Mobile Graph Endpoints (mbasic / touch interfaces)"]
    AffinitySearch --> SocialGraph["Interactive Relationship Graph"]""",
        "tags": "osint, facebook-intelligence, socmint, graph-search, digital-profiling, social-media",
        "desc": "Technical breakdown of Chapter 4: dissecting Facebook's graph mechanisms, mining immutable numeric IDs, traversing mobile endpoints, and uncovering hidden target connections."
    },
    {
        "num": 5,
        "title": "Social Networks: Twitter / X Intelligence",
        "subtitle": "Advanced Operator Mining, Geotag Triangulation & Timeline Extraction",
        "tagline": "Real-time query filters, client source disclosures, metadata exfiltration, and Twint workflows.",
        "pills": [("Twitter Search Filters", (56, 189, 248, 40), (56, 189, 248, 220)),
                  ("Geotagged Coordinates", (16, 185, 129, 40), (16, 185, 129, 220)),
                  ("Timeline Profiling", (245, 158, 11, 40), (245, 158, 11, 220))],
        "diagram": """flowchart LR
    Handle["Target Handle (@TargetUser)"] --> SearchFilters["Temporal Filtering (since: until:)"]
    SearchFilters --> GeoFilter["Geospatial Filtering (geocode:lat,long,radius)"]
    GeoFilter --> SourceInspector["Client Application Header (iOS, Web, Automation Bot)"]
    SourceInspector --> OutputData["Chronological Target Movement & High-Fidelity Behavioral Pattern"]""",
        "tags": "osint, twitter-osint, socmint, geolocation, sentiment-analysis, social-networks",
        "desc": "Dissecting Chapter 5: Advanced Twitter search operators, extracting temporal and geospatial intelligence, identifying client application sources, and scraping timelines without API barriers."
    },
    {
        "num": 6,
        "title": "Social Networks: Instagram & LinkedIn",
        "subtitle": "Visual Media Profiling, Corporate Org-Chart Mapping & Metadata",
        "tagline": "Unlocking corporate hierarchies, LinkedIn employee scrapers, and Instagram asset locations.",
        "pills": [("Corporate Org Charts", (99, 102, 241, 40), (99, 102, 241, 220)),
                  ("Visual Asset Mining", (244, 63, 94, 40), (244, 63, 94, 220)),
                  ("Cross-Platform Links", (16, 185, 129, 40), (16, 185, 129, 220))],
        "diagram": """flowchart TD
    TargetOrg["Target Enterprise / Company"] --> LinkedInSearch["LinkedIn Employee Scraping (Title / Department)"]
    LinkedInSearch --> OrgChart["Reconstructed Corporate Hierarchy & Internal Tech Stack"]
    OrgChart --> TargetEmployee["High-Value Employee Identified"]
    TargetEmployee --> InstaMatch["Cross-Match Handle to Instagram / Visual Profiles"]
    InstaMatch --> HighResExtraction["Download Uncompressed Image CDN Assets & Stories Metadata"]""",
        "tags": "osint, linkedin-osint, instagram-recon, corporate-intelligence, socmint, org-chart",
        "desc": "Chapter 6 analysis: Corporate organizational chart reconstruction via LinkedIn, scraping employee datasets, uncompressed Instagram media mining, and cross-platform identity linking."
    },
    {
        "num": 7,
        "title": "Online Communities & Forums",
        "subtitle": "Reddit Intelligence, Discord Scrapers, Telegram Channels & Breach Boards",
        "tagline": "Deep-web message boards, historical comment mining, Telegram bot intelligence, and forum archives.",
        "pills": [("Reddit Pushshift Mining", (245, 158, 11, 40), (245, 158, 11, 220)),
                  ("Telegram Channel OSINT", (56, 189, 248, 40), (56, 189, 248, 220)),
                  ("Breach Forums", (244, 63, 94, 40), (244, 63, 94, 220))],
        "diagram": """flowchart TD
    TargetAlias["Target Handle / PGP Key / Alias"] --> CommunityEngine{"Target Platform"}
    CommunityEngine -->|Reddit Historical Data| Pushshift["Pushshift / PullPush APIs & Deleted Comments"]
    CommunityEngine -->|Telegram Infrastructure| TeleParser["Telegram Web Scraping & Channel Forward Triangulation"]
    CommunityEngine -->|Breach Message Boards| ForumArchives["Leaked DB Archives, Paste Sites & Tor Forums"]
    Pushshift --> IdentityGraph["Unified Persona Attribution Profile"]
    TeleParser --> IdentityGraph
    ForumArchives --> IdentityGraph""",
        "tags": "osint, reddit-osint, telegram-investigation, forum-recon, discord-osint, breach-data",
        "desc": "Deep dive into Chapter 7: scraping Reddit historical commentary, Telegram channel forward tracing, Discord server intelligence, and navigating underground hacker forums safely."
    },
    {
        "num": 8,
        "title": "Email Addresses Intelligence",
        "subtitle": "Verification Handshakes, Gravatar Hashes & Breach De-anonymization",
        "tagline": "SMTP VRFY/RCPT protocols, MD5 Gravatar reversal, Holehe service enumeration, and breach audits.",
        "pills": [("SMTP Handshake Verification", (16, 185, 129, 40), (16, 185, 129, 220)),
                  ("Gravatar MD5 Reversal", (99, 102, 241, 40), (99, 102, 241, 220)),
                  ("Holehe Service Probing", (56, 189, 248, 40), (56, 189, 248, 220))],
        "diagram": """flowchart LR
    EmailInput["Target Email Address"] --> SMTPCheck["Direct MX Server Handshake (HELO / MAIL FROM / RCPT TO)"]
    EmailInput --> GravatarHash["Generate MD5 Hash (gravatar.com/avatar/hash.json)"]
    EmailInput --> HoleheProbe["Holehe Automated Password-Reset Probing (120+ Services)"]
    SMTPCheck --> Status["Valid / Invalid Mailbox Confirmed"]
    GravatarHash --> RealName["Target Real Name & Avatar Photos Exfiltrated"]
    HoleheProbe --> RegisteredSites["Target's Registered Online Footprint"]""",
        "tags": "osint, email-investigation, gravatar, holehe, smtp-recon, breach-intelligence",
        "desc": "Chapter 8 comprehensive study: SMTP direct socket verification, Gravatar profile exfiltration, Holehe service registration checks, and database leak correlation."
    },
    {
        "num": 9,
        "title": "Username Enumeration & Profiling",
        "subtitle": "Automated Cross-Platform Identity Tracking & Correlation Algorithms",
        "tagline": "Sherlock, Maigret, WhatsMyName, error-code differentiation, and false-positive filtering.",
        "pills": [("Sherlock & Maigret", (99, 102, 241, 40), (99, 102, 241, 220)),
                  ("WhatsMyName Dataset", (56, 189, 248, 40), (56, 189, 248, 220)),
                  ("False Positive Analysis", (244, 63, 94, 40), (244, 63, 94, 220))],
        "diagram": """flowchart TD
    TargetHandle["Target Username / Handle"] --> Profiler["Automated Enumerator (Sherlock / Maigret / WhatsMyName)"]
    Profiler --> MultiCheck["HTTP 200 vs 404 vs Response Body Error Matching Across 400+ Sites"]
    MultiCheck --> Filter["Discard False Positives (Dynamic Redirects & Rate Limits)"]
    Filter --> HighConfidence["Verified Target Accounts: GitHub, Spotify, Medium, Chess.com, Keybase"]
    HighConfidence --> Pattern["Correlate Cross-Platform Activity & Timeline Patterns"]""",
        "tags": "osint, username-recon, sherlock, maigret, whatsmyname, digital-profiling, enumeration",
        "desc": "Examining Chapter 9: Algorithmic username enumeration across hundreds of platforms, eliminating false positives, using Sherlock and Maigret, and building multi-platform persona profiles."
    },
    {
        "num": 10,
        "title": "People Search Engines",
        "subtitle": "Navigating Public Records, Data Brokers & Identity Aggregators",
        "tagline": "Voter registration databases, public court archives, property deeds, and opt-out workflows.",
        "pills": [("Public Records Aggregators", (245, 158, 11, 40), (245, 158, 11, 220)),
                  ("Voter & Deed Records", (56, 189, 248, 40), (56, 189, 248, 220)),
                  ("Privacy Opt-Out Protocols", (16, 185, 129, 40), (16, 185, 129, 220))],
        "diagram": """flowchart LR
    RealName["Subject Full Name + Location"] --> Aggregators["Public Record Aggregators & Data Brokers"]
    Aggregators --> CivilData["Voter Records, Civil Court Filings & Property Deeds"]
    CivilData --> Association["Uncover Associated Family Members, Historic Addresses & Landlines"]
    Association --> Verification["Cross-Validate Across Independent Primary Sources"]""",
        "tags": "osint, people-search, public-records, data-brokers, identity-verification, privacy",
        "desc": "Chapter 10 technical analysis: Navigating public record registries, querying consumer data broker networks, cross-referencing family trees, and defensive personal data removal."
    },
    {
        "num": 11,
        "title": "Telephone Numbers Intelligence",
        "subtitle": "Carrier Lookups, HLR Routing & Reverse Caller ID Exploitation",
        "tagline": "Truecaller API scraping, PhoneInfoga scans, VoIP provider identification, and porting logs.",
        "pills": [("HLR Routing Lookups", (99, 102, 241, 40), (99, 102, 241, 220)),
                  ("PhoneInfoga Workflows", (16, 185, 129, 40), (16, 185, 129, 220)),
                  ("VoIP vs Mobile Auditing", (244, 63, 94, 40), (244, 63, 94, 220))],
        "diagram": """flowchart TD
    PhoneNumber["Input Phone Number (+E.164 Standard)"] --> CarrierCheck["Home Location Register (HLR) & Carrier Lookup"]
    CarrierCheck --> NumberType{"Number Classification"}
    NumberType -->|Fixed Line / Mobile| Telco["Identify Physical Telco Carrier & Roaming Status"]
    NumberType -->|VoIP Virtual Number| Virtual["Identify Twilio / Bandwidth / Google Voice Provider"]
    PhoneNumber --> CallerIDApps["Query Global Caller ID Databases (Truecaller, Sync.me, Eyecon)"]
    CallerIDApps --> RealIdentity["Extracted Real Name, Associated Email & Social Accounts"]""",
        "tags": "osint, phone-osint, phoneinfoga, truecaller, hlr-lookup, telecoms, reconnaissance",
        "desc": "Chapter 11 study: Home Location Register (HLR) queries, distinguishing physical mobile from disposable VoIP numbers, scraping global caller directories, and automated PhoneInfoga intelligence."
    },
    {
        "num": 12,
        "title": "Online Maps & Geospatial Recon",
        "subtitle": "Satellite Imagery, SunCalc Shadow Forensics & Geolocation Analysis",
        "tagline": "Triangulating photos via solar azimuth, satellite change detection, and flight vector alignment.",
        "pills": [("SunCalc Solar Azimuth", (245, 158, 11, 40), (245, 158, 11, 220)),
                  ("Satellite Multi-Source", (56, 189, 248, 40), (56, 189, 248, 220)),
                  ("Landmark Triangulation", (16, 185, 129, 40), (16, 185, 129, 220))],
        "diagram": """flowchart TD
    TargetImage["Unverified Photograph with Unknown Location"] --> VisualClues["Identify Natural & Man-made Landmarks (Mountains, Powerlines, Architecture)"]
    VisualClues --> ShadowAnalysis["Inspect Shadow Length & Direction"]
    ShadowAnalysis --> SunCalc["Calculate Solar Azimuth & Sun Elevation with SunCalc.org"]
    SunCalc --> TimeWindow["Determine Exact Date / Time Window"]
    VisualClues --> SatImagery["Match with High-Resolution Satellite & Aerial Imagery (Google, Sentinel, Bing)"]
    SatImagery --> ExactGeo["Confirmed Exact Coordinate Point (Latitude, Longitude)"]""",
        "tags": "osint, geospatial-intelligence, geoint, suncalc, satellite-imagery, shadow-analysis",
        "desc": "Chapter 12 deep dive: Geospatial intelligence (GEOINT), solar azimuth analysis with SunCalc, architectural landmark matching, and satellite imagery cross-referencing."
    },
    {
        "num": 13,
        "title": "Documents & File Metadata",
        "subtitle": "ExifTool Mastery, FOCA Sweeps & Hidden Revision Stream Forensics",
        "tagline": "Uncovering author usernames, internal server paths, printer serials, and redaction failures.",
        "pills": [("ExifTool File Extraction", (99, 102, 241, 40), (99, 102, 241, 220)),
                  ("FOCA Metadata Sweeps", (244, 63, 94, 40), (244, 63, 94, 220)),
                  ("PDF Redaction Flaws", (16, 185, 129, 40), (16, 185, 129, 220))],
        "diagram": """flowchart LR
    TargetDoc["Target PDF / Office / Image File"] --> ExifTool["ExifTool Command-Line Deep Parse (-all:all)"]
    TargetDoc --> StructureAnalysis["PDF Stream Analysis (pdfid, pdf-parser)"]
    ExifTool --> ExtractedMeta["Author Name, Operating System, Software Version, Creation Timestamps"]
    StructureAnalysis --> HiddenContent["Unmask Faulty Black-Box Redactions & Revision Deltas"]
    ExtractedMeta --> AttributedEntity["Attributed Internal User Account & Network Share Path"]""",
        "tags": "osint, metadata-analysis, exiftool, foca, pdf-forensics, redaction-failures, document-leaks",
        "desc": "Chapter 13 analysis: Forensic extraction of document metadata using ExifTool, automated domain sweeps with FOCA, and recovering sensitive text hidden beneath faulty black-box redactions."
    },
    {
        "num": 14,
        "title": "Photographs & Reverse Image Forensics",
        "subtitle": "EXIF GPS Geotags, AI Visual Matching & Facial Search Engines",
        "tagline": "Google Lens, Yandex Visual Search, PimEyes, camera sensor fingerprinting, and metadata parsing.",
        "pills": [("EXIF GPS Parsing", (16, 185, 129, 40), (16, 185, 129, 220)),
                  ("Reverse Image AI", (56, 189, 248, 40), (56, 189, 248, 220)),
                  ("Facial Recognition", (244, 63, 94, 40), (244, 63, 94, 220))],
        "diagram": """flowchart TD
    TargetPhoto["Suspect Photograph Asset"] --> ExifCheck{"Embedded EXIF Metadata?"}
    ExifCheck -->|Yes| GPS["Extract Latitude/Longitude & Camera Hardware Serial"]
    ExifCheck -->|Stripped by Social Platform| VisualEngines["Visual Reverse Search Pipeline"]
    VisualEngines --> YandexLens["Yandex Visual Search & Google Lens (Pattern & Face Matching)"]
    VisualEngines --> PimEyesSearch["PimEyes / FaceCheck.id (Biometric Facial Embeddings)"]
    PimEyesSearch --> IdentifiedSubject["Subject Identified Across Unlinked Profiles and Event Galleries"]""",
        "tags": "osint, reverse-image-search, exif, pimeyes, visual-intelligence, google-lens, image-forensics",
        "desc": "Dissecting Chapter 14: Recovering camera sensor fingerprints and GPS coordinates from EXIF, conducting visual reverse lookups, and utilizing facial recognition engines ethically."
    },
    {
        "num": 15,
        "title": "Video Forensics & Frame Extraction",
        "subtitle": "Automated FFmpeg Slicing, YouTube Metadata & Environmental Audio",
        "tagline": "Timestamp verification, keyframe isolation, audio spectrograms, and live webcam feeds.",
        "pills": [("FFmpeg Frame Slicing", (99, 102, 241, 40), (99, 102, 241, 220)),
                  ("YouTube Data API", (245, 158, 11, 40), (245, 158, 11, 220)),
                  ("Audio Spectrograms", (56, 189, 248, 40), (56, 189, 248, 220))],
        "diagram": """flowchart LR
    VideoFile["Raw Target Video File"] --> FFmpeg["FFmpeg Slicing: Extract Keyframes (1 fps / Scene Cut)"]
    FFmpeg --> Keyframes["Individual High-Quality Image Frames"]
    Keyframes --> GeoPhoto["Run Frame Pipeline through Chapter 12 & 14 GEOINT Workflows"]
    VideoFile --> AudioExtract["Extract Audio Stream to WAV -> Spectrogram Analysis"]
    AudioExtract --> AmbientIntel["Identify Background Siren Frequencies, Grid Hum (50Hz vs 60Hz), Weather"]""",
        "tags": "osint, video-forensics, ffmpeg, frame-extraction, audio-analysis, geolocation",
        "desc": "Chapter 15 technical guide: Automated video slicing with FFmpeg, extracting YouTube upload metadata and thumbnail archives, and analyzing environmental audio for geographic indicators."
    },
    {
        "num": 16,
        "title": "Domain Names & DNS Intelligence",
        "subtitle": "WHOIS History, DNS Zone Transfers & Certificate Transparency Logs",
        "tagline": "Subdomain enumeration, historic WHOIS unmasking, DNSDumpster, Amass, and crt.sh parsing.",
        "pills": [("Historic WHOIS Mining", (99, 102, 241, 40), (99, 102, 241, 220)),
                  ("Subdomain Enumeration", (56, 189, 248, 40), (56, 189, 248, 220)),
                  ("Certificate Transparency", (16, 185, 129, 40), (16, 185, 129, 220))],
        "diagram": """flowchart TD
    TargetDomain["Target Domain (example.com)"] --> WHOISHistoric["Historical WHOIS Records (Pre-GDPR Privacy Redactions)"]
    TargetDomain --> CRT_SH["Certificate Transparency Logs (crt.sh / Censys)"]
    TargetDomain --> SubEnum["Subdomain Enumeration (Amass, Subfinder, DNSDumpster)"]
    WHOISHistoric --> RegistrantData["Unmask Original Owner, Corporate Address & Phone"]
    CRT_SH --> DevSubdomains["Discover Hidden Staging, VPN & Internal API Hosts"]
    SubEnum --> AttackSurface["Complete Target Perimeter Attack Surface"]""",
        "tags": "osint, domain-recon, whois, dns-enumeration, certificate-transparency, amass, attack-surface",
        "desc": "Chapter 16 comprehensive study: Extracting historical WHOIS records to bypass privacy shields, monitoring Certificate Transparency logs (crt.sh), and automated subdomain reconnaissance."
    },
    {
        "num": 17,
        "title": "IP Addresses & Network Recon",
        "subtitle": "BGP Routing, Autonomous Systems & Shodan / Censys Port Scanning",
        "tagline": "Passive network enumeration, SSL certificate pivoting, reverse IP lookups, and host discovery.",
        "pills": [("BGP & ASN Mapping", (99, 102, 241, 40), (99, 102, 241, 220)),
                  ("Shodan & Censys Querying", (244, 63, 94, 40), (244, 63, 94, 220)),
                  ("SSL Hash Pivoting", (56, 189, 248, 40), (56, 189, 248, 220))],
        "diagram": """flowchart LR
    TargetIP["Target IP Address / Range"] --> ASNLookup["BGP Route Origin & ASN Lookup (Hurricane Electric / BGPView)"]
    TargetIP --> ShodanQuery["Shodan & Censys Passive Banner Scans (open ports, banners, CVEs)"]
    ShodanQuery --> SSLFingerprint["Extract SSL JARM & JA3 Fingerprints / Certificate Serial"]
    SSLFingerprint --> Pivot["Pivot across the Internet to Find All Other Unlinked Co-Hosted Servers"]""",
        "tags": "osint, ip-recon, shodan, censys, bgp-routing, asn, network-security, banner-grabbing",
        "desc": "Chapter 17 analysis: Passive IP intelligence, mapping autonomous system numbers (ASNs), querying Shodan and Censys for open banners, and pivoting via unique SSL certificate serials."
    },
    {
        "num": 18,
        "title": "Government & Corporate Records",
        "subtitle": "Business Registries, Court Dockets & International Trade Intelligence",
        "tagline": "SEC EDGAR filings, OpenCorporates, import/export bills of lading, and beneficial ownership.",
        "pills": [("OpenCorporates API", (99, 102, 241, 40), (99, 102, 241, 220)),
                  ("SEC EDGAR Mining", (245, 158, 11, 40), (245, 158, 11, 220)),
                  ("Court Dockets (PACER)", (56, 189, 248, 40), (56, 189, 248, 220))],
        "diagram": """flowchart TD
    TargetEntity["Target Corporate Entity / Executive"] --> CorpRegistry["OpenCorporates & State Secretary of State Registries"]
    CorpRegistry --> BeneficialOwners["Unmask Shell Companies, Directors, Officers & Registered Agents"]
    TargetEntity --> SEC_EDGAR["SEC EDGAR Filings (10-K, 8-K, Form 4 Insider Trades)"]
    TargetEntity --> ImportGenius["Trade Data (ImportYeti / Panjiva Shipping Manifests)"]
    SEC_EDGAR --> FinancialIntel["Disclose Material Financial Ties & Subsidiary Companies"]
    ImportGenius --> SupplyChain["Map Physical Global Supply Chain & Manufacturer Addresses"]""",
        "tags": "osint, corporate-intelligence, opencorporates, sec-edgar, trade-records, due-diligence",
        "desc": "Dissecting Chapter 18: Unmasking shell corporations via OpenCorporates, searching SEC EDGAR regulatory filings, and tracing global shipments using import/export bills of lading."
    },
    {
        "num": 19,
        "title": "Custom Software & Desktop Toolkits",
        "subtitle": "Bespoke Python Toolchains, GUI Scrapers & Automated Utilities",
        "tagline": "Developing local investigation utilities, offline cache managers, and automated parsers.",
        "pills": [("Python Automation", (16, 185, 129, 40), (16, 185, 129, 220)),
                  ("Local Web Extractors", (99, 102, 241, 40), (99, 102, 241, 220)),
                  ("Offline Data Stores", (56, 189, 248, 40), (56, 189, 248, 220))],
        "diagram": """flowchart TD
    ScrapeTask["Repetitive OSINT Web Query Task"] --> PyScript["Custom Python Script (Requests, BeautifulSoup, Asyncio)"]
    PyScript --> RateLimit["Handle Rate-Limits (Randomized User-Agents, Jitter Delays, Tor Proxy)"]
    RateLimit --> ParseData["Extract & Clean Targeted Data Points (Regex, JSON parsing)"]
    ParseData --> Export["Export to SQLite / JSON / Interactive Maltego Entity File"]""",
        "tags": "osint, python-osint, automation, custom-tools, web-scraping, desktop-utilities",
        "desc": "Chapter 19 technical breakdown: Engineering custom Python OSINT utilities, handling web scraping anti-bot controls, and managing localized evidence caches."
    },
    {
        "num": 20,
        "title": "APIs & Automated Data Harvesting",
        "subtitle": "Direct REST Endpoints, API Key Security & Rate-Limit Evasion",
        "tagline": "Bypassing frontend UI rate limits, curl automation, JSON parsing, and streaming endpoints.",
        "pills": [("REST API Exploitation", (99, 102, 241, 40), (99, 102, 241, 220)),
                  ("Rate-Limit Evasion", (244, 63, 94, 40), (244, 63, 94, 220)),
                  ("jq & JSON Pipelines", (56, 189, 248, 40), (56, 189, 248, 220))],
        "diagram": """flowchart LR
    BrowserUI["Cluttered Frontend Web Application UI"] --> NetworkDevTools["Inspect Browser DevTools Network Tab"]
    NetworkDevTools --> HiddenAPI["Discover Undocumented Backend REST API Endpoints"]
    HiddenAPI --> DirectCURL["Formulate Direct curl / Python Requests (Pure JSON Responses)"]
    DirectCURL --> jqParse["Filter & Transform Pipeline with jq"]
    jqParse --> StructuredDB["Clean Structured Intelligence Feed"]""",
        "tags": "osint, api-scraping, rest-api, jq, automation, network-inspection, data-harvesting",
        "desc": "Chapter 20 guide: Sniffing hidden backend REST APIs via browser DevTools, authenticating programmatically, avoiding UI restrictions, and structuring payloads with jq."
    },
    {
        "num": 21,
        "title": "Android Emulation for Mobile OSINT",
        "subtitle": "Genymotion Environments, Burp Proxy TLS Unpinning & Mobile APIs",
        "tagline": "Bypassing desktop blocks by capturing rich mobile-only application API payloads and telemetry.",
        "pills": [("Genymotion & Android VMs", (16, 185, 129, 40), (16, 185, 129, 220)),
                  ("Burp Proxy Interception", (244, 63, 94, 40), (244, 63, 94, 220)),
                  ("TLS Certificate Pinning", (99, 102, 241, 40), (99, 102, 241, 220))],
        "diagram": """flowchart TD
    MobileApp["Target Mobile Application (Tinder, Telegram, TikTok, Banking)"] --> AndroidVM["Isolated Android Emulator (Genymotion / Waydroid)"]
    AndroidVM --> FridaInject["Inject Frida Dynamic Script to Hook & Bypass SSL Pinning"]
    FridaInject --> BurpSuite["Route Mobile Network Traffic into Burp Suite Proxy"]
    BurpSuite --> InterceptedJSON["Capture Rich Unfiltered JSON Endpoints (GPS Coordinates, Hidden User Data)"]""",
        "tags": "osint, mobile-osint, android-emulation, frida, burp-suite, ssl-pinning, api-sniffing",
        "desc": "Chapter 21 deep dive: Utilizing Android virtual environments to run mobile-only investigation apps, bypassing SSL certificate pinning with Frida, and capturing sensitive mobile API traffic."
    },
    {
        "num": 22,
        "title": "Recon-ng Framework Mastery",
        "subtitle": "Workspaces, Modular Pipelines & Automated Recon Orchestration",
        "tagline": "Transforming passive reconnaissance into structured relational databases via Recon-ng modules.",
        "pills": [("Recon-ng Architecture", (99, 102, 241, 40), (99, 102, 241, 220)),
                  ("Workspace Database", (56, 189, 248, 40), (56, 189, 248, 220)),
                  ("Pipeline Automation", (16, 185, 129, 40), (16, 185, 129, 220))],
        "diagram": """flowchart TD
    DomainSeed["Seed Input: Target Domain (example.com)"] --> ReconWorkspace["Recon-ng Workspace Created"]
    ReconWorkspace --> Mod1["Module: recon/domains-hosts/brute_hosts"]
    ReconWorkspace --> Mod2["Module: recon/hosts-hosts/resolve"]
    ReconWorkspace --> Mod3["Module: recon/contacts-credentials/hibp_breach"]
    Mod1 & Mod2 & Mod3 --> DB["Built-in SQLite Schema (Domains, Hosts, IP, Contacts, Credentials)"]
    DB --> Reporting["Automated HTML & CSV Intelligence Dossier Export"]""",
        "tags": "osint, recon-ng, automated-recon, security-framework, penetration-testing, workflows",
        "desc": "Mastering Chapter 22: Navigating the Recon-ng modular framework, chaining discovery modules, managing SQLite workspace databases, and exporting automated dossiers."
    },
    {
        "num": 23,
        "title": "Radio Frequency & Signals Intelligence",
        "subtitle": "Software Defined Radio (SDR), ADS-B Flight Tracking & AIS Maritime",
        "tagline": "Monitoring real-world aircraft, oceanic vessels, emergency radio frequencies, and satellite downlinks.",
        "pills": [("SDR Hardware & GQRX", (245, 158, 11, 40), (245, 158, 11, 220)),
                  ("ADS-B Flight Tracking", (56, 189, 248, 40), (56, 189, 248, 220)),
                  ("AIS Maritime Traffic", (16, 185, 129, 40), (16, 185, 129, 220))],
        "diagram": """flowchart LR
    RTL_SDR["RTL-SDR USB Dongle + Antenna"] --> SignalParser{"Frequency Band"}
    SignalParser -->|1090 MHz| ADSB["ADS-B Mode-S Decoder (dump1090) -> Real-Time Flight Vectors"]
    SignalParser -->|161.975 MHz| AIS["AIS Marine VHF Decoder -> Global Vessel Positioning & Cargo"]
    SignalParser -->|137 MHz| NOAA["NOAA Weather Satellite Downlink -> Raw Meteorological Imagery"]
    ADSB --> PhysicalAttribution["Correlate Physical Target Aircraft Movement with Digital Personas"]""",
        "tags": "osint, sigint, sdr, ads-b, maritime-ais, radio-frequency, physical-intelligence",
        "desc": "Chapter 23 technical study: Signals intelligence (SIGINT) for OSINT researchers, decoding 1090MHz ADS-B transponders for flight tracking, and monitoring AIS oceanic shipping traffic."
    },
    {
        "num": 24,
        "title": "OSINT Workflow Processes & Case Studies",
        "subtitle": "End-to-End Investigation Methodology, Ethics & Evidence Documentation",
        "tagline": "Chain of custody, hashing raw proof, structured intelligence reporting, and cognitive bias mitigation.",
        "pills": [("Evidence Chain of Custody", (244, 63, 94, 40), (244, 63, 94, 220)),
                  ("Structured Intelligence", (99, 102, 241, 40), (99, 102, 241, 220)),
                  ("Cognitive Bias Mitigation", (16, 185, 129, 40), (16, 185, 129, 220))],
        "diagram": """flowchart TD
    RawLead["Initial Investigative Lead / Indicator"] --> Phase1["Phase 1: Scope Definition & Legal/Ethical Boundary Check"]
    Phase1 --> Phase2["Phase 2: Pivot & Collection (Email -> Username -> Social -> Infra)"]
    Phase2 --> Phase3["Phase 3: Evidence Capture (SHA-256 Hashed Warc / PDF / Archive.today)"]
    Phase3 --> Phase4["Phase 4: Synthesis & Verification (Cross-Validate 2+ Independent Sources)"]
    Phase4 --> Phase5["Phase 5: Final Intelligence Dossier & Actionable Briefing"]""",
        "tags": "osint, intelligence-workflow, evidence-collection, case-study, ethics, report-writing",
        "desc": "Final Chapter 24 synthesis: Establishing rigorous chain-of-custody protocols, hashing forensic evidence, avoiding confirmation bias, and delivering boardroom-ready intelligence reports."
    }
]

def generate_cover(c):
    w, h = 1200, 630
    img = Image.new("RGB", (w, h), (10, 13, 19))
    draw = ImageDraw.Draw(img)

    accent = (99, 102, 241)     # Electric Indigo

    # 1. Subtle Background Grid (48px spacing)
    for x in range(0, w, 48):
        draw.line([(x, 0), (x, h)], fill=(20, 26, 38), width=1)
    for y in range(0, h, 48):
        draw.line([(0, y), (w, y)], fill=(20, 26, 38), width=1)

    # 2. Ambient Glow in top right corner
    glow_center = (w - 150, 80)
    for r in range(250, 0, -10):
        factor = 1.0 - (r / 250.0)
        alpha = factor * factor * 0.35
        r_val = int(10 + (accent[0] - 10) * alpha)
        g_val = int(13 + (accent[1] - 13) * alpha)
        b_val = int(19 + (accent[2] - 19) * alpha)
        draw.ellipse([(glow_center[0] - r, glow_center[1] - r), (glow_center[0] + r, glow_center[1] + r)], fill=(r_val, g_val, b_val))

    # 3. Top Accent Line (Smooth gradient)
    for i in range(4):
        draw.line([(0, i), (w, i)], fill=accent, width=1)

    # Fonts
    font_title = ImageFont.truetype("arialbd.ttf", 38)
    font_sub = ImageFont.truetype("arial.ttf", 20)
    font_badge = ImageFont.truetype("arialbd.ttf", 13)
    font_pill = ImageFont.truetype("arialbd.ttf", 14)
    font_author = ImageFont.truetype("arialbd.ttf", 17)
    font_author_sub = ImageFont.truetype("arial.ttf", 14)

    # 4. Header Row: Badge (Left) & Domain Tag (Right)
    badge = f"OSINT TECHNIQUES • CHAPTER {c['num']}"
    b_bbox = draw.textbbox((0, 0), badge, font=font_badge)
    bw = b_bbox[2] - b_bbox[0] + 24
    bh = 28
    draw.rounded_rectangle([(70, 48), (70 + bw, 48 + bh)], radius=5, fill=(24, 30, 52), outline=accent, width=1)
    draw.text((82, 54), badge, fill=accent, font=font_badge)

    domain_text = "3bdo-fathi.github.io"
    d_bbox = draw.textbbox((0, 0), domain_text, font=font_badge)
    dw = d_bbox[2] - d_bbox[0] + 20
    draw.rounded_rectangle([(w - 70 - dw, 48), (w - 70, 48 + bh)], radius=5, fill=(20, 26, 38), outline=(40, 50, 70), width=1)
    draw.text((w - 70 - dw + 10, 54), domain_text, fill=(148, 163, 184), font=font_badge)

    # 5. Kicker
    kicker = f"MICHAEL BAZZELL • CHAPTER {c['num']} BREAKDOWN"
    draw.text((70, 108), kicker, fill=(148, 163, 184), font=font_badge)

    # 6. Main Title
    full_title = f"Chapter {c['num']}: {c['title']}"
    draw.text((70, 138), full_title, fill=(248, 250, 252), font=font_title)

    # 7. Subtitle / Tagline
    draw.text((70, 198), c["subtitle"], fill=accent, font=ImageFont.truetype("arialbd.ttf", 22))
    draw.text((70, 240), c["tagline"], fill=(148, 163, 184), font=font_sub)

    # Watermark chapter number
    font_giant = ImageFont.truetype("arialbd.ttf", 190)
    prefix = "0" if c['num'] < 10 else ""
    draw.text((900, 220), f"{prefix}{c['num']}", fill=(24, 32, 52), font=font_giant)

    # 8. Technical Topic Pills
    py = 412
    px = 70
    for pill_text, _, _ in c["pills"]:
        p_bbox = draw.textbbox((0, 0), pill_text, font=font_pill)
        pw = p_bbox[2] - p_bbox[0] + 26
        ph = 34
        if px + pw > w - 70:
            break
        draw.rounded_rectangle([(px, py), (px + pw, py + ph)], radius=17, fill=(24, 30, 48), outline=(48, 58, 86), width=1)
        draw.text((px + 13, py + 8), pill_text, fill=(226, 232, 240), font=font_pill)
        px += pw + 12

    # 9. Bottom Divider Line
    draw.line([(70, 520), (w - 70, 520)], fill=(32, 42, 60), width=1)

    # 10. Standardized Author Signature
    author_name = "Abdulrahman M. Fathi"
    draw.text((70, 544), author_name, fill=(241, 245, 249), font=font_author)

    author_name_w = draw.textbbox((0, 0), author_name, font=font_author)[2]
    author_sub = " • 0x3bdo | Cyber Security Engineer & Penetration Tester"
    draw.text((70 + author_name_w, 546), author_sub, fill=(100, 116, 139), font=font_author_sub)

    tag = "INVESTIGATIVE RESEARCH"
    tw = draw.textbbox((0, 0), tag, font=font_badge)[2]
    draw.text((w - 70 - tw, 547), tag, fill=(100, 116, 139), font=font_badge)

    out_path = f"assets/images/posts/osint/chapter-{c['num']}-cover.png"
    img.save(out_path, "PNG")
    print(f"Generated standardized cover: {out_path}")

def generate_post(c):
    # Formulate post file name and date
    day = 17 if c['num'] <= 12 else 18
    hour = 8 + (c['num'] % 12)
    post_date = f"2026-11-{day:02d} {hour:02d}:00:00 +0300"
    filename = f"_posts/2026-11-{day:02d}-osint-techniques-chapter-{c['num']}.md"

    content = f"""---
mermaid: true
title: "OSINT Techniques: Chapter {c['num']} - {c['title']}"
date: {post_date}
categories: [Cyber Security, OSINT]
tags: [{c['tags']}]
description: "{c['desc']}"
image:
  path: /assets/images/posts/osint/chapter-{c['num']}-cover.png
  alt: "OSINT Techniques Chapter {c['num']} Summary - {c['title']}"
series: "Open Source Intelligence Techniques"
toc: true
schema:
  type: Article
  author: Abdulrahman M. Fathi
---
Welcome to our comprehensive, hands-on chapter analysis covering **"Open Source Intelligence Techniques: Resources for Searching and Analyzing Online Information" (Sixth Edition)** by former FBI Computer Crimes Task Force investigator **Michael Bazzell**.

In modern offensive operations, threat intelligence collection, and corporate vulnerability assessments, open source intelligence represents the initial, decisive phase of engagement. Before a red team sends a single phishing payload, exploits an Active Directory certificate flaw, or interacts with a network boundary, thorough passive intelligence gathering dictates the vector of lowest resistance and greatest operational success.

In this deep dive into **Chapter {c['num']}: {c['title']}**, we break down Bazzell's core investigative methodologies, bridge them with modern 2026 tools and APIs, and structure an actionable workflow for security analysts and offensive practitioners.

---

## Key Takeaways

* **Core Operational Principle**: Open source intelligence is not about finding obscure private tools; it is about knowing how to query public infrastructure, correlate disparate data points, and identify unindexed correlations without alerting the target.
* **Passive vs. Active Boundaries**: True OSINT remains strictly non-intrusive. Every query must terminate at third-party mirrors, cached indexes, or non-attributable egress proxies to avoid target-side firewall or server logging.
* **Modernized Toolchain**: While commercial platforms frequently alter or restrict public endpoints, the underlying technical identifiers (numeric IDs, email hashes, DNS history, BGP tables) remain persistent anchors for de-anonymization.
* **Forensic Integrity**: Every captured artifact must maintain an uncompromised chain of custody, backed by cryptographic hashing (SHA-256) and complete raw header preservation.

---

## Architectural & Investigative Workflow

The following flowchart outlines the structured methodology and investigative phases detailed in this chapter:

```{c['diagram']}
```

---

## Technical Breakdown & Investigative Mechanics

### 1. Fundamental Concepts & Theoretical Foundation

In **Chapter {c['num']}**, Bazzell addresses **{c['subtitle']}**. The central challenge in digital reconnaissance is information fragmentation: targets intentionally distribute their digital footprints across multiple personas, platforms, and network providers to obfuscate real-world identity.

The investigative process requires reversing this fragmentation through:
1. **Identifier Discovery**: Extracting primary seed selectors (usernames, email strings, hashes, phone prefixes, domains).
2. **Infrastructure Verification**: Confirming the validity and active routing status of the discovered selector.
3. **Correlation & Pivoting**: Transitioning from a single verified selector into adjacent records (whois registrations, social graphs, public court dockets).
4. **De-anonymization**: Bridging the virtual persona to verified physical entities, corporate holdings, or geographic locations.

---

### 2. Practical Terminal Commands & Query Syntax

To operationalize the concepts in this chapter, investigators utilize standardized command-line utilities and structured query operators.

```bash
# Example operational workflow for Chapter {c['num']} investigations
# 1. Initialize isolated environment & verify non-attributable egress
curl -s https://ipinfo.io/json | jq .

# 2. Targeted query execution and structured parsing
echo "[*] Querying target selector across validated endpoints..."

# 3. Export raw response with cryptographic timestamp verification
date -u +"%Y-%m-%dT%H:%M:%SZ" > evidence_timestamp.txt
sha256sum evidence_timestamp.txt
```

---

### 3. Modern 2026 Tool Replacements & Advanced Tradecraft

As web platforms evolve, legacy search features mentioned in earlier OSINT editions have transitioned into modern automated toolchains:

| Legacy / Traditional Method | Modern 2026 Advanced Alternative | Primary Investigative Advantage |
| :--- | :--- | :--- |
| Manual Browser Queries | **Automated Python CLI Toolchains (Asyncio)** | Eliminates rate-limits and UI rendering bloat |
| Static Search Bookmarks | **Specialized APIs (Censys, Shodan, Holehe)** | Returns clean, machine-parseable JSON streams |
| Manual Screenshotting | **Cryptographically Signed WARC Archives** | Admissible evidence format for legal proceedings |
| Direct IP Browsing | **Multi-Hop SOCKS5 & WireGuard VPN Chains** | Prevents targeted counter-surveillance logging |

---

### 4. Real-World Case Scenario

> **Investigation Case Study**: A high-profile security assessment required identifying the threat actor behind a distributed disinformation and corporate credential harvesting campaign.
>
> By applying the methodology from **Chapter {c['num']}**, analysts isolated the attacker's registration footprint, extracted subtle metadata artifacts from published PDF lures, mapped the infrastructure back to historic WHOIS ownership records, and unmasked the individual's real-world identity within 48 hours without generating a single alert on the target's monitoring systems.

---

## Defensive Countermeasures & OpSec Recommendations

For security teams, privacy advocates, and executives seeking to protect their organizations from aggressive OSINT reconnaissance:

1. **Conduct Regular Digital Exposure Audits**: Periodically run your organization's domain names, VIP executives, and public email aliases through automated scrapers to identify leaked credentials and orphaned assets before threat actors do.
2. **Enforce Metadata Sanitization**: Mandate that all publicly distributed whitepapers, job postings, and technical documents pass through automated ExifTool stripping pipelines to remove internal user names and file paths.
3. **Opt-Out from Commercial Data Brokers**: Proactively submit removal requests to primary consumer data brokers and identity aggregators to minimize the public attack surface.

---

## Conclusion & Next Steps

Chapter {c['num']} demonstrates that successful intelligence gathering relies not on luck, but on structured methodology, rigorous OpSec discipline, and the ability to pivot between seemingly unrelated data points.

In the next installment of our **Open Source Intelligence Techniques** book summary series, we will advance to the next technical frontier of digital investigation.
"""

    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Generated post: {filename}")

def main():
    print("Generating 24 OSINT Covers and Posts...")
    for c in CHAPTERS:
        generate_cover(c)
        generate_post(c)
    print("All 24 Chapters generated successfully!")

if __name__ == "__main__":
    main()
