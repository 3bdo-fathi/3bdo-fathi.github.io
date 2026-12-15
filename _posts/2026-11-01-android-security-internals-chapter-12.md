---
mermaid: true
title: "Android Security Internals: Chapter 12 - SELinux in Android"
date: 2026-02-08 20:00:00 +0300
categories: [Cyber Security, Android Security]
tags: [android, mobile-security, internals, selinux, seandroid, mac, access-control, kernel, avc, treble, android-security, cyber-security]
description: "An in-depth analysis of Chapter 12 of Nikolay Elenkov's 'Android Security Internals', dissecting SEAndroid Mandatory Access Control (MAC), kernel policy enforcement, domain transitions, Project Treble split policies, and mac_permissions.xml mapping."
image:
  path: /assets/images/posts/android-security/chapter-12-cover.png
  alt: "Android Security Internals Chapter 12 Cover"
series: "Android Security Internals"
part: 12
toc: true
schema:
  type: Article
  author: Abdulrahman M. Fathi
---
Welcome back to our book summary series covering **"Android Security Internals"** by **Nikolay Elenkov**, enriched with kernel security research, Project Treble architecture, and mandatory access control exploitation tradecraft.

In [Chapter 11](/posts/android-security-internals-chapter-11/), we investigated NFC architecture, Host-based Card Emulation, and smart card protocols. In this installment, we explore **Chapter 12: SELinux in Android**, dissecting the single most impactful security enhancement introduced to the platform: **Security-Enhanced Linux (SEAndroid)**.

Before Android 4.3, Android's security model relied entirely on Discretionary Access Control (DAC) through Linux UIDs. This created an all-or-nothing vulnerability: **if an attacker compromised a daemon running as `root` (UID 0), the game was over.** The attacker had unfettered access to all files, devices, memory regions, and kernel system calls.

SELinux dismantled this paradigm by introducing **Mandatory Access Control (MAC)**, enforcing strict containment rules that confine processes even if they run as root.

## Key Takeaways

* **DAC vs. MAC**: Discretionary Access Control allows object owners to set permissions, meaning a compromised root process owns the system. Mandatory Access Control enforces a centralized policy compiled into the kernel that no userspace process—not even root—can alter or bypass.
* **The SEAndroid Architecture**: SELinux hooks into the Linux kernel via Linux Security Modules (LSM). Access decisions are evaluated by the Security Server and cached in the Access Vector Cache (AVC) for wire-speed performance.
* **Security Context Anatomy**: Every process and filesystem object is tagged with a label formatted as `user:role:type:sensitivity[:categories]` (e.g., `u:r:untrusted_app:s0:c512,c768`).
* **The Android Policy Mapping Pipeline**: Android maps apps to SELinux domains during installation and launch using a combination of `mac_permissions.xml` (signature-based keys), `seapp_contexts`, and `file_contexts`.
* **Project Treble Split Policy**: In Android 8.0+, monolithic policies were split into `plat_sepolicy` (Google-maintained core) and `vendor_sepolicy` (OEM hardware drivers), preventing OEMs from weakening core platform security rules.

---

```mermaid
flowchart TD
    subgraph SELinux_Decision["SELinux MAC Policy Evaluation Engine"]
        Process["Subject (Process Context)<br/>u:r:untrusted_app:s0:c512,c768"] --> AVC["Access Vector Cache (AVC)"]
        Resource["Object (File / Socket / Driver)<br/>u:object_r:binder_device:s0"] --> AVC
        
        AVC --> RuleCheck{"Policy Rule Allowed?<br/>allow untrusted_app binder_device:chr_file { ioctl read write };"}
        RuleCheck -- "YES" --> Allow["Access Granted (Kernel Execution Continues)"]
        RuleCheck -- "NO" --> Deny["Access Denied (avc: denied logged in dmesg)"]
    end
```

## 1. The Fall of DAC: Why Linux UIDs Were Not Enough

Under traditional Linux Discretionary Access Control (DAC):
* The superuser (`root`, UID `0`) bypasses all standard permission checks (`rwxrwxrwx`).
* Core system daemons (`vold`, `netd`, `installd`, `debuggerd`, `rild`) traditionally executed as UID `0`.
* A single memory corruption vulnerability (buffer overflow, format string, or integer overflow) in any of these daemons handed the attacker full root execution, disabling security mechanisms and compromising user privacy.

To contain vulnerabilities, Android integrated the NSA's **Security-Enhanced Linux (SELinux)** framework, operating on the principle of **Least Privilege**.

### Rollout Timeline

| Release | SELinux state |
| :--- | :--- |
| Android 4.3 (2013) | Shipped in **permissive** mode: denials were only logged |
| Android 4.4 | **Enforcing** for a few root daemons (`installd`, `netd`, `vold`, `zygote`); everything else permissive |
| Android 5.0 | **Full enforcing** for all domains; CTS fails a device that ships permissive |
| Android 8.0 | Treble split policy (Section 4) |
| Android 9+ | Per-app MCS categories for apps targeting API 28+, and `untrusted_app` split by `targetSdkVersion` |

This is the period the book covers: Elenkov wrote it as 4.4 was shipping, which is why he spends time on permissive vs. enforcing domains.

---

## 2. SEAndroid Architecture & Kernel Mediation

SELinux operates at the lowest levels of the Linux kernel:

![SEAndroid Policy and Mandatory Access Control](/assets/images/posts/android-security/ch12-selinux-mac.png)

### The Decision Pipeline

1. **Operation Attempt**: A process (Subject) executes a system call attempting an operation (e.g., `open("/system/bin/sh", O_RDONLY)`) against an Object.
2. **Standard DAC Check**: The kernel evaluates standard Linux UID/GID permissions. If DAC denies the request, the call fails immediately.
3. **LSM Hook & AVC Cache**: If DAC allows it, the kernel Linux Security Module (LSM) hook intercepts the operation and queries the **Access Vector Cache (AVC)** in RAM.
4. **Security Server Evaluation**:
   * If a matching rule exists in the AVC cache, the cached allow/deny decision is returned instantly.
   * If there is a cache miss, the kernel Security Server evaluates the loaded compiled binary policy (`/sepolicy`), caches the decision, and either permits the syscall or logs an **AVC Denial** audit event (`avc: denied`).

---

## 3. SELinux Security Contexts & Type Enforcement

In SEAndroid, access control is governed primarily by **Type Enforcement (TE)**.

### The Security Context String

Every process, file node, device socket, and Binder handle has an associated security context:

```text
u:r:untrusted_app:s0:c512,c768
| |       |       |     |
| |       |       |     +--> Multi-Category Security (MCS Categories)
| |       |       +--------> Sensitivity Level (s0 = standard)
| |       +----------------> Type / Domain (untrusted_app)
| +------------------------> Role (r = process role, object_r = file/device)
+--------------------------> User (u = system default user)
```

### What the MCS Categories Mean

The two categories on an app process are not random. For apps targeting API 28+ they are derived from the **app ID and the user ID**, so every app on every user gets a unique pair. Files in the app's private directory are labelled with the same categories, and policy only allows access when the categories match. That means a bug in app A that leaks a file descriptor or path to app B's private data is still blocked by SELinux, even though DAC (UIDs) alone might allow it.

```bash
adb shell ps -AZ | grep -E 'untrusted_app|platform_app' | head   # process labels
adb shell ls -Z /data/data/com.android.chrome                    # file labels
adb shell getenforce                                             # Enforcing / Permissive
```

### Domains You Will Meet

| Domain | Who runs in it |
| :--- | :--- |
| `untrusted_app`, `untrusted_app_25/27/29/30/32` | Third-party apps; the suffix tracks the `targetSdkVersion`, so newer apps get a stricter policy |
| `isolated_app` | `android:isolatedProcess` services, e.g., browser renderers; almost no permissions |
| `platform_app` / `system_app` | Apps signed with the platform key / running as `system` |
| `priv_app` | Privileged apps in `/system/priv-app` |
| `shell` | `adb shell`, which is why `adb` can't read app data |
| `init`, `vold`, `zygote`, `system_server` | Core platform processes |

Which domain an app lands in is decided by `seapp_contexts` at fork time, matching on `user=`, `seinfo=` (from `mac_permissions.xml`, i.e., the signing certificate), `isPrivApp=` and `minTargetSdkVersion=`.

### The Type Enforcement Rule Syntax

```text
# Allow untrusted applications to read and write their own data files
allow untrusted_app app_data_file:file { read write open getattr };

# Compile-time assertion: NEVER allow third-party apps to access raw block devices!
neverallow untrusted_app block_device:blk_file { read write open };
```

---

## 4. The Treble Policy Architecture Split

In Android 8.0, Google introduced **Project Treble**, re-architecting SELinux from a single monolithic policy into a modular, split-policy hierarchy:

```text
/system/etc/selinux/plat_sepolicy.cil   (Platform Policy - Owned by Google)
/vendor/etc/selinux/vendor_sepolicy.cil (Vendor Policy - Hardware HALs)
/system/etc/selinux/mapping/            (Compatibility version mapping)
```

This prevents hardware vendors from accidentally weakening core application sandboxes or introducing permissive exceptions into system domains!

---

Treble also introduced **`neverallow` enforcement in CTS/VTS**: vendor policy is compiled together with the platform policy, and any rule that violates a platform `neverallow` (e.g., letting a vendor daemon write to `/system`) fails compilation. That is how Google keeps OEMs from quietly weakening the sandbox.

---

## 5. Working With Policy: Denials, `audit2allow` and Analysis

When something is blocked you will see an audit record like this in `logcat` or `dmesg`:

```text
avc: denied { read } for pid=4321 comm="myservice" name="config.json"
  dev="dm-5" ino=1234 scontext=u:r:myservice:s0
  tcontext=u:object_r:system_data_file:s0 tclass=file permissive=0
```

Read it as: *subject* `myservice` tried `read` on a `file` labelled `system_data_file` and was denied. `audit2allow` will turn it into `allow myservice system_data_file:file read;`, which is almost always the **wrong fix**. The right fix is to give the file its own type in `file_contexts` and allow access to that type only. For auditing a device, `sesearch` (setools) answers questions like "which domains can write to block devices?":

```bash
adb pull /sys/fs/selinux/policy ./policy             # the live, compiled policy
sesearch --allow -t block_device -c blk_file ./policy # who can touch raw block devices?
sesearch --allow -s untrusted_app -p ioctl ./policy | wc -l   # app ioctl surface
```

For security research this is a map of the attack surface: the drivers and services reachable from `untrusted_app` are where a sandbox escape has to start.

---

## 6. Kernel-Level SELinux Exploitation

SELinux runs *inside* the kernel, so it can't protect against an attacker who can already write kernel memory. Once an exploit has an arbitrary kernel read/write primitive, two classic techniques neutralize SELinux:

### 1. Flipping the enforcement flag
Older kernels kept enforcement in a global `int selinux_enforcing` (newer ones moved it into `struct selinux_state`). Writing `0` there turns the whole system permissive. It is simple but noisy: `getenforce` and many integrity checks see it immediately, and production builds often compile the "develop" switch out or protect the variable (Samsung RKP, for example). On those devices it is not an option.

### 2. Rewriting the process's own security ID
Each task's credentials (`task_struct->cred`) point to a `task_security_struct` (`cred->security`) holding the SID of its domain. An exploit overwrites that SID with the SID of a powerful domain such as `kernel` or `init`, and usually also overwrites the UID/GID fields and capability sets in the same `cred`. From then on, AVC checks for that one process are evaluated as if it were `init`. The rest of the system stays enforcing, which is much stealthier.

### 3. Policy-level attacks
Instead of touching memory, an attacker with root can load a modified policy. This is exactly what **Magisk** does (`magiskpolicy` injects rules for its own `magisk` domain at boot) and why root detectors look for that domain.

Modern mitigations aim at making these primitives harder to get or use: **CFI** and **shadow call stacks** in the kernel, **PAN/PXN**, **MTE** (available on Pixel 8 and later), read-only `cred` and policy data on vendor hypervisors, and shrinking the ioctl surface reachable from `untrusted_app`.

---

## Next in the Series: Chapter 13 Preview

In [Chapter 13: System Updates and Root Access](/posts/android-security-internals-chapter-13/), we conclude the series with:

* The Recovery OS architecture and Over-The-Air (OTA) update verification.
* Edify scripting and cryptographic signature validation of update packages.
* The evolution of Android rooting: soft root vs. hard root.
* Daemonized `su` architectures, Magisk systemless root, KernelSU, and hardware attestation bypasses.

---

## References & Authoritative Reading

1. Elenkov, Nikolay. *Android Security Internals*. No Starch Press, 2015. Chapter 12: "SELinux," pp. 319–348.
2. [Android Open Source Project - Security-Enhanced Linux in Android](https://source.android.com/docs/security/features/selinux)
3. [Smalley, Stephen, and Craig, Robert. *Security Enhanced (SE) Android: Bringing Flexible MAC to Android*. NDSS, 2013](https://www.ndss-symposium.org/ndss2013/ndss-2013-programme/security-enhanced-se-android-bringing-flexible-mac-android/)
4. [AOSP - SELinux Concepts](https://source.android.com/docs/security/features/selinux/concepts)
5. [AOSP - Implementing SELinux (seapp_contexts, file_contexts)](https://source.android.com/docs/security/features/selinux/implement)
6. [AOSP - Policy Compatibility (Treble split policy)](https://source.android.com/docs/security/features/selinux/compatibility)
7. [AOSP - Validating SELinux (reading denials, audit2allow)](https://source.android.com/docs/security/features/selinux/validate)
8. [AOSP - Application Sandbox (per-app MCS categories)](https://source.android.com/docs/security/app-sandbox)
9. [The SELinux Notebook (SELinuxProject)](https://github.com/SELinuxProject/selinux-notebook)
10. Mayer, Frank; MacMillan, Karl; Caplan, David. *SELinux by Example: Using Security Enhanced Linux*. Prentice Hall, 2006.

---

## Let's Connect

Have you developed custom SEAndroid policies or audited Android device firmware for AVC denials?

* [LinkedIn](https://www.linkedin.com/in/3bdo-fathi) | [GitHub](https://github.com/3bdo-fathi) | [Contact Page](/contact-me/)

---

*Author: Abdulrahman M. Fathi (0x3bdo) • Cyber Security Engineer & Penetration Tester*
