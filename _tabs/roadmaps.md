---
icon: fi fi-br-route
order: 3
title: Roadmaps & Resources
permalink: /roadmaps/
hide_stats: true
---

<style>
  .hub-wrap {
    max-width: 960px;
    margin: 0.5rem auto 3.5rem;
  }

  /* ── Header ── */
  .hub-header {
    text-align: center;
    padding-bottom: 1.75rem;
    margin-bottom: 1.75rem;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
  }

  html[data-mode="light"] .hub-header,
  html[data-bs-theme="light"] .hub-header {
    border-bottom-color: rgba(0, 0, 0, 0.08);
  }

  .hub-title {
    font-size: 1.85rem;
    font-weight: 800;
    color: #f0f6fc;
    letter-spacing: -0.025em;
    margin-bottom: 0.45rem;
  }

  html[data-mode="light"] .hub-title,
  html[data-bs-theme="light"] .hub-title {
    color: #0f172a;
  }

  .hub-subtitle {
    font-size: 0.94rem;
    color: #94a3b8;
    max-width: 640px;
    margin: 0 auto 1.1rem;
    line-height: 1.6;
  }

  html[data-mode="light"] .hub-subtitle,
  html[data-bs-theme="light"] .hub-subtitle {
    color: #475569;
  }

  .hub-stats-row {
    display: inline-flex;
    align-items: center;
    gap: 0.75rem;
    font-size: 0.8rem;
    color: #64748b;
    padding: 0.3rem 0.85rem;
    border-radius: 999px;
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.07);
  }

  html[data-mode="light"] .hub-stats-row,
  html[data-bs-theme="light"] .hub-stats-row {
    background: #f1f5f9;
    border-color: #cbd5e1;
    color: #334155;
  }

  /* ── Type Segment Switcher ── */
  .hub-segment-wrap {
    display: flex;
    justify-content: center;
    margin-bottom: 1.25rem;
    overflow-x: auto;
    padding: 0.25rem 0.5rem;
    scrollbar-width: none;
  }

  .hub-segment-wrap::-webkit-scrollbar {
    display: none;
  }

  @media (max-width: 600px) {
    .hub-segment-wrap {
      justify-content: flex-start;
    }
  }

  .hub-segment {
    display: inline-flex;
    padding: 0.25rem;
    border-radius: 10px;
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid rgba(255, 255, 255, 0.09);
    gap: 0.25rem;
    flex-wrap: nowrap;
    white-space: nowrap;
  }

  @media (max-width: 520px) {
    .hub-seg-btn {
      padding: 0.38rem 0.65rem !important;
      font-size: 0.78rem !important;
    }
  }

  html[data-mode="light"] .hub-segment,
  html[data-bs-theme="light"] .hub-segment {
    background: #f1f5f9;
    border-color: #cbd5e1;
  }

  .hub-seg-btn {
    border: none;
    outline: none;
    background: transparent;
    color: #94a3b8;
    padding: 0.45rem 1rem;
    border-radius: 8px;
    font-size: 0.85rem;
    font-weight: 600;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    transition: all 0.18s ease;
  }

  .hub-seg-btn:hover {
    color: #ffffff;
  }

  html[data-mode="light"] .hub-seg-btn {
    color: #64748b;
  }

  html[data-mode="light"] .hub-seg-btn:hover {
    color: #0f172a;
  }

  .hub-seg-btn.active {
    background: #0284c7;
    color: #ffffff !important;
    box-shadow: 0 2px 8px rgba(2, 132, 199, 0.35);
  }

  .hub-seg-count {
    font-size: 0.74rem;
    padding: 0.1rem 0.4rem;
    border-radius: 999px;
    background: rgba(255, 255, 255, 0.16);
    color: inherit;
  }

  /* ── Search Input ── */
  .hub-search-box {
    position: relative;
    margin-bottom: 1rem;
  }

  .hub-search-icon {
    position: absolute;
    left: 1rem;
    top: 50%;
    transform: translateY(-50%);
    color: #64748b;
    font-size: 0.95rem;
    pointer-events: none;
  }

  .hub-search-input {
    width: 100%;
    padding: 0.65rem 2.5rem 0.65rem 2.6rem;
    border-radius: 9px;
    font-size: 0.92rem;
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.1);
    color: #f1f5f9;
    box-sizing: border-box;
    transition: all 0.18s ease;
  }

  .hub-search-input:focus {
    outline: none;
    border-color: #38bdf8;
    background: rgba(255, 255, 255, 0.06);
    box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.15);
  }

  html[data-mode="light"] .hub-search-input,
  html[data-bs-theme="light"] .hub-search-input {
    background: #ffffff;
    border-color: #cbd5e1;
    color: #0f172a;
  }

  html[data-mode="light"] .hub-search-input:focus,
  html[data-bs-theme="light"] .hub-search-input:focus {
    border-color: #0284c7;
    box-shadow: 0 0 0 3px rgba(2, 132, 199, 0.15);
  }

  .hub-search-clear {
    position: absolute;
    right: 0.85rem;
    top: 50%;
    transform: translateY(-50%);
    background: transparent;
    border: none;
    color: #64748b;
    font-size: 1.25rem;
    cursor: pointer;
    line-height: 1;
    padding: 0.2rem 0.4rem;
  }

  .hub-search-clear:hover {
    color: #f1f5f9;
  }

  /* ── Category Filters Scroll ── */
  .hub-cats-scroll {
    display: flex;
    overflow-x: auto;
    gap: 0.4rem;
    padding-bottom: 0.5rem;
    margin-bottom: 1.25rem;
    scrollbar-width: thin;
  }

  .hub-cat-pill {
    white-space: nowrap;
    border: 1px solid rgba(255, 255, 255, 0.08);
    background: rgba(255, 255, 255, 0.02);
    color: #94a3b8;
    font-size: 0.8rem;
    font-weight: 500;
    padding: 0.32rem 0.75rem;
    border-radius: 999px;
    cursor: pointer;
    transition: all 0.15s ease;
    flex-shrink: 0;
  }

  .hub-cat-pill:hover {
    border-color: rgba(255, 255, 255, 0.2);
    color: #f1f5f9;
  }

  html[data-mode="light"] .hub-cat-pill {
    background: #ffffff;
    border-color: #e2e8f0;
    color: #475569;
  }

  html[data-mode="light"] .hub-cat-pill:hover {
    border-color: #0284c7;
    color: #0f172a;
  }

  .hub-cat-pill.active {
    background: rgba(56, 189, 248, 0.12);
    border-color: #38bdf8;
    color: #38bdf8 !important;
    font-weight: 600;
  }

  html[data-mode="light"] .hub-cat-pill.active {
    background: rgba(2, 132, 199, 0.1);
    border-color: #0284c7;
    color: #0284c7 !important;
  }

  /* ── Status Bar ── */
  .hub-status-bar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-size: 0.82rem;
    color: #64748b;
    margin-bottom: 1.25rem;
    padding: 0 0.2rem;
  }

  .hub-reset-btn {
    border: none;
    background: transparent;
    color: #38bdf8;
    font-size: 0.8rem;
    cursor: pointer;
    text-decoration: underline;
    display: none;
  }

  /* ── Cards Grid ── */
  .hub-grid {
    display: grid;
    grid-template-columns: 1fr;
    gap: 0.95rem;
    margin-bottom: 2.5rem;
  }

  @media (min-width: 680px) {
    .hub-grid {
      grid-template-columns: repeat(2, 1fr);
    }
  }

  .hub-card {
    border-radius: 10px;
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.06);
    padding: 1.15rem 1.25rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    transition: transform 0.18s ease, border-color 0.18s ease;
    box-sizing: border-box;
  }

  .hub-card:hover {
    transform: translateY(-2px);
    border-color: rgba(56, 189, 248, 0.35);
  }

  html[data-mode="light"] .hub-card,
  html[data-bs-theme="light"] .hub-card {
    background: #ffffff;
    border-color: #e2e8f0;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.04);
  }

  html[data-mode="light"] .hub-card:hover,
  html[data-bs-theme="light"] .hub-card:hover {
    border-color: #0284c7;
    box-shadow: 0 4px 12px rgba(2, 132, 199, 0.12);
  }

  .hub-card-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.5rem;
    margin-bottom: 0.65rem;
  }

  .hub-type-badge {
    font-size: 0.7rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    padding: 0.15rem 0.5rem;
    border-radius: 5px;
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
  }

  .hub-type-roadmap {
    background: rgba(56, 189, 248, 0.12);
    color: #38bdf8;
    border: 1px solid rgba(56, 189, 248, 0.25);
  }

  .hub-type-resource {
    background: rgba(52, 211, 153, 0.12);
    color: #34d399;
    border: 1px solid rgba(52, 211, 153, 0.25);
  }

  .hub-cat-badge {
    font-size: 0.72rem;
    color: #64748b;
    background: rgba(255, 255, 255, 0.03);
    padding: 0.15rem 0.45rem;
    border-radius: 4px;
  }

  html[data-mode="light"] .hub-cat-badge {
    background: #f1f5f9;
    color: #475569;
  }

  .hub-card-title {
    font-size: 1.02rem;
    font-weight: 700;
    line-height: 1.35;
    margin: 0 0 0.45rem 0;
  }

  .hub-card-title a {
    color: #f1f5f9 !important;
    text-decoration: none !important;
  }

  .hub-card-title a:hover {
    color: #38bdf8 !important;
  }

  html[data-mode="light"] .hub-card-title a {
    color: #0f172a !important;
  }

  html[data-mode="light"] .hub-card-title a:hover {
    color: #0284c7 !important;
  }

  .hub-card-desc {
    font-size: 0.85rem;
    line-height: 1.55;
    color: #94a3b8;
    margin-bottom: 0.85rem;
    flex-grow: 1;
  }

  html[data-mode="light"] .hub-card-desc {
    color: #57606a;
  }

  .hub-card-tags {
    display: flex;
    flex-wrap: wrap;
    gap: 0.35rem;
    margin-bottom: 0.95rem;
  }

  .hub-tag {
    font-size: 0.72rem;
    padding: 0.12rem 0.45rem;
    border-radius: 4px;
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.06);
    color: #8b949e;
  }

  html[data-mode="light"] .hub-tag {
    background: #f8fafc;
    border-color: #e2e8f0;
    color: #64748b;
  }

  .hub-card-footer {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    padding-top: 0.65rem;
    border-top: 1px solid rgba(255, 255, 255, 0.05);
  }

  html[data-mode="light"] .hub-card-footer {
    border-top-color: #f1f5f9;
  }

  .hub-btn {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    padding: 0.38rem 0.85rem;
    border-radius: 6px;
    font-size: 0.8rem;
    font-weight: 600;
    text-decoration: none !important;
    transition: all 0.16s ease;
  }

  .hub-btn-primary {
    background: rgba(56, 189, 248, 0.1);
    color: #38bdf8 !important;
    border: 1px solid rgba(56, 189, 248, 0.25);
  }

  .hub-btn-primary:hover {
    background: #0284c7;
    color: #ffffff !important;
    border-color: #0284c7;
  }

  .hub-btn-subtle {
    background: transparent;
    color: #64748b !important;
    border: 1px solid transparent;
  }

  .hub-btn-subtle:hover {
    color: #f1f5f9 !important;
    border-color: rgba(255, 255, 255, 0.1);
  }

  html[data-mode="light"] .hub-btn-subtle:hover {
    color: #0f172a !important;
    border-color: #cbd5e1;
  }

  /* ── Empty State ── */
  .hub-empty-state {
    text-align: center;
    padding: 3rem 1.5rem;
    background: rgba(255, 255, 255, 0.02);
    border: 1px dashed rgba(255, 255, 255, 0.1);
    border-radius: 10px;
    display: none;
  }

  .hub-empty-icon {
    font-size: 2rem;
    color: #64748b;
    margin-bottom: 0.5rem;
  }

  /* ── Suggestion Box ── */
  .hub-suggest-card {
    border-radius: 9px;
    background: rgba(56, 189, 248, 0.03);
    border: 1px solid rgba(56, 189, 248, 0.15);
    padding: 1.25rem 1.4rem;
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
    gap: 0.85rem;
  }

  @media (min-width: 680px) {
    .hub-suggest-card {
      flex-direction: row;
      justify-content: space-between;
      text-align: left;
    }
  }

  .hub-suggest-text h4 {
    margin: 0 0 0.25rem 0;
    font-size: 0.95rem;
    font-weight: 700;
    color: #f1f5f9;
  }

  html[data-mode="light"] .hub-suggest-text h4 {
    color: #0f172a;
  }

  .hub-suggest-text p {
    margin: 0;
    font-size: 0.82rem;
    color: #64748b;
  }
</style>

<div class="hub-wrap">

  <!-- Header -->
  <header class="hub-header">
    <h1 class="hub-title">Roadmaps &amp; Resources</h1>
    <p class="hub-subtitle">
      A unified directory of structured offensive security roadmaps, attack methodologies, cheatsheets, and verified laboratory walkthroughs.
    </p>
    <div class="hub-stats-row">
      <span><i class="fi fi-br-layers"></i> 51 References</span>
      <span>&bull;</span>
      <span><i class="fi fi-br-route"></i> 21 Roadmaps</span>
      <span>&bull;</span>
      <span><i class="fi fi-br-boxes"></i> 30 Tools &amp; Methodologies</span>
    </div>
  </header>

  <!-- Segment Switcher (All / Roadmaps / Resources) -->
  <div class="hub-segment-wrap">
    <div class="hub-segment" role="tablist">
      <button type="button" class="hub-seg-btn active" data-type="all">
        All References <span class="hub-seg-count" id="count-all">51</span>
      </button>
      <button type="button" class="hub-seg-btn" data-type="roadmap">
        <i class="fi fi-br-route"></i> Roadmaps <span class="hub-seg-count" id="count-rm">21</span>
      </button>
      <button type="button" class="hub-seg-btn" data-type="resource">
        <i class="fi fi-br-boxes"></i> Resources &amp; Tools <span class="hub-seg-count" id="count-res">30</span>
      </button>
    </div>
  </div>

  <!-- Search Box -->
  <div class="hub-search-box">
    <i class="fi fi-br-search hub-search-icon"></i>
    <input type="text" id="hub-search-input" class="hub-search-input" placeholder="Search roadmaps, frameworks, tools, wordlists, commands..." autocomplete="off">
    <button type="button" id="hub-search-clear" class="hub-search-clear" aria-label="Clear search" style="display: none;">&times;</button>
  </div>

  <!-- Category Pills (Horizontal Scroll) -->
  <div class="hub-cats-scroll" id="hub-cats-scroll">
    <button type="button" class="hub-cat-pill active" data-category="all">All Categories</button>
    <button type="button" class="hub-cat-pill" data-category="web">🌐 Web &amp; API</button>
    <button type="button" class="hub-cat-pill" data-category="mobile">📱 Mobile AppSec</button>
    <button type="button" class="hub-cat-pill" data-category="network">🏢 Active Directory &amp; Network</button>
    <button type="button" class="hub-cat-pill" data-category="privesc">⚡ PrivEsc &amp; Post-Exploit</button>
    <button type="button" class="hub-cat-pill" data-category="reverse">⚙️ Reverse Engineering &amp; PWN</button>
    <button type="button" class="hub-cat-pill" data-category="cloud">☁️ Cloud &amp; DevSecOps</button>
    <button type="button" class="hub-cat-pill" data-category="osint">🔍 OSINT &amp; Recon</button>
    <button type="button" class="hub-cat-pill" data-category="defensive">🛡️ DFIR &amp; Blue Team</button>
    <button type="button" class="hub-cat-pill" data-category="foundations">🎯 Foundations</button>
  </div>

  <!-- Meta Status Bar -->
  <div class="hub-status-bar">
    <span>Showing <strong id="hub-visible-count">51</strong> items</span>
    <button type="button" id="hub-reset-btn" class="hub-reset-btn">Reset Filters</button>
  </div>

  <!-- Empty State -->
  <div class="hub-empty-state" id="hub-empty-state">
    <div class="hub-empty-icon"><i class="fi fi-br-search"></i></div>
    <h4>No matching roadmaps or resources found</h4>
    <p style="color: #64748b; font-size: 0.85rem; margin-bottom: 0.75rem;">Try adjusting your search terms or clearing category filters.</p>
    <button type="button" class="hub-btn hub-btn-primary" id="hub-empty-reset">Reset Filters</button>
  </div>

  <!-- Cards Grid -->
  <div class="hub-grid" id="hub-cards-grid">
    <article class="hub-card" data-type="roadmap" data-category="foundations" data-keywords="roadmap.sh cybersecurity engineer career path security operations networking protocols cryptosystem compliance cyber security engineer roadmap community-curated interactive career roadmap covering security architecture, offensive fundamentals, defense-in-depth, identity management, and governance standards.">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-roadmap"><i class="fi fi-br-route"></i> Roadmap</span>
        <span class="hub-cat-badge">Security Foundations</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://roadmap.sh/cyber-security" target="_blank" rel="noopener noreferrer">Cyber Security Engineer Roadmap</a>
      </h3>
      <p class="hub-card-desc">
        Community-curated interactive career roadmap covering security architecture, offensive fundamentals, defense-in-depth, identity management, and governance standards.
      </p>
      
      <div class="hub-card-footer">
        <a href="https://roadmap.sh/cyber-security" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Open Roadmap on roadmap.sh <i class="fi fi-br-arrow-up-right"></i>
        </a>
        
      </div>
    </article>
    <article class="hub-card" data-type="roadmap" data-category="foundations" data-keywords="essentials foundations networking tcp ip linux cli bash windows internals dns osi security cybersecurity essentials roadmap the essential technical bedrock: computer networking (osi model, tcp/ip, dns, routing), linux command line &amp; permission models, windows os architecture, and python scripting.">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-roadmap"><i class="fi fi-br-route"></i> Roadmap</span>
        <span class="hub-cat-badge">Security Foundations</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://fahemsec.com/roadmaps/essentials" target="_blank" rel="noopener noreferrer">Cybersecurity Essentials Roadmap</a>
      </h3>
      <p class="hub-card-desc">
        The essential technical bedrock: Computer networking (OSI model, TCP/IP, DNS, Routing), Linux command line &amp; permission models, Windows OS architecture, and Python scripting.
      </p>
      
      <div class="hub-card-footer">
        <a href="https://fahemsec.com/roadmaps/essentials" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Open Roadmap on FahemSec <i class="fi fi-br-arrow-up-right"></i>
        </a>
        
      </div>
    </article>
    <article class="hub-card" data-type="roadmap" data-category="mobile" data-keywords="android security mobile penetration testing apk reversing smali frida hooking binder ipc masvs apktool jadx android security roadmap comprehensive pathway for android os internals, apk reverse engineering (smali &amp; jadx), binder ipc subsystem, deep link hijacking, frida dynamic hooking, and owasp masvs.">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-roadmap"><i class="fi fi-br-route"></i> Roadmap</span>
        <span class="hub-cat-badge">Mobile AppSec</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://fahemsec.com/roadmaps/android-security" target="_blank" rel="noopener noreferrer">Android Security Roadmap</a>
      </h3>
      <p class="hub-card-desc">
        Comprehensive pathway for Android OS internals, APK reverse engineering (Smali &amp; Jadx), Binder IPC subsystem, Deep Link hijacking, Frida dynamic hooking, and OWASP MASVS.
      </p>
      
      <div class="hub-card-footer">
        <a href="https://fahemsec.com/roadmaps/android-security" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Open Roadmap on FahemSec <i class="fi fi-br-arrow-up-right"></i>
        </a>
        
      </div>
    </article>
    <article class="hub-card" data-type="roadmap" data-category="network" data-keywords="active directory kerberos bloodhound mimikatz kerberoasting pass the ticket ad cs domain admin lateral movement active directory pentesting roadmap systematic mastery of enterprise windows environments: kerberos protocol internals (kerberoasting, as-rep roasting, delegation), bloodhound graph analysis, ad cs certificate abuse, and domain compromise.">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-roadmap"><i class="fi fi-br-route"></i> Roadmap</span>
        <span class="hub-cat-badge">Active Directory &amp; Network</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://fahemsec.com/roadmaps/active-directory" target="_blank" rel="noopener noreferrer">Active Directory Pentesting Roadmap</a>
      </h3>
      <p class="hub-card-desc">
        Systematic mastery of enterprise Windows environments: Kerberos protocol internals (Kerberoasting, AS-REP Roasting, Delegation), BloodHound graph analysis, AD CS certificate abuse, and Domain compromise.
      </p>
      
      <div class="hub-card-footer">
        <a href="https://fahemsec.com/roadmaps/active-directory" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Open Roadmap on FahemSec <i class="fi fi-br-arrow-up-right"></i>
        </a>
        
      </div>
    </article>
    <article class="hub-card" data-type="roadmap" data-category="network" data-keywords="hack the box htb academy cpts certified penetration testing specialist active directory privilege escalation web attacks command injection file transfers footprinting flags writeups htb cpts labs: complete 41-module solutions the definitive 41-part technical field guide covering the entire hack the box certified penetration testing specialist (cpts) and web exploitation syllabus: getting started, file transfers, web recon, footprinting, linux/windows privilege escalation, login brute forcing, broken authentication, command injections, file inclusion (lfi/rfi), attacking common services &amp; applications, active directory attacks, enterprise pivoting, web proxies, shells &amp; payloads, sqli fundamentals &amp; sqlmap, password attacks, server-side attacks, api exploitation, metasploit, crackmapexec, linux/windows x86 buffer overflows, wordpress cms hacking, file uploads, xss, web fuzzing, wsdl/soap attacks, and complete 802.11 / wep / wps wireless penetration testing. includes 700+ verified lab flags, exploit commands, and 3,600+ lab screenshots.">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-roadmap"><i class="fi fi-br-route"></i> Roadmap</span>
        <span class="hub-cat-badge">Active Directory &amp; Network</span>
      </div>
      <h3 class="hub-card-title">
        <a href="/posts/htb-academy-part-1-getting-started/">HTB CPTS Labs: Complete 41-Module Solutions</a>
      </h3>
      <p class="hub-card-desc">
        The definitive 41-part technical field guide covering the entire Hack The Box Certified Penetration Testing Specialist (CPTS) and Web Exploitation syllabus: Getting Started, File Transfers, Web Recon, Footprinting, Linux/Windows Privilege Escalation, Login Brute Forcing, Broken Authentication, Command Injections, File Inclusion (LFI/RFI), Attacking Common Services &amp; Applications, Active Directory Attacks, Enterprise Pivoting, Web Proxies, Shells &amp; Payloads, SQLi Fundamentals &amp; SQLMap, Password Attacks, Server-Side Attacks, API Exploitation, Metasploit, CrackMapExec, Linux/Windows x86 Buffer Overflows, WordPress CMS Hacking, File Uploads, XSS, Web Fuzzing, WSDL/SOAP Attacks, and Complete 802.11 / WEP / WPS Wireless Penetration Testing. Includes 700+ verified lab flags, exploit commands, and 3,600+ lab screenshots.
      </p>
      
      <div class="hub-card-footer">
        <a href="/posts/htb-academy-part-1-getting-started/" class="hub-btn hub-btn-primary">
          Explore 41-Part HTB Academy Guide <i class="fi fi-br-arrow-right"></i>
        </a>
        
      </div>
    </article>
    <article class="hub-card" data-type="roadmap" data-category="network" data-keywords="ecppt ine certified professional penetration tester x86 assembly buffer overflow active directory pivoting c2 web pentesting client side powershell privilege escalation ecppt penetration testing masterclass an exhaustive, 10-part hands-on guide covering the entire ecppt syllabus: x86 assembly, stack-based &amp; seh buffer overflows, network attacks, active directory kerberos exploitation, privilege escalation, multi-tier pivoting (ligolo-ng), c2 infrastructure, web attacks, client-side weaponization, and powershell amsi evasion.">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-roadmap"><i class="fi fi-br-route"></i> Roadmap</span>
        <span class="hub-cat-badge">Active Directory &amp; Network</span>
      </div>
      <h3 class="hub-card-title">
        <a href="/posts/ecppt-v3-part-1-system-security-x86-assembly/">eCPPT Penetration Testing Masterclass</a>
      </h3>
      <p class="hub-card-desc">
        An exhaustive, 10-part hands-on guide covering the entire eCPPT syllabus: x86 assembly, stack-based &amp; SEH buffer overflows, network attacks, Active Directory Kerberos exploitation, privilege escalation, multi-tier pivoting (Ligolo-ng), C2 infrastructure, web attacks, client-side weaponization, and PowerShell AMSI evasion.
      </p>
      
      <div class="hub-card-footer">
        <a href="/posts/ecppt-v3-part-1-system-security-x86-assembly/" class="hub-btn hub-btn-primary">
          Explore 10-Part eCPPT Guide <i class="fi fi-br-arrow-right"></i>
        </a>
        
      </div>
    </article>
    <article class="hub-card" data-type="roadmap" data-category="reverse" data-keywords="reverse engineering x86 x64 arm assembly ida pro ghidra windbg x64dbg kernel rootkits deobfuscation pe elf reverse engineering roadmap low-level binary analysis mastery: x86/x64 and arm assembly, calling conventions, pe/elf executable headers, ida pro and ghidra workflows, windbg kernel debugging, and rootkit internals.">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-roadmap"><i class="fi fi-br-route"></i> Roadmap</span>
        <span class="hub-cat-badge">Reverse Engineering &amp; PWN</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://fahemsec.com/roadmaps/reverse-engineering" target="_blank" rel="noopener noreferrer">Reverse Engineering Roadmap</a>
      </h3>
      <p class="hub-card-desc">
        Low-level binary analysis mastery: x86/x64 and ARM assembly, calling conventions, PE/ELF executable headers, IDA Pro and Ghidra workflows, WinDbg kernel debugging, and rootkit internals.
      </p>
      
      <div class="hub-card-footer">
        <a href="https://fahemsec.com/roadmaps/reverse-engineering" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Open Roadmap on FahemSec <i class="fi fi-br-arrow-up-right"></i>
        </a>
        
      </div>
    </article>
    <article class="hub-card" data-type="roadmap" data-category="web" data-keywords="hossam shady red nexus methodology bug bounty web pentest reconnaissance attack surface subdomain enumeration nuclei injection idor race conditions graphql red nexus: bug bounty &amp; web pentest methodology interactive full-spectrum offensive testing methodology covering 8 modular phases: reconnaissance &amp; attack surface, authentication &amp; ato, server-side injections, business logic &amp; idor, client-side vectors, tech stack exploitation, and cloud storage audits.">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-roadmap"><i class="fi fi-br-route"></i> Roadmap</span>
        <span class="hub-cat-badge">Web &amp; API Security</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://rednexus.academy/ar/methodology" target="_blank" rel="noopener noreferrer">Red Nexus: Bug Bounty &amp; Web Pentest Methodology</a>
      </h3>
      <p class="hub-card-desc">
        Architected by Hossam Shady (Red Nexus Academy). An interactive 8-phase offensive methodology: Reconnaissance &amp; Attack Surface, Authentication &amp; ATO, Server-Side Injections, Business Logic &amp; IDOR, Client-Side vectors, Tech Stack Exploitation, and Cloud Storage audits.
      </p>
      <div class="hub-card-tags">
        <span class="hub-tag">Hossam Shady</span>
        <span class="hub-tag">Red Nexus</span>
        <span class="hub-tag">Bug Bounty</span>
      </div>
      <div class="hub-card-footer">
        <a href="https://rednexus.academy/ar/methodology" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Explore Methodology <i class="fi fi-br-arrow-up-right"></i>
        </a>
        <a href="https://www.linkedin.com/in/hossam-shady-123330193/" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-subtle">
          <i class="fab fa-linkedin"></i> Hossam Shady
        </a>
      </div>
    </article>
    <article class="hub-card" data-type="roadmap" data-category="web" data-keywords="web security owasp top 10 burp suite sqli xss ssrf csrf idor auth bypass api testing web security roadmap web application penetration testing: http protocol mechanics, owasp top 10 vulnerabilities, burp suite mastery, sql injection, xss, ssrf, authorization bypass, and business logic flaws.">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-roadmap"><i class="fi fi-br-route"></i> Roadmap</span>
        <span class="hub-cat-badge">Web &amp; API Security</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://fahemsec.com/roadmaps/web-security" target="_blank" rel="noopener noreferrer">Web Security Roadmap</a>
      </h3>
      <p class="hub-card-desc">
        Web application penetration testing: HTTP protocol mechanics, OWASP Top 10 vulnerabilities, Burp Suite mastery, SQL injection, XSS, SSRF, authorization bypass, and business logic flaws.
      </p>
      
      <div class="hub-card-footer">
        <a href="https://fahemsec.com/roadmaps/web-security" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Open Roadmap on FahemSec <i class="fi fi-br-arrow-up-right"></i>
        </a>
        
      </div>
    </article>
    <article class="hub-card" data-type="roadmap" data-category="cloud" data-keywords="cloud security pentesting aws azure gcp iam privilege escalation s3 bucket misconfigurations serverless container security cloud pentesting roadmap offensive cloud engineering across aws, azure, and google cloud platform: iam privilege escalation paths, cloud storage misconfigurations, serverless function security, and posture assessment.">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-roadmap"><i class="fi fi-br-route"></i> Roadmap</span>
        <span class="hub-cat-badge">Cloud &amp; DevSecOps</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://fahemsec.com/roadmaps/cloud-security" target="_blank" rel="noopener noreferrer">Cloud Pentesting Roadmap</a>
      </h3>
      <p class="hub-card-desc">
        Offensive cloud engineering across AWS, Azure, and Google Cloud Platform: IAM privilege escalation paths, cloud storage misconfigurations, serverless function security, and posture assessment.
      </p>
      
      <div class="hub-card-footer">
        <a href="https://fahemsec.com/roadmaps/cloud-security" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Open Roadmap on FahemSec <i class="fi fi-br-arrow-up-right"></i>
        </a>
        
      </div>
    </article>
    <article class="hub-card" data-type="roadmap" data-category="cloud" data-keywords="devsecops roadmap.sh sast dast iast rasp sca ci cd pipeline security docker kubernetes secrets scanning devsecops &amp; pipeline security roadmap integrating security into continuous integration and delivery: sast, dast, sca dependency scanning, container image hardening (docker/kubernetes), and infrastructure as code (iac) checks.">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-roadmap"><i class="fi fi-br-route"></i> Roadmap</span>
        <span class="hub-cat-badge">Cloud &amp; DevSecOps</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://roadmap.sh/devops" target="_blank" rel="noopener noreferrer">DevSecOps &amp; Pipeline Security Roadmap</a>
      </h3>
      <p class="hub-card-desc">
        Integrating security into continuous integration and delivery: SAST, DAST, SCA dependency scanning, container image hardening (Docker/Kubernetes), and infrastructure as code (IaC) checks.
      </p>
      
      <div class="hub-card-footer">
        <a href="https://roadmap.sh/devops" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Open Roadmap on roadmap.sh <i class="fi fi-br-arrow-up-right"></i>
        </a>
        
      </div>
    </article>
    <article class="hub-card" data-type="roadmap" data-category="defensive" data-keywords="incident response dfir digital forensics memory forensics volatility event logs threat hunting blue team incident response &amp; dfir roadmap defensive security operations and forensic methodology: adversary tactics analysis, evidence acquisition, memory analysis (volatility), event log timeline correlation, and enterprise containment.">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-roadmap"><i class="fi fi-br-route"></i> Roadmap</span>
        <span class="hub-cat-badge">DFIR &amp; Blue Team</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://fahemsec.com/roadmaps/incident-response" target="_blank" rel="noopener noreferrer">Incident Response &amp; DFIR Roadmap</a>
      </h3>
      <p class="hub-card-desc">
        Defensive security operations and forensic methodology: adversary tactics analysis, evidence acquisition, memory analysis (Volatility), event log timeline correlation, and enterprise containment.
      </p>
      
      <div class="hub-card-footer">
        <a href="https://fahemsec.com/roadmaps/incident-response" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Open Roadmap on FahemSec <i class="fi fi-br-arrow-up-right"></i>
        </a>
        
      </div>
    </article>
    <article class="hub-card" data-type="roadmap" data-category="foundations" data-keywords="cryptography aes rsa ecc hashing tls certificates math padding oracle public key cryptanalysis applied cryptography roadmap mathematical foundations and practical security applications of modern cryptography: symmetric block ciphers (aes), asymmetric key exchange (rsa, ecc), hashing algorithms, and tls protocols.">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-roadmap"><i class="fi fi-br-route"></i> Roadmap</span>
        <span class="hub-cat-badge">Security Foundations</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://fahemsec.com/roadmaps/cryptography" target="_blank" rel="noopener noreferrer">Applied Cryptography Roadmap</a>
      </h3>
      <p class="hub-card-desc">
        Mathematical foundations and practical security applications of modern cryptography: symmetric block ciphers (AES), asymmetric key exchange (RSA, ECC), hashing algorithms, and TLS protocols.
      </p>
      
      <div class="hub-card-footer">
        <a href="https://fahemsec.com/roadmaps/cryptography" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Open Roadmap on FahemSec <i class="fi fi-br-arrow-up-right"></i>
        </a>
        
      </div>
    </article>
    <article class="hub-card" data-type="roadmap" data-category="foundations" data-keywords="desktop application pentesting thick client dll search hijacking named pipes local memory tampering net c++ desktop app pentesting roadmap thick client application security: dll search-order hijacking, insecure ipc and named pipes, local memory tampering, reverse engineering .net/c++ desktop software, and privilege escalation.">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-roadmap"><i class="fi fi-br-route"></i> Roadmap</span>
        <span class="hub-cat-badge">Security Foundations</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://fahemsec.com/roadmaps/desktop-app-pentesting" target="_blank" rel="noopener noreferrer">Desktop App Pentesting Roadmap</a>
      </h3>
      <p class="hub-card-desc">
        Thick client application security: DLL search-order hijacking, insecure IPC and named pipes, local memory tampering, reverse engineering .NET/C++ desktop software, and privilege escalation.
      </p>
      
      <div class="hub-card-footer">
        <a href="https://fahemsec.com/roadmaps/desktop-app-pentesting" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Open Roadmap on FahemSec <i class="fi fi-br-arrow-up-right"></i>
        </a>
        
      </div>
    </article>
    <article class="hub-card" data-type="roadmap" data-category="mobile" data-keywords="owasp masvs mastg mobile appsec verification guide android ios testing standards owasp masvs &amp; mastg standards the authoritative industry standard for mobile app security verification (masvs) and comprehensive technical testing guide (mastg) covering android and ios platforms.">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-roadmap"><i class="fi fi-br-route"></i> Roadmap</span>
        <span class="hub-cat-badge">Mobile AppSec</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://mas.owasp.org/" target="_blank" rel="noopener noreferrer">OWASP MASVS &amp; MASTG Standards</a>
      </h3>
      <p class="hub-card-desc">
        The authoritative industry standard for mobile app security verification (MASVS) and comprehensive technical testing guide (MASTG) covering Android and iOS platforms.
      </p>
      
      <div class="hub-card-footer">
        <a href="https://mas.owasp.org/" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Open Guide on mas.owasp.org <i class="fi fi-br-arrow-up-right"></i>
        </a>
        
      </div>
    </article>
    <article class="hub-card" data-type="roadmap" data-category="mobile" data-keywords="ios security mobile pentesting jailbreak frida objection swift objective c keychain mach o secure enclave ios security &amp; reversing roadmap apple mobile platform security: mach-o binary dissection, objective-c/swift runtime manipulation, jailbreak mechanics, frida instrumentation, keychain storage, and secure enclave boundaries.">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-roadmap"><i class="fi fi-br-route"></i> Roadmap</span>
        <span class="hub-cat-badge">Mobile AppSec</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://fahemsec.com/roadmaps/ios-pentesting" target="_blank" rel="noopener noreferrer">iOS Security &amp; Reversing Roadmap</a>
      </h3>
      <p class="hub-card-desc">
        Apple mobile platform security: Mach-O binary dissection, Objective-C/Swift runtime manipulation, jailbreak mechanics, Frida instrumentation, Keychain storage, and Secure Enclave boundaries.
      </p>
      
      <div class="hub-card-footer">
        <a href="https://fahemsec.com/roadmaps/ios-pentesting" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Open Roadmap on FahemSec <i class="fi fi-br-arrow-up-right"></i>
        </a>
        
      </div>
    </article>
    <article class="hub-card" data-type="roadmap" data-category="network" data-keywords="network pentesting nmap wireshark port scanning vulnerability assessment pivoting lateral movement metasploit network pentesting roadmap internal and perimeter network assessment: host enumeration, port scanning with nmap, service vulnerability analysis, automated exploitation, pivoting techniques, and post-exploitation.">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-roadmap"><i class="fi fi-br-route"></i> Roadmap</span>
        <span class="hub-cat-badge">Active Directory &amp; Network</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://fahemsec.com/roadmaps/network-pentesting" target="_blank" rel="noopener noreferrer">Network Pentesting Roadmap</a>
      </h3>
      <p class="hub-card-desc">
        Internal and perimeter network assessment: host enumeration, port scanning with Nmap, service vulnerability analysis, automated exploitation, pivoting techniques, and post-exploitation.
      </p>
      
      <div class="hub-card-footer">
        <a href="https://fahemsec.com/roadmaps/network-pentesting" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Open Roadmap on FahemSec <i class="fi fi-br-arrow-up-right"></i>
        </a>
        
      </div>
    </article>
    <article class="hub-card" data-type="roadmap" data-category="osint" data-keywords="osint open source intelligence reconnaissance shodan dorking digital footprints metadata profiling attribution osint &amp; intelligence roadmap open source intelligence techniques: gathering and analyzing publicly available data, advanced search engine operators, shodan network intelligence, metadata extraction, and threat attribution.">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-roadmap"><i class="fi fi-br-route"></i> Roadmap</span>
        <span class="hub-cat-badge">OSINT &amp; Intelligence</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://fahemsec.com/roadmaps/osint" target="_blank" rel="noopener noreferrer">OSINT &amp; Intelligence Roadmap</a>
      </h3>
      <p class="hub-card-desc">
        Open Source Intelligence techniques: gathering and analyzing publicly available data, advanced search engine operators, Shodan network intelligence, metadata extraction, and threat attribution.
      </p>
      
      <div class="hub-card-footer">
        <a href="https://fahemsec.com/roadmaps/osint" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Open Roadmap on FahemSec <i class="fi fi-br-arrow-up-right"></i>
        </a>
        
      </div>
    </article>
    <article class="hub-card" data-type="roadmap" data-category="osint" data-keywords="osint framework tools matrix intel techniques domain ip geolocation social records darknet osint framework knowledge base an exhaustive web-based taxonomy linking to open source intelligence resources, categorizing tools for username search, domain resolution, email verification, darknet, and geolocation.">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-roadmap"><i class="fi fi-br-route"></i> Roadmap</span>
        <span class="hub-cat-badge">OSINT &amp; Intelligence</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://osintframework.com/" target="_blank" rel="noopener noreferrer">OSINT Framework Knowledge Base</a>
      </h3>
      <p class="hub-card-desc">
        An exhaustive web-based taxonomy linking to open source intelligence resources, categorizing tools for username search, domain resolution, email verification, darknet, and geolocation.
      </p>
      
      <div class="hub-card-footer">
        <a href="https://osintframework.com/" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Open OSINT Framework <i class="fi fi-br-arrow-up-right"></i>
        </a>
        
      </div>
    </article>
    <article class="hub-card" data-type="roadmap" data-category="reverse" data-keywords="binary exploitation pwn buffer overflow rop return oriented programming shellcoding gdb pwntools aslr dep binary exploitation (pwn) roadmap foundations of user-space exploit development: memory allocation mechanics, stack buffer overflows, rop gadget chaining, shellcoding, format string flaws, and modern mitigation bypasses.">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-roadmap"><i class="fi fi-br-route"></i> Roadmap</span>
        <span class="hub-cat-badge">Reverse Engineering &amp; PWN</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://fahemsec.com/roadmaps/exploitation" target="_blank" rel="noopener noreferrer">Binary Exploitation (PWN) Roadmap</a>
      </h3>
      <p class="hub-card-desc">
        Foundations of user-space exploit development: memory allocation mechanics, stack buffer overflows, ROP gadget chaining, shellcoding, format string flaws, and modern mitigation bypasses.
      </p>
      
      <div class="hub-card-footer">
        <a href="https://fahemsec.com/roadmaps/exploitation" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Open Roadmap on FahemSec <i class="fi fi-br-arrow-up-right"></i>
        </a>
        
      </div>
    </article>
    <article class="hub-card" data-type="roadmap" data-category="web" data-keywords="owasp web api top 10 standard appsec vulnerabilities broken access control injection security misconfiguration owasp web &amp; api security standards the global consensus standard on the most critical security risks for web applications and modern api architectures, complete with risk models and mitigation controls.">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-roadmap"><i class="fi fi-br-route"></i> Roadmap</span>
        <span class="hub-cat-badge">Web &amp; API Security</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://owasp.org/www-project-top-ten/" target="_blank" rel="noopener noreferrer">OWASP Web &amp; API Security Standards</a>
      </h3>
      <p class="hub-card-desc">
        The global consensus standard on the most critical security risks for web applications and modern API architectures, complete with risk models and mitigation controls.
      </p>
      
      <div class="hub-card-footer">
        <a href="https://owasp.org/www-project-top-ten/" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Open Standards on OWASP.org <i class="fi fi-br-arrow-up-right"></i>
        </a>
        
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="cloud" data-keywords="cloudfox bishop fox aws azure attack paths situational awareness iam privilege escalation enumeration cloudfox: situational awareness for cloud testers ">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">Cloud &amp; DevSecOps</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://github.com/BishopFox/cloudfox" target="_blank" rel="noopener noreferrer">CloudFox: Situational Awareness for Cloud Testers</a>
      </h3>
      <p class="hub-card-desc">
        
      </p>
      <div class="hub-card-tags"><span class="hub-tag">Cloud CLI</span><span class="hub-tag">CloudFox</span><span class="hub-tag">Bishop Fox</span></div>
      <div class="hub-card-footer">
        <a href="https://github.com/BishopFox/cloudfox" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          CloudFox: Situational Awareness for Cloud Testers <i class="fi fi-br-arrow-up-right"></i>
        </a>
        <a href="https://bishopfox.com" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-subtle">Bishop Fox</a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="cloud" data-keywords="hacking the cloud aws azure gcp cloud security iam escalation s3 bucket metadata service imds serverless lambda hacking the cloud (encyclopedia) ">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">Cloud &amp; DevSecOps</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://hackingthe.cloud/" target="_blank" rel="noopener noreferrer">Hacking the Cloud (Encyclopedia)</a>
      </h3>
      <p class="hub-card-desc">
        
      </p>
      <div class="hub-card-tags"><span class="hub-tag">Cloud Pentest</span><span class="hub-tag">Cloud Security</span><span class="hub-tag">AWS Pentest</span></div>
      <div class="hub-card-footer">
        <a href="https://hackingthe.cloud/" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Hacking the Cloud (Encyclopedia) <i class="fi fi-br-arrow-up-right"></i>
        </a>
        <a href="https://twitter.com/Frichette_n" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-subtle">Nick Frichette &amp; Community</a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="cloud" data-keywords="scoutsuite ncc group multi cloud auditing compliance aws azure gcp alibaba cloud security posture scoutsuite: multi-cloud security auditing ">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">Cloud &amp; DevSecOps</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://github.com/nccgroup/ScoutSuite" target="_blank" rel="noopener noreferrer">ScoutSuite: Multi-Cloud Security Auditing</a>
      </h3>
      <p class="hub-card-desc">
        
      </p>
      <div class="hub-card-tags"><span class="hub-tag">Posture Audit</span><span class="hub-tag">ScoutSuite</span><span class="hub-tag">NCC Group</span></div>
      <div class="hub-card-footer">
        <a href="https://github.com/nccgroup/ScoutSuite" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          ScoutSuite: Multi-Cloud Security Auditing <i class="fi fi-br-arrow-up-right"></i>
        </a>
        <a href="https://nccgroup.com" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-subtle">NCC Group</a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="foundations" data-keywords="0x7orvs tarek mostafa malware analysis reverse engineering threat intelligence ransomware nightspire akira triage ida x64dbg 0x70rvs research blog (tarek mostafa) ">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">Security Foundations</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://7orvs.github.io/" target="_blank" rel="noopener noreferrer">0x70RVS Research Blog (Tarek Mostafa)</a>
      </h3>
      <p class="hub-card-desc">
        
      </p>
      <div class="hub-card-tags"><span class="hub-tag">Threat Intel</span><span class="hub-tag">Malware Analysis</span><span class="hub-tag">Reverse Engineering</span></div>
      <div class="hub-card-footer">
        <a href="https://7orvs.github.io/" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          0x70RVS Research Blog (Tarek Mostafa) <i class="fi fi-br-arrow-up-right"></i>
        </a>
        <a href="https://www.linkedin.com/in/tarek-mostafa-277b911a4/" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-subtle">Tarek Mostafa (@0x7ORVS)</a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="foundations" data-keywords="owasp api security top 10 bola bfla mass assignment ssrf broken auth rest graphql swagger owasp api security top 10 ">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">Security Foundations</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://owasp.org/www-project-api-security/" target="_blank" rel="noopener noreferrer">OWASP API Security Top 10</a>
      </h3>
      <p class="hub-card-desc">
        
      </p>
      <div class="hub-card-tags"><span class="hub-tag">API Security</span><span class="hub-tag">API Top 10</span><span class="hub-tag">BOLA / IDOR</span></div>
      <div class="hub-card-footer">
        <a href="https://owasp.org/www-project-api-security/" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          OWASP API Security Top 10 <i class="fi fi-br-arrow-up-right"></i>
        </a>
        <a href="https://owasp.org" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-subtle">OWASP API Project</a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="mobile" data-keywords="awesome android security ashishb vulnerable apps decompilers smali jadx apktool dex2jar android internals awesome android security collection ">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">Mobile AppSec</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://github.com/ashishb/android-security-awesome" target="_blank" rel="noopener noreferrer">Awesome Android Security Collection</a>
      </h3>
      <p class="hub-card-desc">
        
      </p>
      <div class="hub-card-tags"><span class="hub-tag">Collection</span><span class="hub-tag">Awesome Android</span><span class="hub-tag">JADX / APKTool</span></div>
      <div class="hub-card-footer">
        <a href="https://github.com/ashishb/android-security-awesome" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Awesome Android Security Collection <i class="fi fi-br-arrow-up-right"></i>
        </a>
        <a href="https://github.com/ashishb" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-subtle">Ashish Bhatia &amp; Contributors</a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="mobile" data-keywords="frida dynamic instrumentation code hooking tls pinning bypass memory tampering android ios runtime frida: dynamic code instrumentation toolkit ">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">Mobile AppSec</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://frida.re/" target="_blank" rel="noopener noreferrer">Frida: Dynamic Code Instrumentation Toolkit</a>
      </h3>
      <p class="hub-card-desc">
        
      </p>
      <div class="hub-card-tags"><span class="hub-tag">Dynamic Hooking</span><span class="hub-tag">Frida</span><span class="hub-tag">TLS Pinning</span></div>
      <div class="hub-card-footer">
        <a href="https://frida.re/" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Frida: Dynamic Code Instrumentation Toolkit <i class="fi fi-br-arrow-up-right"></i>
        </a>
        <a href="https://twitter.com/oleavr" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-subtle">Ole André V. Ravnås &amp; Contributors</a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="mobile" data-keywords="mobsf mobile security framework automated static dynamic analysis android apk ios ipa permissions secrets mobsf: mobile security framework ">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">Mobile AppSec</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://github.com/MobSF/Mobile-Security-Framework-MobSF" target="_blank" rel="noopener noreferrer">MobSF: Mobile Security Framework</a>
      </h3>
      <p class="hub-card-desc">
        
      </p>
      <div class="hub-card-tags"><span class="hub-tag">Automation</span><span class="hub-tag">MobSF</span><span class="hub-tag">Static Analysis</span></div>
      <div class="hub-card-footer">
        <a href="https://github.com/MobSF/Mobile-Security-Framework-MobSF" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          MobSF: Mobile Security Framework <i class="fi fi-br-arrow-up-right"></i>
        </a>
        <a href="https://github.com/ajinabraham" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-subtle">Ajin Abraham &amp; Contributors</a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="mobile" data-keywords="objection sensepost mobile exploration runtime frida keystore keychain ssl pinning jailbreak root detection objection: runtime mobile exploration ">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">Mobile AppSec</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://github.com/sensepost/objection" target="_blank" rel="noopener noreferrer">Objection: Runtime Mobile Exploration</a>
      </h3>
      <p class="hub-card-desc">
        
      </p>
      <div class="hub-card-tags"><span class="hub-tag">CLI Toolkit</span><span class="hub-tag">Objection</span><span class="hub-tag">Root Bypass</span></div>
      <div class="hub-card-footer">
        <a href="https://github.com/sensepost/objection" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Objection: Runtime Mobile Exploration <i class="fi fi-br-arrow-up-right"></i>
        </a>
        <a href="https://sensepost.com" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-subtle">SensePost</a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="mobile" data-keywords="droidhunter hexsecteam android security assessment framework adb device management apk analysis network checks vulnerability scanning remote control tools">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">Mobile AppSec</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://github.com/hexsecteam/DroidHunter" target="_blank" rel="noopener noreferrer">DroidHunter: Android Security Assessment Framework</a>
      </h3>
      <p class="hub-card-desc">
        A versatile CLI-based Android security assessment framework featuring ADB device management, static and dynamic APK analysis, network checks, vulnerability scanning, and remote diagnostics.
      </p>
      <div class="hub-card-tags">
        <span class="hub-tag">Android Pentest</span>
        <span class="hub-tag">ADB Management</span>
        <span class="hub-tag">APK Scanner</span>
      </div>
      <div class="hub-card-footer">
        <a href="https://github.com/hexsecteam/DroidHunter" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          View on GitHub <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="mobile" data-keywords="selimdroid selimwdev automated android dynamic security scanner runtime auditing mobile pentest apk instrumentation">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">Mobile AppSec</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://github.com/selimwdev/SelimDroid" target="_blank" rel="noopener noreferrer">SelimDroid: Automated Android Dynamic Scanner</a>
      </h3>
      <p class="hub-card-desc">
        An automated Android dynamic security scanner built for runtime vulnerability analysis, component exploitation checks, and streamlined mobile application auditing.
      </p>
      <div class="hub-card-tags">
        <span class="hub-tag">Dynamic Analysis</span>
        <span class="hub-tag">Android Scanner</span>
        <span class="hub-tag">Automation</span>
      </div>
      <div class="hub-card-footer">
        <a href="https://github.com/selimwdev/SelimDroid" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          View on GitHub <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="network" data-keywords="bloodhound sharphound specterops active directory attack path graph theory domain admin lateral movement bloodhound community edition (specterops) ">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">Active Directory &amp; Network</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://github.com/SpecterOps/BloodHound" target="_blank" rel="noopener noreferrer">BloodHound Community Edition (SpecterOps)</a>
      </h3>
      <p class="hub-card-desc">
        
      </p>
      <div class="hub-card-tags"><span class="hub-tag">AD Graph Analysis</span><span class="hub-tag">BloodHound</span><span class="hub-tag">SharpHound</span></div>
      <div class="hub-card-footer">
        <a href="https://github.com/SpecterOps/BloodHound" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          BloodHound Community Edition (SpecterOps) <i class="fi fi-br-arrow-up-right"></i>
        </a>
        <a href="https://specterops.io" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-subtle">SpecterOps</a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="network" data-keywords="ad cs active directory certificate services specterops certified pre-owned esc1 esc8 esc13 pki certification authority certified pre-owned: ad cs exploitation whitepaper ">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">Active Directory &amp; Network</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://specterops.io/wp-content/uploads/sites/3/2022/06/Certified_Pre-Owned.pdf" target="_blank" rel="noopener noreferrer">Certified Pre-Owned: AD CS Exploitation Whitepaper</a>
      </h3>
      <p class="hub-card-desc">
        
      </p>
      <div class="hub-card-tags"><span class="hub-tag">Research</span><span class="hub-tag">AD CS</span><span class="hub-tag">ESC1-ESC8</span></div>
      <div class="hub-card-footer">
        <a href="https://specterops.io/wp-content/uploads/sites/3/2022/06/Certified_Pre-Owned.pdf" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Certified Pre-Owned: AD CS Exploitation Whitepaper <i class="fi fi-br-arrow-up-right"></i>
        </a>
        <a href="https://specterops.io" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-subtle">Will Schroeder &amp; Lee Christensen</a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="network" data-keywords="ligolo-ng tunneling pivoting tun interface lateral movement proxy socks5 multi-homed internal networks ligolo-ng: advanced pivoting &amp; tunneling ">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">Active Directory &amp; Network</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://github.com/nicocha30/ligolo-ng" target="_blank" rel="noopener noreferrer">Ligolo-ng: Advanced Pivoting &amp; Tunneling</a>
      </h3>
      <p class="hub-card-desc">
        
      </p>
      <div class="hub-card-tags"><span class="hub-tag">Pivoting</span><span class="hub-tag">Pivoting</span><span class="hub-tag">Ligolo-ng</span></div>
      <div class="hub-card-footer">
        <a href="https://github.com/nicocha30/ligolo-ng" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Ligolo-ng: Advanced Pivoting &amp; Tunneling <i class="fi fi-br-arrow-up-right"></i>
        </a>
        <a href="https://github.com/nicocha30" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-subtle">Nicocha30</a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="network" data-keywords="nmap network scanner nse scripts port scanning banner grabbing service enumeration gordon lyon fyodor nmap network scanning &amp; nse reference ">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">Active Directory &amp; Network</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://nmap.org/book/man.html" target="_blank" rel="noopener noreferrer">Nmap Network Scanning &amp; NSE Reference</a>
      </h3>
      <p class="hub-card-desc">
        
      </p>
      <div class="hub-card-tags"><span class="hub-tag">Network Recon</span><span class="hub-tag">Nmap</span><span class="hub-tag">NSE Scripts</span></div>
      <div class="hub-card-footer">
        <a href="https://nmap.org/book/man.html" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Nmap Network Scanning &amp; NSE Reference <i class="fi fi-br-arrow-up-right"></i>
        </a>
        <a href="https://insecure.org" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-subtle">Gordon Lyon (Fyodor)</a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="network" data-keywords="the hacker recipes chews active directory kerberos as-rep roasting kerberoasting ntlm relay coerce petitpotam ldap the hacker recipes (ad &amp; network attacks) ">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">Active Directory &amp; Network</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://www.thehacker.recipes/" target="_blank" rel="noopener noreferrer">The Hacker Recipes (AD &amp; Network Attacks)</a>
      </h3>
      <p class="hub-card-desc">
        
      </p>
      <div class="hub-card-tags"><span class="hub-tag">AD Playbook</span><span class="hub-tag">Active Directory</span><span class="hub-tag">Kerberos</span></div>
      <div class="hub-card-footer">
        <a href="https://www.thehacker.recipes/" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          The Hacker Recipes (AD &amp; Network Attacks) <i class="fi fi-br-arrow-up-right"></i>
        </a>
        <a href="https://twitter.com/LupinPwn" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-subtle">Lupin (CHEWS) &amp; Contributors</a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="osint" data-keywords="bellingcat investigation toolkit satellite imagery flight tracking digital verification open source research bellingcat online investigation toolkit ">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">OSINT &amp; Intelligence</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://www.bellingcat.com/resources/how-tos/2021/04/09/investigating-the-internet-bellingcats-online-investigation-toolkit/" target="_blank" rel="noopener noreferrer">Bellingcat Online Investigation Toolkit</a>
      </h3>
      <p class="hub-card-desc">
        
      </p>
      <div class="hub-card-tags"><span class="hub-tag">Digital Forensics</span><span class="hub-tag">Bellingcat</span><span class="hub-tag">Geolocation</span></div>
      <div class="hub-card-footer">
        <a href="https://www.bellingcat.com/resources/how-tos/2021/04/09/investigating-the-internet-bellingcats-online-investigation-toolkit/" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Bellingcat Online Investigation Toolkit <i class="fi fi-br-arrow-up-right"></i>
        </a>
        <a href="https://bellingcat.com" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-subtle">Bellingcat Investigative Team</a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="privesc" data-keywords="gtfobins unix linux binaries suid sudo capabilities privilege escalation reverse shells bypass escape gtfobins: unix binaries privesc catalog ">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">PrivEsc &amp; Post-Exploit</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://gtfobins.github.io/" target="_blank" rel="noopener noreferrer">GTFOBins: Unix Binaries PrivEsc Catalog</a>
      </h3>
      <p class="hub-card-desc">
        
      </p>
      <div class="hub-card-tags"><span class="hub-tag">Linux PrivEsc</span><span class="hub-tag">GTFOBins</span><span class="hub-tag">SUID</span></div>
      <div class="hub-card-footer">
        <a href="https://gtfobins.github.io/" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          GTFOBins: Unix Binaries PrivEsc Catalog <i class="fi fi-br-arrow-up-right"></i>
        </a>
        <a href="https://gtfobins.github.io" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-subtle">Emilio Pinna &amp; Andrea Cardaci</a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="privesc" data-keywords="hacktricks carlos polop privilege escalation network pivoting active directory cloud forensics pentesting wiki hacktricks knowledge base ">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">PrivEsc &amp; Post-Exploit</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://book.hacktricks.xyz/" target="_blank" rel="noopener noreferrer">HackTricks Knowledge Base</a>
      </h3>
      <p class="hub-card-desc">
        
      </p>
      <div class="hub-card-tags"><span class="hub-tag">Encyclopedia</span><span class="hub-tag">Privilege Escalation</span><span class="hub-tag">Active Directory</span></div>
      <div class="hub-card-footer">
        <a href="https://book.hacktricks.xyz/" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          HackTricks Knowledge Base <i class="fi fi-br-arrow-up-right"></i>
        </a>
        <a href="https://github.com/carlospolop" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-subtle">Carlos Polop</a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="privesc" data-keywords="lolbas windows binaries scripts lolbins living off the land certutil msiexec mshta rundll32 defense evasion persistence lolbas: living off the land binaries (windows) ">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">PrivEsc &amp; Post-Exploit</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://lolbas-project.github.io/" target="_blank" rel="noopener noreferrer">LOLBAS: Living Off The Land Binaries (Windows)</a>
      </h3>
      <p class="hub-card-desc">
        
      </p>
      <div class="hub-card-tags"><span class="hub-tag">Windows PrivEsc</span><span class="hub-tag">LOLBAS</span><span class="hub-tag">LOLBins</span></div>
      <div class="hub-card-footer">
        <a href="https://lolbas-project.github.io/" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          LOLBAS: Living Off The Land Binaries (Windows) <i class="fi fi-br-arrow-up-right"></i>
        </a>
        <a href="https://twitter.com/Oddvarmoe" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-subtle">Oddvar Moe &amp; LOLBAS Community</a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="privesc" data-keywords="peass-ng linpeas winpeas privilege escalation awesome scripts carloss polop automated audit unquoted service paths token abuse peass-ng: linpeas &amp; winpeas suite ">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">PrivEsc &amp; Post-Exploit</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://github.com/peass-ng/PEASS-ng" target="_blank" rel="noopener noreferrer">PEASS-ng: LinPEAS &amp; WinPEAS Suite</a>
      </h3>
      <p class="hub-card-desc">
        
      </p>
      <div class="hub-card-tags"><span class="hub-tag">Audit Scripts</span><span class="hub-tag">LinPEAS</span><span class="hub-tag">WinPEAS</span></div>
      <div class="hub-card-footer">
        <a href="https://github.com/peass-ng/PEASS-ng" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          PEASS-ng: LinPEAS &amp; WinPEAS Suite <i class="fi fi-br-arrow-up-right"></i>
        </a>
        <a href="https://github.com/carlospolop" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-subtle">Carlos Polop</a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="reverse" data-keywords="ghidra nsa software reverse engineering disassembler decompiler byte code analysis plugins java ghidra sre framework (nsa) ">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">Reverse Engineering &amp; PWN</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://ghidra-sre.org/" target="_blank" rel="noopener noreferrer">Ghidra SRE Framework (NSA)</a>
      </h3>
      <p class="hub-card-desc">
        
      </p>
      <div class="hub-card-tags"><span class="hub-tag">SRE Tool</span><span class="hub-tag">Ghidra</span><span class="hub-tag">Decompiler</span></div>
      <div class="hub-card-footer">
        <a href="https://ghidra-sre.org/" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Ghidra SRE Framework (NSA) <i class="fi fi-br-arrow-up-right"></i>
        </a>
        <a href="https://nsa.gov" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-subtle">National Security Agency</a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="reverse" data-keywords="malwarebazaar abuse ch malware samples sha256 hashes threat intelligence sandbox yara rules malwarebazaar (abuse.ch) ">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">Reverse Engineering &amp; PWN</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://bazaar.abuse.ch/" target="_blank" rel="noopener noreferrer">MalwareBazaar (abuse.ch)</a>
      </h3>
      <p class="hub-card-desc">
        
      </p>
      <div class="hub-card-tags"><span class="hub-tag">Threat Feeds</span><span class="hub-tag">MalwareBazaar</span><span class="hub-tag">Live Samples</span></div>
      <div class="hub-card-footer">
        <a href="https://bazaar.abuse.ch/" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          MalwareBazaar (abuse.ch) <i class="fi fi-br-arrow-up-right"></i>
        </a>
        <a href="https://abuse.ch" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-subtle">abuse.ch Project</a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="reverse" data-keywords="nightmare guyinatuxedo binary exploitation pwn stack buffer overflow rop return oriented programming format string ctf nightmare: hands-on binary exploitation ">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">Reverse Engineering &amp; PWN</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://guyinatuxedo.github.io/" target="_blank" rel="noopener noreferrer">Nightmare: Hands-On Binary Exploitation</a>
      </h3>
      <p class="hub-card-desc">
        
      </p>
      <div class="hub-card-tags"><span class="hub-tag">PWN / Reversing</span><span class="hub-tag">Binary Exploitation</span><span class="hub-tag">ROP Chains</span></div>
      <div class="hub-card-footer">
        <a href="https://guyinatuxedo.github.io/" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Nightmare: Hands-On Binary Exploitation <i class="fi fi-br-arrow-up-right"></i>
        </a>
        <a href="https://guyinatuxedo.github.io" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-subtle">Guyinatuxedo</a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="web" data-keywords="bvxbuster ixzodiak web fuzzing vulnerability discovery bug bounty penetration testing ctf directory fuzzing parameter discovery">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">Web &amp; API Security</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://github.com/ixZODiAK/BVxBuster" target="_blank" rel="noopener noreferrer">BVxBuster: Web Fuzzing &amp; Vulnerability Discovery</a>
      </h3>
      <p class="hub-card-desc">
        All-in-one high-performance web fuzzing and vulnerability discovery framework designed for Bug Bounty hunters, pentesters, and CTF players with advanced directory and parameter detection.
      </p>
      <div class="hub-card-tags">
        <span class="hub-tag">Web Fuzzing</span>
        <span class="hub-tag">Bug Bounty</span>
        <span class="hub-tag">Reconnaissance</span>
      </div>
      <div class="hub-card-footer">
        <a href="https://github.com/ixZODiAK/BVxBuster" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          View on GitHub <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="web" data-keywords="assetnote wordlists recon routing parameters content discovery fuzzing technology discovery assetnote automated wordlists ">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">Web &amp; API Security</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://wordlists.assetnote.io/" target="_blank" rel="noopener noreferrer">Assetnote Automated Wordlists</a>
      </h3>
      <p class="hub-card-desc">
        
      </p>
      <div class="hub-card-tags"><span class="hub-tag">Wordlists</span><span class="hub-tag">Wordlists</span><span class="hub-tag">Recon</span></div>
      <div class="hub-card-footer">
        <a href="https://wordlists.assetnote.io/" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          Assetnote Automated Wordlists <i class="fi fi-br-arrow-up-right"></i>
        </a>
        <a href="https://assetnote.io" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-subtle">Assetnote Research</a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="web" data-keywords="owasp wstg web security testing guide standard checklist authorization input validation session crypto owasp web security testing guide (wstg v4.2) ">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">Web &amp; API Security</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://owasp.org/www-project-web-security-testing-guide/" target="_blank" rel="noopener noreferrer">OWASP Web Security Testing Guide (WSTG v4.2)</a>
      </h3>
      <p class="hub-card-desc">
        
      </p>
      <div class="hub-card-tags"><span class="hub-tag">Standard</span><span class="hub-tag">OWASP Standard</span><span class="hub-tag">AppSec</span></div>
      <div class="hub-card-footer">
        <a href="https://owasp.org/www-project-web-security-testing-guide/" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          OWASP Web Security Testing Guide (WSTG v4.2) <i class="fi fi-br-arrow-up-right"></i>
        </a>
        <a href="https://owasp.org" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-subtle">OWASP Foundation</a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="web" data-keywords="payloadsallthethings swissky sqli xss rce ssti csrf lfi rfi bypass cheatsheet git payloads payloadsallthethings ">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">Web &amp; API Security</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://github.com/swisskyrepo/PayloadsAllTheThings" target="_blank" rel="noopener noreferrer">PayloadsAllTheThings</a>
      </h3>
      <p class="hub-card-desc">
        
      </p>
      <div class="hub-card-tags"><span class="hub-tag">Payloads</span><span class="hub-tag">Payloads</span><span class="hub-tag">Exploit Bypasses</span></div>
      <div class="hub-card-footer">
        <a href="https://github.com/swisskyrepo/PayloadsAllTheThings" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          PayloadsAllTheThings <i class="fi fi-br-arrow-up-right"></i>
        </a>
        <a href="https://github.com/swisskyrepo" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-subtle">Swissky &amp; Community</a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="web" data-keywords="portswigger web security academy burp suite labs sqli xss ssrf csrf cors oauth request smuggling business logic portswigger web security academy ">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">Web &amp; API Security</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://portswigger.net/web-security" target="_blank" rel="noopener noreferrer">PortSwigger Web Security Academy</a>
      </h3>
      <p class="hub-card-desc">
        
      </p>
      <div class="hub-card-tags"><span class="hub-tag">Training</span><span class="hub-tag">Burp Suite</span><span class="hub-tag">Interactive Labs</span></div>
      <div class="hub-card-footer">
        <a href="https://portswigger.net/web-security" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          PortSwigger Web Security Academy <i class="fi fi-br-arrow-up-right"></i>
        </a>
        <a href="https://portswigger.net" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-subtle">PortSwigger (Burp Suite)</a>
      </div>
    </article>
    <article class="hub-card" data-type="resource" data-category="web" data-keywords="seclists daniel miessler fuzzing bruteforce usernames passwords common web directories patterns seclists repository ">
      <div class="hub-card-top">
        <span class="hub-type-badge hub-type-resource"><i class="fi fi-br-boxes"></i> Resource</span>
        <span class="hub-cat-badge">Web &amp; API Security</span>
      </div>
      <h3 class="hub-card-title">
        <a href="https://github.com/danielmiessler/SecLists" target="_blank" rel="noopener noreferrer">SecLists Repository</a>
      </h3>
      <p class="hub-card-desc">
        
      </p>
      <div class="hub-card-tags"><span class="hub-tag">Wordlists</span><span class="hub-tag">SecLists</span><span class="hub-tag">Fuzzing</span></div>
      <div class="hub-card-footer">
        <a href="https://github.com/danielmiessler/SecLists" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-primary">
          SecLists Repository <i class="fi fi-br-arrow-up-right"></i>
        </a>
        <a href="https://danielmiessler.com" target="_blank" rel="noopener noreferrer" class="hub-btn hub-btn-subtle">Daniel Miessler &amp; Community</a>
      </div>
    </article>
  </div>

  <!-- Suggest Resource / Roadmap Banner -->
  <div class="hub-suggest-card">
    <div class="hub-suggest-text">
      <h4>Have a roadmap or resource to suggest?</h4>
      <p>Contributions, curated links, and community frameworks are always welcome.</p>
    </div>
    <a href="/contact-me/" class="hub-btn hub-btn-primary">
      <i class="fi fi-br-paper-plane"></i> Suggest Resource
    </a>
  </div>

</div>

<script>
  (function () {
    var activeType = 'all';
    var activeCategory = 'all';
    var searchQuery = '';

    var segButtons = document.querySelectorAll('.hub-seg-btn');
    var catButtons = document.querySelectorAll('.hub-cat-pill');
    var searchInput = document.getElementById('hub-search-input');
    var searchClear = document.getElementById('hub-search-clear');
    var visibleCountEl = document.getElementById('hub-visible-count');
    var resetBtn = document.getElementById('hub-reset-btn');
    var emptyState = document.getElementById('hub-empty-state');
    var emptyReset = document.getElementById('hub-empty-reset');
    var cards = document.querySelectorAll('.hub-card');

    function applyFilters() {
      var visible = 0;
      var q = searchQuery.toLowerCase().trim();

      cards.forEach(function (card) {
        var cardType = card.getAttribute('data-type');
        var cardCat = card.getAttribute('data-category');
        var cardKw = card.getAttribute('data-keywords') || '';

        var matchType = (activeType === 'all') || (cardType === activeType);
        var matchCat = (activeCategory === 'all') || (cardCat === activeCategory);
        var matchSearch = (!q) || (cardKw.indexOf(q) !== -1);

        if (matchType && matchCat && matchSearch) {
          card.style.display = 'flex';
          visible++;
        } else {
          card.style.display = 'none';
        }
      });

      if (visibleCountEl) visibleCountEl.textContent = visible;

      if (emptyState) {
        emptyState.style.display = (visible === 0) ? 'block' : 'none';
      }

      var isFiltered = (activeType !== 'all') || (activeCategory !== 'all') || (searchQuery.length > 0);
      if (resetBtn) resetBtn.style.display = isFiltered ? 'inline' : 'none';
    }

    function resetAllFilters() {
      activeType = 'all';
      activeCategory = 'all';
      searchQuery = '';
      if (searchInput) searchInput.value = '';
      if (searchClear) searchClear.style.display = 'none';

      segButtons.forEach(function (btn) {
        btn.classList.toggle('active', btn.getAttribute('data-type') === 'all');
      });

      catButtons.forEach(function (btn) {
        btn.classList.toggle('active', btn.getAttribute('data-category') === 'all');
      });

      applyFilters();
    }

    // Segment Buttons
    segButtons.forEach(function (btn) {
      btn.addEventListener('click', function () {
        segButtons.forEach(function (b) { b.classList.remove('active'); });
        btn.classList.add('active');
        activeType = btn.getAttribute('data-type');
        applyFilters();
      });
    });

    // Category Buttons
    catButtons.forEach(function (btn) {
      btn.addEventListener('click', function () {
        catButtons.forEach(function (b) { b.classList.remove('active'); });
        btn.classList.add('active');
        activeCategory = btn.getAttribute('data-category');
        applyFilters();
      });
    });

    // Search Input
    if (searchInput) {
      searchInput.addEventListener('input', function () {
        searchQuery = searchInput.value;
        if (searchClear) {
          searchClear.style.display = searchQuery.length > 0 ? 'block' : 'none';
        }
        applyFilters();
      });
    }

    if (searchClear) {
      searchClear.addEventListener('click', function () {
        if (searchInput) searchInput.value = '';
        searchQuery = '';
        searchClear.style.display = 'none';
        applyFilters();
        if (searchInput) searchInput.focus();
      });
    }

    if (resetBtn) resetBtn.addEventListener('click', resetAllFilters);
    if (emptyReset) emptyReset.addEventListener('click', resetAllFilters);

    // Initial URL Hash / Query Parameter check
    var urlParams = new URLSearchParams(window.location.search);
    var typeParam = urlParams.get('type') || window.location.hash.replace('#', '');
    if (typeParam === 'resources' || typeParam === 'resource') {
      var resBtn = document.querySelector('.hub-seg-btn[data-type="resource"]');
      if (resBtn) resBtn.click();
    } else if (typeParam === 'roadmaps' || typeParam === 'roadmap') {
      var rmBtn = document.querySelector('.hub-seg-btn[data-type="roadmap"]');
      if (rmBtn) rmBtn.click();
    }
  })();
</script>
