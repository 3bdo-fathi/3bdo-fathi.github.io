---
mermaid: true
title: "Bug Bounty Bootcamp: Part 23 - Hacking Android Apps"
date: 2027-01-06 09:00:00 +0200
categories: [Cyber Security, Mobile Security]
tags: [bug-bounty, bug-bounty-bootcamp, android, mobile-security, apk, frida, reverse-engineering, vickie-li]
description: "The mobile app is attack surface too. A study guide built from Chapter 23 of Vickie Li's Bug Bounty Bootcamp: the Android app model, setting up a lab (emulator, tools), getting and decompiling APKs, static analysis for secrets and endpoints, the Manifest and exported components, intercepting traffic past certificate pinning, dynamic analysis with Frida, and the common Android bug classes. Expanded with diagrams, extra sources and hands-on practice."
image:
  path: /assets/images/posts/bug-bounty-bootcamp/part-23-cover.png
  alt: "Bug Bounty Bootcamp Part 23 - Hacking Android Apps"
series: "Bug Bounty Bootcamp"
toc: true
---

A company's **mobile app** is part of its attack surface — and often a softer one than the website. An Android app ships as an **APK** you can decompile, revealing hardcoded secrets, undocumented API endpoints, and client-side logic that the web frontend hides better. Beyond static reading, you can intercept its traffic, bypass certificate pinning, and instrument it live with **Frida**. This part covers the Android app model, building a lab, decompiling and statically analyzing APKs, exported components, traffic interception, dynamic analysis, and the common Android bug classes.

---

> **About this series.** I bought my own copy of *Bug Bounty Bootcamp* by Vickie Li (No Starch Press) and wrote these notes in my own words while studying it — a free, independent summary I'm sharing in the hope it helps someone getting into bug bounty. It is **not** a substitute for the book, which goes much deeper: if these notes help you, [buy a copy](https://nostarch.com/bug-bounty-bootcamp) and support the author. Everything here is for education and **authorized** testing only — test only systems you own or have explicit permission to test.
{: .prompt-info }

## Key Takeaways

- A mobile app is **client code you can inspect** — decompile the APK to find secrets, endpoints, and logic not visible on the web.
- Build a lab: an **emulator** (or rooted test device), **apktool**/**jadx** for decompilation, Burp for traffic, and **Frida**/**objection** for runtime.
- **Static analysis** first: grep the decompiled code for API keys, tokens, URLs, Firebase/S3 endpoints, and crypto.
- The **AndroidManifest** reveals permissions and **exported components** (activities, services, receivers, providers) — exported-without-protection components are classic bugs.
- Intercept HTTPS by trusting your CA and **bypassing certificate pinning** (Frida/objection) when the app pins.
- **Dynamic analysis with Frida** hooks methods at runtime to bypass checks (root/pinning), inspect data, and reach hidden logic.
- Common bugs: **hardcoded secrets**, **insecure data storage**, **exported-component abuse / intent issues**, **weak crypto**, and the same **API/web bugs** behind the app.

---

## How is an Android app structured?

An app is distributed as an **APK** (a zip) containing compiled **DEX** bytecode (your Java/Kotlin, runnable by the Android runtime), native libraries, resources, and the **AndroidManifest.xml** — the app's declaration of components and permissions. Because DEX decompiles cleanly back to readable Java-like code, the "client" is far more legible than minified web JS.

```mermaid
flowchart TD
    APK["APK (zip)"] --> DEX["classes.dex (app bytecode)"]
    APK --> MAN["AndroidManifest.xml<br/>(components + permissions)"]
    APK --> RES["Resources / assets<br/>(strings, configs, keys)"]
    APK --> LIB["Native libs (.so)"]
    DEX --> JADX["Decompile -> readable Java/Kotlin"]
    MAN --> COMP["Activities, Services, Receivers,<br/>Content Providers"]
```

> **The app often talks to the same backend as the website — plus more.** Mobile backends frequently expose endpoints the web app doesn't, sometimes with weaker auth. Finding those endpoints in the APK and testing them (Part 24) is one of the highest-value reasons to hack the app at all.
{: .prompt-info }

---

## How do you set up an Android lab?

```mermaid
flowchart LR
    GET["Get the APK"] --> TOOLS["Decompile: jadx / apktool"]
    TOOLS --> STATIC["Static analysis"]
    RUN["Run: emulator / rooted test device"] --> PROXY["Proxy traffic via Burp (+ CA)"]
    PROXY --> PIN{"Cert pinning?"}
    PIN -->|"Yes"| FRIDA["Frida/objection bypass"]
    PIN -->|"No"| TRAFFIC["Read API traffic"]
    FRIDA --> TRAFFIC
    STATIC --> DYNAMIC["Dynamic analysis (Frida hooks)"]
    TRAFFIC --> DYNAMIC
```

- **Get the APK** — from the device, an APK-mirror site, or the app's own download (only for in-scope, legally obtainable apps).
- **Emulator or rooted test device** — Android Studio's emulator or a dedicated rooted device you own.
- **Decompilers** — **jadx** (DEX → readable Java), **apktool** (resources + smali), **dex2jar** as needed.
- **Traffic** — route the device/emulator through Burp and install Burp's CA.
- **Runtime** — **Frida** and **objection** for hooking, pinning bypass, and inspection.

---

## Static analysis: what to look for

Decompile with jadx and read/grep. High-value targets:

| Look for | Why |
| --- | --- |
| **Hardcoded secrets** | API keys, tokens, signing keys, cloud creds baked into code/resources |
| **API endpoints / hostnames** | Base URLs, internal/staging hosts, undocumented routes to test |
| **Firebase / S3 / GCS references** | Often misconfigured for public read/write |
| **Auth & crypto logic** | Weak/custom crypto, hardcoded keys/IVs, JWT handling |
| **Debug/test flags & backdoors** | Debug endpoints, bypass flags left enabled |
| **Local storage paths** | Where the app writes data (shared prefs, DBs, files) |

> **Secrets in the APK are public.** Anything compiled into the app — keys, tokens, endpoints — is readable by anyone who downloads it. "It's hidden in the binary" is not protection. A live, privileged key in an APK is frequently a finding on its own.
{: .prompt-tip }

---

## The Manifest and exported components

`AndroidManifest.xml` lists the app's **components** and whether they're **exported** (reachable by other apps). The four component types:

- **Activities** — screens; an exported activity may be launchable to bypass login or reach internal screens.
- **Services** — background workers; exported ones may perform privileged actions on request.
- **Broadcast Receivers** — react to intents; exported ones may be triggerable by a malicious app.
- **Content Providers** — data interfaces; exported or path-traversable ones can leak or modify app data.

```mermaid
flowchart TD
    MAN2["AndroidManifest.xml"] --> PERM["Dangerous permissions"]
    MAN2 --> EXP["exported=true components"]
    EXP --> ACT["Launch internal Activities<br/>(auth bypass)"]
    EXP --> PROV["Query Content Providers<br/>(data leak / SQLi)"]
    EXP --> RCV["Trigger Receivers / Services<br/>(unintended actions)"]
```

An exported component that performs sensitive actions without checking the caller is the Android analogue of broken access control — a malicious app (or an **intent** crafted with a tool like `adb` / drozer) can invoke it.

---

## Intercepting traffic and bypassing pinning

To read the app's API traffic, route it through Burp and trust Burp's CA. Modern apps often add **certificate pinning** — the app only accepts a specific certificate, so even a trusted CA won't let you intercept. Bypass it at runtime:

- **objection** — `android sslpinning disable` hooks common pinning implementations automatically.
- **Frida scripts** — universal pinning-bypass scripts hook the relevant TLS/validation methods.
- **Patching** — repackage the APK with pinning removed (network-security-config edits), as a fallback.

```mermaid
flowchart LR
    APPT["App HTTPS traffic"] --> CA["Trust Burp CA"]
    CA --> PIN2{"Pinned?"}
    PIN2 -->|"No"| READ2["Read/modify API calls in Burp"]
    PIN2 -->|"Yes"| BYPASS["objection / Frida pinning bypass"]
    BYPASS --> READ2
    READ2 --> API["Test the API as in Part 24"]
```

Once you can read the traffic, the app becomes a client to the same APIs — test them with everything from Parts 6–21.

---

## Dynamic analysis with Frida

**Frida** injects into the running app and lets you **hook methods** — read arguments and return values, change them, or replace implementations. Uses in bug bounty:

- **Bypass client-side checks** — root detection, pinning, jailbreak/tamper checks, feature gating.
- **Inspect runtime data** — decrypted values, keys in memory, tokens, request/response bodies.
- **Reach hidden logic** — force a code path, flip a boolean, call an internal method directly.

```mermaid
flowchart LR
    FRIDA2["Frida attaches to app"] --> HOOK["Hook target methods"]
    HOOK --> READ3["Read args/returns (keys, data)"]
    HOOK --> MOD["Modify returns (bypass checks)"]
    HOOK --> CALL["Invoke internal methods"]
```

> **Instrument your own test device.** Frida and repackaging require a device/emulator you own and an app you're authorized to test. Don't install bypass tooling on systems or accounts that aren't yours, and keep to the program's mobile scope.
{: .prompt-warning }

---

## Common Android bug classes

```mermaid
flowchart TD
    AND["Android bugs"] --> SEC["Hardcoded secrets / keys"]
    AND --> STORE["Insecure data storage<br/>(plaintext prefs/DB, logs)"]
    AND --> COMP2["Exported component abuse / intent injection"]
    AND --> CRYPTO["Weak / custom crypto"]
    AND --> NET["Cleartext traffic / broken TLS validation"]
    AND --> API2["The backend API bugs (Part 24)"]
    AND --> WEB["WebView issues (JS bridges, file access)"]
```

- **Hardcoded secrets** — keys/tokens compiled in.
- **Insecure data storage** — sensitive data in plaintext shared prefs, SQLite, external storage, or logs.
- **Exported-component / intent issues** — reachable components performing privileged actions, or injectable intents.
- **Weak crypto** — hardcoded keys/IVs, ECB mode, home-grown schemes.
- **Transport issues** — cleartext HTTP, disabled/validation-skipping TLS.
- **WebView flaws** — JavaScript bridges exposing native methods, file access enabling local file theft.
- **Backend API bugs** — the same IDOR/auth/logic issues (Parts 10, 17, 24), often weaker on mobile endpoints.

---

## Tools of the Trade

| Tool | Role |
| --- | --- |
| **jadx / jadx-gui** | DEX → readable Java/Kotlin |
| **apktool** | Decode resources + smali, repackage |
| **dex2jar + JD-GUI** | Alternate decompile path |
| **MobSF** | All-in-one static+dynamic analyzer (great first pass) |
| **Frida + objection** | Runtime hooking, pinning/root bypass, memory inspection |
| **adb** | Install, pull/push, launch components, read logs |
| **drozer** | Enumerate & attack exported components / content providers |
| **nuclei / trufflehog** | Scan extracted strings for secrets & keys |
| **apkleaks** | Grep an APK for URLs, endpoints, and secrets fast |

```mermaid
flowchart LR
    APK["APK"] --> MOBSF["MobSF: quick static+dynamic triage"]
    APK --> JADX["jadx: read code"]
    APK --> APKL["apkleaks: endpoints + secrets"]
    JADX --> MAN["Manifest: exported components"]
    MAN --> DROZER["drozer: attack components/providers"]
    RUN["emulator/rooted device"] --> OBJ["objection: pinning/root bypass"]
    OBJ --> BURP["Burp: read API traffic -> Part 24"]
    JADX --> FRIDA["Frida: hook checks + dump keys"]
```

> **Start with MobSF + apkleaks, then go deep.** MobSF gives you a fast report (permissions, exported components, hardcoded secrets, insecure storage) and `apkleaks` dumps every URL/endpoint/secret in seconds — so within minutes you know whether to dig into jadx and the backend API.
{: .prompt-tip }

---

## Command & Payload Cheat Sheet

Acquire, decompile, and grep:

```bash
adb shell pm list packages | grep target          # find the package
adb shell pm path com.target.app                  # locate the APK
adb pull /data/app/.../base.apk target.apk
jadx -d out target.apk                             # decompile to ./out
apkleaks -f target.apk                             # URLs, endpoints, secrets
grep -rEi 'https?://|api[_-]?key|secret|token|firebaseio|s3\.amazonaws' out/ | sort -u
```

Read the Manifest, then invoke exported components:

```bash
apktool d target.apk -o apktool_out
grep -A3 'android:exported="true"' apktool_out/AndroidManifest.xml
# launch an exported activity (e.g. bypass login to an internal screen)
adb shell am start -n com.target.app/.InternalActivity
# query an exported content provider for data
adb shell content query --uri content://com.target.app.provider/users
# drozer, broader
drozer console connect
run app.provider.finduri com.target.app
```

Dynamic analysis with objection / Frida:

```bash
objection -g com.target.app explore
# then inside objection:
android sslpinning disable
android root disable
android hooking watch class_method com.target.app.Crypto.decrypt --dump-args --dump-return

# universal Frida pinning bypass
frida -U -f com.target.app -l frida-multiple-unpinning.js
```

Once pinning is bypassed, route the device through Burp (Wi-Fi proxy + installed CA) and test the backend API with everything from Parts 6–21 and 24.

---

## Good Practice and Common Pitfalls

- **Start with static analysis** — decompile and grep before you run anything; secrets and endpoints are often right there.
- **Read the Manifest early** — exported components and permissions point straight at bugs.
- **Treat the app as a map to the API** — the biggest wins are often backend bugs the app reveals.
- **Expect pinning** — have objection/Frida ready; don't conclude "no traffic" when the app simply pins.
- **Use your own authorized device/emulator** and stay within the mobile scope.
- **Don't over-value "it's in the binary"** — compiled secrets are public; that's the point.

---

## Hands-On Practice

- Set up an Android emulator, install **jadx**, **apktool**, **Frida**, and **objection**, and route traffic through Burp with the CA trusted.
- Decompile an intentionally vulnerable app (e.g. **InsecureBankv2**, **DIVA**, or **OWASP MASTG** crackmes) and grep for secrets and endpoints.
- Read the **AndroidManifest** and launch an exported activity with `adb` to bypass a login screen.
- Use **objection** to disable certificate pinning and read the app's API calls in Burp.
- Write a small **Frida** hook to bypass a root-detection check and reach the app's main flow.

---

## Frequently Asked Questions

**Why hack the mobile app when there's a website?**  
Because the mobile app is additional attack surface and often a softer one. It ships as an APK you can decompile into readable code, exposing hardcoded secrets, undocumented API endpoints, and client-side logic that the web frontend obscures. Crucially, mobile apps frequently talk to backend endpoints the website never uses — sometimes with weaker authentication — so the APK becomes a map to API bugs you'd never find from the web alone.

**Are secrets compiled into an APK actually a vulnerability?**  
Often, yes. Anything baked into the app — API keys, tokens, cloud credentials, signing material — is readable by anyone who downloads and decompiles it, so "hidden in the binary" provides no protection. A live, privileged credential in an APK (for example a cloud key or a third-party API key with real access) is frequently a finding on its own. Validate what the key grants within the program's scope, then report it with a recommendation to rotate and move it server-side.

**What are exported components and why do they matter?**  
Android apps are built from four component types — activities (screens), services (background workers), broadcast receivers (event handlers), and content providers (data interfaces) — declared in the AndroidManifest. A component marked `exported=true` can be invoked by other apps on the device. If an exported component performs a sensitive action or exposes data without verifying the caller, a malicious app or a crafted intent can trigger it. That's the Android equivalent of broken access control, and it's a classic source of auth bypass and data leakage.

**How do I intercept app traffic when certificate pinning blocks Burp?**  
Pinning makes the app accept only a specific certificate, so trusting Burp's CA isn't enough on its own. Bypass it at runtime: objection's `android sslpinning disable` hooks common pinning implementations automatically, universal Frida scripts hook the TLS validation methods, and as a fallback you can repackage the APK with the network-security configuration altered. Once pinning is bypassed, the app's HTTPS traffic flows through Burp and you can test the backend API like any other web target. Do this only on a device or emulator you own, with an app you're authorized to test.

**What is Frida used for in mobile bug bounty?**  
Frida is a dynamic instrumentation toolkit that injects into the running app and lets you hook methods — reading their arguments and return values, modifying them, or replacing the implementation entirely. In practice that means bypassing client-side checks (root detection, certificate pinning, tamper or feature gates), inspecting runtime data like decrypted values and in-memory keys or tokens, and reaching hidden logic by forcing code paths or calling internal methods directly. It turns the app from a black box into something you can observe and control at runtime, which is essential when important logic only exists in the client.

---

## Related

- **[Part 22: Conducting Code Reviews](/posts/bug-bounty-bootcamp-part-22-conducting-code-reviews/)** — the previous part; decompiled APK code is reviewed the same way.
- **[Part 24: API Hacking](/posts/bug-bounty-bootcamp-part-24-api-hacking/)** — the backend the app talks to, and where many mobile findings land.
- **[Part 21: Information Disclosure](/posts/bug-bounty-bootcamp-part-21-information-disclosure/)** — hardcoded secrets in APKs are an information-disclosure case.

---

## References

* [Bug Bounty Bootcamp — Vickie Li (No Starch Press)](https://nostarch.com/bug-bounty-bootcamp) — the book this series is built from.
* [OWASP MASTG — Mobile App Security Testing Guide](https://mas.owasp.org/MASTG/) · [MASVS](https://mas.owasp.org/MASVS/)
* [HackTricks — Android app pentesting](https://book.hacktricks.xyz/mobile-pentesting/android-app-pentesting)
* [Frida CodeShare](https://codeshare.frida.re/) — ready-made hooks (pinning/root bypass).
* [HackerOne Hacktivity](https://hackerone.com/hacktivity) — disclosed mobile and mobile-backend reports.
* [OWASP Mobile Application Security (MASVS / MASTG)](https://mas.owasp.org/)
* [jadx](https://github.com/skylot/jadx) · [apktool](https://apktool.org/) · [Frida](https://frida.re/) · [objection](https://github.com/sensepost/objection)
* [OWASP — InsecureBankv2](https://github.com/dineshshetty/Android-InsecureBankv2) · [DIVA Android](https://github.com/payatu/diva-android)
* [Android — Application Fundamentals & Manifest](https://developer.android.com/guide/components/fundamentals)

---

The mobile app is a client to an API — and APIs are a world of their own. The next part dives into **API Hacking**: REST and GraphQL, authentication, the BOLA/BFLA access-control bugs that dominate API risk, and how to discover and test endpoints the UI never shows.
