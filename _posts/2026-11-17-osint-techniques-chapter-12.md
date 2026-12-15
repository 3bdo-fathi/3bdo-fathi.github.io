---
math: true
mermaid: true
title: "OSINT Techniques: Chapter 12 - Online Maps & GEOINT"
date: 2026-07-04 20:00:00 +0300
categories: [Cyber Security, OSINT]
tags: [osint, geoint, maps, satellite-imagery, suncalc, shadow-analysis, overpass-turbo, google-earth, michael-bazzell]
description: "An exhaustive breakdown of Chapter 12 of Michael Bazzell's 'Open Source Intelligence Techniques', analyzing geospatial intelligence (GEOINT), solar shadow analysis with SunCalc, multi-provider satellite platforms, and Overpass Turbo query automation."
image:
  path: /assets/images/posts/osint/chapter-12-cover.png
  alt: "OSINT Techniques Chapter 12 Summary - Online Maps & GEOINT"
series: "Open Source Intelligence Techniques"
part: 12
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

---

## Practical Geospatial Intelligence & Chronolocation Cheat-Sheet

| Intelligence Phase | Tool / Operator Example | Operational Benefit |
| :--- | :--- | :--- |
| **Solar Chronolocation** | `SunCalc.org (Elevation & Azimuth calculation)` | Measures cast shadow length and angle to calculate exact time and date of image capture |
| **Multispectral Satellite Triage** | `Sentinel Hub EO Browser (ESA Sentinel-2)` | Provides 10-meter resolution satellite imagery refreshed every 5 days for temporal comparison |
| **Historical Infrastructure Slider** | `Google Earth Pro Desktop (Historical Imagery)` | Visualizes terrain, road construction, and building developments across multi-year timeline |
| **Overpass Turbo Geospatial Query** | `[out:json]; node['amenity'='place_of_worship'](around:2000,lat,lon); out;` | Filters geographic features (mosques, churches, water towers) within precise radius |
| **Street-Level Panoramas** | `Mapillary / KartaView open imagery` | Supplies dashcam and street-level photography in regions devoid of Google Street View |


---

## Authoritative References & Verified Investigative Sources

* **Michael Bazzell, IntelTechniques**: *Online Maps, Satellite Imagery and Geospatial Intelligence*. [https://inteltechniques.com/book1.html](https://inteltechniques.com/book1.html).
* **Bellingcat Guides**: *The Beginner's Guide to Social Media Verification & Geolocation*. [https://www.bellingcat.com/resources/how-tos/](https://www.bellingcat.com/resources/how-tos/).
* **European Space Agency (ESA)**: *Copernicus Data Space Ecosystem (successor to the Open Access Hub, retired in 2023) for Sentinel imagery*. [https://dataspace.copernicus.eu/](https://dataspace.copernicus.eu/).
* **OpenStreetMap Foundation**: *Overpass API Query Language Specifications*. [https://wiki.openstreetmap.org/wiki/Overpass_API](https://wiki.openstreetmap.org/wiki/Overpass_API).
* **USGS EarthExplorer**: *Satellite, Aerial, and Land Cover Data Archives*. [https://earthexplorer.usgs.gov/](https://earthexplorer.usgs.gov/).

---

*Author: Abdulrahman M. Fathi (0x3bdo) • Cyber Security Engineer & Penetration Tester*
