---
mermaid: true
title: "OSINT Techniques: Chapter 18 - Government & Corporate Records"
date: 2026-08-01 14:00:00 +0300
categories: [Cyber Security, OSINT]
tags: [osint, corporate-records, opencorporates, sec-edgar, importyeti, pacer, supply-chain, compliance, michael-bazzell]
description: "An exhaustive breakdown of Chapter 18 of Michael Bazzell's 'Open Source Intelligence Techniques', analyzing corporate entity registries, SEC EDGAR filings, international maritime bills of lading, and court docket mining."
image:
  path: /assets/images/posts/osint/chapter-18-cover.png
  alt: "OSINT Techniques Chapter 18 Summary - Government & Corporate Records"
series: "Open Source Intelligence Techniques"
part: 18
toc: true
schema:
  type: Article
  author: Abdulrahman M. Fathi
---
Welcome to our eighteenth chapter analysis covering **"Open Source Intelligence Techniques: Resources for Searching and Analyzing Online Information" (Sixth Edition)** by **Michael Bazzell**.

When tracking organized cybercrime syndicates, financial fraudsters, sanctioned state actors, or corporate espionage networks, investigations invariably intersect with the legal mechanisms of capitalism: **registered corporate entities, offshore shell holding companies, public regulatory filings, and international maritime trade manifests.**

In **Chapter 18: Government & Corporate Records**, Bazzell establishes the methodology for corporate intelligence. Modern organizations cannot operate in complete secrecy; to open bank accounts, acquire property, import physical goods, or sue competitors, they must file paperwork with government registries. In this comprehensive guide, we dissect the OpenCorporates global database, mine US Securities and Exchange Commission (SEC) EDGAR regulatory filings, analyze maritime shipping bills of lading via ImportYeti, and query federal court dockets.

---

## Key Takeaways

* **The Shell Company Vulnerability**: While jurisdictions like Delaware, Wyoming, Nevada, and the Cayman Islands allow anonymous corporate formations, corporations must maintain a registered legal agent, file annual reports, and list beneficial officers or authorized signatories.
* **OpenCorporates as the Global Aggregator**: *OpenCorporates* indexes over 200 million companies across 140 jurisdictions, providing a unified search engine for tracing corporate directors across multiple international holdings.
* **SEC EDGAR Regulatory Goldmine**: Publicly traded US corporations must disclose extensive operational details in SEC filings: Form 10-K (annual reports), Form 10-Q (quarterly reports), Form 8-K (material events and cybersecurity incidents), and Form 4 (insider stock transactions).
* **Maritime Shipping Manifests (Bills of Lading)**: International ocean freight imports are public records under US Customs regulations. Databases like *ImportYeti* and *Panjiva* map an organization's complete manufacturing supply chain, vendor relationships, and shipping frequency.
* **Judicial Court Dockets (PACER & CourtListener)**: Federal civil, criminal, and bankruptcy filings contain unredacted exhibits, contractual agreements, deposition transcripts, and law enforcement search warrant affidavits.

---

## Architectural & Investigative Workflow

The following flowchart outlines the corporate and regulatory intelligence aggregation pipeline:

```mermaid
flowchart TD
    subgraph Corporate_Entity_Mapping["Phase 1: Legal Entity & Officer Discovery"]
        TargetCompany["Target Enterprise / Shell Company Name"] --> OpenCorp["OpenCorporates Global Registry Search"]
        OpenCorp --> Filings["Articles of Incorporation & Registered Agent Records"]
        Filings --> Officers["Extract Officer, Director & Shareholder Names"]
    end
    subgraph Regulatory_Financial_Mining["Phase 2: Regulatory & Financial Disclosures"]
        TargetCompany --> EDGAR["SEC EDGAR System (Form 10-K, 8-K, Form 4)"]
        EDGAR --> Subsidiaries["Exhibit 21: Full List of Subsidiaries & Offshore Holdings"]
        EDGAR --> Executives["Executive Compensation, Stock Sales & Legal Proceedings"]
    end
    subgraph Supply_Chain_Maritime["Phase 3: Maritime Trade & Bills of Lading"]
        TargetCompany --> ImportYeti["ImportYeti / Panjiva US Customs Manifests"]
        ImportYeti --> OverseasSuppliers["Identify Foreign Suppliers, Freight Ports, Product Weights"]
    end
    subgraph Judicial_Records["Phase 4: Litigation & Court Forensics"]
        Officers --> CourtListener["CourtListener / PACER Federal & State Dockets"]
        CourtListener --> Depositions["Evidentiary Exhibits, Contracts, Settlement Terms"]
        Officers --> UnifiedDossier["Comprehensive Corporate & Executive Dossier"]
        Subsidiaries --> UnifiedDossier
        OverseasSuppliers --> UnifiedDossier
        Depositions --> UnifiedDossier
    end
```

---

## Technical Breakdown & Investigative Mechanics

### 1. Global Entity Reconnaissance via OpenCorporates API

OpenCorporates provides a programmatic REST API to query registered corporate entities and officers worldwide:

```bash
# Querying OpenCorporates for a target enterprise entity via curl
curl -s "https://api.opencorporates.com/v0.4/companies/search?q=Target+Holdings&format=json"     | jq '.results.companies[] | {
        name: .company.name,
        jurisdiction: .company.jurisdiction_code,
        incorporation_date: .company.incorporation_date,
        status: .company.current_status,
        registry_url: .company.opencorporates_url
    }'
```

#### What Corporate Filings Reveal:
* **Date of Formation**: Verifies if an entity is a legitimate operating business or an ephemeral shell created two weeks before a suspicious transaction.
* **Registered Agent**: Identifies legal representation (e.g., Corporation Service Company, CT Corporation) or unmasks a personal attorney's office address.
* **Associated Directors**: Discovering that the same individual serves as director for 50 unrelated companies indicates a professional nominee director used to obscure true beneficial ownership.

---

### 2. Mining SEC EDGAR Filings for Threat Intelligence

The US Securities and Exchange Commission (SEC) maintains **EDGAR**, an electronic database of all filings submitted by public companies:

```text
# High-Value SEC EDGAR Forms:
# 10-K: Annual comprehensive business review.
# 10-Q: Quarterly unaudited financial statement.
# 8-K:  Current report of unscheduled material events (e.g., ransomware breaches).
# Form 4: Insider stock acquisitions and sales by executive directors.
# DEF 14A: Proxy statements detailing board relationships and beneficial ownership.
```

#### Finding Corporate Subsidiaries via Exhibit 21:
Every annual **Form 10-K** filing includes **Exhibit 21 (Subsidiaries of the Registrant)**, which provides an exhaustive, legally verified list of every global subsidiary, operating company, and regional entity owned by the parent corporation:

```text
Search Query on SEC EDGAR:
"Acme Corporation" "Exhibit 21" OR "List of Subsidiaries"
```
* **Red Team Utility**: Maps forgotten international subsidiaries operating independent, unmonitored IT networks and domain infrastructure.

---

### 3. Supply Chain Forensics via Maritime Bills of Lading (ImportYeti)

Under the US Freedom of Information Act and Customs regulations, every ocean freight container entering a US port generates a **Bill of Lading (BOL)**:

```mermaid
graph LR
    Supplier["Foreign Supplier Factory (e.g., Shenzhen Electronics Co.)"] --> Vessel["Container Vessel Manifest"]
    Vessel --> USPort["US Port of Entry (Long Beach / Newark)"]
    USPort --> BOL["US Customs Bill of Lading (Public Manifest)"]
    BOL --> ImportYeti["ImportYeti / Panjiva Searchable Record"]
    ImportYeti --> Analyst["Analyst Maps Vendor, Volume, HS Codes, Frequency"]
```

#### Critical Data Points Extracted from Bills of Lading:
1. **True Manufacturing Partners**: Bypasses corporate marketing claims to expose the exact foreign factories producing a company's hardware.
2. **Harmonized System (HS) Codes**: Classifies the precise materials or technology being shipped (e.g., encrypted hardware, specialized chemicals).
3. **Shipment Volume & Seasonality**: Detects product launch timelines months before public press releases by tracking spikes in ocean freight container arrivals.

---

### 4. Mining Judicial Dockets via CourtListener & PACER

When companies or individuals face litigation, federal court filings provide unfiltered documentary evidence:

#### The RECAP Project & CourtListener:
While official PACER access costs $0.10 per page, the non-profit **Free Law Project** operates *CourtListener* and the *RECAP* browser extension, providing free public access to millions of federal court dockets:

* **Unredacted Contract Attachments**: Breach of contract lawsuits frequently attach full commercial agreements, source code licensing deals, and non-disclosure agreements as court exhibits.
* **Search Warrant Affidavits**: Criminal indictments often attach FBI or Homeland Security Investigations (HSI) search warrant affidavits detailing IP addresses, seized cryptocurrency wallets, and undercover informant communications.

---

## Real-World Case Scenario

> **Case Study: Uncovering Sanctioned Procurement Networks**
>
> An investigative journalism consortium suspected that an aerospace component manufacturer in Western Europe was illegally exporting dual-use guidance components to a sanctioned regime.
>
> An OSINT investigator executed a corporate intelligence sweep:
> 1. Querying **OpenCorporates** identified a newly incorporated intermediary trading firm in Dubai: *"Vanguard Logistics FZE"*.
> 2. The corporate registry listed a sole director with an address in Cyprus.
> 3. Running the company name through **ImportYeti** revealed 24 maritime container shipments arriving from an electronics supplier in Southeast Asia, with cargo descriptions matching drone telemetry transmitters.
> 4. Searching **CourtListener** for the director's name uncovered a 2019 civil bankruptcy proceeding in London where the director had declared ownership of three offshore shell companies registered in the British Virgin Islands.
> 5. The documentary trail linked the intermediary directly to a front company operated by the sanctioned military apparatus, leading to asset freezes by international regulators.

---

## Defensive Countermeasures & OpSec Recommendations

For corporate executives, high-net-worth founders, and compliance officers:

1. **Utilize Nominee Services & Statutory Trusts**: Structure private assets and operating businesses through statutory business trusts or professional corporate nominee directors to maintain privacy on public Secretary of State portals.
2. **Request Customs Confidentiality for Maritime Shipments**: Submit an official request to US Customs and Border Protection (CBP) under 19 CFR 103.31 requesting biennial confidentiality of your corporate name and address on vessel manifests.
3. **File Motions to Seal Sensitive Court Exhibits**: During litigation, ensure legal counsel proactively files protective orders and motions to seal proprietary technical exhibits and customer lists before they are entered into the public docket.

---

## Conclusion & Next Steps

Chapter 18 proves that regulatory compliance and legal filings create an immutable public paper trail. By leveraging OpenCorporates APIs, mining SEC EDGAR disclosures, and analyzing maritime bills of lading, an investigator can deconstruct complex corporate ownership structures.

In **Chapter 19: Custom Python Tools**, we transition into software automation: authoring asynchronous scrapers, implementing rate-limit jitter, and building proxy-rotated intelligence pipelines.

---

## Practical Corporate Registries & Regulatory Filings Cheat-Sheet

| Registry / Portal | Search Vector / Query | Intelligence Yield |
| :--- | :--- | :--- |
| **SEC EDGAR (United States)** | `sec.gov/edgar/searchedgar/companysearch` | Provides 10-K annual reports, insider ownership, beneficial owners, and executive rosters |
| **OpenCorporates Global Registry** | `opencorporates.com/companies?q=Target+Name` | Correlates cross-border corporate parent/subsidiary relationships and officer histories |
| **UK Companies House** | `find-and-update.company-information.service.gov.uk` | Supplies free downloadable filings, registered addresses, and directors' dates of birth |
| **Offshore Leaks Database (ICIJ)** | `offshoreleaks.icij.org` | Maps offshore companies, trusts, and beneficial owners from Panama/Pandora Papers |
| **UCC Lien & Financial Filings** | `State Secretary of State Business Portals` | Discloses commercial loans, equipment leases, and collateralized corporate debt |


---

## Authoritative References & Verified Investigative Sources

* **Michael Bazzell, IntelTechniques**: *Government and Corporate Records Investigation*. [https://inteltechniques.com/book1.html](https://inteltechniques.com/book1.html).
* **U.S. Securities and Exchange Commission**: *SEC EDGAR Company Filings Database*. [https://www.sec.gov/edgar](https://www.sec.gov/edgar).
* **OpenCorporates**: *The Open Database of the Corporate World*. [https://opencorporates.com/](https://opencorporates.com/).
* **UK Companies House**: *Official Register of Companies in the United Kingdom*. [https://find-and-update.company-information.service.gov.uk/](https://find-and-update.company-information.service.gov.uk/).
* **OCCRP Aleph Platform**: *Organized Crime and Corruption Reporting Project Data Archive*. [https://aleph.occrp.org/](https://aleph.occrp.org/).

---

*Author: Abdulrahman M. Fathi (0x3bdo) • Cyber Security Engineer & Penetration Tester*
