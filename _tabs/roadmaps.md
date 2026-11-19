---
icon: fi fi-br-route
order: 2
title: Roadmaps & Resources
permalink: /roadmaps/
hide_stats: true
---

<style>
  /* Remove duplicate dynamic page title from layout */
  h1.dynamic-title {
    display: none !important;
  }

  .hub-container {
    max-width: 1140px;
    margin: 0.5rem auto 3.5rem;
    font-size: 0.95rem;
  }

  /* ── Header ── */
  .hub-header {
    text-align: center;
    padding-bottom: 1.5rem;
    margin-bottom: 1.5rem;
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
    margin-bottom: 0.35rem;
  }

  html[data-mode="light"] .hub-title,
  html[data-bs-theme="light"] .hub-title {
    color: #0f172a;
  }

  .hub-desc {
    font-size: 0.92rem;
    color: #94a3b8;
    margin: 0;
  }

  html[data-mode="light"] .hub-desc,
  html[data-bs-theme="light"] .hub-desc {
    color: #64748b;
  }

  /* ── Controls Toolbar ── */
  .hub-controls {
    display: flex;
    flex-direction: column;
    gap: 0.85rem;
    margin-bottom: 1.5rem;
  }

  .hub-top-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 0.75rem;
  }

  .hub-tabs {
    display: inline-flex;
    padding: 0.2rem;
    border-radius: 8px;
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid rgba(255, 255, 255, 0.08);
    gap: 0.2rem;
  }

  html[data-mode="light"] .hub-tabs,
  html[data-bs-theme="light"] .hub-tabs {
    background: #f1f5f9;
    border-color: #cbd5e1;
  }

  .hub-tab-btn {
    border: none;
    background: transparent;
    color: #94a3b8;
    padding: 0.35rem 0.85rem;
    border-radius: 6px;
    font-size: 0.82rem;
    font-weight: 600;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    transition: all 0.16s ease;
  }

  .hub-tab-btn:hover {
    color: #ffffff;
  }

  html[data-mode="light"] .hub-tab-btn {
    color: #64748b;
  }

  html[data-mode="light"] .hub-tab-btn:hover {
    color: #0f172a;
  }

  .hub-tab-btn.active {
    background: var(--tac-green, #34d399);
    color: #090c0a !important;
    font-weight: 700;
  }

  html[data-mode="light"] .hub-tab-btn.active,
  html[data-bs-theme="light"] .hub-tab-btn.active {
    background: #059669;
    color: #ffffff !important;
  }

  .hub-tab-count {
    font-size: 0.74rem;
    opacity: 0.85;
  }

  /* Search Input */
  .hub-search-box {
    position: relative;
    width: 100%;
  }

  .hub-search-icon {
    position: absolute;
    left: 0.85rem;
    top: 50%;
    transform: translateY(-50%);
    color: #64748b;
    font-size: 0.85rem;
    pointer-events: none;
  }

  .hub-search-input {
    width: 100%;
    padding: 0.55rem 2.2rem 0.55rem 2.3rem;
    border-radius: 8px;
    font-size: 0.88rem;
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.09);
    color: #f1f5f9;
    box-sizing: border-box;
    transition: all 0.16s ease;
  }

  .hub-search-input:focus {
    outline: none;
    border-color: var(--tac-green, #34d399);
    background: rgba(255, 255, 255, 0.06);
    box-shadow: 0 0 0 2px rgba(52, 211, 153, 0.2);
  }

  html[data-mode="light"] .hub-search-input,
  html[data-bs-theme="light"] .hub-search-input {
    background: #ffffff;
    border-color: #cbd5e1;
    color: #0f172a;
  }

  html[data-mode="light"] .hub-search-input:focus,
  html[data-bs-theme="light"] .hub-search-input:focus {
    border-color: #059669;
    box-shadow: 0 0 0 2px rgba(5, 150, 105, 0.2);
  }

  .hub-search-clear {
    position: absolute;
    right: 0.75rem;
    top: 50%;
    transform: translateY(-50%);
    background: transparent;
    border: none;
    color: #64748b;
    font-size: 1.15rem;
    cursor: pointer;
    line-height: 1;
    padding: 0.1rem 0.3rem;
  }

  /* Category Filter Pills */
  .hub-cats {
    display: flex;
    overflow-x: auto;
    gap: 0.35rem;
    padding-bottom: 0.3rem;
    scrollbar-width: none;
  }

  .hub-cats::-webkit-scrollbar {
    display: none;
  }

  .hub-cat-btn {
    white-space: nowrap;
    border: 1px solid rgba(255, 255, 255, 0.07);
    background: rgba(255, 255, 255, 0.02);
    color: #94a3b8;
    font-size: 0.78rem;
    font-weight: 500;
    padding: 0.28rem 0.65rem;
    border-radius: 6px;
    cursor: pointer;
    transition: all 0.15s ease;
    flex-shrink: 0;
  }

  .hub-cat-btn:hover {
    border-color: rgba(255, 255, 255, 0.18);
    color: #f1f5f9;
  }

  html[data-mode="light"] .hub-cat-btn {
    background: #ffffff;
    border-color: #e2e8f0;
    color: #475569;
  }

  html[data-mode="light"] .hub-cat-btn:hover {
    border-color: #059669;
    color: #0f172a;
  }

  .hub-cat-btn.active {
    background: rgba(52, 211, 153, 0.12);
    border-color: var(--tac-green, #34d399);
    color: var(--tac-green, #34d399) !important;
    font-weight: 600;
  }

  html[data-mode="light"] .hub-cat-btn.active,
  html[data-bs-theme="light"] .hub-cat-btn.active {
    background: rgba(5, 150, 105, 0.1);
    border-color: #059669;
    color: #059669 !important;
  }

  /* Status Bar */
  .hub-meta {
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-size: 0.8rem;
    color: #64748b;
    margin-bottom: 1rem;
  }

  .hub-reset {
    background: transparent;
    border: none;
    color: var(--tac-green, #34d399);
    font-size: 0.78rem;
    cursor: pointer;
    text-decoration: underline;
    display: none;
  }

  /* ── Linear Rows List (سطور تحت بعض) ── */
  .clean-grid {
    display: flex;
    flex-direction: column;
    gap: 0.4rem;
    margin-bottom: 2rem;
  }

  .clean-card {
    border-radius: 8px;
    background: rgba(255, 255, 255, 0.015);
    border: 1px solid rgba(255, 255, 255, 0.06);
    border-left: 3px solid transparent;
    padding: 0.7rem 1rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1.25rem;
    transition: background 0.15s ease, border-color 0.15s ease, transform 0.15s ease;
    box-sizing: border-box;
  }

  .clean-card:hover {
    background: rgba(255, 255, 255, 0.035);
    border-color: rgba(52, 211, 153, 0.35);
    border-left-color: var(--tac-green, #34d399);
    transform: translateX(3px);
  }

  html[data-mode="light"] .clean-card,
  html[data-bs-theme="light"] .clean-card {
    background: #ffffff;
    border-color: #e2e8f0;
    border-left-color: transparent;
    box-shadow: 0 1px 2px rgba(0, 0, 0, 0.02);
  }

  html[data-mode="light"] .clean-card:hover,
  html[data-bs-theme="light"] .clean-card:hover {
    background: #f8fafc;
    border-color: #cbd5e1;
    border-left-color: #059669;
    box-shadow: 0 2px 6px rgba(5, 150, 105, 0.08);
    transform: translateX(3px);
  }

  .clean-row-main {
    display: flex;
    flex-direction: column;
    gap: 0.22rem;
    flex: 1;
    min-width: 0;
  }

  .clean-row-header {
    display: flex;
    align-items: center;
    gap: 0.55rem;
    flex-wrap: wrap;
  }

  .card-type-pill {
    font-size: 0.68rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.03em;
    padding: 0.12rem 0.45rem;
    border-radius: 4px;
    display: inline-flex;
    align-items: center;
    gap: 0.3rem;
    flex-shrink: 0;
  }

  .card-type-pill.type-rm {
    background: rgba(52, 211, 153, 0.12);
    color: var(--tac-green, #34d399);
    border: 1px solid rgba(52, 211, 153, 0.28);
  }

  .card-type-pill.type-res {
    background: rgba(52, 211, 153, 0.08);
    color: #94a3b8;
    border: 1px solid rgba(255, 255, 255, 0.12);
  }

  .card-cat-pill {
    font-size: 0.72rem;
    color: #64748b;
    flex-shrink: 0;
  }

  .clean-card-title {
    font-size: 0.95rem;
    font-weight: 700;
    line-height: 1.35;
    margin: 0;
  }

  .clean-card-title a {
    color: #f1f5f9 !important;
    text-decoration: none !important;
  }

  .clean-card-title a:hover {
    color: var(--tac-green, #34d399) !important;
  }

  html[data-mode="light"] .clean-card-title a {
    color: #0f172a !important;
  }

  html[data-mode="light"] .clean-card-title a:hover {
    color: #059669 !important;
  }

  .clean-card-desc {
    font-size: 0.82rem;
    line-height: 1.45;
    color: #8b949e;
    margin: 0;
  }

  html[data-mode="light"] .clean-card-desc {
    color: #64748b;
  }

  .clean-card-action {
    display: flex;
    align-items: center;
    flex-shrink: 0;
  }

  .clean-btn {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    font-size: 0.78rem;
    font-weight: 600;
    color: var(--tac-green, #34d399) !important;
    text-decoration: none !important;
    padding: 0.32rem 0.75rem;
    border-radius: 6px;
    background: rgba(52, 211, 153, 0.08);
    border: 1px solid rgba(52, 211, 153, 0.25);
    white-space: nowrap;
    transition: all 0.15s ease;
  }

  .clean-btn:hover {
    background: var(--tac-green, #34d399);
    color: #090c0a !important;
    border-color: var(--tac-green, #34d399);
  }

  html[data-mode="light"] .clean-btn {
    color: #059669 !important;
    background: rgba(5, 150, 105, 0.06);
    border-color: rgba(5, 150, 105, 0.2);
  }

  html[data-mode="light"] .clean-btn:hover {
    background: #059669;
    color: #ffffff !important;
    border-color: #059669;
  }

  @media (max-width: 640px) {
    .clean-card {
      flex-direction: column;
      align-items: flex-start;
      gap: 0.65rem;
      padding: 0.75rem 0.85rem;
    }
    .clean-card-action {
      align-self: flex-end;
    }
  }

  /* Empty State */
  .clean-empty {
    text-align: center;
    padding: 2.5rem 1.5rem;
    background: rgba(255, 255, 255, 0.02);
    border: 1px dashed rgba(255, 255, 255, 0.1);
    border-radius: 8px;
    display: none;
    color: #8b949e;
    font-size: 0.88rem;
  }

  /* Bottom Suggest */
  .hub-footer-box {
    text-align: center;
    padding: 1.25rem;
    border-radius: 8px;
    background: rgba(52, 211, 153, 0.03);
    border: 1px solid rgba(52, 211, 153, 0.18);
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 1rem;
    flex-wrap: wrap;
    font-size: 0.85rem;
    color: #94a3b8;
  }

  .hub-footer-btn {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    padding: 0.35rem 0.85rem;
    border-radius: 6px;
    font-size: 0.8rem;
    font-weight: 700;
    background: var(--tac-green, #34d399);
    color: #090c0a !important;
    border: 1px solid var(--tac-green, #34d399);
    text-decoration: none !important;
  }

  html[data-mode="light"] .hub-footer-btn,
  html[data-bs-theme="light"] .hub-footer-btn {
    background: #059669;
    color: #ffffff !important;
    border-color: #059669;
  }
</style>

<div class="hub-container">

  <!-- Minimal Header -->
  <header class="hub-header">
    <h1 class="hub-title">Roadmaps &amp; Resources</h1>
    <p class="hub-desc">Curated offensive security roadmaps, tools, and technical references.</p>
  </header>

  <!-- Controls -->
  <div class="hub-controls">
    <div class="hub-top-row">
      <!-- Tabs -->
      <div class="hub-tabs">
        <button type="button" class="hub-tab-btn active" data-type="all">
          All <span class="hub-tab-count">(126)</span>
        </button>
        <button type="button" class="hub-tab-btn" data-type="roadmap">
          <i class="fi fi-br-route"></i> Roadmaps <span class="hub-tab-count">(21)</span>
        </button>
        <button type="button" class="hub-tab-btn" data-type="resource">
          <i class="fi fi-br-boxes"></i> Resources <span class="hub-tab-count">(105)</span>
        </button>
      </div>

      <div class="hub-meta">
        <span>Showing <strong id="visible-count">126</strong> items</span>
        <button type="button" id="btn-reset" class="hub-reset">Reset</button>
      </div>
    </div>

    <!-- Search Input -->
    <div class="hub-search-box">
      <i class="fi fi-br-search hub-search-icon"></i>
      <input type="text" id="hub-search" class="hub-search-input" placeholder="Search roadmaps, tools, wordlists, commands..." autocomplete="off">
      <button type="button" id="btn-clear" class="hub-search-clear" style="display: none;">&times;</button>
    </div>

    <!-- Category Pills -->
    <div class="hub-cats">
      <button type="button" class="hub-cat-btn active" data-category="all">All</button>
      <button type="button" class="hub-cat-btn" data-category="web">Web &amp; API</button>
      <button type="button" class="hub-cat-btn" data-category="mobile">Mobile AppSec</button>
      <button type="button" class="hub-cat-btn" data-category="network">Active Directory &amp; Network</button>
      <button type="button" class="hub-cat-btn" data-category="privesc">PrivEsc</button>
      <button type="button" class="hub-cat-btn" data-category="reverse">Reverse Engineering</button>
      <button type="button" class="hub-cat-btn" data-category="cloud">Cloud &amp; DevSecOps</button>
      <button type="button" class="hub-cat-btn" data-category="osint">OSINT</button>
      <button type="button" class="hub-cat-btn" data-category="defensive">DFIR</button>
      <button type="button" class="hub-cat-btn" data-category="foundations">Foundations</button>
    </div>
  </div>

  <!-- Empty State -->
  <div class="clean-empty" id="hub-empty">
    <p>No matching roadmaps or resources found.</p>
    <button type="button" class="hub-footer-btn" id="empty-reset">Reset Filters</button>
  </div>

  <!-- Cards Grid -->
  <div class="clean-grid" id="cards-grid">
    <article class="clean-card" data-type="roadmap" data-category="foundations" data-keywords="roadmap.sh cybersecurity engineer career path security operations networking protocols cryptosystem compliance cyber security engineer roadmap community-curated interactive career roadmap covering security architecture, offensive fundamentals, defense-in-depth, identity management, and governance standards. cyber security engineer roadmap interactive career roadmap covering security architecture, offensive tactics, and governance.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-rm"><i class="fi fi-br-route"></i> Roadmap</span>
          <span class="card-cat-pill">Security Foundations</span>
          <h3 class="clean-card-title">
            <a href="https://roadmap.sh/cyber-security" target="_blank" rel="noopener noreferrer">Cyber Security Engineer Roadmap</a>
          </h3>
        </div>
        <p class="clean-card-desc">Interactive career roadmap covering security architecture, offensive tactics, and governance.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://roadmap.sh/cyber-security" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="roadmap" data-category="foundations" data-keywords="essentials foundations networking tcp ip linux cli bash windows internals dns osi security cybersecurity essentials roadmap the essential technical bedrock: computer networking (osi model, tcp/ip, dns, routing), linux command line &amp; permission models, windows os architecture, and python scripting. cybersecurity essentials roadmap core fundamentals: computer networking, tcp/ip, linux cli, and os architecture.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-rm"><i class="fi fi-br-route"></i> Roadmap</span>
          <span class="card-cat-pill">Security Foundations</span>
          <h3 class="clean-card-title">
            <a href="https://fahemsec.com/roadmaps/essentials" target="_blank" rel="noopener noreferrer">Cybersecurity Essentials Roadmap</a>
          </h3>
        </div>
        <p class="clean-card-desc">Core fundamentals: computer networking, TCP/IP, Linux CLI, and OS architecture.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://fahemsec.com/roadmaps/essentials" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="roadmap" data-category="mobile" data-keywords="android security mobile penetration testing apk reversing smali frida hooking binder ipc masvs apktool jadx android security roadmap comprehensive pathway for android os internals, apk reverse engineering (smali &amp; jadx), binder ipc subsystem, deep link hijacking, frida dynamic hooking, and owasp masvs. android security roadmap learning path for android os internals, apk reversing, frida, and owasp masvs.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-rm"><i class="fi fi-br-route"></i> Roadmap</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://fahemsec.com/roadmaps/android-security" target="_blank" rel="noopener noreferrer">Android Security Roadmap</a>
          </h3>
        </div>
        <p class="clean-card-desc">Learning path for Android OS internals, APK reversing, Frida, and OWASP MASVS.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://fahemsec.com/roadmaps/android-security" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="roadmap" data-category="network" data-keywords="active directory kerberos bloodhound mimikatz kerberoasting pass the ticket ad cs domain admin lateral movement active directory pentesting roadmap systematic mastery of enterprise windows environments: kerberos protocol internals (kerberoasting, as-rep roasting, delegation), bloodhound graph analysis, ad cs certificate abuse, and domain compromise. active directory pentesting roadmap enterprise windows attacks: kerberos, bloodhound, ad cs, and domain privilege escalation.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-rm"><i class="fi fi-br-route"></i> Roadmap</span>
          <span class="card-cat-pill">Active Directory &amp; Network</span>
          <h3 class="clean-card-title">
            <a href="https://fahemsec.com/roadmaps/active-directory" target="_blank" rel="noopener noreferrer">Active Directory Pentesting Roadmap</a>
          </h3>
        </div>
        <p class="clean-card-desc">Enterprise Windows attacks: Kerberos, BloodHound, AD CS, and domain privilege escalation.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://fahemsec.com/roadmaps/active-directory" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="roadmap" data-category="network" data-keywords="hack the box htb academy cpts certified penetration testing specialist active directory privilege escalation web attacks command injection file transfers footprinting writeups htb academy 41-module walkthroughs the definitive 41-part technical field guide covering the hack the box certified penetration testing specialist (cpts) and web exploitation syllabus: getting started, file transfers, web recon, footprinting, linux/windows privilege escalation, login brute forcing, broken authentication, command injections, file inclusion (lfi/rfi), attacking common services &amp; applications, active directory attacks, enterprise pivoting, web proxies, shells &amp; payloads, sqli fundamentals &amp; sqlmap, password attacks, server-side attacks, api exploitation, metasploit, crackmapexec, linux/windows x86 buffer overflows, wordpress cms hacking, file uploads, xss, web fuzzing, wsdl/soap attacks, and 802.11 wireless penetration testing. htb academy 41-module walkthroughs step-by-step walkthroughs, terminal commands, and methodology notes for 41 htb academy modules.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-rm"><i class="fi fi-br-route"></i> Roadmap</span>
          <span class="card-cat-pill">Active Directory &amp; Network</span>
          <h3 class="clean-card-title">
            <a href="/posts/htb-academy-part-1-getting-started/">HTB Academy: 41-Module Walkthroughs</a>
          </h3>
        </div>
        <p class="clean-card-desc">Step-by-step walkthroughs, terminal commands, and methodology notes for 41 HTB Academy modules.</p>
      </div>
      <div class="clean-card-action">
        <a href="/posts/htb-academy-part-1-getting-started/" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="roadmap" data-category="network" data-keywords="ecppt ine certified professional penetration tester x86 assembly buffer overflow active directory pivoting c2 web pentesting client side powershell privilege escalation ecppt penetration testing guide a 10-part hands-on guide covering the ecppt syllabus: x86 assembly, stack-based &amp; seh buffer overflows, network attacks, active directory kerberos exploitation, privilege escalation, multi-tier pivoting (ligolo-ng), c2 infrastructure, web attacks, client-side weaponization, and powershell amsi evasion. ecppt penetration testing guide hands-on series: buffer overflows, active directory, ligolo-ng pivoting, and c2.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-rm"><i class="fi fi-br-route"></i> Roadmap</span>
          <span class="card-cat-pill">Active Directory &amp; Network</span>
          <h3 class="clean-card-title">
            <a href="/posts/ecppt-v3-part-1-system-security-x86-assembly/">eCPPT Penetration Testing Guide</a>
          </h3>
        </div>
        <p class="clean-card-desc">Hands-on series: buffer overflows, Active Directory, Ligolo-ng pivoting, and C2 concepts.</p>
      </div>
      <div class="clean-card-action">
        <a href="/posts/ecppt-v3-part-1-system-security-x86-assembly/" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="roadmap" data-category="reverse" data-keywords="reverse engineering x86 x64 arm assembly ida pro ghidra windbg x64dbg kernel rootkits deobfuscation pe elf reverse engineering roadmap low-level binary analysis mastery: x86/x64 and arm assembly, calling conventions, pe/elf executable headers, ida pro and ghidra workflows, windbg kernel debugging, and rootkit internals. reverse engineering roadmap x86/x64 assembly, ghidra, windbg, kernel internals, and anti-reversing analysis.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-rm"><i class="fi fi-br-route"></i> Roadmap</span>
          <span class="card-cat-pill">Reverse Engineering &amp; PWN</span>
          <h3 class="clean-card-title">
            <a href="https://fahemsec.com/roadmaps/reverse-engineering" target="_blank" rel="noopener noreferrer">Reverse Engineering Roadmap</a>
          </h3>
        </div>
        <p class="clean-card-desc">x86/x64 assembly, Ghidra, WinDbg, kernel internals, and anti-reversing analysis.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://fahemsec.com/roadmaps/reverse-engineering" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="roadmap" data-category="web" data-keywords="hossam shady red nexus methodology bug bounty web pentest reconnaissance attack surface subdomain enumeration nuclei injection idor race conditions graphql red nexus: bug bounty &amp; web pentest methodology interactive full-spectrum offensive testing methodology covering 8 modular phases: reconnaissance &amp; attack surface, authentication &amp; ato, server-side injections, business logic &amp; idor, client-side vectors, tech stack exploitation, and cloud storage audits. red nexus: bug bounty &amp; web pentest methodology modular 8-phase offensive methodology by hossam shady for web and bug bounty.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-rm"><i class="fi fi-br-route"></i> Roadmap</span>
          <span class="card-cat-pill">Web &amp; API Security</span>
          <h3 class="clean-card-title">
            <a href="https://rednexus.academy/ar/methodology" target="_blank" rel="noopener noreferrer">Red Nexus: Bug Bounty &amp; Web Pentest Methodology</a>
          </h3>
        </div>
        <p class="clean-card-desc">Modular 8-phase offensive methodology by Hossam Shady for web and bug bounty.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://rednexus.academy/ar/methodology" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="roadmap" data-category="web" data-keywords="web security owasp top 10 burp suite sqli xss ssrf csrf idor auth bypass api testing web security roadmap web application penetration testing: http protocol mechanics, owasp top 10 vulnerabilities, burp suite mastery, sql injection, xss, ssrf, authorization bypass, and business logic flaws. web security roadmap web penetration testing: http protocol, owasp top 10, burp suite, and api security.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-rm"><i class="fi fi-br-route"></i> Roadmap</span>
          <span class="card-cat-pill">Web &amp; API Security</span>
          <h3 class="clean-card-title">
            <a href="https://fahemsec.com/roadmaps/web-security" target="_blank" rel="noopener noreferrer">Web Security Roadmap</a>
          </h3>
        </div>
        <p class="clean-card-desc">Web penetration testing: HTTP protocol, OWASP Top 10, Burp Suite, and API security.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://fahemsec.com/roadmaps/web-security" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="roadmap" data-category="cloud" data-keywords="cloud security pentesting aws azure gcp iam privilege escalation s3 bucket misconfigurations serverless container security cloud pentesting roadmap offensive cloud engineering across aws, azure, and google cloud platform: iam privilege escalation paths, cloud storage misconfigurations, serverless function security, and posture assessment. cloud pentesting roadmap offensive cloud security across aws, azure, and gcp iam, buckets, and metadata services.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-rm"><i class="fi fi-br-route"></i> Roadmap</span>
          <span class="card-cat-pill">Cloud &amp; DevSecOps</span>
          <h3 class="clean-card-title">
            <a href="https://fahemsec.com/roadmaps/cloud-security" target="_blank" rel="noopener noreferrer">Cloud Pentesting Roadmap</a>
          </h3>
        </div>
        <p class="clean-card-desc">Offensive cloud security across AWS, Azure, and GCP IAM, buckets, and metadata services.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://fahemsec.com/roadmaps/cloud-security" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="roadmap" data-category="cloud" data-keywords="devsecops roadmap.sh sast dast iast rasp sca ci cd pipeline security docker kubernetes secrets scanning devsecops &amp; pipeline security roadmap integrating security into continuous integration and delivery: sast, dast, sca dependency scanning, container image hardening (docker/kubernetes), and infrastructure as code (iac) checks. devsecops &amp; pipeline security roadmap integrating sast, dast, sca, secrets detection, and container security into ci/cd pipelines.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-rm"><i class="fi fi-br-route"></i> Roadmap</span>
          <span class="card-cat-pill">Cloud &amp; DevSecOps</span>
          <h3 class="clean-card-title">
            <a href="https://roadmap.sh/devops" target="_blank" rel="noopener noreferrer">DevSecOps &amp; Pipeline Security Roadmap</a>
          </h3>
        </div>
        <p class="clean-card-desc">Integrating SAST, DAST, SCA, secrets detection, and container security into CI/CD pipelines.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://roadmap.sh/devops" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="roadmap" data-category="defensive" data-keywords="incident response dfir digital forensics memory forensics volatility event logs threat hunting blue team incident response &amp; dfir roadmap defensive security operations and forensic methodology: adversary tactics analysis, evidence acquisition, memory analysis (volatility), event log timeline correlation, and enterprise containment. incident response &amp; dfir roadmap digital forensics, memory analysis with volatility, log correlation, and threat hunting.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-rm"><i class="fi fi-br-route"></i> Roadmap</span>
          <span class="card-cat-pill">DFIR &amp; Blue Team</span>
          <h3 class="clean-card-title">
            <a href="https://fahemsec.com/roadmaps/incident-response" target="_blank" rel="noopener noreferrer">Incident Response &amp; DFIR Roadmap</a>
          </h3>
        </div>
        <p class="clean-card-desc">Digital forensics, memory analysis with Volatility, log correlation, and threat hunting.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://fahemsec.com/roadmaps/incident-response" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="roadmap" data-category="foundations" data-keywords="cryptography aes rsa ecc hashing tls certificates math padding oracle public key cryptanalysis applied cryptography roadmap mathematical foundations and practical security applications of modern cryptography: symmetric block ciphers (aes), asymmetric key exchange (rsa, ecc), hashing algorithms, and tls protocols. applied cryptography roadmap symmetric and asymmetric encryption, hashing algorithms, pki, and cryptographic flaws.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-rm"><i class="fi fi-br-route"></i> Roadmap</span>
          <span class="card-cat-pill">Security Foundations</span>
          <h3 class="clean-card-title">
            <a href="https://fahemsec.com/roadmaps/cryptography" target="_blank" rel="noopener noreferrer">Applied Cryptography Roadmap</a>
          </h3>
        </div>
        <p class="clean-card-desc">Symmetric and asymmetric encryption, hashing algorithms, PKI, and cryptographic flaws.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://fahemsec.com/roadmaps/cryptography" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="roadmap" data-category="foundations" data-keywords="desktop application pentesting thick client dll search hijacking named pipes local memory tampering net c++ desktop app pentesting roadmap thick client application security: dll search-order hijacking, insecure ipc and named pipes, local memory tampering, reverse engineering .net/c++ desktop software, and privilege escalation. desktop app pentesting roadmap auditing desktop software, dll hijacking, local memory inspection, and ipc mechanisms.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-rm"><i class="fi fi-br-route"></i> Roadmap</span>
          <span class="card-cat-pill">Security Foundations</span>
          <h3 class="clean-card-title">
            <a href="https://fahemsec.com/roadmaps/desktop-app-pentesting" target="_blank" rel="noopener noreferrer">Desktop App Pentesting Roadmap</a>
          </h3>
        </div>
        <p class="clean-card-desc">Auditing desktop software, DLL hijacking, local memory inspection, and IPC mechanisms.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://fahemsec.com/roadmaps/desktop-app-pentesting" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="roadmap" data-category="mobile" data-keywords="owasp masvs mastg mobile appsec verification guide android ios testing standards owasp masvs &amp; mastg standards the authoritative industry standard for mobile app security verification (masvs) and comprehensive technical testing guide (mastg) covering android and ios platforms. owasp masvs &amp; mastg standards authoritative mobile application security verification standard and technical testing guide.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-rm"><i class="fi fi-br-route"></i> Roadmap</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://mas.owasp.org/" target="_blank" rel="noopener noreferrer">OWASP MASVS &amp; MASTG Standards</a>
          </h3>
        </div>
        <p class="clean-card-desc">Authoritative mobile application security verification standard and technical testing guide.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://mas.owasp.org/" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="roadmap" data-category="mobile" data-keywords="ios security mobile pentesting jailbreak frida objection swift objective c keychain mach o secure enclave ios security &amp; reversing roadmap apple mobile platform security: mach-o binary dissection, objective-c/swift runtime manipulation, jailbreak mechanics, frida instrumentation, keychain storage, and secure enclave boundaries. ios security &amp; reversing roadmap apple platform security: mach-o binaries, runtime manipulation, and keychain auditing.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-rm"><i class="fi fi-br-route"></i> Roadmap</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://fahemsec.com/roadmaps/ios-pentesting" target="_blank" rel="noopener noreferrer">iOS Security &amp; Reversing Roadmap</a>
          </h3>
        </div>
        <p class="clean-card-desc">Apple platform security: Mach-O binaries, runtime manipulation, and Keychain auditing.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://fahemsec.com/roadmaps/ios-pentesting" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="roadmap" data-category="network" data-keywords="network pentesting nmap wireshark port scanning vulnerability assessment pivoting lateral movement metasploit network pentesting roadmap internal and perimeter network assessment: host enumeration, port scanning with nmap, service vulnerability analysis, automated exploitation, pivoting techniques, and post-exploitation. network pentesting roadmap port scanning, service enumeration, network vulnerability assessment, and lateral movement.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-rm"><i class="fi fi-br-route"></i> Roadmap</span>
          <span class="card-cat-pill">Active Directory &amp; Network</span>
          <h3 class="clean-card-title">
            <a href="https://fahemsec.com/roadmaps/network-pentesting" target="_blank" rel="noopener noreferrer">Network Pentesting Roadmap</a>
          </h3>
        </div>
        <p class="clean-card-desc">Port scanning, service enumeration, network vulnerability assessment, and lateral movement.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://fahemsec.com/roadmaps/network-pentesting" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="roadmap" data-category="osint" data-keywords="osint open source intelligence reconnaissance shodan dorking digital footprints metadata profiling attribution osint &amp; intelligence roadmap open source intelligence techniques: gathering and analyzing publicly available data, advanced search engine operators, shodan network intelligence, metadata extraction, and threat attribution. osint &amp; intelligence roadmap open source intelligence techniques, digital profiling, and metadata investigation.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-rm"><i class="fi fi-br-route"></i> Roadmap</span>
          <span class="card-cat-pill">OSINT &amp; Intelligence</span>
          <h3 class="clean-card-title">
            <a href="https://fahemsec.com/roadmaps/osint" target="_blank" rel="noopener noreferrer">OSINT &amp; Intelligence Roadmap</a>
          </h3>
        </div>
        <p class="clean-card-desc">Open source intelligence techniques, digital profiling, and metadata investigation.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://fahemsec.com/roadmaps/osint" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="roadmap" data-category="osint" data-keywords="osint framework tools matrix intel techniques domain ip geolocation social records darknet osint framework knowledge base an exhaustive web-based taxonomy linking to open source intelligence resources, categorizing tools for username search, domain resolution, email verification, darknet, and geolocation. osint framework knowledge base curated directory of osint tools, search engines, and intelligence gathering resources.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-rm"><i class="fi fi-br-route"></i> Roadmap</span>
          <span class="card-cat-pill">OSINT &amp; Intelligence</span>
          <h3 class="clean-card-title">
            <a href="https://osintframework.com/" target="_blank" rel="noopener noreferrer">OSINT Framework Knowledge Base</a>
          </h3>
        </div>
        <p class="clean-card-desc">Curated directory of OSINT tools, search engines, and intelligence gathering resources.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://osintframework.com/" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="roadmap" data-category="reverse" data-keywords="binary exploitation pwn buffer overflow rop return oriented programming shellcoding gdb pwntools aslr dep binary exploitation (pwn) roadmap foundations of user-space exploit development: memory allocation mechanics, stack buffer overflows, rop gadget chaining, shellcoding, format string flaws, and modern mitigation bypasses. binary exploitation (pwn) roadmap memory corruption, stack overflows, rop chains, shellcoding, and defense bypasses.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-rm"><i class="fi fi-br-route"></i> Roadmap</span>
          <span class="card-cat-pill">Reverse Engineering &amp; PWN</span>
          <h3 class="clean-card-title">
            <a href="https://fahemsec.com/roadmaps/exploitation" target="_blank" rel="noopener noreferrer">Binary Exploitation (PWN) Roadmap</a>
          </h3>
        </div>
        <p class="clean-card-desc">Memory corruption, stack overflows, ROP chains, shellcoding, and defense bypasses.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://fahemsec.com/roadmaps/exploitation" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="roadmap" data-category="web" data-keywords="owasp web api top 10 standard appsec vulnerabilities broken access control injection security misconfiguration owasp web &amp; api security standards the global consensus standard on the most critical security risks for web applications and modern api architectures, complete with risk models and mitigation controls. owasp web &amp; api security standards the global standard for critical vulnerabilities in web applications and modern apis.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-rm"><i class="fi fi-br-route"></i> Roadmap</span>
          <span class="card-cat-pill">Web &amp; API Security</span>
          <h3 class="clean-card-title">
            <a href="https://owasp.org/www-project-top-ten/" target="_blank" rel="noopener noreferrer">OWASP Web &amp; API Security Standards</a>
          </h3>
        </div>
        <p class="clean-card-desc">The global standard for critical vulnerabilities in web applications and modern APIs.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://owasp.org/www-project-top-ten/" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="cloud" data-keywords="cloudfox bishop fox aws azure attack paths situational awareness iam privilege escalation enumeration cloudfox: situational awareness for cloud testers  cloudfox: situational awareness for cloud testers cli tool for automating situational awareness and attack path discovery in cloud environments.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Cloud &amp; DevSecOps</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/BishopFox/cloudfox" target="_blank" rel="noopener noreferrer">CloudFox: Situational Awareness for Cloud Testers</a>
          </h3>
        </div>
        <p class="clean-card-desc">CLI tool for automating situational awareness and attack path discovery in cloud environments.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/BishopFox/cloudfox" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="cloud" data-keywords="hacking the cloud aws azure gcp cloud security iam escalation s3 bucket metadata service imds serverless lambda hacking the cloud (encyclopedia)  hacking the cloud (encyclopedia) encyclopedia of offensive tactics and privilege escalation techniques for aws, azure, and gcp.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Cloud &amp; DevSecOps</span>
          <h3 class="clean-card-title">
            <a href="https://hackingthe.cloud/" target="_blank" rel="noopener noreferrer">Hacking the Cloud (Encyclopedia)</a>
          </h3>
        </div>
        <p class="clean-card-desc">Encyclopedia of offensive tactics and privilege escalation techniques for AWS, Azure, and GCP.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://hackingthe.cloud/" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="cloud" data-keywords="scoutsuite ncc group multi cloud auditing compliance aws azure gcp alibaba cloud security posture scoutsuite: multi-cloud security auditing  scoutsuite: multi-cloud security auditing open-source multi-cloud security-posture auditing tool for aws, azure, and google cloud.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Cloud &amp; DevSecOps</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/nccgroup/ScoutSuite" target="_blank" rel="noopener noreferrer">ScoutSuite: Multi-Cloud Security Auditing</a>
          </h3>
        </div>
        <p class="clean-card-desc">Open-source multi-cloud security-posture auditing tool for AWS, Azure, and Google Cloud.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/nccgroup/ScoutSuite" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="foundations" data-keywords="0x7orvs tarek mostafa malware analysis reverse engineering threat intelligence ransomware nightspire akira triage ida x64dbg 0x70rvs research blog (tarek mostafa)  0x70rvs research blog (tarek mostafa) deep-dive malware analysis, ransomware reversing, and threat actor profiling by tarek mostafa.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Security Foundations</span>
          <h3 class="clean-card-title">
            <a href="https://7orvs.github.io/" target="_blank" rel="noopener noreferrer">0x70RVS Research Blog (Tarek Mostafa)</a>
          </h3>
        </div>
        <p class="clean-card-desc">Deep-dive malware analysis, ransomware reversing, and threat actor profiling by Tarek Mostafa.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://7orvs.github.io/" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="foundations" data-keywords="0x7ouda mahmoud yaqout digital forensics dfir incident response memory forensics threat hunting soc blue team 0x7ouda.sh research lab (mahmoud yaqout) deep-dive digital forensics, incident response, and memory forensics investigations by mahmoud yaqout.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Security Foundations</span>
          <h3 class="clean-card-title">
            <a href="https://0x7ouda.github.io/" target="_blank" rel="noopener noreferrer">0x7ouda.sh Research Lab (Mahmoud Yaqout)</a>
          </h3>
        </div>
        <p class="clean-card-desc">Deep-dive digital forensics, incident response, and memory forensics investigations by Mahmoud Yaqout.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://0x7ouda.github.io/" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="foundations" data-keywords="egypt security salaries egyptsecsalaries cybersecurity pay compensation benchmark market rates levels soc penetration testing appsec career egypt verified anonymous salary data egypt security salaries (egyptsecsalaries) verified, anonymous cybersecurity salary benchmark and market compensation intelligence for security professionals across egypt.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Security Foundations</span>
          <h3 class="clean-card-title">
            <a href="https://egyptsecsalaries.com/" target="_blank" rel="noopener noreferrer">Egypt Security Salaries (Market Compensation Benchmark)</a>
          </h3>
        </div>
        <p class="clean-card-desc">Verified, anonymous cybersecurity salary benchmark and market compensation intelligence for security professionals across Egypt.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://egyptsecsalaries.com/" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="foundations" data-keywords="owasp api security top 10 bola bfla mass assignment ssrf broken auth rest graphql swagger owasp api security top 10  owasp api security top 10 reference standard on the top 10 most critical security risks in modern rest/graphql apis.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Security Foundations</span>
          <h3 class="clean-card-title">
            <a href="https://owasp.org/www-project-api-security/" target="_blank" rel="noopener noreferrer">OWASP API Security Top 10</a>
          </h3>
        </div>
        <p class="clean-card-desc">Reference standard on the top 10 most critical security risks in modern REST/GraphQL APIs.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://owasp.org/www-project-api-security/" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="awesome android security ashishb vulnerable apps decompilers smali jadx apktool dex2jar android internals awesome android security collection  awesome android security collection curated collection of android security tools, vulnerable apps, and reversing resources.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/ashishb/android-security-awesome" target="_blank" rel="noopener noreferrer">Awesome Android Security Collection</a>
          </h3>
        </div>
        <p class="clean-card-desc">Curated collection of Android security tools, vulnerable apps, and reversing resources.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/ashishb/android-security-awesome" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="frida dynamic instrumentation code hooking tls pinning bypass memory tampering android ios runtime frida: dynamic code instrumentation toolkit  frida: dynamic code instrumentation toolkit dynamic code injection and instrumentation toolkit for android and ios runtime auditing.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://frida.re/" target="_blank" rel="noopener noreferrer">Frida: Dynamic Code Instrumentation Toolkit</a>
          </h3>
        </div>
        <p class="clean-card-desc">Dynamic code injection and instrumentation toolkit for Android and iOS runtime auditing.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://frida.re/" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="mobsf mobile security framework automated static dynamic analysis android apk ios ipa permissions secrets mobsf: mobile security framework  mobsf: mobile security framework automated framework for static and dynamic analysis of android and ios mobile applications.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/MobSF/Mobile-Security-Framework-MobSF" target="_blank" rel="noopener noreferrer">MobSF: Mobile Security Framework</a>
          </h3>
        </div>
        <p class="clean-card-desc">Automated framework for static and dynamic analysis of Android and iOS mobile applications.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/MobSF/Mobile-Security-Framework-MobSF" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="objection sensepost mobile exploration runtime frida keystore keychain ssl pinning jailbreak root detection objection: runtime mobile exploration  objection: runtime mobile exploration frida-powered runtime exploration toolkit for mobile assessment and ssl pinning bypass.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/sensepost/objection" target="_blank" rel="noopener noreferrer">Objection: Runtime Mobile Exploration</a>
          </h3>
        </div>
        <p class="clean-card-desc">Frida-powered runtime exploration toolkit for mobile assessment and SSL pinning bypass.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/sensepost/objection" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="droidhunter hexsecteam android security assessment framework adb device management apk analysis network checks vulnerability scanning remote control tools droidhunter: android security assessment framework cli-based framework for android assessment, adb management, apk analysis, and scanning.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/hexsecteam/DroidHunter" target="_blank" rel="noopener noreferrer">DroidHunter: Android Security Assessment Framework</a>
          </h3>
        </div>
        <p class="clean-card-desc">CLI-based framework for Android assessment, ADB management, APK analysis, and scanning.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/hexsecteam/DroidHunter" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="selimdroid selimwdev automated android dynamic security scanner runtime auditing mobile pentest apk instrumentation selimdroid: automated android dynamic scanner automated dynamic runtime security scanner for android vulnerability discovery.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/selimwdev/SelimDroid" target="_blank" rel="noopener noreferrer">SelimDroid: Automated Android Dynamic Scanner</a>
          </h3>
        </div>
        <p class="clean-card-desc">Automated dynamic runtime security scanner for Android vulnerability discovery.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/selimwdev/SelimDroid" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="network" data-keywords="awesome wifi pentest wireless pentesting matter0x00 802.11 wpa3 802.1x eap cwp red team aircrack-ng hashcat rogue ap evil twin wireless pentest notes awesome wi-fi pentest: the attacker's playbook comprehensive offensive field reference and study notes covering 802.11 standards, wpa3, enterprise 802.1x, and red-team wireless testing.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Active Directory &amp; Network</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/Matter0x00/AWESOME-Wifi-Pentest" target="_blank" rel="noopener noreferrer">Awesome Wi-Fi Pentest (Wireless PenTest Notes)</a>
          </h3>
        </div>
        <p class="clean-card-desc">Comprehensive field reference for wireless security: 802.11, WPA3, 802.1X enterprise audits, and offensive tradecraft.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/Matter0x00/AWESOME-Wifi-Pentest" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="network" data-keywords="bloodhound sharphound specterops active directory attack path graph theory domain admin lateral movement bloodhound community edition (specterops)  bloodhound community edition (specterops) graph theory tool for discovering hidden attack paths in active directory and azure environments.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Active Directory &amp; Network</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/SpecterOps/BloodHound" target="_blank" rel="noopener noreferrer">BloodHound Community Edition (SpecterOps)</a>
          </h3>
        </div>
        <p class="clean-card-desc">Graph theory tool for discovering hidden attack paths in Active Directory and Azure environments.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/SpecterOps/BloodHound" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="network" data-keywords="ad cs active directory certificate services specterops certified pre-owned esc1 esc8 esc13 pki certification authority certified pre-owned: ad cs exploitation whitepaper  certified pre-owned: ad cs exploitation whitepaper groundbreaking research whitepaper detailing active directory certificate services attacks.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Active Directory &amp; Network</span>
          <h3 class="clean-card-title">
            <a href="https://specterops.io/wp-content/uploads/sites/3/2022/06/Certified_Pre-Owned.pdf" target="_blank" rel="noopener noreferrer">Certified Pre-Owned: AD CS Exploitation Whitepaper</a>
          </h3>
        </div>
        <p class="clean-card-desc">Groundbreaking research whitepaper detailing Active Directory Certificate Services attacks.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://specterops.io/wp-content/uploads/sites/3/2022/06/Certified_Pre-Owned.pdf" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="network" data-keywords="ligolo-ng tunneling pivoting tun interface lateral movement proxy socks5 multi-homed internal networks ligolo-ng: advanced pivoting &amp; tunneling  ligolo-ng: advanced pivoting &amp; tunneling lightweight, high-performance tunneling tool using tun interfaces for internal network pivoting.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Active Directory &amp; Network</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/nicocha30/ligolo-ng" target="_blank" rel="noopener noreferrer">Ligolo-ng: Advanced Pivoting &amp; Tunneling</a>
          </h3>
        </div>
        <p class="clean-card-desc">Lightweight, high-performance tunneling tool using TUN interfaces for internal network pivoting.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/nicocha30/ligolo-ng" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="network" data-keywords="nmap network scanner nse scripts port scanning banner grabbing service enumeration gordon lyon fyodor nmap network scanning &amp; nse reference  nmap network scanning &amp; nse reference the industry-standard network discovery, port scanning, and vulnerability detection tool.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Active Directory &amp; Network</span>
          <h3 class="clean-card-title">
            <a href="https://nmap.org/book/man.html" target="_blank" rel="noopener noreferrer">Nmap Network Scanning &amp; NSE Reference</a>
          </h3>
        </div>
        <p class="clean-card-desc">The industry-standard network discovery, port scanning, and vulnerability detection tool.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://nmap.org/book/man.html" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="network" data-keywords="the hacker recipes chews active directory kerberos as-rep roasting kerberoasting ntlm relay coerce petitpotam ldap the hacker recipes (ad &amp; network attacks)  the hacker recipes (ad &amp; network attacks) hands-on cheat sheet for active directory, kerberos, and internal network exploitation.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Active Directory &amp; Network</span>
          <h3 class="clean-card-title">
            <a href="https://www.thehacker.recipes/" target="_blank" rel="noopener noreferrer">The Hacker Recipes (AD &amp; Network Attacks)</a>
          </h3>
        </div>
        <p class="clean-card-desc">Hands-on cheat sheet for Active Directory, Kerberos, and internal network exploitation.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://www.thehacker.recipes/" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="osint" data-keywords="bellingcat investigation toolkit satellite imagery flight tracking digital verification open source research bellingcat online investigation toolkit  bellingcat online investigation toolkit digital forensics, geolocation, satellite imagery, and open-source investigative tools.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">OSINT &amp; Intelligence</span>
          <h3 class="clean-card-title">
            <a href="https://www.bellingcat.com/resources/how-tos/2021/04/09/investigating-the-internet-bellingcats-online-investigation-toolkit/" target="_blank" rel="noopener noreferrer">Bellingcat Online Investigation Toolkit</a>
          </h3>
        </div>
        <p class="clean-card-desc">Digital forensics, geolocation, satellite imagery, and open-source investigative tools.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://www.bellingcat.com/resources/how-tos/2021/04/09/investigating-the-internet-bellingcats-online-investigation-toolkit/" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="privesc" data-keywords="gtfobins unix linux binaries suid sudo capabilities privilege escalation reverse shells bypass escape gtfobins: unix binaries privesc catalog  gtfobins: unix binaries privesc catalog curated list of unix binaries usable for security restrictions bypass and privilege escalation.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">PrivEsc &amp; Post-Exploit</span>
          <h3 class="clean-card-title">
            <a href="https://gtfobins.github.io/" target="_blank" rel="noopener noreferrer">GTFOBins: Unix Binaries PrivEsc Catalog</a>
          </h3>
        </div>
        <p class="clean-card-desc">Curated list of Unix binaries usable for security restrictions bypass and privilege escalation.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://gtfobins.github.io/" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="privesc" data-keywords="hacktricks carlos polop privilege escalation network pivoting active directory cloud forensics pentesting wiki hacktricks knowledge base  hacktricks knowledge base massive offensive security wiki covering web, network, cloud, and privilege escalation.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">PrivEsc &amp; Post-Exploit</span>
          <h3 class="clean-card-title">
            <a href="https://book.hacktricks.xyz/" target="_blank" rel="noopener noreferrer">HackTricks Knowledge Base</a>
          </h3>
        </div>
        <p class="clean-card-desc">Massive offensive security wiki covering web, network, cloud, and privilege escalation.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://book.hacktricks.xyz/" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="privesc" data-keywords="lolbas windows binaries scripts lolbins living off the land certutil msiexec mshta rundll32 defense evasion persistence lolbas: living off the land binaries (windows)  lolbas: living off the land binaries (windows) catalog of native windows binaries and scripts usable for defense evasion and post-exploit.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">PrivEsc &amp; Post-Exploit</span>
          <h3 class="clean-card-title">
            <a href="https://lolbas-project.github.io/" target="_blank" rel="noopener noreferrer">LOLBAS: Living Off The Land Binaries (Windows)</a>
          </h3>
        </div>
        <p class="clean-card-desc">Catalog of native Windows binaries and scripts usable for defense evasion and post-exploit.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://lolbas-project.github.io/" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="privesc" data-keywords="peass-ng linpeas winpeas privilege escalation awesome scripts carloss polop automated audit unquoted service paths token abuse peass-ng: linpeas &amp; winpeas suite  peass-ng: linpeas &amp; winpeas suite privilege escalation audit scripts for automated misconfiguration discovery on linux and windows.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">PrivEsc &amp; Post-Exploit</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/peass-ng/PEASS-ng" target="_blank" rel="noopener noreferrer">PEASS-ng: LinPEAS &amp; WinPEAS Suite</a>
          </h3>
        </div>
        <p class="clean-card-desc">Privilege escalation audit scripts for automated misconfiguration discovery on Linux and Windows.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/peass-ng/PEASS-ng" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="reverse" data-keywords="ghidra nsa software reverse engineering disassembler decompiler byte code analysis plugins java ghidra sre framework (nsa)  ghidra sre framework (nsa) free open-source software reverse engineering suite with decompiler and disassembler.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Reverse Engineering &amp; PWN</span>
          <h3 class="clean-card-title">
            <a href="https://ghidra-sre.org/" target="_blank" rel="noopener noreferrer">Ghidra SRE Framework (NSA)</a>
          </h3>
        </div>
        <p class="clean-card-desc">Free open-source software reverse engineering suite with decompiler and disassembler.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://ghidra-sre.org/" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="reverse" data-keywords="malwarebazaar abuse ch malware samples sha256 hashes threat intelligence sandbox yara rules malwarebazaar (abuse.ch)  malwarebazaar (abuse.ch) community repository of verified malware samples and threat intelligence hashes.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Reverse Engineering &amp; PWN</span>
          <h3 class="clean-card-title">
            <a href="https://bazaar.abuse.ch/" target="_blank" rel="noopener noreferrer">MalwareBazaar (abuse.ch)</a>
          </h3>
        </div>
        <p class="clean-card-desc">Community repository of verified malware samples and threat intelligence hashes.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://bazaar.abuse.ch/" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="reverse" data-keywords="nightmare guyinatuxedo binary exploitation pwn stack buffer overflow rop return oriented programming format string ctf nightmare: hands-on binary exploitation  nightmare: hands-on binary exploitation comprehensive course on binary exploitation, stack overflows, format strings, and rop.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Reverse Engineering &amp; PWN</span>
          <h3 class="clean-card-title">
            <a href="https://guyinatuxedo.github.io/" target="_blank" rel="noopener noreferrer">Nightmare: Hands-On Binary Exploitation</a>
          </h3>
        </div>
        <p class="clean-card-desc">Comprehensive course on binary exploitation, stack overflows, format strings, and ROP.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://guyinatuxedo.github.io/" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="web" data-keywords="bvxbuster ixzodiak web fuzzing vulnerability discovery bug bounty penetration testing ctf directory fuzzing parameter discovery bvxbuster: web fuzzing &amp; vulnerability discovery high-performance web fuzzing and vulnerability discovery framework for bug bounty and ctfs.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Web &amp; API Security</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/ixZODiAK/BVxBuster" target="_blank" rel="noopener noreferrer">BVxBuster: Web Fuzzing &amp; Vulnerability Discovery</a>
          </h3>
        </div>
        <p class="clean-card-desc">High-performance web fuzzing and vulnerability discovery framework for bug bounty and CTFs.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/ixZODiAK/BVxBuster" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="web" data-keywords="assetnote wordlists recon routing parameters content discovery fuzzing technology discovery assetnote automated wordlists  assetnote automated wordlists continuously updated wordlists mined from high-traffic internet technologies and apis.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Web &amp; API Security</span>
          <h3 class="clean-card-title">
            <a href="https://wordlists.assetnote.io/" target="_blank" rel="noopener noreferrer">Assetnote Automated Wordlists</a>
          </h3>
        </div>
        <p class="clean-card-desc">Continuously updated wordlists mined from high-traffic internet technologies and APIs.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://wordlists.assetnote.io/" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="web" data-keywords="owasp wstg web security testing guide standard checklist authorization input validation session crypto owasp web security testing guide (wstg v4.2)  owasp web security testing guide (wstg v4.2) comprehensive technical guide for testing the security of web applications and web services.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Web &amp; API Security</span>
          <h3 class="clean-card-title">
            <a href="https://owasp.org/www-project-web-security-testing-guide/" target="_blank" rel="noopener noreferrer">OWASP Web Security Testing Guide (WSTG v4.2)</a>
          </h3>
        </div>
        <p class="clean-card-desc">Comprehensive technical guide for testing the security of web applications and web services.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://owasp.org/www-project-web-security-testing-guide/" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="web" data-keywords="payloadsallthethings swissky sqli xss rce ssti csrf lfi rfi bypass cheatsheet git payloads payloadsallthethings  payloadsallthethings extensive repository of bypass payloads, cheatsheets, and exploit syntax for web penetration testing.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Web &amp; API Security</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/swisskyrepo/PayloadsAllTheThings" target="_blank" rel="noopener noreferrer">PayloadsAllTheThings</a>
          </h3>
        </div>
        <p class="clean-card-desc">Extensive repository of bypass payloads, cheatsheets, and exploit syntax for web penetration testing.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/swisskyrepo/PayloadsAllTheThings" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="web" data-keywords="portswigger web security academy burp suite labs sqli xss ssrf csrf cors oauth request smuggling business logic portswigger web security academy  portswigger web security academy free interactive hands-on laboratories covering owasp web vulnerabilities and burp suite.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Web &amp; API Security</span>
          <h3 class="clean-card-title">
            <a href="https://portswigger.net/web-security" target="_blank" rel="noopener noreferrer">PortSwigger Web Security Academy</a>
          </h3>
        </div>
        <p class="clean-card-desc">Free interactive hands-on laboratories covering OWASP web vulnerabilities and Burp Suite.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://portswigger.net/web-security" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="web" data-keywords="seclists daniel miessler fuzzing bruteforce usernames passwords common web directories patterns seclists repository  seclists repository the security tester&#x27;s essential collection of usernames, passwords, urls, and fuzzing payloads.">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Web &amp; API Security</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/danielmiessler/SecLists" target="_blank" rel="noopener noreferrer">SecLists Repository</a>
          </h3>
        </div>
        <p class="clean-card-desc">The security tester&#x27;s essential collection of usernames, passwords, URLs, and fuzzing payloads.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/danielmiessler/SecLists" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="web" data-keywords="ffuf fast web fuzzer go directory discovery fuzzing vhost parameters endpoint brute force web security bug bounty">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Web &amp; API Security</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/ffuf/ffuf" target="_blank" rel="noopener noreferrer">ffuf: High-Speed Web Fuzzing Suite</a>
          </h3>
        </div>
        <p class="clean-card-desc">Blazing-fast CLI web fuzzer in Go for discovering endpoints, directories, virtual hosts, and parameters.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/ffuf/ffuf" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="web" data-keywords="caido rust lightweight burp suite web security proxy intercepting replay http https bug bounty">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Web &amp; API Security</span>
          <h3 class="clean-card-title">
            <a href="https://caido.io/" target="_blank" rel="noopener noreferrer">Caido: Lightweight Web Security Toolkit</a>
          </h3>
        </div>
        <p class="clean-card-desc">Modern, lightweight Burp Suite alternative written in Rust with fast proxying and replay capabilities.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://caido.io/" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="web" data-keywords="nuclei projectdiscovery vulnerability scanner yaml templates cve automation bug bounty recon">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Web &amp; API Security</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/projectdiscovery/nuclei" target="_blank" rel="noopener noreferrer">Nuclei: Fast Community-Powered Vulnerability Scanner</a>
          </h3>
        </div>
        <p class="clean-card-desc">Fast and customizable vulnerability scanner based on community-curated YAML templates.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/projectdiscovery/nuclei" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="web" data-keywords="subfinder projectdiscovery recon subdomain enumeration passive reconnaissance dns attack surface">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Web &amp; API Security</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/projectdiscovery/subfinder" target="_blank" rel="noopener noreferrer">Subfinder: Fast Subdomain Enumeration Tool</a>
          </h3>
        </div>
        <p class="clean-card-desc">Passive subdomain enumeration tool that discovers valid subdomains using passive online sources.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/projectdiscovery/subfinder" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="web" data-keywords="kiterunner assetnote api discovery swagger graphql rest endpoints fuzzing routes">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Web &amp; API Security</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/assetnote/kiterunner" target="_blank" rel="noopener noreferrer">Kiterunner: API Endpoint &amp; Route Discovery</a>
          </h3>
        </div>
        <p class="clean-card-desc">High-speed context-aware API fuzzer tailored for modern REST, GraphQL, and Swagger routes.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/assetnote/kiterunner" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="web" data-keywords="katana projectdiscovery web crawler spider endpoint discovery scraping javascript parsing recon">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Web &amp; API Security</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/projectdiscovery/katana" target="_blank" rel="noopener noreferrer">Katana: High-Performance Web Crawler</a>
          </h3>
        </div>
        <p class="clean-card-desc">Next-generation crawling and spidering framework for web applications and API surfaces.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/projectdiscovery/katana" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="web" data-keywords="sqlmap sqli sql injection database takeover automated exploitation database extraction rce">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Web &amp; API Security</span>
          <h3 class="clean-card-title">
            <a href="https://sqlmap.org/" target="_blank" rel="noopener noreferrer">SQLMap: Automatic SQL Injection &amp; Takeover</a>
          </h3>
        </div>
        <p class="clean-card-desc">Open-source penetration testing tool that automates detecting and exploiting SQL injection flaws.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://sqlmap.org/" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="web" data-keywords="xss cross site scripting portswigger cheat sheet payloads waf bypass vectors dom xss burp suite">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Web &amp; API Security</span>
          <h3 class="clean-card-title">
            <a href="https://portswigger.net/web-security/cross-site-scripting/cheat-sheet" target="_blank" rel="noopener noreferrer">PortSwigger XSS Cheat Sheet</a>
          </h3>
        </div>
        <p class="clean-card-desc">Interactive encyclopedia of modern cross-site scripting vectors, WAF bypasses, and browser execution payloads.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://portswigger.net/web-security/cross-site-scripting/cheat-sheet" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="jadx decompiler dex java apk reverse engineering smali android static analysis gui cli">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/skylot/jadx" target="_blank" rel="noopener noreferrer">JADX: Dex to Java Decompiler (GUI &amp; CLI)</a>
          </h3>
        </div>
        <p class="clean-card-desc">The industry-standard tool for decompiling Android DEX and APK files into readable Java source code.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/skylot/jadx" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="apktool apk smali decoding rebuilding manifest resources android reversing patch">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://apktool.org/" target="_blank" rel="noopener noreferrer">Apktool: Decode &amp; Rebuild Android Binary APKs</a>
          </h3>
        </div>
        <p class="clean-card-desc">Essential tool for decoding APK resources to nearly original form and rebuilding after modification.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://apktool.org/" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="owasp masvs mastg mobile application security testing guide android ios verification standard baseline">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://mas.owasp.org/" target="_blank" rel="noopener noreferrer">OWASP MASVS &amp; MASTG: Mobile Security Standard</a>
          </h3>
        </div>
        <p class="clean-card-desc">The definitive security standard and testing guide for iOS and Android application security.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://mas.owasp.org/" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="medusa frida dynamic instrumentation android hooking memory dump trace interception runtime">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/medusax/medusa" target="_blank" rel="noopener noreferrer">Medusa: Extensible Frida Mobile Framework</a>
          </h3>
        </div>
        <p class="clean-card-desc">Powerful Frida-based dynamic analysis framework for tracing and intercepting Android app behaviors.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/medusax/medusa" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="scrcpy genymobile android screen mirror usb control device physical testing adb mobile">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/Genymobile/scrcpy" target="_blank" rel="noopener noreferrer">Scrcpy: High-Performance Android Display &amp; Control</a>
          </h3>
        </div>
        <p class="clean-card-desc">Lightweight utility to display and control physical Android devices over USB or TCP/IP without root.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/Genymobile/scrcpy" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="frida snippets ssl pinning root detection bypass certificate unpinning hooks android ios runtime">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/iddoeldor/frida-snippets" target="_blank" rel="noopener noreferrer">Frida Snippets: SSL Pinning &amp; Root Bypass Collection</a>
          </h3>
        </div>
        <p class="clean-card-desc">Curated collection of practical Frida scripts for SSL unpinning, root bypass, and crypto inspection.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/iddoeldor/frida-snippets" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="network" data-keywords="netexec nxc crackmapexec active directory smb winrm ldap mssql rdp spray lateral movement post exploitation">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Active Directory &amp; Network</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/Pennyw0rth/NetExec" target="_blank" rel="noopener noreferrer">NetExec (nxc): Active Directory &amp; Network Auditing</a>
          </h3>
        </div>
        <p class="clean-card-desc">The modern successor to CrackMapExec for automating security assessments of large Active Directory networks.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/Pennyw0rth/NetExec" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="network" data-keywords="impacket fortra secretsdump psexec wmiexec ticketer ntlmrelayx active directory kerberos smb">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Active Directory &amp; Network</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/fortra/impacket" target="_blank" rel="noopener noreferrer">Impacket: Network Protocol &amp; Exploit Suite</a>
          </h3>
        </div>
        <p class="clean-card-desc">Essential Python collection for crafting network packets, dumping NTDS secrets, and executing remote commands.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/fortra/impacket" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="network" data-keywords="mimikatz gentilkiwi lsass dump kerberos tickets pass the hash golden ticket silver ticket dpapi lsa">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Active Directory &amp; Network</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/gentilkiwi/mimikatz" target="_blank" rel="noopener noreferrer">Mimikatz: Windows Credential &amp; Kerberos Extraction</a>
          </h3>
        </div>
        <p class="clean-card-desc">The landmark Windows post-exploitation tool for extracting plaintext passwords, hashes, and Kerberos tickets.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/gentilkiwi/mimikatz" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="network" data-keywords="certipy ly4k ad cs active directory certificate services esc1 esc8 domain privilege escalation pki">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Active Directory &amp; Network</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/ly4k/Certipy" target="_blank" rel="noopener noreferrer">Certipy: AD CS Enumeration &amp; Exploitation</a>
          </h3>
        </div>
        <p class="clean-card-desc">Comprehensive tool for analyzing, enumerating, and exploiting misconfigured Active Directory Certificate Services.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/ly4k/Certipy" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="network" data-keywords="chisel tunneling pivoting socks5 proxy port forwarding firewall evasion reverse tunnel network">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Active Directory &amp; Network</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/jpillora/chisel" target="_blank" rel="noopener noreferrer">Chisel: Fast Network Pivoting &amp; Port Forwarding</a>
          </h3>
        </div>
        <p class="clean-card-desc">Fast TCP/UDP tunnel transported over HTTP and secured via SSH, built for enterprise pivoting.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/jpillora/chisel" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="network" data-keywords="responder spiderlabs llmnr nbt-ns mdns poisoning netntlm rogue authentication relay hash capture">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Active Directory &amp; Network</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/SpiderLabs/Responder" target="_blank" rel="noopener noreferrer">Responder: LLMNR, NBT-NS &amp; MDNS Poisoning Toolkit</a>
          </h3>
        </div>
        <p class="clean-card-desc">Offensive tool for poisoning multicast name resolution requests and capturing NetNTLM credentials.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/SpiderLabs/Responder" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="reverse" data-keywords="cyberchef gchq decoding hashing base64 hex deobfuscation crypto analysis data conversion cyber swiss knife">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Reverse Engineering</span>
          <h3 class="clean-card-title">
            <a href="https://gchq.github.io/CyberChef/" target="_blank" rel="noopener noreferrer">CyberChef: The Cyber Swiss Army Knife (GCHQ)</a>
          </h3>
        </div>
        <p class="clean-card-desc">Web application for analyzing and decoding data, encryption formats, compression, and regex matching.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://gchq.github.io/CyberChef/" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="reverse" data-keywords="x64dbg debugger windows assembly disassembly malware analysis reverse engineering breakpoints x86 x64">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Reverse Engineering</span>
          <h3 class="clean-card-title">
            <a href="https://x64dbg.com/" target="_blank" rel="noopener noreferrer">x64dbg: Windows Binary Debugging Platform</a>
          </h3>
        </div>
        <p class="clean-card-desc">Modern, open-source x64 and x32 debugger for Windows with assembly disassembly and memory inspection.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://x64dbg.com/" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="privesc" data-keywords="lse linux smart enumeration privilege escalation bash sudo suid cron capabilities privesc local">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Privilege Escalation</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/diego-treitos/linux-smart-enumeration" target="_blank" rel="noopener noreferrer">Linux Smart Enumeration (LSE)</a>
          </h3>
        </div>
        <p class="clean-card-desc">Clean Linux privilege escalation script with graduated verbosity levels to highlight privilege flaws.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/diego-treitos/linux-smart-enumeration" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="cloud" data-keywords="prowler cloud security aws azure gcp kubernetes cis benchmark compliance iam audits posture">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Cloud &amp; DevSecOps</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/prowler-cloud/prowler" target="_blank" rel="noopener noreferrer">Prowler: Multi-Cloud Security Assessment Engine</a>
          </h3>
        </div>
        <p class="clean-card-desc">Comprehensive security tool for AWS, Azure, GCP, and Kubernetes security assessments and CIS benchmarks.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/prowler-cloud/prowler" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
      <article class="clean-card" data-type="resource" data-category="web" data-keywords="httpx projectdiscovery http prober probe tech detection status codes headers recon">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Web &amp; API Security</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/projectdiscovery/httpx" target="_blank" rel="noopener noreferrer">httpx: Fast &amp; Multi-Purpose HTTP Prober</a>
          </h3>
        </div>
        <p class="clean-card-desc">Fast HTTP toolkit for probing multiple hosts, detecting technologies, status codes, and TLS data.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/projectdiscovery/httpx" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="web" data-keywords="arjun s0md3v parameter discovery hidden query params json fuzzing endpoints web">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Web &amp; API Security</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/s0md3v/Arjun" target="_blank" rel="noopener noreferrer">Arjun: HTTP Parameter Discovery Suite</a>
          </h3>
        </div>
        <p class="clean-card-desc">High-precision CLI parameter discovery tool to uncover hidden query, body, and JSON parameters.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/s0md3v/Arjun" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="web" data-keywords="dalfox hahwul xss scanner dom reflected parameter analysis automation bug bounty">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Web &amp; API Security</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/hahwul/dalfox" target="_blank" rel="noopener noreferrer">DalFox: Powerful Parameter Analysis &amp; XSS Scanner</a>
          </h3>
        </div>
        <p class="clean-card-desc">Fast, parameter analysis and XSS scanner engine designed for high-confidence vulnerability finding.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/hahwul/dalfox" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="web" data-keywords="dirsearch maurosoria directory brute force paths admin panel discovery web fuzzing">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Web &amp; API Security</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/maurosoria/dirsearch" target="_blank" rel="noopener noreferrer">dirsearch: Advanced Web Path Scanner</a>
          </h3>
        </div>
        <p class="clean-card-desc">Mature, multi-threaded directory and file brute-forcer with wordlist management and proxy support.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/maurosoria/dirsearch" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="web" data-keywords="jwt_tool ticarpi jwt json web token none algorithm forging cracking hmac rsa">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Web &amp; API Security</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/ticarpi/jwt_tool" target="_blank" rel="noopener noreferrer">jwt_tool: JSON Web Token Exploitation Suite</a>
          </h3>
        </div>
        <p class="clean-card-desc">Comprehensive toolkit for validating, forging, cracking, and tampering with JSON Web Tokens (JWT).</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/ticarpi/jwt_tool" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="web" data-keywords="gittools internetwache exposed git repository dumper source code extraction leak">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Web &amp; API Security</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/internetwache/GitTools" target="_blank" rel="noopener noreferrer">GitTools: Exposed .git Repository Dumper</a>
          </h3>
        </div>
        <p class="clean-card-desc">Utility suite to find, dump, and extract source code from publicly accessible .git repositories.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/internetwache/GitTools" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="web" data-keywords="graphqlmap swisskyrepo graphql api introspection schema query mutation injection">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Web &amp; API Security</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/swisskyrepo/GraphQLmap" target="_blank" rel="noopener noreferrer">GraphQLmap: GraphQL Auditing Engine</a>
          </h3>
        </div>
        <p class="clean-card-desc">CLI auditing tool to interrogate GraphQL endpoints for introspection, queries, and mutations.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/swisskyrepo/GraphQLmap" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="web" data-keywords="smuggler defparam http request smuggling desync cl te te cl transfer encoding rfc">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Web &amp; API Security</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/defparam/smuggler" target="_blank" rel="noopener noreferrer">Smuggler: HTTP Request Smuggling Scanner</a>
          </h3>
        </div>
        <p class="clean-card-desc">Specialized Python 3 engine for detecting and exploiting HTTP Request Smuggling vulnerabilities.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/defparam/smuggler" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="web" data-keywords="trufflehog trufflesecurity secrets scanner api keys tokens private credentials git leak">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Web &amp; API Security</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/trufflesecurity/trufflehog" target="_blank" rel="noopener noreferrer">TruffleHog: High-Entropy Secrets Scanner</a>
          </h3>
        </div>
        <p class="clean-card-desc">High-performance secrets scanner that detects API keys, private credentials, and tokens across files and git history.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/trufflesecurity/trufflehog" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="bytecode viewer konloch java android decompiler apk dex jar reverse engineering workbench">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/Konloch/bytecode-viewer" target="_blank" rel="noopener noreferrer">Bytecode Viewer: Java &amp; Android Reverse Suite</a>
          </h3>
        </div>
        <p class="clean-card-desc">Unified GUI workbench bundling Procyon, CFR, Fernflower, and Dex2Jar for in-depth bytecode reversing.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/Konloch/bytecode-viewer" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="apkleaks dwisiswant0 secrets scanner hardcoded api keys uri endpoints android apk">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/dwisiswant0/apkleaks" target="_blank" rel="noopener noreferrer">APKLeaks: Secret &amp; URI Scanner for APKs</a>
          </h3>
        </div>
        <p class="clean-card-desc">Automated tool that scans decompiled APK source code for sensitive URIs, endpoints, and hardcoded secrets.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/dwisiswant0/apkleaks" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="rms runtime mobile security frida web gui hooking dynamic analysis android ios">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/m0bilesecurity/RMS-Runtime-Mobile-Security" target="_blank" rel="noopener noreferrer">RMS: Runtime Mobile Security (Web Interface for Frida)</a>
          </h3>
        </div>
        <p class="clean-card-desc">Web-based GUI interface powered by Frida to dynamically monitor and intercept mobile app calls at runtime.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/m0bilesecurity/RMS-Runtime-Mobile-Security" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="dex2jar pxb1988 android dex classes jar java bytecode reverse engineering">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/pxb1988/dex2jar" target="_blank" rel="noopener noreferrer">dex2jar: Android DEX to Java Class Translator</a>
          </h3>
        </div>
        <p class="clean-card-desc">Foundational tools to convert Android .dex format into standard Java .class JAR archives.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/pxb1988/dex2jar" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="ios frida scripts jailbreak detection bypass keychain dump method swizzling mobile">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/interference-security/frida-scripts" target="_blank" rel="noopener noreferrer">iOS Frida Scripts Collection</a>
          </h3>
        </div>
        <p class="clean-card-desc">Handy repository of Frida hooks for iOS jailbreak bypass, Keychain dumping, and method swizzling.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/interference-security/frida-scripts" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="network" data-keywords="kerbrute ropnop kerberos user enumeration password spray pre auth active directory">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Active Directory &amp; Network</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/ropnop/kerbrute" target="_blank" rel="noopener noreferrer">Kerbrute: Kerberos Brute-Force &amp; Username Enumeration</a>
          </h3>
        </div>
        <p class="clean-card-desc">Rapid tool for Kerberos pre-authentication brute forcing, user enumeration, and password spraying.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/ropnop/kerbrute" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="network" data-keywords="coercer p0dalirius petitpotam dfscoerce shadowcoerce rpc coercion active directory relay">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Active Directory &amp; Network</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/p0dalirius/Coercer" target="_blank" rel="noopener noreferrer">Coercer: Windows Authentication Coercion Engine</a>
          </h3>
        </div>
        <p class="clean-card-desc">Automates forcing Windows servers to authenticate to external SMB/HTTP listeners across diverse RPC protocols.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/p0dalirius/Coercer" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="network" data-keywords="bloodhound.py fox-it ingestor active directory graph neo4j python remote enumeration">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Active Directory &amp; Network</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/fox-it/BloodHound.py" target="_blank" rel="noopener noreferrer">BloodHound.py: Python Active Directory Ingestor</a>
          </h3>
        </div>
        <p class="clean-card-desc">Pure Python ingestor for BloodHound to collect active directory relationship graphs from non-domain systems.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/fox-it/BloodHound.py" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="network" data-keywords="powerview powersploit powershell active directory situational awareness ldap enumeration">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Active Directory &amp; Network</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/PowerShellMafia/PowerSploit" target="_blank" rel="noopener noreferrer">PowerView: Comprehensive PowerShell AD Situational Awareness</a>
          </h3>
        </div>
        <p class="clean-card-desc">The landmark PowerShell script for querying Active Directory domain trusts, group policies, and user permissions.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/PowerShellMafia/PowerSploit" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="network" data-keywords="rubeus ghostpack c# kerberos kerberoasting asrep roasting golden ticket tgt ticket">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Active Directory &amp; Network</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/GhostPack/Rubeus" target="_blank" rel="noopener noreferrer">Rubeus: Raw C# Kerberos Interaction &amp; Abuse</a>
          </h3>
        </div>
        <p class="clean-card-desc">C# toolset designed for raw Kerberos interaction, Kerberoasting, AS-REP roasting, and ticket requests.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/GhostPack/Rubeus" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="network" data-keywords="snaffler snaffcon smb network share secrets certificates passwords connection strings">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Active Directory &amp; Network</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/SnaffCon/Snaffler" target="_blank" rel="noopener noreferrer">Snaffler: Enterprise Network Share Credential Finder</a>
          </h3>
        </div>
        <p class="clean-card-desc">C# tool for discovery of sensitive files, connection strings, and certificates across enterprise SMB shares.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/SnaffCon/Snaffler" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="privesc" data-keywords="beroot alessandroz privilege escalation checker windows linux macos misconfiguration">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Privilege Escalation</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/AlessandroZ/BeRoot" target="_blank" rel="noopener noreferrer">BeRoot: Multi-Platform Privilege Escalation Checker</a>
          </h3>
        </div>
        <p class="clean-card-desc">Post-exploitation tool checking for local privilege escalation vectors on Windows, Linux, and macOS.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/AlessandroZ/BeRoot" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="privesc" data-keywords="watson rasta mouse windows privilege escalation missing kbs patch kernel exploit c#">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Privilege Escalation</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/rasta-mouse/Watson" target="_blank" rel="noopener noreferrer">Watson: Windows Missing KBs &amp; Exploit Recommender</a>
          </h3>
        </div>
        <p class="clean-card-desc">C# .NET tool that inspects the local Windows host for missing patches and highlights matching kernel exploits.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/rasta-mouse/Watson" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="reverse" data-keywords="pwntools gallopsled pwn exploit development binary buffer overflow rop shellcode ctf">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Reverse Engineering</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/Gallopsled/pwntools" target="_blank" rel="noopener noreferrer">pwntools: CTF Framework &amp; Exploit Development</a>
          </h3>
        </div>
        <p class="clean-card-desc">The premier Python framework for rapid prototyping of binary exploits, shellcoding, and socket interaction.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/Gallopsled/pwntools" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="reverse" data-keywords="ropgadget jonathan salwan rop return oriented programming binary gadgets elf pe">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Reverse Engineering</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/JonathanSalwan/ROPgadget" target="_blank" rel="noopener noreferrer">ROPgadget: Binary Gadget Search &amp; ROP Generator</a>
          </h3>
        </div>
        <p class="clean-card-desc">Command-line tool that finds ROP and JOP gadgets in ELF/PE binaries to assist in crafting return-oriented exploits.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/JonathanSalwan/ROPgadget" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="reverse" data-keywords="radare2 r2 reverse engineering disassembly debugging binary analysis elf pe unix">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Reverse Engineering</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/radareorg/radare2" target="_blank" rel="noopener noreferrer">radare2: UNIX-Like Reverse Engineering Framework</a>
          </h3>
        </div>
        <p class="clean-card-desc">Open-source command-line framework for binary analysis, disassembly, debugging, and hex editing.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/radareorg/radare2" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="cloud" data-keywords="pacu rhino security labs aws amazon cloud penetration testing iam privesc s3">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Cloud &amp; DevSecOps</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/RhinoSecurityLabs/pacu" target="_blank" rel="noopener noreferrer">Pacu: AWS Posture Exploitation Framework</a>
          </h3>
        </div>
        <p class="clean-card-desc">Modular open-source AWS exploitation framework created by Rhino Security Labs for cloud penetration testing.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/RhinoSecurityLabs/pacu" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="osint" data-keywords="sherlock sherlock-project osint username social media reconnaissance hunter account">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">OSINT</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/sherlock-project/sherlock" target="_blank" rel="noopener noreferrer">Sherlock: Username Reconnaissance Across Social Networks</a>
          </h3>
        </div>
        <p class="clean-card-desc">High-speed OSINT tool to hunt down social media accounts by target username across hundreds of platforms.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/sherlock-project/sherlock" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="osint" data-keywords="spiderfoot smicallef osint automation reconnaissance threat intelligence ip domain email">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">OSINT</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/smicallef/spiderfoot" target="_blank" rel="noopener noreferrer">SpiderFoot: Automated OSINT &amp; Reconnaissance Engine</a>
          </h3>
        </div>
        <p class="clean-card-desc">Comprehensive OSINT automation tool that gathers intelligence on IP addresses, domain names, and e-mails.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/smicallef/spiderfoot" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="defensive" data-keywords="volatility volatility3 memory forensics ram dump malware analysis incident response dfir">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">DFIR &amp; Threat Hunting</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/volatilityfoundation/volatility3" target="_blank" rel="noopener noreferrer">Volatility 3: Advanced Memory Forensics Framework</a>
          </h3>
        </div>
        <p class="clean-card-desc">The world-leading Python 3 framework for analyzing RAM dumps, hidden processes, and kernel malware.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/volatilityfoundation/volatility3" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="defensive" data-keywords="chainsaw withsecure rust windows event logs sigma rules forensics triage threat hunting dfir">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">DFIR &amp; Threat Hunting</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/WithSecureLabs/chainsaw" target="_blank" rel="noopener noreferrer">Chainsaw: Rapid Windows Event Log &amp; Artifact Analyzer</a>
          </h3>
        </div>
        <p class="clean-card-desc">Blazing-fast command-line tool written in Rust to triage and search Windows Event Logs using Sigma rules.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/WithSecureLabs/chainsaw" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
      <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="drozer withsecure f-secure android ipc content provider activities intent filter attack surface">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/WithSecureLabs/drozer" target="_blank" rel="noopener noreferrer">drozer: Android Security Assessment Framework</a>
          </h3>
        </div>
        <p class="clean-card-desc">Comprehensive framework for assessing Android vulnerabilities, IPC exposure, intent sniffing, and content providers.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/WithSecureLabs/drozer" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="androguard python android reverse engineering bytecode dex control flow graph static analysis">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/androguard/androguard" target="_blank" rel="noopener noreferrer">Androguard: Reverse Engineering &amp; Malware Analysis for Android</a>
          </h3>
        </div>
        <p class="clean-card-desc">Python framework for parsing DEX/APK structures, decompiling bytecode, and generating control flow graphs.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/androguard/androguard" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="r2frida nowsecure radare2 frida dynamic memory instrumentation disassembly patching android ios">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/nowsecure/r2frida" target="_blank" rel="noopener noreferrer">r2frida: Radare2 &amp; Frida Mobile Instrumentation</a>
          </h3>
        </div>
        <p class="clean-card-desc">Seamless integration of radare2 with Frida for advanced binary memory inspection, disassembling, and patching.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/nowsecure/r2frida" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="mariana trench meta facebook android taint tracking static analysis source sink vulnerability">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/facebook/mariana-trench" target="_blank" rel="noopener noreferrer">Mariana Trench: Meta Fast Android Taint Analyzer</a>
          </h3>
        </div>
        <p class="clean-card-desc">Deep-spec security analysis engine by Meta targeting server and Android apps for source-to-sink taint tracking.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/facebook/mariana-trench" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="qark linkedin quick android review kit static analysis vulnerability scanner source apk">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/linkedin/qark" target="_blank" rel="noopener noreferrer">QARK: Quick Android Review Kit (LinkedIn)</a>
          </h3>
        </div>
        <p class="clean-card-desc">Automated code review and vulnerability discovery tool for finding common security flaws in Android source and APKs.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/linkedin/qark" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="bagbak chichou ios ipa dumper decrypt fairplay app store decrypted binary extraction">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/ChiChou/bagbak" target="_blank" rel="noopener noreferrer">bagbak: One-Click Decrypted iOS IPA Dumper</a>
          </h3>
        </div>
        <p class="clean-card-desc">Frida-based utility that extracts and decrypts encrypted iOS App Store apps into cleartext IPA packages.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/ChiChou/bagbak" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="grapefruit passionfruit ios runtime frida web ui keychain memory classes method hooking">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/ChiChou/grapefruit" target="_blank" rel="noopener noreferrer">Grapefruit: iOS Runtime Mobile Security Dashboard</a>
          </h3>
        </div>
        <p class="clean-card-desc">Full-featured web management dashboard for inspecting iOS application classes, Keychain items, and memory.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/ChiChou/grapefruit" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="frida-ios-dump alonemonkey ios ipa decrypted jailbreak app store extraction fairplay">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/AloneMonkey/frida-ios-dump" target="_blank" rel="noopener noreferrer">Frida-iOS-Dump: Automated iOS Decryption Tool</a>
          </h3>
        </div>
        <p class="clean-card-desc">Python script leveraging Frida to dump and rebuild unencrypted IPA packages directly from jailbroken devices.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/AloneMonkey/frida-ios-dump" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="magiskt rust user certs nviso burp suite ca certificate android 7 14 transparent proxy interception">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/NVISOsecurity/MagiskTrustUserCerts" target="_blank" rel="noopener noreferrer">MagiskTrustUserCerts: Android System CA Trust Injector</a>
          </h3>
        </div>
        <p class="clean-card-desc">Magisk module to automatically add user certificates into system trust store for transparent HTTPS proxying.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/NVISOsecurity/MagiskTrustUserCerts" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="classyshark google android apk inspection dex native so libraries method count">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/google/android-classyshark" target="_blank" rel="noopener noreferrer">ClassyShark: Standalone Android Executable Browser</a>
          </h3>
        </div>
        <p class="clean-card-desc">Google-developed binary inspection tool for investigating APKs, classes, native libraries, and method counts.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/google/android-classyshark" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="pidcat jakewharton logcat android logging debugging runtime filtering adb">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/JakeWharton/pidcat" target="_blank" rel="noopener noreferrer">pidcat: Colorized Android Logcat Filtering</a>
          </h3>
        </div>
        <p class="clean-card-desc">Essential CLI logcat script by Jake Wharton for filtering and colorizing logs specific to target Android package.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/JakeWharton/pidcat" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="house nccgroup frida web dashboard dynamic hooking interception code generation android">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/nccgroup/house" target="_blank" rel="noopener noreferrer">House: Frida Web UI for Mobile Application Analysis</a>
          </h3>
        </div>
        <p class="clean-card-desc">NCC Group runtime mobile analysis toolkit that combines a sleek web dashboard with custom Frida script generation.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/nccgroup/house" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="awesome ios security apple iphone jailbreak mach-o fairplay keychain secure enclave">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/qazbnm456/awesome-cve-poc" target="_blank" rel="noopener noreferrer">Awesome-iOS-Security Collection</a>
          </h3>
        </div>
        <p class="clean-card-desc">Curated encyclopedia of iOS exploitation techniques, jailbreak mechanics, security writeups, and tooling.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/qazbnm456/awesome-cve-poc" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="insecurebankv2 dineshshetty vulnerable android application lab practice reversing runtime crypto">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/dineshshetty/Android-InsecureBankv2" target="_blank" rel="noopener noreferrer">InsecureBankv2: Vulnerable Android Security Testing Lab</a>
          </h3>
        </div>
        <p class="clean-card-desc">Intentionally vulnerable Android banking application made to practice reversing, IPC abuse, and crypto flaws.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/dineshshetty/Android-InsecureBankv2" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="burp suite mobile assistant portswigger ios tls pinning certificate injection proxy">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://portswigger.net/burp/documentation/desktop/tools/mobile-assistant" target="_blank" rel="noopener noreferrer">Burp Suite Mobile Assistant for iOS</a>
          </h3>
        </div>
        <p class="clean-card-desc">PortSwigger utility for jailbroken iOS devices that automates certificate injection and TLS pinning bypass.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://portswigger.net/burp/documentation/desktop/tools/mobile-assistant" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="android tamer live distribution linux mobile security testing lab environment">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://androidtamer.com/" target="_blank" rel="noopener noreferrer">Android Tamer: Security Testing Platform</a>
          </h3>
        </div>
        <p class="clean-card-desc">Specialized live Linux distribution preloaded with Android and mobile security testing tools and environments.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://androidtamer.com/" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="ghidra jni analyzer native libraries so android shared object reverse engineering">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/Ariel-Alon/Ghidra-JNI-Analyzer" target="_blank" rel="noopener noreferrer">Ghidra JNI Analyzer for Android Native Libraries</a>
          </h3>
        </div>
        <p class="clean-card-desc">Ghidra plugin automating the recovery and annotation of JNI native functions inside Android shared libraries (.so).</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/Ariel-Alon/Ghidra-JNI-Analyzer" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    <article class="clean-card" data-type="resource" data-category="mobile" data-keywords="owasp masvs checklist verification matrix audit requirements controls mobile security">
      <div class="clean-row-main">
        <div class="clean-row-header">
          <span class="card-type-pill type-res"><i class="fi fi-br-boxes"></i> Resource</span>
          <span class="card-cat-pill">Mobile AppSec</span>
          <h3 class="clean-card-title">
            <a href="https://github.com/OWASP/owasp-masvs" target="_blank" rel="noopener noreferrer">OWASP MASVS Checklist &amp; Verification Matrix</a>
          </h3>
        </div>
        <p class="clean-card-desc">Official audit verification matrix detailing requirements for architecture, data storage, crypto, and network security.</p>
      </div>
      <div class="clean-card-action">
        <a href="https://github.com/OWASP/owasp-masvs" target="_blank" rel="noopener noreferrer" class="clean-btn">
          <span>Explore</span> <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>
    </div>

  <!-- Minimal Footer Suggestion -->
  <div class="hub-footer-box">
    <span>Have a roadmap or resource to suggest?</span>
    <a href="/contact-me/" class="hub-footer-btn">
      <i class="fi fi-br-paper-plane"></i> Suggest Resource
    </a>
  </div>

</div>

<script>
  (function () {
    var activeType = 'all';
    var activeCat = 'all';
    var searchQuery = '';

    var tabBtns = document.querySelectorAll('.hub-tab-btn');
    var catBtns = document.querySelectorAll('.hub-cat-btn');
    var searchInput = document.getElementById('hub-search');
    var searchClear = document.getElementById('btn-clear');
    var countEl = document.getElementById('visible-count');
    var resetBtn = document.getElementById('btn-reset');
    var emptyBox = document.getElementById('hub-empty');
    var emptyReset = document.getElementById('empty-reset');
    var cards = document.querySelectorAll('.clean-card');

    function filterCards() {
      var visible = 0;
      var q = searchQuery.toLowerCase().trim();
      var terms = q ? q.split(/\s+/).filter(Boolean) : [];

      cards.forEach(function (card) {
        var cType = card.getAttribute('data-type');
        var cCat = card.getAttribute('data-category');
        var cKw = card.getAttribute('data-keywords') || '';
        var cText = (cKw + ' ' + (card.textContent || '')).toLowerCase();

        var matchType = (activeType === 'all') || (cType === activeType);
        var matchCat = (activeCat === 'all') || (cCat === activeCat);
        var matchSearch = (terms.length === 0) || terms.every(function (t) {
          return cText.indexOf(t) !== -1;
        });

        if (matchType && matchCat && matchSearch) {
          card.style.display = 'flex';
          visible++;
        } else {
          card.style.display = 'none';
        }
      });

      if (countEl) countEl.textContent = visible;
      if (emptyBox) emptyBox.style.display = (visible === 0) ? 'block' : 'none';

      var isFiltered = (activeType !== 'all') || (activeCat !== 'all') || (searchQuery.length > 0);
      if (resetBtn) resetBtn.style.display = isFiltered ? 'inline' : 'none';
    }

    function resetFilters() {
      activeType = 'all';
      activeCat = 'all';
      searchQuery = '';
      if (searchInput) searchInput.value = '';
      if (searchClear) searchClear.style.display = 'none';

      tabBtns.forEach(function (b) { b.classList.toggle('active', b.getAttribute('data-type') === 'all'); });
      catBtns.forEach(function (b) { b.classList.toggle('active', b.getAttribute('data-category') === 'all'); });

      filterCards();
    }

    tabBtns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var clickedType = btn.getAttribute('data-type');
        if (btn.classList.contains('active') && clickedType !== 'all') {
          activeType = 'all';
          tabBtns.forEach(function (b) { b.classList.toggle('active', b.getAttribute('data-type') === 'all'); });
        } else {
          tabBtns.forEach(function (b) { b.classList.remove('active'); });
          btn.classList.add('active');
          activeType = clickedType;
        }
        filterCards();
      });
    });

    catBtns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var clickedCat = btn.getAttribute('data-category');
        if (btn.classList.contains('active') && clickedCat !== 'all') {
          activeCat = 'all';
          catBtns.forEach(function (b) { b.classList.toggle('active', b.getAttribute('data-category') === 'all'); });
        } else {
          catBtns.forEach(function (b) { b.classList.remove('active'); });
          btn.classList.add('active');
          activeCat = clickedCat;
        }
        filterCards();
      });
    });

    if (searchInput) {
      searchInput.addEventListener('input', function () {
        searchQuery = searchInput.value;
        if (searchClear) searchClear.style.display = searchQuery.length > 0 ? 'block' : 'none';
        filterCards();
      });

      searchInput.addEventListener('keydown', function (e) {
        if (e.key === 'Escape') {
          searchInput.value = '';
          searchQuery = '';
          if (searchClear) searchClear.style.display = 'none';
          filterCards();
        }
      });
    }

    if (searchClear) {
      searchClear.addEventListener('click', function () {
        if (searchInput) searchInput.value = '';
        searchQuery = '';
        searchClear.style.display = 'none';
        filterCards();
        if (searchInput) searchInput.focus();
      });
    }

    if (resetBtn) resetBtn.addEventListener('click', resetFilters);
    if (emptyReset) emptyReset.addEventListener('click', resetFilters);

    // Initial query param or hash check
    var urlParams = new URLSearchParams(window.location.search);
    var typeParam = urlParams.get('type') || window.location.hash.replace('#', '');
    if (typeParam === 'resources' || typeParam === 'resource') {
      var resBtn = document.querySelector('.hub-tab-btn[data-type="resource"]');
      if (resBtn) resBtn.click();
    } else if (typeParam === 'roadmaps' || typeParam === 'roadmap') {
      var rmBtn = document.querySelector('.hub-tab-btn[data-type="roadmap"]');
      if (rmBtn) rmBtn.click();
    } else {
      filterCards();
    }
  })();
</script>
