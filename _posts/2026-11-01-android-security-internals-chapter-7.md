---
mermaid: true
title: "Android Security Internals: Chapter 7 - Credential Storage"
date: 2026-02-22 15:00:00 +0300
categories: [Cyber Security, Android Security]
tags: [android, mobile-security, internals, keystore, cryptography, trustzone, tee, keymaster, strongbox, mastg, android-security, cyber-security]
description: "A rigorous technical analysis of Chapter 7 of Nikolay Elenkov's 'Android Security Internals', examining the keystore native daemon, master key derivation, hardware-backed keys, Keymaster HAL, StrongBox, and ARM TrustZone integration."
image:
  path: /assets/images/posts/android-security/chapter-7-cover.png
  alt: "Android Security Internals Chapter 7 Cover"
series: "Android Security Internals"
part: 7
toc: true
schema:
  type: Article
  author: Abdulrahman M. Fathi
---
Welcome back to our book summary series covering **"Android Security Internals"** by **Nikolay Elenkov**, expanded with hardware security research from **Google Project Zero** and the **OWASP Mobile Application Security Verification Standard (MASVS)**.

In [Chapter 6](/posts/android-security-internals-chapter-6/), we dissected network security, the system CA store, and TLS certificate validation. In this installment, we explore **Chapter 7: Credential Storage**, examining the architecture responsible for protecting cryptographic keys, digital certificates, and user secrets when the device is at rest.

Storing private cryptographic keys on a mobile device presents a classic security paradox: **If malicious code or a local root exploit compromises the Android operating system, how can private keys remain secure?**

Android resolves this through a multi-layered credential subsystem anchored by the native `/system/bin/keystore` daemon, user-derived master keys, hardware isolation powered by the Keymaster Hardware Abstraction Layer (HAL) running inside ARM TrustZone, and dedicated tamper-resistant **StrongBox** security chips.

## Key Takeaways

* **The Insecurity of Software Storage**: Storing cryptographic secrets in `SharedPreferences`, SQLite databases, or hardcoded strings leaves them vulnerable to backup extraction, memory dumping, and root compromise.
* **The `keystore` Daemon**: Android offloads key operations to `/system/bin/keystore` (and modern Rust-based `keystore2`), a dedicated native daemon running under its own isolated UID (`1017`, `AID_KEYSTORE`).
* **Per-UID Key Namespaces**: Keys stored in the keystore are indexed by the calling application's Linux UID, cryptographically isolating one application's keys from another.
* **Master Key Derivation**: In the design the book describes, keystore files on disk are encrypted using an AES master key, which is itself encrypted using a key derived from the user's lockscreen PIN/password via PBKDF2. Modern `keystore2` replaces this with *super-encryption* keys bound to the user's Synthetic Password.
* **Hardware-Backed Root of Trust**: Modern Android integrates Keymaster/KeyMint HAL modules running inside ARM TrustZone (TEE) or dedicated StrongBox microcontrollers. For hardware-backed keys, the key material leaves the secure environment only as an encrypted blob that only the TEE can unwrap; signing and decryption happen inside it. Note that the *data* you encrypt or sign still passes through normal-world RAM.

---

```mermaid
flowchart LR
    subgraph Keystore_Hardware["Hardware-Backed Keymaster / KeyMint Architecture"]
        direction TB
        App["App Process (Normal World)"] -->|IPC| KeystoreDaemon["keystore2 Daemon (AIDL)"]
        KeystoreDaemon -->|HAL Call| KeyMintHAL["Keymaster (HIDL) / KeyMint (AIDL) HAL"]
        KeyMintHAL -->|SMC / Secure Monitor Call| TrustZone["ARM TrustZone TEE (Secure OS)"]
        KeyMintHAL -->|SPI Bus| StrongBox["StrongBox Dedicated Hardware Chip"]
        
        TrustZone --> MasterKey["Master Encryption Keys (Never Expose to RAM)"]
        StrongBox --> MasterKey
    end
```

## 1. The Credential Storage Landscape

Before diving into the native KeyStore architecture, let's contrast the storage models available to Android applications:

| Storage Mechanism | Storage Path | Encryption State | Threat Exposure |
| :--- | :--- | :--- | :--- |
| **`SharedPreferences`** | `/data/data/<pkg>/shared_prefs/` | Plaintext XML | Trivial extraction via ADB backup or root |
| **SQLite Database** | `/data/data/<pkg>/databases/` | Plaintext binary | Direct extraction; requires third-party SQLCipher for encryption |
| **Internal Flash File** | `/data/data/<pkg>/files/` | Plaintext | Readable by any process sharing the UID or root |
| **Android KeyStore** | `/data/misc/keystore/` | Encrypted AES blob / TEE | Hardware-isolated; private keys never leave secure hardware |

---

## 2. The `keystore` Native Daemon & Rust `keystore2`

The core of Android's credential management is `/system/bin/keystore`, launched by `init` during boot:

```text
service keystore /system/bin/keystore /data/misc/keystore
    class main
    user keystore
    group keystore drmrpc readproc
```

![Android KeyStore Architecture](/assets/images/posts/android-security/ch7-keystore-architecture.png)

### The Shift to Rust: `keystore2` in Android 12+

In Android 12, Google completely rewrote the KeyStore daemon in **Rust** (`keystore2`), eliminating entire classes of memory safety vulnerabilities (use-after-free, buffer overflows, integer overflows) that historically plagued C++ native system daemons.

### Storage Namespace

Encrypted keys are saved to disk in `/data/misc/keystore/user_0/` using a strict naming pattern:
```text
<caller_uid>_<key_type>_<key_alias>
```
For example, an RSA private key named `auth_key` owned by UID `10087` is stored on disk as:
```text
10087_USRPKEY_auth_key
```
If UID `10088` attempts to read or sign with `auth_key`, the `keystore` daemon checks the calling UID against the file prefix and terminates the operation with a permission error.

### How `keystore2` Stores Keys (Android 12+)

The per-file layout above is the legacy format. `keystore2` replaced it with a single SQLite database, `/data/misc/keystore/persistent.sqlite`, where each key entry is addressed by a **domain + namespace + alias** tuple:

| Domain | Namespace means | Typical user |
| :--- | :--- | :--- |
| `APP` | the caller's UID | Ordinary apps via `AndroidKeyStore` |
| `SELINUX` | an SELinux-labelled keystore namespace | System daemons (e.g., `wifi`, `vold`) |
| `GRANT` | a grant ID issued by the owner | Sharing a key with another UID |
| `BLOB` | opaque key blob supplied by the caller | Callers that store blobs themselves |

Access is decided by **both** the UID and SELinux (`keystore2_key` class permissions such as `use`, `get_info`, `delete`), so a compromised system app can no longer reach other namespaces just by being UID 1000. Keys that require the user to be authenticated are additionally *super-encrypted* with a key that is wiped from memory when the device locks (`setUnlockedDeviceRequired(true)`).

---

## 3. Hardware-Backed Keys: Keymaster HAL & StrongBox

Software encryption in userspace has a fatal vulnerability: if an attacker exploits a Linux kernel vulnerability to gain root privileges, they can read the master key directly from `keystore` daemon memory.

To neutralize this threat, Android introduced **hardware-backed credential storage**.

### ARM TrustZone vs. StrongBox Keymaster

Android supports two tiers of hardware isolation:

1. **Trusted Execution Environment (TEE - ARM TrustZone)**:
   * Shares the main application processor silicon.
   * CPU core switches into Secure World via the `SMC` (Secure Monitor Call) instruction.
   * Isolated microkernel (e.g., Qualcomm QSEE, Trusty OS).
2. **StrongBox (Dedicated Secure Element, Android 9+)**:
   * A physically separate microcontroller with its own CPU, RAM, secure storage and true random number generator (e.g., Google Titan M/M2 on Pixel devices, Samsung Knox Vault).
   * Because it does not share caches or cores with the application processor, it is *not exposed* to the microarchitectural side channels (Spectre-class) that affect TEEs on the main SoC. It is also designed to resist physical attacks such as glitching and power analysis.
   * The trade-off is speed and capability: StrongBox supports a smaller algorithm set (e.g., RSA-2048, EC P-256, AES, HMAC-SHA256) and is much slower than the TEE. Use it for a few high-value keys, not bulk encryption.

### The Keymaster Hardware Pipeline

```java
// Generating a hardware-backed key in Android
KeyPairGenerator kpg = KeyPairGenerator.getInstance(
    KeyProperties.KEY_ALGORITHM_RSA, "AndroidKeyStore");

kpg.initialize(new KeyGenParameterSpec.Builder(
    "SecureEnterpriseKey",
    KeyProperties.PURPOSE_SIGN | KeyProperties.PURPOSE_VERIFY)
    .setDigests(KeyProperties.DIGEST_SHA256)
    .setSignaturePaddings(KeyProperties.SIGNATURE_PADDING_RSA_PSS)
    .setUserAuthenticationRequired(true)
    // API 30+: replaces the deprecated setUserAuthenticationValidityDurationSeconds()
    .setUserAuthenticationParameters(30,
        KeyProperties.AUTH_BIOMETRIC_STRONG | KeyProperties.AUTH_DEVICE_CREDENTIAL)
    .setIsStrongBoxBacked(true) // Throws StrongBoxUnavailableException if absent
    .setAttestationChallenge(serverNonce) // Request a Key Attestation chain
    .build());

KeyPair keyPair = kpg.generateKeyPair();
```

Two practical notes for code review:

* `setIsStrongBoxBacked(true)` makes generation **fail** with `StrongBoxUnavailableException` on devices without StrongBox. Correct code catches it and falls back to the TEE (check with `PackageManager.FEATURE_STRONGBOX_KEYSTORE`), not to a software key.
* Verify the result: `KeyInfo.getSecurityLevel()` (API 31+) tells you whether a key really landed in `TRUSTED_ENVIRONMENT`, `STRONGBOX` or `SOFTWARE`. On emulators and some low-end devices it is `SOFTWARE`, which an attacker with root can read.

---

## 4. Hardware Key Attestation

How can an enterprise MDM or mobile banking backend verify that an encryption key was genuinely generated inside authentic hardware and not simulated by an attacker inside an emulator or rooted device?

Android provides **Key Attestation**:
1. When generating a key, the application requests an attestation challenge.
2. The TEE/StrongBox generates an X.509 certificate chain rooted in a **Google Hardware Root Certificate**.
3. Inside the leaf certificate, an ASN.1 extension (`1.3.6.1.4.1.11129.2.1.17`, the `KeyDescription` sequence) embeds verified hardware security details:
   * `attestationSecurityLevel` / `keyMintSecurityLevel`: Software, TrustedEnvironment, or StrongBox.
   * `attestationChallenge`: the server nonce, which proves the chain is fresh and not replayed.
   * `RootOfTrust` (in the hardware-enforced list): `verifiedBootKey`, `deviceLocked`, `verifiedBootState` (Verified / SelfSigned / Unverified / Failed) and `verifiedBootHash`.
   * `osVersion`, `osPatchLevel`, `vendorPatchLevel`, `bootPatchLevel`, and `attestationApplicationId` (package name + signing certificate digests of the app that created the key).

### Verifying Attestation Correctly (Server Side)

Most real-world attestation bugs are verification bugs, not cryptography bugs. A sound verifier:

1. Validates the **whole chain** up to one of Google's published attestation root keys and checks Google's **revocation list** (`https://android.googleapis.com/attestation/status`), because leaked device keys ("keyboxes") are revoked there.
2. Compares `attestationChallenge` to the nonce it issued for this session.
3. Reads security-relevant fields from the **hardware-enforced** list (`teeEnforced` / `hardwareEnforced`), never the `softwareEnforced` list.
4. Checks `attestationApplicationId` against the expected package and signing-cert digest.
5. Enforces policy: `deviceLocked == true`, `verifiedBootState == Verified`, and a minimum patch level.

Doing this only on the device is pointless: root can hook the verifier. That is also why [Play Integrity](/posts/android-security-internals-chapter-13/) moved its strongest signals to hardware-backed attestation.

---

## 5. Gal Beniamini's Research: Attacking Qualcomm TrustZone

In mid-2016, researcher Gal Beniamini (who later joined Google Project Zero) published a series on his *Bits, Please!* blog that chained bugs into Qualcomm's TrustZone implementation (QSEE):

* **Step 1 – reach the Secure World**: from a privileged normal-world context with access to `/dev/qseecom`, he exploited a bug in the Widevine DRM trustlet (CVE-2015-6639) to get code execution inside QSEE, then a QSEE kernel bug (CVE-2016-2431) to escalate within TrustZone.
* **Step 2 – read the key material**: Qualcomm's Keymaster trustlet derives its keys from the hardware-bound key, but the *derived* keys live in memory that QSEE code can read. With QSEE code execution he extracted those Keymaster keys. He did **not** read the hardware fuse itself.
* **Impact**: Android FDE (see [Chapter 10](/posts/android-security-internals-chapter-10/)) bound its KEK derivation to a Keymaster RSA key. With that key extracted, the "hardware binding" step can be reproduced off-device, so the whole scrypt chain could be brute-forced on a GPU cluster. Throttling and wipe-after-N-attempts no longer applied.

**The lessons that shaped later Android designs:**

1. A TEE shared with dozens of vendor trustlets has a large attack surface. This pushed Google toward a **separate chip** (StrongBox, Titan M) and toward **Weaver/Gatekeeper throttling** that is enforced where the key is.
2. Key derivation should be bound to a key that the secure environment can *use* but even its own trustlets cannot *read*. KeyMint and hardware-wrapped keys are built around this.
3. The vulnerable path required root in the normal world first. TEE bugs are almost always the *second* stage of a chain, which is why kernel hardening and SELinux restrictions on `/dev/qseecom` matter.

---

## 6. Assessment Checklist (MASVS-CRYPTO / MASVS-STORAGE)

| Check | How to test |
| :--- | :--- |
| Secrets not in `SharedPreferences`/files in plaintext | Pull `/data/data/<pkg>/` on a rooted test device; grep for tokens, keys, PINs |
| Keys generated in `AndroidKeyStore`, not imported from hardcoded bytes | Static analysis: search for `SecretKeySpec(` with constant arrays |
| Hardware-backed where it matters | Hook `KeyInfo.getSecurityLevel()` / `isInsideSecureHardware()` with Frida |
| Auth-bound keys actually require auth | Try to use the key after the validity window without biometrics; check `setUserAuthenticationRequired` and `setInvalidatedByBiometricEnrollment` |
| Biometric login uses a `CryptoObject` | A `BiometricPrompt` callback with no `CryptoObject` can be bypassed by hooking `onAuthenticationSucceeded` |
| Attestation verified on the server | Replay an old attestation chain or one from a different package; the backend must reject it |

---

## Next in the Series: Chapter 8 Preview

In [Chapter 8: Online Account Management](/posts/android-security-internals-chapter-8/), we will examine:

* Centralized single sign-on via the `AccountManager` architecture.
* Developing custom authenticators with `AbstractAccountAuthenticator`.
* OAuth token delegation, caching in `accounts.db`, and invalidation.
* Security risks including account token hijacking and rogue authenticators.

---

## References & Authoritative Reading

1. Elenkov, Nikolay. *Android Security Internals*. No Starch Press, 2015. Chapter 7: "Credential Storage," pp. 171–190.
2. [Android Developers - Hardware-backed Keystore Guide](https://developer.android.com/privacy-and-security/keystore)
3. [AOSP Documentation - Keymaster & KeyMint Architecture](https://source.android.com/docs/security/features/keystore)
4. [Beniamini, Gal. *Extracting Qualcomm's KeyMaster Keys - Breaking Android Full Disk Encryption*. Bits, Please! blog, 2016](https://bits-please.blogspot.com/2016/06/extracting-qualcomms-keymaster-keys.html)
5. [AOSP - Key and ID Attestation](https://source.android.com/docs/security/features/keystore/attestation)
6. [Android Developers - Verifying hardware-backed key pairs with Key Attestation](https://developer.android.com/privacy-and-security/security-key-attestation)
7. [Android Developers - KeyGenParameterSpec.Builder reference](https://developer.android.com/reference/android/security/keystore/KeyGenParameterSpec.Builder)
8. [AOSP - KeyMint / Keymaster implementer reference](https://source.android.com/docs/security/features/keystore/implementer-ref)
9. [AOSP - Gatekeeper](https://source.android.com/docs/security/features/authentication/gatekeeper)
10. [OWASP MASTG - Mobile Application Security Testing Guide](https://mas.owasp.org/MASTG/)

---

## Let's Connect

Have you analyzed Android hardware key attestation or audited KeyStore implementations?

* [LinkedIn](https://www.linkedin.com/in/3bdo-fathi) | [GitHub](https://github.com/3bdo-fathi) | [Contact Page](/contact-me/)

---

*Author: Abdulrahman M. Fathi (0x3bdo) • Cyber Security Engineer & Penetration Tester*
