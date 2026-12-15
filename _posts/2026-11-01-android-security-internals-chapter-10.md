---
mermaid: true
title: "Android Security Internals: Chapter 10 - Device Security"
date: 2026-02-04 18:00:00 +0300
categories: [Cyber Security, Android Security]
tags: [android, mobile-security, internals, full-disk-encryption, fde, fbe, dm-crypt, dm-verity, verified-boot, direct-boot, android-security, cyber-security]
description: "An exhaustive technical breakdown of Chapter 10 of Nikolay Elenkov's 'Android Security Internals', covering Full Disk Encryption (dm-crypt), File-Based Encryption (FBE), Direct Boot, crypto_footer layout, Keymaster key derivation, and Verified Boot (dm-verity) hash trees."
image:
  path: /assets/images/posts/android-security/chapter-10-cover.png
  alt: "Android Security Internals Chapter 10 Cover"
series: "Android Security Internals"
part: 10
toc: true
schema:
  type: Article
  author: Abdulrahman M. Fathi
---
Welcome back to our book summary series covering **"Android Security Internals"** by **Nikolay Elenkov**, enriched with storage encryption analysis, File-Based Encryption (FBE), Direct Boot architecture, and Android Verified Boot (AVB 2.0).

Operating system access controls (such as Linux UIDs and SELinux policies) only protect data while the Android kernel is running. If an adversary steals a physical smartphone, connects high-speed hardware programmers to the eMMC flash chip, or boots a custom recovery kernel, all software-level protections vanish.

To counter physical and hardware attacks, Android implements two formidable defenses: **Storage Encryption** (Full Disk Encryption via `dm-crypt` and File-Based Encryption via `fscrypt`), and **Verified Boot** via `dm-verity`.

## Key Takeaways

* **The Physical Attack Threat**: Software sandboxes are irrelevant if an attacker can read raw flash memory sectors via chip-off forensics, JTAG debugging, or unauthorized bootloader flashing.
* **Full Disk Encryption (FDE)**: Android leverages the Linux kernel's `dm-crypt` subsystem to transparently encrypt the entire `/data` partition at the block level using AES-CBC-ESSIV or AES-XTS.
* **The `crypto_footer` Layout**: Metadata required to decrypt the volume resides in a 16 KB footer located at the physical end of the `/data` partition. It contains the encrypted Volume Encryption Key (VEK), salt, and KDF parameters.
* **Evolution to File-Based Encryption (FBE)**: In Android 7.0+, FDE was superseded by FBE, enabling **Direct Boot mode**. Storage is split into Credential Encrypted (CE) and Device Encrypted (DE) areas.
* **Hardware-Bound Key Derivation**: The encryption key is derived by passing the user's PIN/password through scrypt (PBKDF2 on the oldest releases), then binding the result to a key held inside the TEE via Keymaster. The goal is to force guessing to happen *on the device*, where it can be rate-limited. That guarantee is only as strong as the TEE: in 2016 Gal Beniamini extracted Qualcomm's Keymaster keys and showed the FDE scheme could then be brute-forced off-device (see [Chapter 7](/posts/android-security-internals-chapter-7/)).
* **Verified Boot & `dm-verity`**: While FDE/FBE ensures confidentiality of user data at rest, `dm-verity` guarantees the integrity of read-only partitions such as `/system` and `/vendor` using a tree of SHA-256 hashes (Merkle Tree). Blocks are checked lazily as they are read; a block that fails verification returns an I/O error, and depending on the configured mode the device logs the error, restarts, or refuses to boot that image.

---

```mermaid
flowchart LR
    subgraph Encryption_Models["Android Storage Encryption Architecture"]
        FDE["Full Disk Encryption (FDE)<br/>Single Key encrypts entire /data block device<br/>(Deprecated in Android 10+)"]
        FBE["File-Based Encryption (FBE)<br/>Individual files encrypted with distinct keys<br/>(Current Android Standard)"]
        
        FBE --> CE["Credential Encrypted (CE) Storage<br/>Accessible ONLY after user enters lockscreen passcode"]
        FBE --> DE["Device Encrypted (DE) Storage<br/>Accessible immediately upon boot (Direct Boot mode)"]
    end
```

## 1. Physical Device Partition Layout

Flash storage in an Android device is partitioned into specialized blocks. The layout below is the *classic* one described in the book (Android 4.x era):

```text
eMMC / UFS Physical Flash Storage
├── /boot          (Linux kernel + initial ramdisk rootfs)
├── /system        (Read-only OS binaries, framework JARs, system apps)
├── /recovery      (Minimal recovery kernel for OTA updates and wipes)
├── /cache         (Temporary download space for OTA update packages)
├── /vendor        (Proprietary OEM hardware binaries and HAL drivers)
├── /misc          (Bootloader control flags and recovery boot messages)
└── /data          (UserData: application sandboxes, databases, photos)
    └── [crypto_footer] (16 KB encrypted metadata at end of partition)
```

### What Changed on Modern Devices

The book predates three big structural changes, and you will meet all of them on any device you audit today:

| Change | Introduced | Security relevance |
| :--- | :--- | :--- |
| **A/B (seamless) updates** — two copies of each OS partition (`boot_a`/`boot_b`, …) | Android 7.0 | Updates are written to the inactive slot; a failed boot falls back to the old slot. `/cache` and the dedicated `recovery` partition disappear on many devices. |
| **Dynamic partitions** — `system`, `vendor`, `product` live as logical volumes inside one `super` partition | Android 10 | Partition sizes can change via OTA; you inspect them with `lpdump` instead of the GPT. |
| **`vbmeta` partition** (AVB 2.0) | Android 8.0 | Holds the signed hashes/hash-tree roots for every verified partition. |
| **`init_boot` / `vendor_boot`** | Android 12–13 | The generic ramdisk moves out of `boot`, which matters for Magisk patching (see [Chapter 13](/posts/android-security-internals-chapter-13/)). |

```bash
# Inspect the layout on a live device (no root needed for most of these)
adb shell getprop ro.boot.slot_suffix        # _a or _b on A/B devices
adb shell ls -l /dev/block/by-name/           # partition name -> block device
adb shell lpdump 2>/dev/null | head -40       # logical partitions inside 'super' (root)
```

---

## 2. Full Disk Encryption (FDE) & `dm-crypt`

Full Disk Encryption protects all user data stored in the `/data` partition (`/userdata`).

![Full Disk Encryption and dm-verity Architecture](/assets/images/posts/android-security/ch10-fde-dmverity.png)

### The `dm-crypt` Kernel Driver

Android implements FDE using the Linux **Device Mapper (`dm`)** framework:
* When encryption is active, the physical partition (e.g., `/dev/block/mmcblk0p28`) is wrapped by the `dm-crypt` driver.
* The driver exposes a virtual mapped block device: `/dev/block/dm-0`.
* The ext4 filesystem is mounted onto `/dev/block/dm-0`.
* Whenever an application reads or writes data, `dm-crypt` transparently encrypts and decrypts 512-byte sectors on the fly. Stock Android FDE used **`aes-cbc-essiv:sha256` with a 128-bit key**; ESSIV derives each sector's IV from a hash of the key so that identical plaintext in different sectors produces different ciphertext.

### The Volume Encryption Key (VEK)

The actual encryption of the disk blocks is performed using a randomly generated 128-bit or 256-bit symmetric key known as the **Volume Encryption Key (VEK)**.
* The VEK is never written to disk in plaintext.
* Instead, it is encrypted by a **Key Encryption Key (KEK)** derived from the user's lockscreen password and hardware secrets.

---

## 3. The `crypto_footer` Structure

The metadata lives either in the last 16 KB of the `/data` partition or in a dedicated `metadata` partition, depending on the device's `fstab` (`encryptable=footer` vs. a path). The structure is `struct crypt_mnt_ftr` in `system/vold/cryptfs.h`. The abridged version below keeps the fields that matter for an attacker:

```c
/* Abridged from AOSP system/vold/cryptfs.h (FDE, Android 4.4 - 9) */
struct crypt_mnt_ftr {
    uint32_t magic;                  /* 0xD0B5B1C4 */
    uint16_t major_version;
    uint16_t minor_version;
    uint32_t ftr_size;
    uint32_t flags;                  /* e.g. CRYPT_ENCRYPTION_IN_PROGRESS */
    uint32_t keysize;                /* 16 bytes for aes-cbc-essiv */
    uint64_t fs_size;                /* size of the fs in 512-byte sectors */
    uint32_t failed_decrypt_count;
    unsigned char crypto_type_name[64]; /* "aes-cbc-essiv:sha256" */
    unsigned char master_key[48];    /* the *encrypted* volume key (VEK) */
    unsigned char salt[16];          /* KDF salt */
    uint8_t  kdf_type;               /* PBKDF2, scrypt, or scrypt+Keymaster */
    uint8_t  N_factor, r_factor, p_factor; /* scrypt cost parameters */
    uint32_t keymaster_blob_size;
    uint8_t  keymaster_blob[2048];   /* Keymaster-wrapped RSA key used in KDF */
    uint8_t  scrypted_intermediate_key[32];
    /* ... */
};
```

### How the KEK Was Derived (Android 5.0 - 9)

Reading the fields above in order gives you the whole key ladder:

```text
PIN/password ──scrypt(salt, N,r,p)──► IK1
IK1 ──(padded) RSA-sign with Keymaster key in TEE──► IK2      ← hardware binding
IK2 ──scrypt(salt)──► IK3
IK3 ──split──► KEK (16 B) + IV (16 B)
AES-128-CBC-Decrypt(KEK, IV, master_key) ──► VEK  → handed to dm-crypt
```

The RSA signing step is the hardware binding: without the Keymaster key that never leaves the TEE, an attacker who dumped the flash cannot run the scrypt chain on a GPU farm. Before Android 4.4, the KEK came straight from PBKDF2 over the password (2,000 iterations), and 4.4 switched to scrypt without hardware binding. In both cases a dumped footer could be brute-forced offline, in minutes for short PINs. Elenkov covers these designs, and it is why tools like `bruteforce_stdcrypto` existed.

---

## 4. Modern Evolution: File-Based Encryption (FBE) & Direct Boot

In Android 7.0, Google introduced **File-Based Encryption (FBE)**, solving a major usability flaw of FDE: in FDE, the device could not perform basic functions (sound alarms, receive phone calls) after rebooting until the user entered their PIN.

### The Two FBE Storage Domains

1. **Credential Encrypted (CE) Storage**:
   * Encrypted using a key derived from the user's lockscreen PIN/password.
   * Path: `/data/user/0/<pkg>`
   * Inaccessible until the user unlocks the screen after boot.
2. **Device Encrypted (DE) Storage**:
   * Encrypted using a key tied exclusively to hardware secrets (accessible immediately on boot).
   * Path: `/data/user_de/0/<pkg>`
   * Enables **Direct Boot mode**: alarms, incoming calls, and accessibility services operate seamlessly before user unlock!

```xml
<!-- Supporting Direct Boot mode in AndroidManifest.xml -->
<receiver
    android:name=".AlarmReceiver"
    android:directBootAware="true"
    android:exported="false">
    <intent-filter>
        <!-- Delivered while CE storage is still locked -->
        <action android:name="android.intent.action.LOCKED_BOOT_COMPLETED" />
    </intent-filter>
</receiver>
```

`BOOT_COMPLETED` is only delivered *after* the user unlocks, so a receiver that should run in Direct Boot must listen for `LOCKED_BOOT_COMPLETED`, and it must only touch DE storage via `createDeviceProtectedStorageContext()`. Anything written there is protected only by the device key, so **never put tokens or user secrets in DE storage**. That is a common finding in mobile assessments.

### Under the Hood: `fscrypt`, Keys and Timeline

* FBE is implemented by the kernel's **`fscrypt`** layer (ext4 and f2fs). Each directory gets an encryption policy; each file gets a unique per-file key derived from the master key and a per-file nonce. Contents use **AES-256-XTS** and filenames **AES-256-CTS** (Adiantum is allowed on low-end CPUs without AES instructions).
* **CE keys** are protected by the user's **Synthetic Password**, which is derived from the lockscreen credential *and* secrets held by **Gatekeeper/Weaver** in the TEE or secure element. Wrong guesses are throttled in hardware, which is what turns a 4-digit PIN into something that cannot be brute-forced in practice.
* **Metadata encryption** (Android 9+) encrypts everything fscrypt does not cover (directory layout, file sizes, permissions) with a key bound to the hardware.
* **Hardware-wrapped keys** (Android 11+) let inline-encryption hardware use the FBE keys without the raw key ever being visible to the kernel.
* Timeline: FBE introduced in **Android 7.0**, mandatory for new devices launching with **Android 10**, and FDE support removed from the platform in **Android 13**.

```bash
# Check which scheme a device uses
adb shell getprop ro.crypto.type        # "file" (FBE) or "block" (FDE)
adb shell getprop ro.crypto.state       # "encrypted"
adb shell dumpsys lock_settings | head  # synthetic password / credential type (root)
```

---

## 5. Verified Boot: `dm-verity` & AVB 2.0

While Full Disk Encryption guarantees data privacy, it does not prevent an adversary from tampering with the operating system binaries in `/system`.

Android solves this using **Verified Boot** powered by the kernel's **`dm-verity`** block integrity driver.

### The Merkle Hash Tree Architecture

Instead of calculating a single hash over the entire multi-gigabyte `/system` partition, `dm-verity` organizes hashes into a hierarchical **Merkle Tree**:

1. **Layer 0**: The `/system` partition is divided into 4096-byte (4 KB) blocks. A SHA-256 hash is computed for every individual block.
2. **Intermediate Layers**: Hashes from Layer 0 are grouped into 4 KB blocks, and each block is hashed again.
3. **The Root Hash**: At the apex sits a single 32-byte cryptographic hash: the **Root Hash**.
4. **AVB 2.0 (`vbmeta`)**: In modern Android Verified Boot 2.0, the root hash and partition descriptors are signed and packed into a dedicated `vbmeta` partition, verified directly by the hardware bootloader.

Because verification is lazy, booting stays fast: only the blocks that are actually read get hashed, and each check walks one path from the leaf up to the root. A 4 KB hash block holds 128 SHA-256 digests, so even a multi-GB partition needs only 3–4 tree levels.

### The Chain of Trust and Boot States

```text
Boot ROM (immutable) → bootloader (signed by OEM)
   → vbmeta (signed; embedded or user-settable root key)
      → boot / init_boot / vendor_boot   (whole-image hash descriptors)
      → system / vendor / product        (hashtree descriptors → dm-verity)
```

AVB reports the result to the user and to Key Attestation through a **boot state**:

| State | Meaning | Shown to user |
| :--- | :--- | :--- |
| **GREEN** | Locked bootloader, verified with the OEM key | Nothing |
| **YELLOW** | Locked, verified with a *user-set* root key (e.g., GrapheneOS) | Warning + key fingerprint |
| **ORANGE** | Bootloader unlocked; no verification enforced | "Your device software can't be checked" warning |
| **RED** | Verification failed on a locked device | Device refuses to boot |

Two more details matter for attackers:

* **Rollback protection**: `vbmeta` carries a rollback index that is compared with tamper-evident storage (RPMB or the secure element). An attacker cannot flash an older, signed-but-vulnerable image to reopen a patched bug.
* **Unlocking wipes `/data`**: `fastboot flashing unlock` forces a factory reset, so an unlocked bootloader can't be used to read existing user data. This is why forensic tools target the bootloader/BootROM layer (e.g., the `checkm8`-style class of bugs on other platforms, or Qualcomm EDL exploits) instead of simply unlocking.

```bash
adb shell getprop ro.boot.verifiedbootstate   # green / yellow / orange
adb shell getprop ro.boot.vbmeta.device_state # locked / unlocked
avbtool info_image --image vbmeta.img         # inspect descriptors from a factory image
```

---

## 6. Assessment Checklist

When you test an app or a device against these controls, focus on:

1. **App secrets in DE storage**: grep `/data/user_de/0/<pkg>/` on a test device for tokens; anything there is readable before first unlock.
2. **Direct Boot components**: list `directBootAware` components in the manifest and check they don't expose sensitive data pre-unlock.
3. **Device posture**: on corporate fleets, confirm `ro.crypto.type=file` and a `green` boot state; for apps, rely on Key Attestation / Play Integrity verdicts (server-side) instead of reading properties that root can spoof.
4. **Backups**: verify `android:allowBackup` / `dataExtractionRules` exclude credentials, because backups sit outside the FBE protections. This is MASVS-STORAGE-2.

---

## Next in the Series: Chapter 11 Preview

In [Chapter 11: NFC and Secure Elements](/posts/android-security-internals-chapter-11/), we will analyze:

* The Near Field Communication (NFC) architecture stack and operating modes.
* Hardware Secure Elements: UICC (SIM cards) and embedded Secure Elements (eSE).
* Android 4.4's breakthrough: Host-based Card Emulation (HCE) and ISO 7816-4 APDU routing.
* Cloud tokenization architectures and NFC relay attack surfaces.

---

## References & Authoritative Reading

1. Elenkov, Nikolay. *Android Security Internals*. No Starch Press, 2015. Chapter 10: "Device Security," pp. 251–288.
2. [Android Open Source Project - Verified Boot (AVB / dm-verity)](https://source.android.com/docs/security/features/verifiedboot)
3. [AOSP Documentation - Full-Disk Encryption Implementation Details](https://source.android.com/docs/security/features/encryption/full-disk)
4. [AOSP - File-Based Encryption](https://source.android.com/docs/security/features/encryption/file-based)
5. [AOSP - Metadata Encryption](https://source.android.com/docs/security/features/encryption/metadata)
6. [AOSP - Hardware-wrapped Keys](https://source.android.com/docs/security/features/encryption/hw-wrapped-keys)
7. [Android Developers - Support Direct Boot mode](https://developer.android.com/privacy-and-security/direct-boot)
8. [Linux Kernel Docs - Filesystem-level encryption (fscrypt)](https://www.kernel.org/doc/html/latest/filesystems/fscrypt.html)
9. [Linux Kernel Docs - dm-verity](https://www.kernel.org/doc/html/latest/admin-guide/device-mapper/verity.html)
10. [AOSP - Verified Boot Flow (boot states)](https://source.android.com/docs/security/features/verifiedboot/boot-flow)
11. [Android Verified Boot 2.0 README (avbtool, rollback protection)](https://android.googlesource.com/platform/external/avb/+/main/README.md)
12. [AOSP - Gatekeeper](https://source.android.com/docs/security/features/authentication/gatekeeper)
13. [Beniamini, Gal. *Extracting Qualcomm's KeyMaster Keys - Breaking Android Full Disk Encryption*. Bits, Please! blog, 2016](https://bits-please.blogspot.com/2016/06/extracting-qualcomms-keymaster-keys.html)
14. Percival, Colin. *Stronger Key Derivation via Sequential Memory-Hard Functions (scrypt)*. BSDCan, 2009.

---

## Let's Connect

Have you audited mobile verified boot chains or analyzed storage encryption mechanisms?

* [LinkedIn](https://www.linkedin.com/in/3bdo-fathi) | [GitHub](https://github.com/3bdo-fathi) | [Contact Page](/contact-me/)

---

*Author: Abdulrahman M. Fathi (0x3bdo) • Cyber Security Engineer & Penetration Tester*
