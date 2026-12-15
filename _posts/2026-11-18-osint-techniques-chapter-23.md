---
math: true
mermaid: true
title: "OSINT Techniques: Chapter 23 - Radio Frequency & SIGINT"
date: 2026-08-11 19:00:00 +0300
categories: [Cyber Security, OSINT]
tags: [osint, sigint, radio-frequency, rtl-sdr, sdr, ads-b, dump1090, ais, maritime, aviation, michael-bazzell]
description: "An exhaustive breakdown of Chapter 23 of Michael Bazzell's 'Open Source Intelligence Techniques', analyzing Software Defined Radio (SDR) hardware, Mode-S ADS-B aircraft transponder decoding, and maritime VHF AIS vessel tracking."
image:
  path: /assets/images/posts/osint/chapter-23-cover.png
  alt: "OSINT Techniques Chapter 23 Summary - Radio Frequency & SIGINT"
series: "Open Source Intelligence Techniques"
part: 23
toc: true
schema:
  type: Article
  author: Abdulrahman M. Fathi
---
Welcome to our twenty-third chapter analysis covering **"Open Source Intelligence Techniques: Resources for Searching and Analyzing Online Information" (Sixth Edition)** by **Michael Bazzell**.

Most analysts view open source intelligence as a purely digital discipline confined to internet fiber cables, web browsers, and cloud APIs. However, the physical atmosphere around us is saturated with unencrypted, broadcast radio frequency (RF) transmissions: **commercial airline transponders, maritime cargo ship navigation beacons, satellite downlinks, pager dispatches, smart electric meters, and emergency response radio networks.**

In **Chapter 23: Radio Frequency & SIGINT**, Bazzell bridges OSINT with **Signals Intelligence (SIGINT).** Thanks to the advent of low-cost **Software Defined Radios (RTL-SDR)**, an investigator equipped with a $35 USB dongle and an antenna can transform their laptop into a wide-band radio interception station. In this comprehensive guide, we dissect SDR hardware architectures, decode 1090MHz Mode-S ADS-B aviation transponders via `dump1090`, and track maritime shipping vessels via VHF AIS beacons.

---

## Key Takeaways

* **Democratization of SIGINT via SDR**: Traditional radio scanners were expensive, single-purpose hardware. A Software Defined Radio (SDR) digitizes raw radio frequency spectrum, offloading all signal demodulation, filtering, and protocol decoding to software running on a general-purpose computer.
* **Aviation Tracking via ADS-B (1090 MHz)**: Modern commercial and military aircraft continuously broadcast unencrypted Automatic Dependent Surveillance-Broadcast (ADS-B) beacons detailing their ICAO 24-bit address, callsign, altitude, GPS position, and velocity.
* **Maritime Tracking via AIS (161.975 & 162.025 MHz)**: International maritime law mandates that commercial cargo vessels and tankers broadcast Automatic Identification System (AIS) VHF packets transmitting their Maritime Mobile Service Identity (MMSI), vessel name, draft, cargo type, and destination.
* **Bypassing FlightRadar24 Censors**: Commercial flight tracking portals (FlightRadar24, FlightAware) honor military, government, and VIP privacy blocking requests. Operating a personal RTL-SDR receiver decodes raw RF waves directly from the sky, rendering third-party censorship impossible.

---

## Architectural & Investigative Workflow

The following flowchart outlines the SDR hardware setup, RF signal acquisition, and automated protocol decoding pipeline:

```mermaid
flowchart TD
    subgraph RF_Hardware_Acquisition["Phase 1: RF Signal Capture & SDR Hardware"]
        Antenna["Tuned Antenna (1090 MHz for Aviation / 162 MHz for Marine)"] --> SDR["RTL-SDR v4 Dongle (RTL2832U + R828D Tuner)"]
        SDR --> USB["USB Digital I/Q Stream (2.4 MSPS Sampling Rate)"]
    end
    subgraph Demodulation_Decoding["Phase 2: Software Demodulation & Protocol Decoding"]
        USB --> ADS_B["dump1090 Demodulator (Mode-S 1090 MHz)"]
        USB --> AIS["rtl-ais Demodulator (Marine VHF 162 MHz)"]
        ADS_B --> JSON_Feed["Aviation Beast/SBS JSON Telemetry Stream"]
        AIS --> NMEA_Feed["Marine NMEA 0183 Raw Sentence Stream"]
    end
    subgraph Mapping_Visualization["Phase 3: Real-Time Geospatial Visualization"]
        JSON_Feed --> Tar1090["tar1090 / Virtual Radar Web Interface"]
        NMEA_Feed --> OpenCPN["OpenCPN Marine Chartplotter Interface"]
    end
    subgraph Intelligence_Synthesis["Phase 4: Operational Intelligence"]
        Tar1090 --> Dossier["Track VIP Jets, Cargo Flights & Military Movements"]
        OpenCPN --> Dossier
    end
```

---

## Technical Breakdown & Investigative Mechanics

### 1. Hardware Architecture: The RTL-SDR v4

The RTL-SDR started as an inexpensive DVB-T television tuner based on the **Realtek RTL2832U** demodulator chip. When researchers discovered the chip could deliver raw 8-bit I/Q radio frequency samples directly to host software, it revolutionized open-source signals intelligence:

#### Technical Specifications of Modern RTL-SDR v4:
* **Frequency Tuning Range**: $\approx 500\text{ kHz}$ to $1.766\text{ GHz}$ (covers HF, VHF, UHF bands).
* **Instantaneous Bandwidth**: Up to $3.2\text{ MHz}$ (2.4 MSPS recommended stable).
* **Bias-Tee Support**: Provides software-switchable 4.5V DC power through the coaxial cable to power Low Noise Amplifiers (LNAs).
* **TCXO (Temperature Compensated Crystal Oscillator)**: 1 PPM frequency stability to prevent tuning drift.

```bash
# Verify RTL-SDR hardware detection on Linux
lsusb | grep -i rtl
rtl_test -t
```

---

### 2. Decoding Aircraft Telemetry via Mode-S / ADS-B (`dump1090`)

Commercial aircraft broadcast ADS-B packets on **1090 MHz**. The open-source utility **`dump1090`** demodulates these Mode-S pulses in real time:

```bash
# Installing dump1090 on Linux
sudo apt-get install -y dump1090-fa

# Launch dump1090 with interactive terminal display and internal web server
dump1090 --interactive --net --net-http-port 8080
```

#### Understanding Decoded ADS-B Aircraft Data:
```text
Hex    Mode  Sqwk  Flight   Alt    Spd  Hdg    Lat       Long   Sig  Msgs   Ti
-------------------------------------------------------------------------------
A19C4F S     4210  AAL104   34000  480  085   38.8976  -77.0365  28   142    0
```
* **Hex (ICAO Address)**: `A19C4F` is the permanent 24-bit aircraft registration assigned by the FAA. Even if the aircraft changes callsigns or paints over its tail number, this hex code is immutable.
* **Flight**: `AAL104` (American Airlines Flight 104).
* **Alt & Spd**: Operating at 34,000 feet at 480 knots ground speed.
* **Lat/Long**: Precise GPS coordinates broadcast directly by the aircraft's onboard navigation unit.

#### Querying Unlisted Aircraft via the ICAO Hex Code:
Once the 24-bit hex code (`A19C4F`) is captured, query public civil aviation registries (e.g., FAA Registry, PlaneSpotters.net) to unmask the true corporate owner, registered leasing trust, or executive charter firm.

---

### 3. Tracking Maritime Vessel Traffic via AIS (`rtl-ais`)

International maritime vessels transmit Automatic Identification System (AIS) beacons on two VHF frequencies:
* **Channel A**: `161.975 MHz`
* **Channel B**: `162.025 MHz`

```bash
# Installing rtl-ais
git clone https://github.com/dgiardini/rtl-ais.git
cd rtl-ais && make

# Launch dual-channel AIS receiver and forward NMEA sentences to UDP port 10110
./rtl_ais -n -p 0 -h 127.0.0.1 -P 10110
```

#### Parsing Marine NMEA 0183 Sentences:
```text
!AIVDM,1,1,,B,15N82l001v0l<VfM1bF7`@3P0000,0*1C
```
Passing this stream to **OpenCPN** (an open-source marine chartplotter) or decoding with Python parses:
* **MMSI (Maritime Mobile Service Identity)**: 9-digit unique vessel identifier.
* **Vessel Name**: E.g., *"Ever Given"*.
* **Cargo Type**: Dangerous Goods / Crude Oil Tanker / Container.
* **Draft & Destination**: E.g., *"Draft: 14.5m, Destination: Rotterdam"*.

---

### 4. Bypassing Flight Censorship: Private Flight Tracking

Commercial tracking sites (FlightRadar24) actively censor flights on behalf of wealthy individuals, military units, and politicians under the **LADD (Limiting Aircraft Data Display)** program.

```mermaid
graph TD
    Jet["Private Executive Jet in Flight"] --> Radio["Radio Broadcasts Raw 1090 MHz Transponder Signal"]
    Radio --> Commercial["Commercial FlightRadar24 (Censors Flight per VIP Request)"]
    Radio --> LocalSDR["Investigator's Local RTL-SDR Dongle ($35 Hardware)"]
    LocalSDR --> Dump["dump1090 / ADSBexchange Community"]
    Dump --> TruePos["Uncensored Real-Time Flight Path & Landings Revealed!"]
```
* **ADSBexchange**: The open, uncensored flight tracking community operated by independent radio hobbyists that refuses to filter flights, providing true open-source air traffic transparency.

---

## Real-World Case Scenario

> **Case Study: Tracking an Unsanctioned Cargo Vessel Transfer at Sea**
>
> An international monitoring agency suspected that a sanctioned oil tanker was conducting covert ship-to-ship (STS) crude transfers in international waters off the coast of Cyprus.
>
> Commercial satellite providers reported the tanker had turned off its long-range satellite AIS transponder ("gone dark").
>
> An OSINT team established an autonomous SIGINT listening post:
> 1. Deployed an **RTL-SDR v4** with a tuned 162MHz VHF collinear antenna on a coastal bluff in southern Cyprus.
> 2. Connected the SDR to a low-power Raspberry Pi running `rtl-ais` connected to a 4G telemetry link.
> 3. While the tanker disabled its high-power satellite broadcasts, it briefly transmitted a low-power local VHF AIS safety beacon to alert a second rendezvous tanker.
> 4. The coastal SDR captured the transmission, recording the MMSI, position, and heading, proving the covert transfer was underway.

---

## Defensive Countermeasures & OpSec Recommendations

For corporate jet operators, maritime captains, and privacy-conscious executives:

1. **Enroll in Privacy ICAO Address (PIA) Programs**: In the United States, the FAA offers the PIA program, allowing aircraft operators to use temporary, randomized 24-bit ICAO addresses that change frequently to hinder long-term flight tracking.
2. **Utilize Flight Block Lists for Web Display**: Enroll in the FAA's LADD program to ensure commercial tracking platforms do not display executive tail numbers to the general public.
3. **Be Aware of Line-of-Sight RF Realities**: Remember that physical radio waves cannot be encrypted under international aviation and maritime safety treaties; any broadcast signal can be captured by an amateur radio within line-of-sight ($100-250\text{ miles}$ for aircraft at cruise altitude).

---

## Conclusion & Next Steps

Chapter 23 demonstrates that open source intelligence extends beyond the internet into the electromagnetic spectrum. By leveraging low-cost Software Defined Radios, an investigator can intercept aviation transponders and maritime navigation signals directly from the physical environment.

In **Chapter 24: OSINT Workflow & Investigative Reporting**, we conclude our exhaustive series by synthesizing all disciplines into a professional intelligence lifecycle, mastering chain-of-custody preservation, cognitive bias mitigation, and executive briefing formats.

---

## Practical Software-Defined Radio & SIGINT Tracking Cheat-Sheet

| Signal Vector | Command / Tool Configuration | Intelligence Capability |
| :--- | :--- | :--- |
| **Capture ADS-B Aircraft Transponders** | `dump1090 --net --interactive` | Captures Mode-S aircraft transponder broadcasts on 1090MHz, displaying real-time flight vectors |
| **Decode 433MHz Wireless Devices** | `rtl_433 -F json` | Decodes wireless weather stations, tire pressure monitors, and remote telemetry transmitters |
| **Track Marine AIS Vessels** | `rtl_ais -h 127.0.0.1 -p 10110` | Receives Automatic Identification System radio packets from ships and vessels on 162MHz |
| **Global HF WebSDR Monitoring** | `WebSDR.org` | Enables real-time radio spectrum listening via crowdsourced SDR receivers across the globe |
| **Record Raw RF Spectrum** | `rtl_sdr -f 144.800M -s 2.4M -n 24000000 capture.iq` | Archives raw I/Q radio frequency spectrum data for offline demodulation and signal analysis |


---

## Authoritative References & Verified Investigative Sources

* **Michael Bazzell, IntelTechniques**: *Radio Frequency Interception and Signal Intelligence*. [https://inteltechniques.com/book1.html](https://inteltechniques.com/book1.html).
* **RTL-SDR Community**: *Software Defined Radio Technical Guides and Receiver Architectures*. [https://www.rtl-sdr.com/](https://www.rtl-sdr.com/).
* **ADS-B Exchange**: *Co-op Aircraft Tracking Network and Open Data Feeds*. [https://www.adsbexchange.com/](https://www.adsbexchange.com/).
* **MarineTraffic Platform**: *Global Ship Tracking and Vessel Traffic Intelligence*. [https://www.marinetraffic.com/](https://www.marinetraffic.com/).
* **GNU Radio Project**: *The Free & Open Source Software Development Toolkit for SDR*. [https://www.gnuradio.org/](https://www.gnuradio.org/).

---

*Author: Abdulrahman M. Fathi (0x3bdo) • Cyber Security Engineer & Penetration Tester*
