---
math: true
mermaid: true
title: "Android Security Internals: Chapter 8 - Online Account Management"
date: 2026-02-24 16:00:00 +0300
categories: [Cyber Security, Android Security]
tags: [android, mobile-security, internals, accountmanager, oauth, authentication, sso, access-control, mastg, android-security, cyber-security]
description: "A technical breakdown of Chapter 8 of Nikolay Elenkov's 'Android Security Internals', focusing on AccountManagerService, AbstractAccountAuthenticator, token delegation protocols, OAuth security boundaries, and PKCE."
image:
  path: /assets/images/posts/android-security/chapter-8-cover.png
  alt: "Android Security Internals Chapter 8 Cover"
series: "Android Security Internals"
part: 8
toc: true
schema:
  type: Article
  author: Abdulrahman M. Fathi
---
Welcome back to our book summary series covering **"Android Security Internals"** by **Nikolay Elenkov**, enriched with identity security research, OAuth 2.0 mobile security profiles, and auditing tradecraft from the **OWASP Mobile Application Security Verification Standard (MASVS-AUTH)**.

In [Chapter 7](/posts/android-security-internals-chapter-7/), we explored credential storage, master key derivation, and ARM TrustZone integration. In this installment, we explore **Chapter 8: Online Account Management**, analyzing how Android centralizes identity, manages authentication tokens, and provides seamless Single Sign-On (SSO) across applications.

Rather than forcing every application to implement its own login screens, store raw user passwords, and handle OAuth token refresh loops independently, Android introduced the **`AccountManager`** framework. In this chapter, we dissect how `AccountManagerService` coordinates authenticators, manages SQLite token storage, and enforces security boundaries to prevent unauthorized token harvesting.

## Key Takeaways

* **Centralized Identity**: Android decouples account authentication from third-party applications. Apps request authentication tokens through `AccountManager` without ever handling raw user passwords.
* **The Authenticator Architecture**: Identity providers (Google, Microsoft, Twitter) implement an `AbstractAccountAuthenticator` service that handles login workflows, multi-factor authentication (MFA), and credential verification.
* **Token Storage in `accounts.db`**: Account metadata, passwords and cached auth tokens are stored per-user in a SQLite database owned by `system`. The values are **not encrypted by the framework**; they rely on file permissions and storage encryption. Since Android 7.0 the database is split into `accounts_de.db` (Device Encrypted) and `accounts_ce.db` (Credential Encrypted, holding passwords and tokens).
* **Caller Authorization & Signature Matching**: If a requesting application is signed with the **exact same cryptographic key** as the authenticator, `AccountManagerService` grants the auth token silently. Otherwise, an interactive user consent prompt is enforced.
* **Attack Surfaces**: Flawed authenticators that leak tokens via unverified intents, expose exported components, or store plain-text passwords can lead to account hijacking across the device.

---

```mermaid
sequenceDiagram
    autonumber
    actor ClientApp as Client App (Third-Party)
    participant AM as AccountManagerService
    participant Auth as Authenticator (e.g. Google Services)
    actor IdP as Remote Identity Provider (OAuth Server)

    ClientApp->>AM: getAuthToken(account, "oauth2:scope", options)
    AM->>AM: Check client app signature & user authorization
    AM->>Auth: Authenticator.getAuthToken()
    Auth->>IdP: Exchange Refresh Token for fresh Access Token
    IdP-->>Auth: Return Access Token & Expiry
    Auth-->>AM: Return token (AMS caches it in accounts_ce.db unless customTokens=true)
    AM-->>ClientApp: Return Bundle with Auth Token
```

## 1. The `AccountManager` Architectural Framework

Android's online account management framework is organized around three primary actors:

![AccountManager Authentication & Token Delegation Flow](/assets/images/posts/android-security/ch8-account-manager.png)

### Core Components

1. **`AccountManager`**: The client-side Java facade used by applications to list accounts, request tokens, and register listeners.
2. **`AccountManagerService`**: The centralized system service running inside `system_server`, mediating all account queries and persisting tokens on disk.
3. **`AbstractAccountAuthenticator`**: An abstract base class implemented by identity providers to handle provider-specific authentication flows.
4. **Account databases**: Per-user SQLite stores owned by `system` (UID 1000). The path changed with Direct Boot (see below).

---

## 2. Implementing an Authenticator Service

To register a custom account type (e.g., `com.example.corporate.account`), a developer must declare a dedicated service in `AndroidManifest.xml`:

```xml
<service
    android:name=".sync.AccountAuthenticatorService"
    android:exported="true">
    <intent-filter>
        <action android:name="android.accounts.AccountAuthenticator" />
    </intent-filter>
    <meta-data
        android:name="android.accounts.AccountAuthenticator"
        android:resource="@xml/authenticator" />
</service>
```

### The Authenticator Metadata: `res/xml/authenticator.xml`

```xml
<account-authenticator xmlns:android="http://schemas.android.com/apk/res/android"
    android:accountType="com.example.corporate.account"
    android:icon="@drawable/ic_corp_account"
    android:smallIcon="@drawable/ic_corp_small"
    android:label="@string/corp_account_label"
    android:accountPreferences="@xml/account_preferences" />
```

---

The service must be `exported` so that `system_server` can bind to it, but that is not a hole by itself: `AccountManagerService` binds to it with the `android.accounts.AccountAuthenticator` action, and the framework passes the real caller's identity in the options bundle. The real risk is what the authenticator **returns** (see Section 5).

---

## 3. Storage and Token Persistence

| Android version | Location | Contents |
| :--- | :--- | :--- |
| 4.x – 6.0 (book era) | `/data/system/users/<userId>/accounts.db` | Accounts, passwords, auth tokens, grants, extras |
| 7.0+ (Direct Boot) | `/data/system_de/<userId>/accounts_de.db` | Account names/types and visibility (available before unlock) |
| 7.0+ | `/data/system_ce/<userId>/accounts_ce.db` | Passwords, `authtokens`, extras (only after first unlock) |

```bash
# List registered accounts and the authenticators that own them (no root)
adb shell dumpsys account

# Inspect the CE database on a rooted test device
adb shell su -c "sqlite3 /data/system_ce/0/accounts_ce.db '.tables'"
adb shell su -c "sqlite3 /data/system_ce/0/accounts_ce.db \
  'SELECT a.name, a.type, t.type, substr(t.authtoken,1,16) FROM authtokens t JOIN accounts a ON a._id=t.accounts_id;'"
```

Elenkov points out the consequence: passwords set with `setPassword()` and tokens cached by AMS are stored **as-is**. On a rooted device, or after a TEE/FBE compromise, they can be read directly. Good authenticators therefore:

* never call `setPassword()` with the user's real password; they store a **refresh token** instead,
* keep tokens short-lived and scoped,
* set `customTokens=true` in `authenticator.xml` when they don't want AMS to cache tokens at all.

---

## 3.1 Who Gets a Token? Grants, Visibility and Permissions

`getAuthToken()` is guarded by a few rules that you should know when reviewing an app:

1. **Same signer = silent grant.** If the caller is signed with the same certificate as the authenticator, AMS returns the token without asking.
2. **Otherwise, an explicit grant.** AMS returns a `KEY_INTENT` for the system's *"An app is requesting access to your account"* screen. Approval writes a row into the `grants` table for that UID + token type, and later calls succeed silently.
3. **Account visibility (Android 8.0+).** `GET_ACCOUNTS` no longer reveals other apps' accounts. An app only sees accounts that the authenticator marked visible for it (`setAccountVisibility()`), or ones the user picked through `AccountManager.newChooseAccountIntent()`. Apps targeting older SDKs still get the legacy behaviour, which is worth flagging.
4. **Removed permissions.** `USE_CREDENTIALS`, `MANAGE_ACCOUNTS` and `AUTHENTICATE_ACCOUNTS` were removed in Android 6.0 and replaced by the signature/grant checks above.

---

## 4. Modern OAuth 2.0 & Proof Key for Code Exchange (PKCE)

The book's authenticators talk to Google's proprietary login endpoints. Modern identity providers expect the **OAuth 2.0 for Native Apps** profile (RFC 8252):

* Do the login in the **system browser or a Custom Tab**, never in a `WebView`. A `WebView` belongs to the app, so the app can read the user's password and inject JavaScript. Google has blocked OAuth sign-in from embedded WebViews since 2021.
* Receive the redirect through an **App Link** (`https://` with `autoVerify`), not a custom scheme. A custom scheme like `myapp://callback` can be registered by any other app.
* Use **PKCE** on every request, because a native app cannot keep a client secret.


In modern enterprise mobile architectures, authenticators avoid storing static credentials and rely strictly on **OAuth 2.0 with PKCE (RFC 7636)**:

1. **Code Verifier**: The client generates a high-entropy cryptographic random string $V$.
2. **Code Challenge**: The client computes $C = \text{BASE64URL}(\text{SHA256}(V))$ (the `S256` method; never use `plain`).
3. **Authorization Request**: Sends $C$ to the authorization server via an in-app browser tab (Chrome Custom Tabs).
4. **Token Exchange**: When exchanging the authorization code, the client sends the original $V$. The server computes $\text{SHA256}(V)$ and validates that it matches $C$.
5. **Security Defense**: Even if an attacker registers a rogue URI scheme handler to intercept the authorization code, they cannot exchange it for an access token without the secret code verifier $V$ stored in client memory!

```kotlin
// AppAuth-Android generates the verifier/challenge pair for you
val request = AuthorizationRequest.Builder(
        serviceConfig, clientId, ResponseTypeValues.CODE,
        Uri.parse("https://app.example.com/oauth2redirect"))   // verified App Link
    .setScopes("openid", "profile")
    .build()                                                     // PKCE S256 by default
authService.performAuthorizationRequest(request, pendingIntent)  // opens a Custom Tab
```

### Where This Is Heading: Credential Manager and Passkeys

Since Android 14, Google recommends the **Credential Manager** API (`androidx.credentials`) for sign-in. It puts passwords, passkeys (FIDO2/WebAuthn) and federated "Sign in with Google" behind one system UI, and the legacy Google Sign-In library is deprecated. Passkeys remove the phishable shared secret entirely: the private key stays in the device's keystore or a credential provider, and the server stores only a public key.

---

## 5. Attacking Authenticators: Real Vulnerability Classes

### 5.1 "LaunchAnyWhere": trusting `KEY_INTENT` (CVE-2014-8609)

When an app calls `addAccount()`, the authenticator may return a `Bundle` containing `KEY_INTENT`, an Intent the **caller** then starts so the user can log in. In Android 4.x the Settings app (running as `system`) started that Intent with no checks. A malicious authenticator could therefore return an Intent for any component, even a non-exported one, and Settings would launch it with system privileges. The public proof of concept used it to reset a PIN-protected device's lock screen.

The fix made `AccountManagerService` check that the Intent in `KEY_INTENT` resolves to an activity **signed by the same key as the authenticator**.

### 5.2 Bundle mismatch (2017–2018)

That check runs on a `Bundle` that is *deserialized twice*: once in `system_server` for the check, and again in the app that launches the Intent. Several framework classes had `writeToParcel`/`readFromParcel` methods that were not symmetrical (CVE-2017-13315 and several sibling CVEs fixed in the 2018 bulletins). A crafted parcel could look harmless to the checker and contain a different `KEY_INTENT` when re-read, which reopened LaunchAnyWhere. Google responded in two steps: `AccountManagerService` now re-parcels the result and compares it before trusting `KEY_INTENT`, and Android 13 made `Bundle` values length-prefixed and lazily deserialized, which closes the bug class much more broadly.

### 5.3 Typical bugs in third-party authenticators

| Finding | Why it matters |
| :--- | :--- |
| Real password stored with `setPassword()` | Readable from `accounts_ce.db` on any rooted or compromised device |
| Long-lived bearer tokens without `invalidateAuthToken()` handling | A leaked token stays valid for months |
| Login UI in a `WebView` with `addJavascriptInterface` | Credential theft and JS-to-native bridge abuse |
| Custom-scheme redirect without PKCE | Authorization code interception by a rogue app |
| Exported login activity that returns tokens via `setResult()` | Any app can call `startActivityForResult()` and receive a token |

---

## 6. Assessment Checklist (MASVS-AUTH)

1. Run `adb shell dumpsys account` and list every account type and authenticator package.
2. Decompile the authenticator: check what `getAuthToken()` returns, whether `setPassword()` stores the real password, and whether `addAccount()`/`confirmCredentials()` return attacker-influenced `KEY_INTENT`s.
3. Install a second test app signed with a **different** key and call `getAuthToken()`. You should get a consent intent, not a token.
4. Verify the OAuth flow uses a Custom Tab, App Link redirect and PKCE `S256` (capture the `/authorize` request in Burp).
5. On a rooted test device, read `accounts_ce.db` after login and confirm no plaintext password is cached.

---

## Next in the Series: Chapter 9 Preview

In [Chapter 9: Enterprise Security](/posts/android-security-internals-chapter-9/), we will analyze:

* The Device Administration API and `DevicePolicyManagerService` (DPMS).
* Enforcing lockscreen complexity, hardware camera disablement, and remote device wiping.
* Enterprise containerization architectures: Samsung KNOX and Android for Work (Managed Profiles).
* Mobile Device Management (MDM) enrollment workflows and ransomware abuse of device admin privileges.

---

## References & Authoritative Reading

1. Elenkov, Nikolay. *Android Security Internals*. No Starch Press, 2015. Chapter 8: "Online Account Management," pp. 191–214.
2. [Android Developers - AccountManager API Guide](https://developer.android.com/reference/android/accounts/AccountManager)
3. [RFC 7636: *Proof Key for Code Exchange by OAuth Public Clients (PKCE)*. IETF, 2015](https://www.rfc-editor.org/rfc/rfc7636)
4. [RFC 8252: *OAuth 2.0 for Native Apps*. IETF, 2017](https://www.rfc-editor.org/rfc/rfc8252)
5. [RFC 9700: *Best Current Practice for OAuth 2.0 Security*. IETF, 2025](https://www.rfc-editor.org/rfc/rfc9700)
6. [OWASP Mobile Application Security Verification Standard (MASVS-AUTH)](https://mas.owasp.org/MASVS/07-MASVS-AUTH/)
7. [Android 8.0 Behavior Changes - Account access and discoverability](https://developer.android.com/about/versions/oreo/android-8.0-changes)
8. [Android Developers - Credential Manager](https://developer.android.com/identity/sign-in/credential-manager)
9. [NVD - CVE-2014-8609 (Settings "LaunchAnyWhere")](https://nvd.nist.gov/vuln/detail/CVE-2014-8609)
10. [NVD - CVE-2017-13315 (Parcel serialization mismatch)](https://nvd.nist.gov/vuln/detail/CVE-2017-13315)
11. Chin, Erika, et al. *Analyzing Inter-Application Communication in Android*. ACM MobiSys, 2011.

---

## Let's Connect

Have you audited mobile Single Sign-On (SSO) integrations or OAuth token flows on Android?

* [LinkedIn](https://www.linkedin.com/in/3bdo-fathi) | [GitHub](https://github.com/3bdo-fathi) | [Contact Page](/contact-me/)

---

*Author: Abdulrahman M. Fathi (0x3bdo) • Cyber Security Engineer & Penetration Tester*
