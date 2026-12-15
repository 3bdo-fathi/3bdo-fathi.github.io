---
mermaid: true
title: "The Deep Infrastructure Architecture of Cloudflare"
date: 2026-01-13 12:00:00 +0300
categories: [Cyber Security, Network Security]
tags: [cloudflare, networking, ddos, infrastructure, ddos-protection, waf, cdn, reverse-proxy, web-security, anycast-routing, cyber-security]
description: "A deep technical breakdown of Cloudflare's infrastructure: BGP Anycast routing, Unimog load balancing, XDP/eBPF packet processing, the Rust proxy stack (Pingora & FL2), Keyless SSL, and origin hardening strategies."
image:
  path: /assets/images/posts/appsec/cloudflare-architecture-cover.png
  alt: "The Deep Infrastructure Architecture of Cloudflare Cover Banner"
toc: true
schema:
  type: Article
  author: Abdulrahman M. Fathi
---
In this article, we'll explore a topic that I found both interesting and worth sharing. My goal is to break it down in a practical and easy-to-follow way while highlighting the concepts that matter most from both a security and engineering perspective.

When network engineers and security architects look at Cloudflare, they don't simply see a CDN or a web application firewall. They see one of the most sophisticated distributed systems operating on the Internet today.

Marketing materials often describe Cloudflare as a reverse proxy running on an Anycast network. While technically correct, that description barely scratches the surface. Behind the scenes lies a highly engineered platform built on commodity x86 servers, custom networking stacks, kernel-level optimizations, and globally distributed infrastructure capable of processing millions of requests every second.

In this article, we'll move beyond the marketing terms and take a closer look at the low-level request lifecycle, traffic routing, packet processing, and architectural decisions that allow Cloudflare to operate at Internet scale.

---

## 1. Traffic Ingestion: BGP Anycast and Asymmetric Routing

![Cloudflare Edge Reverse Proxy Architecture](/assets/images/posts/appsec/cloudflare-architecture.png)
*Figure 1: Global Anycast routing, edge reverse proxy inspection pipeline (eBPF/XDP, DDoS mitigation, Pingora proxy engine), and secure origin server communication.*



Cloudflare announces its IPv4 and IPv6 prefixes from all of its global data centers simultaneously using **BGP (Border Gateway Protocol) Anycast**. Every edge node advertises the exact same IP addresses.

```
                          [ Internet Core / ISP Routers ]
                                 /        |            \
                                /         |             \
                    [Edge: Cairo]   [Edge: Frankfurt]   [Edge: London]
                      (All advertising the same IP: 104.16.0.1)
```

Anycast routes each user to the *topologically* nearest data center (in BGP terms, not necessarily the geographically closest one). It also raises an obvious question: what happens to a long-lived TCP connection if a route changes mid-session and packets start arriving at a different data center that has no record of the handshake?

In practice this is rare. BGP paths are stable compared with the lifetime of a typical HTTP connection, so connection-breaking route changes affect a tiny fraction of flows, and clients simply reconnect. Cloudflare's published engineering effort focuses on a different, much more frequent problem: **keeping connections alive *inside* a data center** while individual servers are added, drained, or rebooted.

### Inside the Data Center: "Unimog" Layer 4 Load Balancing

Every server in a Cloudflare data center runs **Unimog**, Cloudflare's XDP-based Layer 4 load balancer. Routers spread incoming packets across servers using ECMP; Unimog then decides which server should *actually* handle each connection and forwards the packet there (encapsulated) if it landed on the wrong machine.

Because Unimog uses a consistent-hashing "daisy chain" with a second-chance lookup, packets for an existing connection still reach the server holding that socket even after the load-balancing tables change. This is what lets Cloudflare rebalance load and take servers out of rotation without resetting live connections. Unimog does **not** forward traffic between data centers.

---

## 2. Kernel-Level Packet Processing: XDP, eBPF

Once a packet passes the L4 boundary and hits an individual machine, passing it through the standard Linux network stack would destroy performance. A volumetric DDoS attack would immediately choke the kernel's memory management and lock up the CPU.

To prevent this, Cloudflare processes packets at the lowest possible layer using **XDP (eXpress Data Path)** and **eBPF (Extended Berkeley Packet Filter)**.

```
[ NIC Ring Buffer ] ──> [ XDP Driver Layer (eBPF) ] ──> (Drop L3/L4 DDoS)
                                 │
                    [ Standard Linux Network Stack ]
                                 │
                     [ User-Space Edge Proxy (FL2) ]
```

**The L3/L4 Mitigation Layer:** Before the kernel allocates an `sk_buff` structure, eBPF programs attached at the XDP hook in the NIC driver inspect packet headers. Cloudflare's **L4Drop** system compiles attack signatures (generated automatically by its `dosd` detection daemon) into XDP programs, so volumetric floods, spoofed UDP packets, and malformed SYN floods are dropped *here* using minimal CPU cycles.

---

```mermaid
sequenceDiagram
    autonumber
    actor Client as Visitor Browser
    participant Edge as Cloudflare Anycast Edge (PoP)
    participant WAF as L7 WAF & Bot Mitigation
    participant Cache as Edge Proxy and Cache (FL2)
    actor Origin as Customer Origin Web Server

    Client->>Edge: HTTPS Request (BGP Anycast Nearest PoP)
    Edge->>Edge: L4 DDoS Mitigation (XDP / eBPF Drop)
    Edge->>WAF: TLS Termination & Managed Ruleset Inspection
    alt Malicious Request Detected
        WAF-->>Client: 403 Forbidden / Managed Challenge
    else Clean Request
        WAF->>Cache: Cache Lookup (Static Assets)
        alt Cache Hit
            Cache-->>Client: 200 OK (Served from Edge RAM/SSD)
        else Cache Miss
            Cache->>Origin: TLS Forward to Protected Origin (Authenticated Origin Pull)
            Origin-->>Cache: Upstream Response Stream
            Cache-->>Client: Encrypted Response Delivered to Visitor
        end
    end
```

## 3. The Application Layer: From NGINX to Rust (Pingora & FL2)

Once a valid TCP connection is established and the TLS handshake completes, the raw HTTP/HTTPS bytes must be interpreted. For over a decade, Cloudflare relied on a heavily customized NGINX with LuaJIT business logic.

That stack has been replaced in two steps, both in **Rust**:

* **Pingora** (announced 2022, open-sourced 2024) is a multi-threaded HTTP proxy framework that replaced NGINX for the connections Cloudflare makes *to origin servers* and to the wider Internet. Because worker threads share one connection pool, Pingora reuses far more upstream connections than NGINX's per-process pools did.
* **FL2** (rolled out in 2025) is the rewrite of "FL", the core edge proxy where WAF, caching rules, and other product logic execute. It replaced the NGINX + LuaJIT design with a modular Rust architecture built on Cloudflare's internal Oxy framework.

```
[ User Request ] ──> [ Edge Proxy (FL2, Rust) ]
                            │
            ┌───────────────┴───────────────┐
            ▼                               ▼
    [ WAF / Security Engine ]       [ Quicksilver KV Store ]
    (Ruleset Engine, wirefilter)    (Cache Policies & Config)
```

### Inside the Edge Request Pipeline:

**The Security Engine (WAF execution):** The WAF runs inline in the edge proxy. Rules are written in a Wireshark-like expression language and evaluated by the **Ruleset Engine**, whose matcher (`wirefilter`) is written in Rust and open source. HTTP headers, URIs, and request bodies are matched against managed and custom rulesets before a request is cached or forwarded.

**Global State Sync (Quicksilver):** Cloudflare engineered **Quicksilver**, a low-latency, globally distributed Key-Value store. It replicates configuration changes to every data center within seconds, so the edge proxy can execute cache and routing lookups against a local replica rather than a remote database.

---

## 4. Advanced Cryptographic Architectures: Keyless SSL

When handling HTTPS for enterprise customers, security compliance often prohibits companies from exporting private SSL/TLS keys outside their infrastructure.

Cloudflare solved this with **Keyless SSL**.

```
[ Client ] ──> [ Cloudflare Edge ] ────────────────────> [ Customer Infrastructure ]
                   │ (Performs TLS Handshake)                    │
                   │                                             │
                   └─> [ Cryptographic Session Request ] ─────> [ Keyless Keyserver ]
                       (Signs handshake via private key)
```

During a Keyless SSL TLS handshake, the Cloudflare edge node manages the entire session creation *except* for the step requiring the private key signature. The private key never leaves the customer's premises.

### TLS 1.3 and Zero Round-Trip Time (0-RTT)

Cloudflare supports **TLS 1.3** with optional **0-RTT** session resumption (a per-zone setting). Returning clients can send encrypted HTTP data alongside their first TLS handshake message.

0-RTT ("early") data can be **replayed** by an attacker, so Cloudflare only accepts it for safe requests: `GET` requests (initially only those without query strings), never `POST` or `PUT`. Requests that arrive as early data are marked with the `Cf-0rtt-Unique` header, and an origin can refuse to process them by answering `425 Too Early` ([RFC 8470](https://www.rfc-editor.org/rfc/rfc8470)), which makes the client retry after the full handshake.

---

## 5. Security Implications: The Bypassing Matrix

From an offensive and defensive perspective, understanding Cloudflare's architecture shifts how security posture is evaluated.

```
[ Attack Path A: Through Cloudflare ] ──> (Block/Mitigate) ──> [ Cloudflare Edge ]
                                                                        │
[ Attack Path B: Direct-to-Origin ] ────────────────────────────────────┴──> [ Origin ]
```

### The Direct-to-Origin Vulnerability

Cloudflare is effective only if traffic is forced to route *through* it. If an attacker discovers your origin IP address, they can attack the backend directly, rendering the WAF and DDoS layers useless.

### Hardening the Architecture

To defend against origin exposure:

1. **Cloudflare Tunnel (`cloudflared`):** The strongest option. The origin opens *outbound-only* connections to Cloudflare, so it needs no public inbound ports at all and there is no origin IP to discover.

2. **Authenticated Origin Pulls (AOP):** Configure your origin server to require mutual TLS (mTLS) and reject any connection that doesn't present a Cloudflare client certificate. Prefer a **zone-level or per-hostname certificate you upload**: the global AOP certificate is shared by every Cloudflare customer, so an attacker could route requests to your origin through *their own* Cloudflare zone and still pass the check.

3. **IP Access Control Lists (ACLs):** Drop all incoming traffic on ports 80 and 443 unless the source IP belongs to [Cloudflare's IP ranges](https://www.cloudflare.com/ips/). Like the shared AOP certificate, this proves the traffic came *through Cloudflare*, not through *your* zone, so combine it with one of the options above.

4. **Hunt for leaks of the origin IP:** historical DNS records, mail server (`MX`/SPF) records, TLS certificates indexed by Censys or Shodan, and outbound requests made by the origin itself (webhooks, image fetchers) are the usual ways origin IPs are exposed.

---

## Conclusion

Cloudflare's success comes from rethinking how modern infrastructure should be built, optimized, and secured at scale.

From Anycast routing to kernel-level packet processing with XDP and eBPF, Cloudflare demonstrates how software engineering solves problems that once required specialized hardware. Unimog, Quicksilver, Keyless SSL, and the move from NGINX to Rust (Pingora and FL2) show how distributed systems are evolving to meet Internet demands.

For security professionals, understanding these architectural decisions explains how defensive technologies operate, where weaknesses may exist, and why certain security controls are implemented.

The deeper we understand the systems powering the Internet, the better equipped we become to secure, assess, and improve them.

Thank you for taking the time to read this article.

I hope you found it useful and learned something new.

Until the next article, stay curious and keep learning.

---

## References & Further Reading

1. [Cloudflare Blog — How we built Pingora, the proxy that connects Cloudflare to the Internet (2022)](https://blog.cloudflare.com/how-we-built-pingora-the-proxy-that-connects-cloudflare-to-the-internet/)
2. [Cloudflare Blog — Open sourcing Pingora (2024)](https://blog.cloudflare.com/pingora-open-source)
3. [Cloudflare Blog — Cloudflare just got faster and more secure, powered by Rust (FL2, 2025)](https://blog.cloudflare.com/20-percent-internet-upgrade/)
4. [Cloudflare Blog — Unimog: Cloudflare's edge load balancer](https://blog.cloudflare.com/unimog-cloudflares-edge-load-balancer/)
5. [Cloudflare Blog — L4Drop: XDP DDoS Mitigations](https://blog.cloudflare.com/l4drop-xdp-ebpf-based-ddos-mitigations/)
6. [Cloudflare Blog — Introducing Quicksilver: Configuration Distribution at Internet Scale](https://blog.cloudflare.com/introducing-quicksilver-configuration-distribution-at-internet-scale/)
7. [Cloudflare Engineering — Keyless SSL: The Technical Details](https://blog.cloudflare.com/keyless-ssl-the-nitty-gritty-technical-details)
8. [Cloudflare Blog — Introducing Zero Round Trip Time Resumption (0-RTT)](https://blog.cloudflare.com/introducing-0-rtt/)
9. [RFC 8470 — Using Early Data in HTTP](https://www.rfc-editor.org/rfc/rfc8470)
10. [Cloudflare Docs — Authenticated Origin Pulls (mTLS Configuration)](https://developers.cloudflare.com/ssl/origin-configuration/authenticated-origin-pull)
11. [Cloudflare Docs — Cloudflare Tunnel](https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/)
12. [Cloudflare IP Ranges — Official IPv4 & IPv6 Subnet Lists](https://www.cloudflare.com/ips/)

---

## Let's Connect

Have a question, suggestion, or topic you'd like to discuss? Feel free to reach out or connect:

* [LinkedIn](https://www.linkedin.com/in/3bdo-fathi) · [GitHub](https://github.com/3bdo-fathi) · [Contact Page](/contact-me/)

---

*Author: Abdulrahman M. Fathi (0x3bdo) • Cyber Security Engineer & Penetration Tester*
