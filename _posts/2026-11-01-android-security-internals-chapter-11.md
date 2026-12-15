---
mermaid: true
title: "Android Security Internals: Chapter 11 - NFC and Secure Elements"
date: 2026-02-06 19:00:00 +0300
categories: [Cyber Security, Android Security]
tags: [android, mobile-security, internals, nfc, hce, secure-element, contactless, smart-cards, apdu, emv, android-security, cyber-security]
description: "A technical dissection of Chapter 11 of Nikolay Elenkov's 'Android Security Internals', examining the NFC architecture stack, Host-based Card Emulation (HCE), ISO 7816-4 APDU routing, and hardware Secure Elements (UICC/eSE)."
image:
  path: /assets/images/posts/android-security/chapter-11-cover.png
  alt: "Android Security Internals Chapter 11 Cover"
series: "Android Security Internals"
part: 11
toc: true
schema:
  type: Article
  author: Abdulrahman M. Fathi
---
Welcome back to our book summary series covering **"Android Security Internals"** by **Nikolay Elenkov**, enriched with EMV contactless payment specifications and wireless security research.

In [Chapter 10](/posts/android-security-internals-chapter-10/), we examined physical device security, full disk encryption, and verified boot integrity. In this installment, we explore **Chapter 11: NFC and Secure Elements**, dissecting the short-range wireless radio stack that powers contactless mobile payments, transit ticketing, access control badges, and cryptographic identity tokens.

For years, contactless mobile transactions were trapped behind a formidable architectural barrier: **telecom carrier control of the physical SIM card.**

In this deep dive, we trace the evolution from hardware-bound Secure Elements (UICC and eSE) to Android 4.4's industry-disrupting innovation: **Host-based Card Emulation (HCE)**. We will analyze the ISO 7816-4 smart card protocol, trace how `NfcService` dispatches APDUs, and evaluate contactless attack surfaces like relay attacks and rogue AID registrations.

## Key Takeaways

* **The Three Operating Modes**: Android's NFC subsystem operates in three distinct modes: Reader/Writer mode, Peer-to-Peer mode (Android Beam), and Card Emulation mode.
* **The Hardware Secure Element Bottleneck**: Early mobile payment deployments required a dedicated hardware Secure Element (UICC/SIM card or embedded eSE). The NFC controller talks to the SIM over the Single Wire Protocol (SWP), but the *keys that decide who may install a payment applet* (GlobalPlatform card-manager / security-domain keys) belonged to the carrier. Banks and developers therefore needed the carrier's permission to issue a card.
* **Host-based Card Emulation (HCE)**: Introduced in Android 4.4 (KitKat), HCE allows software applications to emulate contactless smart cards directly inside Android userspace, bypassing carrier-controlled hardware chips entirely.
* **ISO 7816-4 Smart Card Protocol**: NFC card transactions communicate via Application Protocol Data Units (APDUs). `NfcService` routes incoming command APDUs to registered applications using Application Identifiers (AIDs).
* **Payment Tokenization Defenses**: Because software-emulated cards running in Android userspace are theoretically vulnerable to memory inspection on rooted devices, the payment industry adopted **Cloud-Based Tokenization (DPANs)** and single-use transaction cryptograms.

---

```mermaid
sequenceDiagram
    autonumber
    actor POS as Point of Sale NFC Terminal
    participant Antenna as Hardware NFC Controller
    participant NFCService as Android NfcService (HostCardEmulation)
    participant PaymentApp as Banking / Card App (HostApduService)

    POS->>Antenna: RF Field Activation & SELECT AID Command
    Antenna->>NFCService: Deliver APDU Command Buffer
    NFCService->>NFCService: Resolve AID to Registered HostApduService
    NFCService->>PaymentApp: processCommandApdu(byte[] apdu, Bundle extras)
    PaymentApp->>PaymentApp: Compute Dynamic Cryptogram in Memory
    PaymentApp-->>NFCService: Return Response APDU (90 00 SUCCESS)
    NFCService-->>POS: Transmit Contactless Response over RF Interface
```

## 1. The Android NFC Architecture Stack

Android's Near Field Communication stack spans from the physical radio controller chip to high-level framework services:

![Host-based Card Emulation & ISO 7816-4 APDU Routing](/assets/images/posts/android-security/ch11-hce-apdu.png)

### The Three NFC Operating Modes

1. **Reader/Writer Mode**: The device acts as an active NFC reader, powering and reading data from passive RFID/NFC tags, smart posters, and contactless cards (NDEF format).
2. **Peer-to-Peer (P2P) Mode**: Two Android devices communicate bidirectionally using the Simple NDEF Exchange Protocol (SNEP) to exchange URLs, contacts, or photos (Android Beam). Beam was deprecated in Android 10 and its APIs removed in Android 14, replaced by Nearby Share / Quick Share over Bluetooth and Wi-Fi.
3. **Card Emulation Mode**: The Android smartphone behaves as a passive contactless smart card, responding to RF queries from point-of-sale (POS) payment terminals and transit gates.

---

## 2. Hardware Secure Elements: UICC vs. eSE

Before Host-based Card Emulation existed, mobile payment security relied exclusively on dedicated **Hardware Secure Elements (SE)**.

### Types of Hardware Secure Elements

1. **UICC (SIM Card)**: The subscriber identity module provided by the mobile operator. It contains a secure microcontroller running Java Card OS. The NFC controller links to the SIM card via a physical wire using the **Single Wire Protocol (SWP)**.
2. **eSE (Embedded Secure Element)**: A dedicated tamper-resistant silicon chip soldered directly onto the device motherboard by the OEM (e.g., Google Nexus S, modern Apple iPhones).

### Talking to a Secure Element from an App: OMAPI

Apps don't talk to a secure element through raw NFC. They use the **Open Mobile API** (SIMalliance/GlobalPlatform), exposed natively as `android.se.omapi` since Android 9 (the book describes the earlier `seek-for-android` add-on). Access is controlled by **Access Rule Files (ARF/ARA-M)** stored *on the secure element*: the SE lists which app signing-certificate hashes may open a channel to which applet AID. A bank's SIM applet can only be reached by the bank's app, and the OS enforces what the SE says.

```kotlin
val se = SEService(context, executor) { /* connected */ }
val reader = se.readers.first { it.name.startsWith("SIM") }   // or "eSE"
val channel = reader.openSession().openLogicalChannel(appletAid) // ARA-M check happens here
val response = channel.transmit(commandApdu)
```

### Why Hardware SE Failed as a Mass Payment Solution

* **The Carrier Tollgate**: Because carriers owned the SIM card, any bank or merchant wishing to deploy a mobile wallet had to negotiate proprietary business and technical agreements with hundreds of regional telecom carriers globally.
* **Fragmentation**: Devices possessed incompatible secure element configurations, severely limiting developer adoption.

---

## 3. Host-based Card Emulation (HCE) Architecture

In Android 4.4, Google bypassed the hardware Secure Element bottleneck by introducing **Host-based Card Emulation (HCE)**:

```text
Contactless POS Terminal
          |
          | 13.56 MHz RF Field (ISO 14443-4)
          v
NFC Radio Controller
          |   (listen-mode routing table: AID → host or SE)
          | Routes APDU packets directly over NCI bus
          v
libnfc-nci.so (Native HAL)
          |
          v
NfcService (system_server)
   ├── Extracts Application Identifier (AID) from SELECT command
   ├── Queries AID routing table
   └── Dispatches APDU to target application's HostApduService
          |
          v (Binder IPC)
Bank / Payment Application (HostApduService)
   └── Computes cryptogram and returns Response APDU
```

---

## 4. ISO 7816-4 APDU Protocol & AID Routing

Contactless smart cards communicate with terminals using **Application Protocol Data Units (APDUs)** conforming to the ISO/IEC 7816-4 standard.

### The APDU Communication Format

An APDU exchange follows a strict Command-Response cycle:

```text
Command APDU (Terminal -> Device):
[CLA (1B)] [INS (1B)] [P1 (1B)] [P2 (1B)] [Lc (1B)] [Data (variable)] [Le (1B)]

Response APDU (Device -> Terminal):
[Data (variable)] [Status Word SW1 (1B)] [Status Word SW2 (1B)]
```

For example, a successful transaction response terminates with the status bytes:
```text
SW1 SW2 = 0x90 0x00  (Success / OK)
```

### Implementing a `HostApduService`

```xml
<!-- In AndroidManifest.xml -->
<service android:name=".PaymentService"
         android:exported="true"
         android:permission="android.permission.BIND_NFC_SERVICE">
    <intent-filter>
        <action android:name="android.nfc.cardemulation.action.HOST_APDU_SERVICE"/>
    </intent-filter>
    <meta-data android:name="android.nfc.cardemulation.host_apdu_service"
               android:resource="@xml/apduservice"/>
</service>
```

```xml
<!-- res/xml/apduservice.xml -->
<host-apdu-service xmlns:android="http://schemas.android.com/apk/res/android"
    android:description="@string/service_desc"
    android:requireDeviceUnlock="true">
    <aid-group android:description="@string/payment_group" android:category="payment">
        <!-- MasterCard Contactless AID -->
        <aid-filter android:name="A0000000041010" />
        <!-- Visa Contactless AID -->
        <aid-filter android:name="A0000000031010" />
    </aid-group>
</host-apdu-service>
```

---

## 5. EMV Transaction Flow & Cloud Tokenization

In a real-world contactless EMV transaction, the terminal and the phone exchange several standardized APDUs:

1. `SELECT PPSE`: Terminal queries the Proximity Payment System Environment (`2PAY.SYS.DDF01`).
2. `SELECT AID`: Terminal selects the specific payment network (Visa or MasterCard AID).
3. `GET PROCESSING OPTIONS (GPO)`: Phone supplies Application Interchange Profile (AIP) and Application File Locator (AFL).
4. `READ RECORDS`: Terminal extracts card metadata.
5. `GENERATE AC`: Phone generates an Application Cryptogram using a **Limited-Use Key (LUK)** provided by a cloud Token Service Provider (TSP).

Even if a malicious root app dumps memory, it only compromises a limited-use key bound to a device-specific token (DPAN). It can't be used as the real card number, and it expires after a few transactions or a short time window.

### AID Routing Rules You Should Know

* Each AID group has a **category**. For `payment`, the user picks one default app in *Settings → Contactless payments*, and only that app receives payment AIDs. For `other`, AID conflicts produce a chooser dialog.
* `android:requireDeviceUnlock="true"` keeps the service silent while the device is locked. Wallets that allow locked payments (e.g., for transit) do so deliberately and compensate with amount limits.
* An app can claim a conflicting `other`-category AID (e.g., a building's access-control AID) and race the legitimate app. In a review, check that your service validates *who* it is talking to (mutual authentication or a cryptogram), not just which AID was selected.

---

## 6. Attack Surface: Relay Attacks and NFC Malware

### Relay attacks

Contactless protocols assume the card is physically near the reader. A **relay attack** breaks that assumption by forwarding APDUs over the network:

```text
[Victim card] ⇄ NFC ⇄ [Phone A: reader mode] ⇄ Internet ⇄ [Phone B: HCE] ⇄ NFC ⇄ [Terminal / ATM]
```

Francis et al. demonstrated this with two off-the-shelf NFC phones in 2011–2012, and the open-source **NFCGate** research tool (TU Darmstadt) made it a reusable Android app. EMV's main defence is timing: a transaction must finish within strict time limits, and the *relay resistance protocol* in newer contactless kernels (introduced in Mastercard's) measures round-trip time precisely. Terminals that don't support it, and the generous timeouts many actually allow, still leave room for Internet relays.

### From research to crime: NGate (2024)

In August 2024 ESET documented **NGate**, Android malware built on NFCGate and targeting customers of Czech banks. Victims were phished into installing a fake banking app, asked to "verify" their card by tapping it on the phone, and asked for the PIN. The app relayed the card's NFC traffic to the attacker's phone, which then withdrew cash at ATMs. No card cloning was needed, and the phone never had to be rooted. This is why banking apps should never ask users to tap their physical card, and why reader-mode access to payment AIDs is worth monitoring.

### Other attack surfaces

* **NFC stack bugs**: the NCI/NFC HAL parses attacker-controlled RF data, which makes it a remote (proximity) attack surface. Several critical RCE bugs in `libnfc-nci` have been fixed in monthly bulletins.
* **NDEF tag handling**: malicious tags can trigger intents (URLs, app launches). Apps with an `NDEF_DISCOVERED` filter must validate tag content like any other untrusted input.
* **HCE apps on rooted devices**: the LUK and cryptogram logic live in app memory, so HCE wallets add root/integrity checks and keep only a few LUKs at a time.

---

## 7. Assessment Checklist

1. List HCE services and AIDs: `adb shell dumpsys nfc` (look for the registered AID cache and routing).
2. Check `requireDeviceUnlock`, the AID category, and whether the service authenticates the reader.
3. For payment apps: confirm keys are limited-use and replenished server-side, and that no static card data (PAN, CVV) is stored on the device.
4. Fuzz `processCommandApdu()` with malformed APDUs (wrong `Lc`, truncated data). It is an IPC entry point fed by a radio.

---

## Next in the Series: Chapter 12 Preview

In [Chapter 12: SELinux in Android](/posts/android-security-internals-chapter-12/), we will analyze:

* Mandatory Access Control (MAC) vs. Discretionary Access Control (DAC).
* The SEAndroid architecture, kernel security server, and Access Vector Cache (AVC).
* Compiling policy files (`sepolicy`, `file_contexts`, `seapp_contexts`, `mac_permissions.xml`).
* Project Treble split policies (`plat_sepolicy` vs `vendor_sepolicy`) and SELinux bypass exploitation.

---

## References & Authoritative Reading

1. Elenkov, Nikolay. *Android Security Internals*. No Starch Press, 2015. Chapter 11: "NFC and Secure Elements," pp. 289–318.
2. [Android Developers - Host-based Card Emulation Overview](https://developer.android.com/develop/connectivity/nfc/hce)
3. ISO/IEC 7816-4: *Identification cards - Integrated circuit cards*.
4. [EMVCo: *EMV Contactless Specifications for Payment Systems*](https://www.emvco.com/specifications/)
5. [Francis, Lishoy, et al. *Practical Relay Attack on Contactless Transactions by Using NFC Mobile Phones*. IACR ePrint 2011/618 (RFIDSec Asia 2012)](https://eprint.iacr.org/2011/618)
6. [Android Developers - `android.se.omapi.SEService` (Open Mobile API)](https://developer.android.com/reference/android/se/omapi/SEService)
7. [NFCGate - NFC research toolkit (TU Darmstadt)](https://github.com/nfcgate/nfcgate)
8. [ESET Research - NGate Android malware relays NFC traffic to steal cash, 2024](https://www.welivesecurity.com/en/eset-research/ngate-android-malware-relays-nfc-traffic-to-steal-cash/)

---

## Let's Connect

Have you audited mobile payment architectures or analyzed NFC smart card protocols?

* [LinkedIn](https://www.linkedin.com/in/3bdo-fathi) | [GitHub](https://github.com/3bdo-fathi) | [Contact Page](/contact-me/)

---

*Author: Abdulrahman M. Fathi (0x3bdo) • Cyber Security Engineer & Penetration Tester*
