---
mermaid: true
title: "OSINT Techniques: Chapter 10 - People Search Engines"
date: 2026-06-30 18:00:00 +0300
categories: [Cyber Security, OSINT]
tags: [osint, people-search, data-brokers, public-records, voter-rolls, property-deeds, opt-out, privacy, michael-bazzell]
description: "An exhaustive breakdown of Chapter 10 of Michael Bazzell's 'Open Source Intelligence Techniques', analyzing consumer data brokers, public record aggregators, voter database mining, and privacy removal protocols."
image:
  path: /assets/images/posts/osint/chapter-10-cover.png
  alt: "OSINT Techniques Chapter 10 Summary - People Search Engines"
series: "Open Source Intelligence Techniques"
part: 10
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

---

## Practical People Search Engines & Identity Dossiers Cheat-Sheet

| Data Vector | Service / Query Pattern | Intelligence Objective |
| :--- | :--- | :--- |
| **Address & Phone Aggregators** | `site:truepeoplesearch.com/results?name='First Last'&citystatezip='State'` | Aggregates multi-decade historical physical addresses and registered landlines |
| **Associate & Kinship Mapping** | `site:fastpeoplesearch.com 'First Last'` | Correlates known co-residents, family members, and business partners |
| **Voter Registry Verification** | `site:voterrecords.com 'First Last'` | Extracts voter registration date, political party affiliation, and birth year |
| **Deceased & Probate Indexes** | `familysearch.org/search/collection/1202535` | Verifies Social Security Death Index (SSDI) records and probate notices |
| **Opt-Out Privacy Audits** | `inteltechniques.com/data/workbook.pdf` | Maintains operational compliance by checking whether personal data brokers expose staff |


---

## Authoritative References & Verified Investigative Sources

* **Michael Bazzell, IntelTechniques**: *People Search Engines & Data Broker Removal Strategies*. [https://inteltechniques.com/book1.html](https://inteltechniques.com/book1.html).
* **National Association of Counties (NACo)**: *Public Records & County Courthouse Portals Directory*. [https://www.naco.org/](https://www.naco.org/).
* **Electronic Privacy Information Center (EPIC)**: *Data Brokers and Personal Information Privacy*. [https://epic.org/](https://epic.org/).
* **Federal Trade Commission (FTC)**: *Data Brokers: A Call for Transparency and Accountability (2014)*. [https://www.ftc.gov/reports/data-brokers-call-transparency-accountability-report-federal-trade-commission-may-2014](https://www.ftc.gov/reports/data-brokers-call-transparency-accountability-report-federal-trade-commission-may-2014).
* **SANS Reading Room**: *Open Source Intelligence for Personnel Security and Background Triage*. [https://www.sans.org/](https://www.sans.org/).

---

*Author: Abdulrahman M. Fathi (0x3bdo) • Cyber Security Engineer & Penetration Tester*
