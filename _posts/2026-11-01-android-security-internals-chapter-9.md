---
mermaid: true
title: "Android Security Internals: Chapter 9 - Enterprise Security"
date: 2026-02-26 17:00:00 +0300
categories: [Cyber Security, Android Security]
tags: [android, mobile-security, internals, enterprise, mdm, devicepolicy, knox, managed-profiles, ransomware, android-security, cyber-security]
description: "An in-depth review of Chapter 9 of Nikolay Elenkov's 'Android Security Internals', evaluating Device Administration APIs, DevicePolicyManagerService, enterprise containerization, Samsung KNOX, and MDM policy enforcement."
image:
  path: /assets/images/posts/android-security/chapter-9-cover.png
  alt: "Android Security Internals Chapter 9 Cover"
series: "Android Security Internals"
part: 9
toc: true
schema:
  type: Article
  author: Abdulrahman M. Fathi
---
Welcome back to our book summary series covering **"Android Security Internals"** by **Nikolay Elenkov**, enriched with enterprise mobile architecture and threat intelligence analysis on mobile banking trojans and ransomware.

In [Chapter 8](/posts/android-security-internals-chapter-8/), we explored online account management and authentication token delegation. In this installment, we explore **Chapter 9: Enterprise Security**, examining the architecture designed to allow corporate IT administrators and Mobile Device Management (MDM) solutions to enforce security baselines on corporate and Bring Your Own Device (BYOD) hardware.

Enterprise mobile security demands strict controls: enforcing complex PINs, preventing screen captures, disabling hardware cameras, isolating corporate email from personal social media apps, and executing cryptographic remote wipes if a device is lost.

In this deep dive, we dissect the **Device Administration API**, examine how `DevicePolicyManagerService` enforces hardware policies, explore the containerization models of **Samsung KNOX** and **Managed Profiles**, and analyze how Android ransomware abused these enterprise APIs to hold user devices hostage.

## Key Takeaways

* **The Device Administration API**: Introduced in Android 2.2, this framework allows authorized applications to enforce system-wide security policies including PIN complexity, screen lock timeouts, and remote wiping.
* **The `DeviceAdminReceiver` Component**: Enterprise apps register a broadcast receiver that listens for administrative callbacks (`onPasswordFailed`, `onPasswordSucceeded`, `onLockTaskModeEntering`).
* **Declarative Policy Metadata**: Admin permissions must be explicitly listed in `res/xml/device_admin.xml` and approved by the user through a high-friction system confirmation dialog.
* **Dual-Persona Containerization**: To reconcile employee privacy with enterprise security, Android evolved from all-or-nothing device control to **Managed Profiles** (Android for Work) and **Samsung KNOX**, creating a cryptographically isolated work container coexisting with personal applications.
* **Malicious Abuse by Ransomware**: Historically, Android ransomware leveraged Device Admin privileges to block uninstallation, override the screen lock PIN, and render devices unusable until a ransom was paid.

---

```mermaid
flowchart TD
    subgraph Enterprise_Knox["Android Enterprise & Knox Container Architecture"]
        PersonalSpace["Personal Profile (Parent User)<br/>Apps, Personal Media, Private Storage"]
        WorkProfile["Managed Work Profile (Work User)<br/>Enterprise Apps, Corporate Email, VPN"]
        
        DPMS["DevicePolicyManagerService (DPMS)"] -->|Enforces Security Policies| WorkProfile
        DPMS -->|Remote Wipe, Passcode Rules, Disallow Camera| PersonalSpace
        
        Knox["Samsung Knox Real-Time Kernel Protection (RKP)"] -->|Protects kernel page tables & credentials| Kernel["Linux Kernel"]
    end
```

## 1. The Device Administration Architecture

The enterprise administration architecture consists of three core components:

![Android Enterprise & Dual-Persona Containerization Architecture](/assets/images/posts/android-security/ch9-enterprise-knox.png)

### 1. `DevicePolicyManager` (DPM)
The public framework class used by enterprise applications to query policy states and issue commands (e.g., `lockNow()`, `wipeData()`).

### 2. `DevicePolicyManagerService` (DPMS)
The privileged system service running inside `system_server` (UID `1000`). It coordinates with other core system services (`WindowManagerService`, `Keyguard`, `vold`) to enforce policies in real time.

You can see the current state on any device without root:

```bash
adb shell dumpsys device_policy | head -60   # active admins, owners, policies
adb shell dpm list-owners                     # Device Owner / Profile Owners (Android 11+)
```

### 3. Policy State Persistence: `device_policies.xml`
The active administrators and their policy configurations are saved in `/data/system/device_policies.xml` (per-user copies live under `/data/system/users/<id>/`):

```xml
<policies setup-complete="true">
    <admin name="com.example.mdm/.EnterpriseAdminReceiver">
        <policies flags="415" />
        <password-quality quality="196608" />
        <password-minimum-length length="8" />
        <max-failed-password-wipe wipe="5" />
        <disable-camera value="true" />
    </admin>
</policies>
```

---

## 2. Implementing a Device Administrator

To become a Device Administrator, an application must declare a `DeviceAdminReceiver` subclass and register it with the `BIND_DEVICE_ADMIN` permission:

```xml
<receiver
    android:name=".EnterpriseAdminReceiver"
    android:permission="android.permission.BIND_DEVICE_ADMIN">
    <meta-data
        android:name="android.app.device_admin"
        android:resource="@xml/device_admin" />
    <intent-filter>
        <action android:name="android.app.action.DEVICE_ADMIN_ENABLED" />
    </intent-filter>
</receiver>
```

### Declaring Policies: `res/xml/device_admin.xml`

```xml
<device-admin xmlns:android="http://schemas.android.com/apk/res/android">
    <uses-policies>
        <limit-password />
        <watch-login />
        <reset-password />
        <force-lock />
        <wipe-data />
        <expire-password />
        <encrypted-storage />
        <disable-camera />
    </uses-policies>
</device-admin>
```

---

## 3. Containerization: Samsung KNOX & Managed Profiles

The early Device Administration API had a fatal usability flaw: **it was all-or-nothing.** If an employee enrolled their personal smartphone into their employer's MDM, the IT administrator had the power to wipe the entire device, deleting family photos and personal data alongside corporate documents.

To solve this, the industry shifted toward **dual-persona containerization**.

### Samsung KNOX Architecture

Samsung developed KNOX to provide enterprise containerization backed by hardware security:
* **Knox Warranty Bit (eFuse)**: Samsung's bootloader checks the signature of the boot images it loads. If it ever boots an image *not* signed by Samsung (custom kernel, Magisk-patched boot image, custom recovery), it permanently blows a one-time-programmable fuse. From then on, Knox-protected features (Knox containers/Secure Folder, Samsung Pay, Knox Vault-backed keys) refuse to work, even after the stock firmware is restored.
* **TrustZone-based Integrity Measurement Architecture (TIMA)**: Measured the kernel and boot state from the TEE and fed the result into Knox attestation, so a server can tell a tampered device from a clean one.
* **Real-time Kernel Protection (RKP)**: Runs in a more privileged context than the kernel (TrustZone on early devices, and Samsung's EL2 hypervisor "uH" on later ones). It makes kernel code and page tables read-only to the kernel itself and guards `cred` structures, so a kernel write primitive can't simply patch credentials. Project Zero's 2017 research ("Lifting the (Hyper) Visor") showed it is a strong but bypassable layer.

### Android for Work (Managed Profiles)

Beginning in Android 5.0, Google integrated native containerization into AOSP via **Managed Profiles**:
* A work profile is created as a separate Android user (typically user ID `10`, so work apps run as UIDs like `1010xxx`) with the `FLAG_MANAGED_PROFILE` flag. Because it is a separate user, it gets its own app data directories, its own FBE keys and its own Keystore namespace.
* Work applications and personal applications run side-by-side in the launcher, with work apps marked by a distinctive "work badge" briefcase icon.
* Cross-profile data flow is blocked by default by the **multi-user boundary** itself: intents only cross profiles when the admin adds *cross-profile intent filters* (`addCrossProfileIntentFilter()`), and features like clipboard, contacts lookup and widgets are separately controllable with user restrictions.
* IT administrators can remotely wipe the work profile without touching a single byte of the user's personal photos, messages, or apps!

### The Modern Model: Android Enterprise Management Modes

The Device Administration API described in the book has been replaced. Since **Android 9** many of its policies are deprecated, and since **Android 10** an app targeting API 29+ gets a `SecurityException` if it tries to use the old admin-only password, camera and keyguard policies. Enterprise management now goes through a **Device Policy Controller (DPC)** that runs in one of these modes:

| Mode | Who controls what | Typical use |
| :--- | :--- | :--- |
| **Device Owner** (fully managed) | Admin controls the whole device | Company-owned phones, kiosks |
| **Profile Owner** (work profile) | Admin controls only the work profile | BYOD |
| **Work profile on company-owned device** (Android 11+) | Profile Owner plus a limited set of device-wide policies | Company-owned but personally used. Replaced the old "COMP" mode for privacy |
| **Dedicated device / Lock Task** | Device Owner pins one or more apps | Kiosks, POS, logistics scanners |

Device Owner can only be set during setup (QR code, NFC, zero-touch, or `adb shell dpm set-device-owner` on a device with no accounts), which is what makes it hard for malware to obtain.


---

## 4. Malicious Abuse: Android Ransomware

Between 2014 and 2018, Device Administrator privileges were a favourite tool of mobile ransomware and banking trojans. Families such as **Koler** and **Simplocker** locked or encrypted devices, and **Android/LockerPin** (ESET, 2015) was the first widespread family to actually *change the lock-screen PIN* via Device Admin. MITRE tracks this as **ATT&CK for Mobile T1626.001 – Device Administrator Permissions**.

### The Ransomware Attack Flow

```text
1. Malicious APK masquerades as "System Update" or "Flash Player"
2. Prompts user to activate Device Administrator privileges
3. Once granted, ransomware executes:
   ├── dpm.resetPassword("attacker_secret_pin");
   ├── dpm.lockNow();
   └── Overlays un-dismissible ransom screen demanding Bitcoin
4. Attempts to uninstall fail:
   Android blocks uninstallation of active Device Admin packages!
```

LockerPin also defeated removal: when the user opened *Device administrators* to deactivate it, the malware's callback (`onDisableRequested`) put an overlay on top of the confirmation dialog, so the user could never reach the "Deactivate" button.

### Defense: Booting into Safe Mode

The primary countermeasure against Device Admin ransomware is **Safe Mode**:
1. When Android boots into Safe Mode (on most devices: long-press *Power off* on the power menu, or hold Volume Down while the device boots), the system starts with all third-party applications disabled.
2. The user navigates to Settings, safely revokes Device Admin privileges from the malware, and uninstalls the package cleanly. If the PIN was already changed, Safe Mode doesn't help; a factory reset (or Find My Device erase) is the only option without a backup.
3. **Platform hardening that closed the hole:**
   * **Android 7.0**: `resetPassword()` from a plain device admin can only *set* a password when none exists; it can no longer change an existing one.
   * **Android 8.0**: Device/Profile Owners must use `resetPasswordWithToken()`, which needs a token that was activated while the user was unlocked.
   * **Android 9–10**: the remaining admin-only policies were deprecated and then blocked for new apps.
   * **Google Play** policy and Play Protect now flag apps that request Device Admin without a legitimate enterprise purpose.

Modern Android banking trojans (e.g., Anatsa, Hook, Octo) have moved on from Device Admin to the **Accessibility Service**, which lets them read the screen and click on the user's behalf. Because of that, Android 13+ blocks Accessibility for sideloaded apps by default ("Restricted settings").

---

## 5. Assessment Checklist

1. **For an MDM/DPC app**: confirm it uses Device Owner / Profile Owner APIs, not the deprecated Device Admin policies, and that its enrollment flow can't be triggered by another app (check exported activities and `PROVISION_*` intents).
2. **For any app requesting `BIND_DEVICE_ADMIN`**: list the policies in `device_admin.xml`; `wipe-data`, `reset-password` and `force-lock` in a non-enterprise app are a red flag.
3. **For BYOD reviews**: verify which cross-profile intent filters and user restrictions are set (`dumpsys device_policy`). Overly broad filters leak work data to personal apps.
4. **For incident response**: `dumpsys device_policy` and `/data/system/device_policies.xml` show which package became an admin and when. This is a quick triage step on a locked-out device.

---

## Next in the Series: Chapter 10 Preview

In [Chapter 10: Device Security](/posts/android-security-internals-chapter-10/), we will analyze:

* The physical partition layout and boot sequence.
* Full Disk Encryption (FDE) vs. File-Based Encryption (FBE) and Direct Boot mode.
* The `crypto_footer` structure and Keymaster key derivation.
* Verified Boot architecture and `dm-verity` Merkle hash trees.

---

## References & Authoritative Reading

1. Elenkov, Nikolay. *Android Security Internals*. No Starch Press, 2015. Chapter 9: "Enterprise Security," pp. 215–250.
2. [Android Developers - Device Administration API Overview](https://developer.android.com/guide/topics/admin/device-admin)
3. [Android Enterprise - Work Profile Architecture](https://source.android.com/docs/devices/admin/managed-profiles)
4. [Samsung Knox Platform Whitepaper](https://docs.samsungknox.com/admin/fundamentals/whitepaper/)
5. [Android Developers - Build a Device Policy Controller](https://developer.android.com/work/dpc/build-dpc)
6. [Android Developers - DevicePolicyManager API reference](https://developer.android.com/reference/android/app/admin/DevicePolicyManager)
7. [MITRE ATT&CK for Mobile - T1626.001 Device Administrator Permissions](https://attack.mitre.org/techniques/T1626/001/)
8. [ESET WeLiveSecurity - Aggressive Android ransomware spreading in the USA (LockerPin), 2015](https://www.welivesecurity.com/2015/09/10/aggressive-android-ransomware-spreading-in-the-usa/)
9. [ESET - The Rise of Android Ransomware (whitepaper), 2016](https://www.welivesecurity.com/wp-content/uploads/2016/02/Rise_of_Android_Ransomware.pdf)
10. [Google Project Zero - Lifting the (Hyper) Visor: Bypassing Samsung's Real-Time Kernel Protection, 2017](https://googleprojectzero.blogspot.com/2017/02/lifting-hyper-visor-bypassing-samsungs.html)

---

## Let's Connect

Have you configured Android Enterprise profiles or investigated ransomware abuse of Device Admin APIs?

* [LinkedIn](https://www.linkedin.com/in/3bdo-fathi) | [GitHub](https://github.com/3bdo-fathi) | [Contact Page](/contact-me/)

---

*Author: Abdulrahman M. Fathi (0x3bdo) • Cyber Security Engineer & Penetration Tester*
