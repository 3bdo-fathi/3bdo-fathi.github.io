---
layout: page
icon: fi fi-br-boxes
order: 4
title: Resources
permalink: /resources/
hide_stats: true
---

<style>
  .resources-container {
    max-width: 960px;
    margin: 0.5rem auto 3.5rem;
  }

  /* ── Header Hero ── */
  .resources-hero {
    position: relative;
    padding: 1.85rem 2.2rem;
    border-radius: 14px;
    background: #000000;
    border: 1px solid #2f3336;
    box-shadow: 0 4px 20px rgba(1, 4, 9, 0.45);
    margin-bottom: 2rem;
  }

  html[data-mode="light"] .resources-hero,
  html[data-bs-theme="light"] .resources-hero {
    background: #ffffff;
    border-color: #d0d7de;
    box-shadow: 0 2px 12px rgba(140, 149, 159, 0.15);
  }

  .resources-hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding: 0.28rem 0.75rem;
    border-radius: 20px;
    font-size: 0.74rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    background: rgba(245, 158, 11, 0.12);
    color: #f59e0b;
    border: 1px solid rgba(245, 158, 11, 0.25);
    margin-bottom: 0.85rem;
  }

  .resources-title {
    font-size: 1.95rem;
    font-weight: 800;
    letter-spacing: -0.025em;
    color: #f0f6fc;
    margin-bottom: 0.55rem;
    line-height: 1.25;
  }

  html[data-mode="light"] .resources-title,
  html[data-bs-theme="light"] .resources-title {
    color: #1f2328 !important;
  }

  .resources-desc {
    font-size: 0.96rem;
    line-height: 1.65;
    color: #8b949e;
    margin: 0;
  }

  html[data-mode="light"] .resources-desc,
  html[data-bs-theme="light"] .resources-desc {
    color: #57606a !important;
  }

  /* ── Filter Bar & Search ── */
  .resources-controls {
    display: flex;
    flex-direction: column;
    gap: 1.15rem;
    margin-bottom: 2rem;
  }

  .resources-search-wrap {
    position: relative;
    width: 100%;
  }

  .resources-search-input {
    width: 100%;
    height: 44px;
    padding: 0 1rem 0 2.65rem;
    border-radius: 8px;
    background: #0d1117;
    border: 1px solid #30363d;
    color: #c9d1d9;
    font-size: 0.92rem;
    transition: all 0.2s ease;
    box-sizing: border-box;
  }

  .resources-search-input:focus {
    outline: none;
    border-color: #f59e0b;
    box-shadow: 0 0 0 3px rgba(245, 158, 11, 0.2);
    background: #161b22;
  }

  html[data-mode="light"] .resources-search-input,
  html[data-bs-theme="light"] .resources-search-input {
    background: #ffffff;
    border-color: #d0d7de;
    color: #1f2328;
  }

  html[data-mode="light"] .resources-search-input:focus,
  html[data-bs-theme="light"] .resources-search-input:focus {
    border-color: #d97706;
    box-shadow: 0 0 0 3px rgba(217, 119, 6, 0.15);
  }

  .resources-search-icon {
    position: absolute;
    left: 0.95rem;
    top: 50%;
    transform: translateY(-50%);
    color: #8b949e;
    font-size: 0.95rem;
    pointer-events: none;
  }

  .resources-filter-pills {
    display: flex;
    flex-wrap: wrap;
    gap: 0.55rem;
    align-items: center;
  }

  .res-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    padding: 0.38rem 0.85rem;
    border-radius: 20px;
    font-size: 0.82rem;
    font-weight: 600;
    color: #8b949e;
    background: #161b22;
    border: 1px solid #30363d;
    cursor: pointer;
    transition: all 0.18s ease;
    user-select: none;
  }

  .res-pill:hover {
    color: #f0f6fc;
    border-color: #8b949e;
    transform: translateY(-1px);
  }

  .res-pill.active {
    background: rgba(245, 158, 11, 0.16);
    color: #fbbf24;
    border-color: #f59e0b;
    box-shadow: 0 2px 10px rgba(245, 158, 11, 0.25);
  }

  html[data-mode="light"] .res-pill,
  html[data-bs-theme="light"] .res-pill {
    background: #f6f8fa;
    border-color: #d0d7de;
    color: #57606a;
  }

  html[data-mode="light"] .res-pill:hover,
  html[data-bs-theme="light"] .res-pill:hover {
    color: #1f2328;
    border-color: #8c959f;
  }

  html[data-mode="light"] .res-pill.active,
  html[data-bs-theme="light"] .res-pill.active {
    background: rgba(217, 119, 6, 0.12);
    color: #b45309;
    border-color: #d97706;
  }

  .res-count-bar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-size: 0.84rem;
    color: #8b949e;
    padding: 0 0.25rem;
    margin-bottom: 0.75rem;
  }

  /* ── Resource Cards Grid ── */
  .resources-grid {
    display: flex;
    flex-direction: column;
    gap: 1.25rem;
  }

  .res-card {
    position: relative;
    border-radius: 12px;
    background: #000000;
    border: 1px solid #2f3336;
    padding: 1.45rem 1.65rem;
    transition: transform 0.2s cubic-bezier(0.16, 1, 0.3, 1), border-color 0.2s ease, box-shadow 0.2s ease;
    box-sizing: border-box;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }

  .res-card:hover {
    transform: translateY(-2px);
    border-color: #58a6ff;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.55);
  }

  html[data-mode="light"] .res-card,
  html[data-bs-theme="light"] .res-card {
    background: #ffffff;
    border-color: #d0d7de;
    box-shadow: 0 2px 8px rgba(140, 149, 159, 0.12);
  }

  html[data-mode="light"] .res-card:hover,
  html[data-bs-theme="light"] .res-card:hover {
    border-color: #0969da;
    box-shadow: 0 6px 20px rgba(9, 105, 218, 0.15);
  }

  .res-card-top {
    display: flex;
    align-items: flex-start;
    gap: 1rem;
    margin-bottom: 0.85rem;
  }

  .res-icon-box {
    width: 44px;
    height: 44px;
    min-width: 44px;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.25rem;
    border: 1px solid rgba(255, 255, 255, 0.08);
    background: rgba(255, 255, 255, 0.04);
    color: #58a6ff;
    flex-shrink: 0;
  }

  .res-meta-col {
    flex-grow: 1;
  }

  .res-title-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 0.5rem;
    margin-bottom: 0.3rem;
  }

  .res-title {
    font-size: 1.15rem;
    font-weight: 700;
    color: #f0f6fc;
    margin: 0;
    line-height: 1.35;
  }

  .res-title a {
    color: inherit;
    text-decoration: none;
    transition: color 0.18s ease;
  }

  .res-title a:hover {
    color: #58a6ff;
  }

  html[data-mode="light"] .res-title,
  html[data-bs-theme="light"] .res-title {
    color: #1f2328;
  }

  html[data-mode="light"] .res-title a:hover,
  html[data-bs-theme="light"] .res-title a:hover {
    color: #0969da;
  }

  .res-category-badge {
    padding: 0.2rem 0.55rem;
    border-radius: 6px;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.02em;
    text-transform: uppercase;
  }

  .res-author-row {
    font-size: 0.82rem;
    color: #8b949e;
  }

  .res-author-row a {
    color: #58a6ff;
    text-decoration: none;
    font-weight: 600;
  }

  .res-author-row a:hover {
    text-decoration: underline;
  }

  .res-body-desc {
    font-size: 0.88rem;
    line-height: 1.6;
    color: #8b949e;
    margin-bottom: 1rem;
  }

  html[data-mode="light"] .res-body-desc,
  html[data-bs-theme="light"] .res-body-desc {
    color: #57606a;
  }

  .res-card-bottom {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 0.75rem;
    padding-top: 0.85rem;
    border-top: 1px solid rgba(255, 255, 255, 0.06);
  }

  html[data-mode="light"] .res-card-bottom,
  html[data-bs-theme="light"] .res-card-bottom {
    border-top-color: #d0d7de;
  }

  .res-tags-wrap {
    display: flex;
    flex-wrap: wrap;
    gap: 0.35rem;
  }

  .res-tag {
    font-size: 0.73rem;
    padding: 0.15rem 0.45rem;
    border-radius: 4px;
    background: rgba(255, 255, 255, 0.04);
    color: #8b949e;
    border: 1px solid rgba(255, 255, 255, 0.06);
  }

  html[data-mode="light"] .res-tag,
  html[data-bs-theme="light"] .res-tag {
    background: #f6f8fa;
    color: #57606a;
    border-color: #d0d7de;
  }

  .res-btn {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding: 0.42rem 0.95rem;
    border-radius: 6px;
    font-size: 0.82rem;
    font-weight: 600;
    text-decoration: none !important;
    background: rgba(88, 166, 255, 0.1);
    color: #58a6ff;
    border: 1px solid rgba(88, 166, 255, 0.3);
    transition: all 0.18s ease;
  }

  .res-btn:hover {
    background: #58a6ff;
    color: #ffffff;
    box-shadow: 0 4px 14px rgba(88, 166, 255, 0.35);
    transform: translateY(-1px);
  }

  html[data-mode="light"] .res-btn,
  html[data-bs-theme="light"] .res-btn {
    background: rgba(9, 105, 218, 0.08);
    color: #0969da;
    border-color: rgba(9, 105, 218, 0.3);
  }

  html[data-mode="light"] .res-btn:hover,
  html[data-bs-theme="light"] .res-btn:hover {
    background: #0969da;
    color: #ffffff;
  }

  /* ── Add New Resource Prompt Box ── */
  .res-submit-card {
    border-radius: 12px;
    border: 2px dashed rgba(255, 255, 255, 0.15);
    background: rgba(255, 255, 255, 0.02);
    padding: 1.85rem;
    text-align: center;
    margin-top: 1.75rem;
  }

  html[data-mode="light"] .res-submit-card,
  html[data-bs-theme="light"] .res-submit-card {
    border-color: #d0d7de;
    background: #f6f8fa;
  }

  .res-submit-card i {
    font-size: 1.85rem;
    color: #f59e0b;
    margin-bottom: 0.5rem;
    display: inline-block;
  }

  .res-submit-title {
    font-size: 1.15rem;
    font-weight: 700;
    color: #f0f6fc;
    margin-bottom: 0.35rem;
  }

  html[data-mode="light"] .res-submit-title,
  html[data-bs-theme="light"] .res-submit-title {
    color: #1f2328;
  }

  .res-submit-desc {
    font-size: 0.86rem;
    color: #8b949e;
    max-width: 620px;
    margin: 0 auto;
    line-height: 1.6;
  }

  .res-empty-state {
    text-align: center;
    padding: 3rem 1rem;
    color: #8b949e;
    display: none;
  }
</style>

<div class="resources-container">
  <!-- Hero Section -->
  <header class="resources-hero">
    <div class="resources-hero-badge">
      <i class="fi fi-br-boxes"></i>
      <span>Curated Security Knowledge</span>
    </div>
    <h1 class="resources-title">Technical Resources &amp; Methodologies</h1>
    <p class="resources-desc">
      A vetted, high-yield collection of offensive security methodologies, mobile appsec standards, malware research archives, active directory playbooks, and payload repositories curated for penetration testers and researchers.
    </p>
  </header>

  <!-- Filter & Search Controls -->
  <div class="resources-controls">
    <div class="resources-search-wrap">
      <i class="fi fi-br-search resources-search-icon"></i>
      <input
        type="text"
        id="res-search-input"
        class="resources-search-input"
        placeholder="Search resources by keyword, technology, author, or category... (e.g., Red Nexus, Android, Frida, Active Directory, Nmap)"
        autocomplete="off"
      >
    </div>

    <div class="resources-filter-pills" id="res-filter-bar">
      <button type="button" class="res-pill active" data-filter="all">
        <i class="fi fi-br-apps"></i> All Resources
      </button>
      <button type="button" class="res-pill" data-filter="web">
        <i class="fi fi-br-globe"></i> Web &amp; API Security
      </button>
      <button type="button" class="res-pill" data-filter="mobile">
        <i class="fi fi-br-smartphone"></i> Android &amp; Mobile
      </button>
      <button type="button" class="res-pill" data-filter="network">
        <i class="fi fi-br-network"></i> Network &amp; Active Directory
      </button>
      <button type="button" class="res-pill" data-filter="privesc">
        <i class="fi fi-br-terminal"></i> Privilege Escalation
      </button>
      <button type="button" class="res-pill" data-filter="malware">
        <i class="fi fi-br-shield-check"></i> Malware &amp; RE
      </button>
      <button type="button" class="res-pill" data-filter="cloud">
        <i class="fi fi-br-cloud"></i> Cloud Security
      </button>
      <button type="button" class="res-pill" data-filter="osint">
        <i class="fi fi-br-eye"></i> OSINT &amp; Recon
      </button>
    </div>
  </div>

  <div class="res-count-bar">
    <span id="res-count-label">Showing all verified resources</span>
    <span id="res-count-badge" class="badge bg-secondary">31 Resources</span>
  </div>

  <!-- Resource Cards List -->
  <div class="resources-grid" id="resources-grid">

    <!-- ==========================================
         WEB & API SECURITY
         ========================================== -->

    <!-- 1. Red Nexus Methodology -->
    <article class="res-card" data-category="web" data-keywords="red nexus methodology bug bounty web pentest reconnaissance attack surface subdomain enumeration nuclei injection idor race conditions graphql oauth jwt">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(239, 68, 68, 0.12); color: #f87171; border-color: rgba(239, 68, 68, 0.25);">
            <i class="fi fi-br-bullseye"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://rednexus.academy/ar/methodology" target="_blank" rel="noopener noreferrer">
                  Red Nexus: Bug Bounty &amp; Web Pentest Methodology
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(239, 68, 68, 0.15); color: #f87171; border: 1px solid rgba(239, 68, 68, 0.3);">Methodology</span>
            </div>
            <div class="res-author-row">
              By <a href="https://rednexus.academy/" target="_blank" rel="noopener noreferrer">Red Nexus Academy</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          Interactive full-spectrum offensive testing methodology covering 8 modular phases: Reconnaissance &amp; Attack Surface, Authentication &amp; ATO, Server-Side Injections, Business Logic &amp; IDOR, Client-Side vectors, Tech Stack Exploitation, and Cloud Storage audits.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">Bug Bounty</span>
          <span class="res-tag">Web Pentest</span>
          <span class="res-tag">Recon &amp; Nuclei</span>
          <span class="res-tag">Burp Suite</span>
          <span class="res-tag">IDOR &amp; Logic</span>
        </div>
        <a href="https://rednexus.academy/ar/methodology" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>Explore Methodology</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- 2. PortSwigger Web Security Academy -->
    <article class="res-card" data-category="web" data-keywords="portswigger web security academy burp suite labs sqli xss ssrf csrf cors oauth request smuggling business logic">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(249, 115, 22, 0.12); color: #fb923c; border-color: rgba(249, 115, 22, 0.25);">
            <i class="fi fi-br-globe"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://portswigger.net/web-security" target="_blank" rel="noopener noreferrer">
                  PortSwigger Web Security Academy
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(249, 115, 22, 0.15); color: #fb923c; border: 1px solid rgba(249, 115, 22, 0.3);">Training</span>
            </div>
            <div class="res-author-row">
              By <a href="https://portswigger.net" target="_blank" rel="noopener noreferrer">PortSwigger (Burp Suite)</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          The industry-standard interactive learning platform with realistic, free vulnerable labs and deep-dive documentation on modern vulnerabilities including HTTP Request Smuggling, OAuth abuse, and JWT attacks.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">Burp Suite</span>
          <span class="res-tag">Interactive Labs</span>
          <span class="res-tag">Request Smuggling</span>
          <span class="res-tag">AppSec</span>
        </div>
        <a href="https://portswigger.net/web-security" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>Access Academy</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- 3. OWASP Web Security Testing Guide (WSTG) -->
    <article class="res-card" data-category="web" data-keywords="owasp wstg web security testing guide standard checklist authorization input validation session crypto">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(34, 197, 94, 0.12); color: #4ade80; border-color: rgba(34, 197, 94, 0.25);">
            <i class="fi fi-br-shield-check"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://owasp.org/www-project-web-security-testing-guide/" target="_blank" rel="noopener noreferrer">
                  OWASP Web Security Testing Guide (WSTG v4.2)
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(34, 197, 94, 0.15); color: #4ade80; border: 1px solid rgba(34, 197, 94, 0.3);">Standard</span>
            </div>
            <div class="res-author-row">
              By <a href="https://owasp.org" target="_blank" rel="noopener noreferrer">OWASP Foundation</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          The premier cybersecurity testing framework and standard for web applications and APIs. Features repeatable, testable checklists for validating input sanitization, cryptography, access controls, and business logic.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">OWASP Standard</span>
          <span class="res-tag">AppSec</span>
          <span class="res-tag">Testing Guide</span>
          <span class="res-tag">Checklists</span>
        </div>
        <a href="https://owasp.org/www-project-web-security-testing-guide/" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>Open Guide</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- 4. OWASP API Security Project -->
    <article class="res-card" data-category="web" data-keywords="owasp api security top 10 bola bfla mass assignment ssrf broken auth rest graphql swagger">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(6, 182, 212, 0.12); color: #22d3ee; border-color: rgba(6, 182, 212, 0.25);">
            <i class="fi fi-br-network"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://owasp.org/www-project-api-security/" target="_blank" rel="noopener noreferrer">
                  OWASP API Security Top 10
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(6, 182, 212, 0.15); color: #22d3ee; border: 1px solid rgba(6, 182, 212, 0.3);">API Security</span>
            </div>
            <div class="res-author-row">
              By <a href="https://owasp.org" target="_blank" rel="noopener noreferrer">OWASP API Project</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          Dedicated testing standard focusing on architectural and logical flaws in modern APIs: Broken Object Level Authorization (BOLA), Broken Function Level Authorization (BFLA), SSRF, and unsafe consumption of third-party APIs.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">API Top 10</span>
          <span class="res-tag">BOLA / IDOR</span>
          <span class="res-tag">REST &amp; GraphQL</span>
          <span class="res-tag">Microservices</span>
        </div>
        <a href="https://owasp.org/www-project-api-security/" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>View API Top 10</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- 5. PayloadsAllTheThings -->
    <article class="res-card" data-category="web" data-keywords="payloadsallthethings swissky sqli xss rce ssti csrf lfi rfi bypass cheatsheet git payloads">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(245, 158, 11, 0.12); color: #fbbf24; border-color: rgba(245, 158, 11, 0.25);">
            <i class="fi fi-br-terminal"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://github.com/swisskyrepo/PayloadsAllTheThings" target="_blank" rel="noopener noreferrer">
                  PayloadsAllTheThings
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(245, 158, 11, 0.15); color: #fbbf24; border: 1px solid rgba(245, 158, 11, 0.3);">Payloads</span>
            </div>
            <div class="res-author-row">
              By <a href="https://github.com/swisskyrepo" target="_blank" rel="noopener noreferrer">Swissky &amp; Community</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          World-renowned open-source repository of useful payloads, syntax bypasses, and exploit chains for Web Application Security, CTFs, and Red Team operations covering SQLi, SSTI, Command Injection, and deserialization.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">Payloads</span>
          <span class="res-tag">Exploit Bypasses</span>
          <span class="res-tag">SQLi / XSS</span>
          <span class="res-tag">Cheat Sheet</span>
        </div>
        <a href="https://github.com/swisskyrepo/PayloadsAllTheThings" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>View on GitHub</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- 6. Assetnote Wordlists -->
    <article class="res-card" data-category="web" data-keywords="assetnote wordlists recon routing parameters content discovery fuzzing technology discovery">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(16, 185, 129, 0.12); color: #34d399; border-color: rgba(16, 185, 129, 0.25);">
            <i class="fi fi-br-boxes"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://wordlists.assetnote.io/" target="_blank" rel="noopener noreferrer">
                  Assetnote Automated Wordlists
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(16, 185, 129, 0.15); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.3);">Wordlists</span>
            </div>
            <div class="res-author-row">
              By <a href="https://assetnote.io" target="_blank" rel="noopener noreferrer">Assetnote Research</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          Continuously updated, technology-specific discovery wordlists compiled from Internet-wide telemetry and source code audits. Essential for uncovering hidden endpoints, API routes, and parameter surfaces.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">Wordlists</span>
          <span class="res-tag">Recon</span>
          <span class="res-tag">API Discovery</span>
          <span class="res-tag">Fuzzing</span>
        </div>
        <a href="https://wordlists.assetnote.io/" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>Explore Wordlists</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- 7. SecLists -->
    <article class="res-card" data-category="web" data-keywords="seclists daniel miessler fuzzing bruteforce usernames passwords common web directories patterns">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(99, 102, 241, 0.12); color: #818cf8; border-color: rgba(99, 102, 241, 0.25);">
            <i class="fi fi-br-terminal"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://github.com/danielmiessler/SecLists" target="_blank" rel="noopener noreferrer">
                  SecLists Repository
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(99, 102, 241, 0.15); color: #818cf8; border: 1px solid rgba(99, 102, 241, 0.3);">Wordlists</span>
            </div>
            <div class="res-author-row">
              By <a href="https://danielmiessler.com" target="_blank" rel="noopener noreferrer">Daniel Miessler &amp; Community</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          The security researcher's collection of usernames, passwords, URLs, sensitive data patterns, and fuzzing payloads. Universally integrated across Gobuster, ffuf, Hydra, and Burp Intruder.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">SecLists</span>
          <span class="res-tag">Fuzzing</span>
          <span class="res-tag">Bruteforce</span>
          <span class="res-tag">Dictionaries</span>
        </div>
        <a href="https://github.com/danielmiessler/SecLists" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>View on GitHub</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- ==========================================
         ANDROID & MOBILE SECURITY
         ========================================== -->

    <!-- 8. OWASP Mobile AppSec (MAS / MASTG / MASVS) -->
    <article class="res-card" data-category="mobile" data-keywords="owasp mas mastg masvs mobile application security testing guide android ios verification standard frida">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(16, 185, 129, 0.12); color: #34d399; border-color: rgba(16, 185, 129, 0.25);">
            <i class="fi fi-br-smartphone"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://mas.owasp.org/" target="_blank" rel="noopener noreferrer">
                  OWASP Mobile Application Security (MAS / MASTG / MASVS)
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(16, 185, 129, 0.15); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.3);">Mobile Standard</span>
            </div>
            <div class="res-author-row">
              By <a href="https://mas.owasp.org" target="_blank" rel="noopener noreferrer">OWASP MAS Project</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          The definitive, international standard for mobile security testing. Contains the Mobile Application Security Verification Standard (MASVS) and comprehensive test cases in the Mobile Application Security Testing Guide (MASTG) for Android and iOS.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">MASTG</span>
          <span class="res-tag">MASVS</span>
          <span class="res-tag">Android AppSec</span>
          <span class="res-tag">iOS Security</span>
        </div>
        <a href="https://mas.owasp.org/" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>Explore MAS Portal</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- 9. Frida Dynamic Instrumentation -->
    <article class="res-card" data-category="mobile" data-keywords="frida dynamic instrumentation code hooking tls pinning bypass memory tampering android ios runtime">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(236, 72, 153, 0.12); color: #f472b6; border-color: rgba(236, 72, 153, 0.25);">
            <i class="fi fi-br-terminal"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://frida.re/" target="_blank" rel="noopener noreferrer">
                  Frida: Dynamic Code Instrumentation Toolkit
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(236, 72, 153, 0.15); color: #f472b6; border: 1px solid rgba(236, 72, 153, 0.3);">Dynamic Hooking</span>
            </div>
            <div class="res-author-row">
              By <a href="https://twitter.com/oleavr" target="_blank" rel="noopener noreferrer">Ole André V. Ravnås &amp; Contributors</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          World-class dynamic instrumentation toolkit for developers, reverse engineers, and security researchers. Inject custom JavaScript snippets into native processes to hook APIs, bypass SSL/TLS pinning, and modify runtime values.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">Frida</span>
          <span class="res-tag">TLS Pinning</span>
          <span class="res-tag">Runtime Hooking</span>
          <span class="res-tag">Android / iOS</span>
        </div>
        <a href="https://frida.re/" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>Read Documentation</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- 10. MobSF (Mobile Security Framework) -->
    <article class="res-card" data-category="mobile" data-keywords="mobsf mobile security framework automated static dynamic analysis android apk ios ipa permissions secrets">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(59, 130, 246, 0.12); color: #60a5fa; border-color: rgba(59, 130, 246, 0.25);">
            <i class="fi fi-br-smartphone"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://github.com/MobSF/Mobile-Security-Framework-MobSF" target="_blank" rel="noopener noreferrer">
                  MobSF: Mobile Security Framework
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(59, 130, 246, 0.15); color: #60a5fa; border: 1px solid rgba(59, 130, 246, 0.3);">Automation</span>
            </div>
            <div class="res-author-row">
              By <a href="https://github.com/ajinabraham" target="_blank" rel="noopener noreferrer">Ajin Abraham &amp; Contributors</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          Automated, all-in-one mobile application (Android/iOS/Windows) pentesting, malware analysis, and security assessment framework capable of performing both static and dynamic analysis with REST APIs.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">MobSF</span>
          <span class="res-tag">Static Analysis</span>
          <span class="res-tag">Dynamic Analysis</span>
          <span class="res-tag">Hardcoded Secrets</span>
        </div>
        <a href="https://github.com/MobSF/Mobile-Security-Framework-MobSF" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>View on GitHub</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- 11. Objection Runtime Mobile Exploration -->
    <article class="res-card" data-category="mobile" data-keywords="objection sensepost mobile exploration runtime frida keystore keychain ssl pinning jailbreak root detection">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(168, 85, 247, 0.12); color: #c084fc; border-color: rgba(168, 85, 247, 0.25);">
            <i class="fi fi-br-smartphone"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://github.com/sensepost/objection" target="_blank" rel="noopener noreferrer">
                  Objection: Runtime Mobile Exploration
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(168, 85, 247, 0.15); color: #c084fc; border: 1px solid rgba(168, 85, 247, 0.3);">CLI Toolkit</span>
            </div>
            <div class="res-author-row">
              By <a href="https://sensepost.com" target="_blank" rel="noopener noreferrer">SensePost</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          Frida-powered runtime mobile security assessment toolkit. Enables instant bypasses for root detection and SSL pinning, heap exploration, SQLite database inspection, and iOS Keychain / Android Keystore dumps.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">Objection</span>
          <span class="res-tag">Root Bypass</span>
          <span class="res-tag">Keychain / Keystore</span>
          <span class="res-tag">SensePost</span>
        </div>
        <a href="https://github.com/sensepost/objection" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>View on GitHub</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- 12. Awesome Android Security -->
    <article class="res-card" data-category="mobile" data-keywords="awesome android security ashishb vulnerable apps decompilers smali jadx apktool dex2jar android internals">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(34, 197, 94, 0.12); color: #4ade80; border-color: rgba(34, 197, 94, 0.25);">
            <i class="fi fi-br-boxes"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://github.com/ashishb/android-security-awesome" target="_blank" rel="noopener noreferrer">
                  Awesome Android Security Collection
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(34, 197, 94, 0.15); color: #4ade80; border: 1px solid rgba(34, 197, 94, 0.3);">Collection</span>
            </div>
            <div class="res-author-row">
              By <a href="https://github.com/ashishb" target="_blank" rel="noopener noreferrer">Ashish Bhatia &amp; Contributors</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          Carefully curated collection of Android security tools, vulnerable benchmark apps (AndroGoat, InsecureBank, Damn Vulnerable Android App), decompilers (JADX, APKTool), and foundational reverse engineering tutorials.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">Awesome Android</span>
          <span class="res-tag">JADX / APKTool</span>
          <span class="res-tag">Vulnerable Apps</span>
          <span class="res-tag">Curated List</span>
        </div>
        <a href="https://github.com/ashishb/android-security-awesome" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>View on GitHub</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- ==========================================
         NETWORK & ACTIVE DIRECTORY
         ========================================== -->

    <!-- 13. The Hacker Recipes (Active Directory) -->
    <article class="res-card" data-category="network" data-keywords="the hacker recipes chews active directory kerberos as-rep roasting kerberoasting ntlm relay coerce petitpotam ldap">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(239, 68, 68, 0.12); color: #f87171; border-color: rgba(239, 68, 68, 0.25);">
            <i class="fi fi-br-network"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://www.thehacker.recipes/" target="_blank" rel="noopener noreferrer">
                  The Hacker Recipes (AD &amp; Network Attacks)
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(239, 68, 68, 0.15); color: #f87171; border: 1px solid rgba(239, 68, 68, 0.3);">AD Playbook</span>
            </div>
            <div class="res-author-row">
              By <a href="https://twitter.com/LupinPwn" target="_blank" rel="noopener noreferrer">Lupin (CHEWS) &amp; Contributors</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          Exceptional offensive playbook covering real-world Active Directory exploitation: Kerberoasting, AS-REP roasting, Unconstrained Delegation, NTLM relaying, PetitPotam/Coerce attacks, and LDAP abuse.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">Active Directory</span>
          <span class="res-tag">Kerberos</span>
          <span class="res-tag">NTLM Relay</span>
          <span class="res-tag">Coerce Attacks</span>
        </div>
        <a href="https://www.thehacker.recipes/" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>Open Recipes</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- 14. BloodHound & SharpHound -->
    <article class="res-card" data-category="network" data-keywords="bloodhound sharphound specterops active directory attack path graph theory domain admin lateral movement">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(168, 85, 247, 0.12); color: #c084fc; border-color: rgba(168, 85, 247, 0.25);">
            <i class="fi fi-br-network"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://github.com/SpecterOps/BloodHound" target="_blank" rel="noopener noreferrer">
                  BloodHound Community Edition (SpecterOps)
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(168, 85, 247, 0.15); color: #c084fc; border: 1px solid rgba(168, 85, 247, 0.3);">AD Graph Analysis</span>
            </div>
            <div class="res-author-row">
              By <a href="https://specterops.io" target="_blank" rel="noopener noreferrer">SpecterOps</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          Single-page JavaScript web app using graph theory to reveal the hidden and often unintended relationships within an Active Directory or Azure environment, allowing attackers and defenders to map paths to Domain Admin.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">BloodHound</span>
          <span class="res-tag">SharpHound</span>
          <span class="res-tag">Attack Paths</span>
          <span class="res-tag">Domain Admin</span>
        </div>
        <a href="https://github.com/SpecterOps/BloodHound" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>View on GitHub</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- 15. Nmap Official Reference & NSE Guide -->
    <article class="res-card" data-category="network" data-keywords="nmap network scanner nse scripts port scanning banner grabbing service enumeration gordon lyon fyodor">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(56, 189, 248, 0.12); color: #38bdf8; border-color: rgba(56, 189, 248, 0.25);">
            <i class="fi fi-br-network"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://nmap.org/book/man.html" target="_blank" rel="noopener noreferrer">
                  Nmap Network Scanning &amp; NSE Reference
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(56, 189, 248, 0.15); color: #38bdf8; border: 1px solid rgba(56, 189, 248, 0.3);">Network Recon</span>
            </div>
            <div class="res-author-row">
              By <a href="https://insecure.org" target="_blank" rel="noopener noreferrer">Gordon Lyon (Fyodor)</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          The definitive guide to network discovery, port auditing, OS fingerprinting, and vulnerability scanning with the Nmap Scripting Engine (NSE). Essential for mastering flags, timing templates, and stealth scanning.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">Nmap</span>
          <span class="res-tag">NSE Scripts</span>
          <span class="res-tag">Port Scanning</span>
          <span class="res-tag">Footprinting</span>
        </div>
        <a href="https://nmap.org/book/man.html" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>Read Nmap Guide</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- 16. Certified Pre-Owned (AD CS Exploitation) -->
    <article class="res-card" data-category="network" data-keywords="ad cs active directory certificate services specterops certified pre-owned esc1 esc8 esc13 pki certification authority">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(239, 68, 68, 0.12); color: #f87171; border-color: rgba(239, 68, 68, 0.25);">
            <i class="fi fi-br-lock"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://specterops.io/wp-content/uploads/sites/3/2022/06/Certified_Pre-Owned.pdf" target="_blank" rel="noopener noreferrer">
                  Certified Pre-Owned: AD CS Exploitation Whitepaper
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(239, 68, 68, 0.15); color: #f87171; border: 1px solid rgba(239, 68, 68, 0.3);">Research</span>
            </div>
            <div class="res-author-row">
              By <a href="https://specterops.io" target="_blank" rel="noopener noreferrer">Will Schroeder &amp; Lee Christensen</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          Landmark security paper introducing offensive operations against Active Directory Certificate Services (AD CS). Thoroughly covers certificate enrollment escalation techniques (ESC1 through ESC8) to achieve instant domain compromise.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">AD CS</span>
          <span class="res-tag">ESC1-ESC8</span>
          <span class="res-tag">PKI Escalation</span>
          <span class="res-tag">Domain Admin</span>
        </div>
        <a href="https://specterops.io/wp-content/uploads/sites/3/2022/06/Certified_Pre-Owned.pdf" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>Download PDF</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- 17. Ligolo-ng (Modern Pivoting) -->
    <article class="res-card" data-category="network" data-keywords="ligolo-ng tunneling pivoting tun interface lateral movement proxy socks5 multi-homed internal networks">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(14, 165, 233, 0.12); color: #38bdf8; border-color: rgba(14, 165, 233, 0.25);">
            <i class="fi fi-br-network"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://github.com/nicocha30/ligolo-ng" target="_blank" rel="noopener noreferrer">
                  Ligolo-ng: Advanced Pivoting &amp; Tunneling
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(14, 165, 233, 0.15); color: #38bdf8; border: 1px solid rgba(14, 165, 233, 0.3);">Pivoting</span>
            </div>
            <div class="res-author-row">
              By <a href="https://github.com/nicocha30" target="_blank" rel="noopener noreferrer">Nicocha30</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          A high-performance tunneling tool that creates a virtual TUN interface on your attacker machine, allowing direct routing of raw sockets, nmap scans, and tools into multi-homed internal subnets without proxychains overhead.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">Pivoting</span>
          <span class="res-tag">Ligolo-ng</span>
          <span class="res-tag">TUN Routing</span>
          <span class="res-tag">Lateral Movement</span>
        </div>
        <a href="https://github.com/nicocha30/ligolo-ng" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>View on GitHub</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- ==========================================
         PRIVILEGE ESCALATION & CHEATSHEETS
         ========================================== -->

    <!-- 18. GTFOBins -->
    <article class="res-card" data-category="privesc" data-keywords="gtfobins unix linux binaries suid sudo capabilities privilege escalation reverse shells bypass escape">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(245, 158, 11, 0.12); color: #fbbf24; border-color: rgba(245, 158, 11, 0.25);">
            <i class="fi fi-br-terminal"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://gtfobins.github.io/" target="_blank" rel="noopener noreferrer">
                  GTFOBins: Unix Binaries PrivEsc Catalog
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(245, 158, 11, 0.15); color: #fbbf24; border: 1px solid rgba(245, 158, 11, 0.3);">Linux PrivEsc</span>
            </div>
            <div class="res-author-row">
              By <a href="https://gtfobins.github.io" target="_blank" rel="noopener noreferrer">Emilio Pinna &amp; Andrea Cardaci</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          The definitive curated list of Unix binaries that can be exploited by an attacker to bypass local security restrictions, escape restricted shells, spawn root processes via SUID, and abuse sudo permissions.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">GTFOBins</span>
          <span class="res-tag">SUID</span>
          <span class="res-tag">Sudo Bypass</span>
          <span class="res-tag">Linux PrivEsc</span>
        </div>
        <a href="https://gtfobins.github.io/" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>Search Binaries</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- 19. LOLBAS Project -->
    <article class="res-card" data-category="privesc" data-keywords="lolbas windows binaries scripts lolbins living off the land certutil msiexec mshta rundll32 defense evasion persistence">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(59, 130, 246, 0.12); color: #60a5fa; border-color: rgba(59, 130, 246, 0.25);">
            <i class="fi fi-br-terminal"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://lolbas-project.github.io/" target="_blank" rel="noopener noreferrer">
                  LOLBAS: Living Off The Land Binaries (Windows)
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(59, 130, 246, 0.15); color: #60a5fa; border: 1px solid rgba(59, 130, 246, 0.3);">Windows PrivEsc</span>
            </div>
            <div class="res-author-row">
              By <a href="https://twitter.com/Oddvarmoe" target="_blank" rel="noopener noreferrer">Oddvar Moe &amp; LOLBAS Community</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          Documenting every built-in Microsoft-signed binary, script, and library (LOLBins) that can be abused for payload execution, file downloads, AMSI/AppLocker bypass, persistence, and privilege escalation.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">LOLBAS</span>
          <span class="res-tag">LOLBins</span>
          <span class="res-tag">AppLocker Bypass</span>
          <span class="res-tag">Windows Red Team</span>
        </div>
        <a href="https://lolbas-project.github.io/" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>Search LOLBins</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- 20. PEASS-ng (LinPEAS / WinPEAS) -->
    <article class="res-card" data-category="privesc" data-keywords="peass-ng linpeas winpeas privilege escalation awesome scripts carloss polop automated audit unquoted service paths token abuse">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(16, 185, 129, 0.12); color: #34d399; border-color: rgba(16, 185, 129, 0.25);">
            <i class="fi fi-br-terminal"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://github.com/peass-ng/PEASS-ng" target="_blank" rel="noopener noreferrer">
                  PEASS-ng: LinPEAS &amp; WinPEAS Suite
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(16, 185, 129, 0.15); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.3);">Audit Scripts</span>
            </div>
            <div class="res-author-row">
              By <a href="https://github.com/carlospolop" target="_blank" rel="noopener noreferrer">Carlos Polop</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          The universally adopted privilege escalation scripts for Windows, Linux, and macOS. Automatically hunts for missing patches, writable paths, misconfigured services, sudo tokens, credentials in memory, and sensitive files.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">LinPEAS</span>
          <span class="res-tag">WinPEAS</span>
          <span class="res-tag">Automated PrivEsc</span>
          <span class="res-tag">Misconfigurations</span>
        </div>
        <a href="https://github.com/peass-ng/PEASS-ng" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>View on GitHub</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- 21. HackTricks Knowledge Base -->
    <article class="res-card" data-category="privesc" data-keywords="hacktricks carlos polop privilege escalation network pivoting active directory cloud forensics pentesting wiki">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(129, 140, 248, 0.12); color: #a5b4fc; border-color: rgba(129, 140, 248, 0.25);">
            <i class="fi fi-br-book-bookmark"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://book.hacktricks.xyz/" target="_blank" rel="noopener noreferrer">
                  HackTricks Knowledge Base
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(129, 140, 248, 0.15); color: #a5b4fc; border: 1px solid rgba(129, 140, 248, 0.3);">Encyclopedia</span>
            </div>
            <div class="res-author-row">
              By <a href="https://github.com/carlospolop" target="_blank" rel="noopener noreferrer">Carlos Polop</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          The encyclopedic offensive security wiki covering practical penetration testing, Windows and Linux privilege escalation tricks, Active Directory, Cloud security, and network protocol exploitation.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">Privilege Escalation</span>
          <span class="res-tag">Active Directory</span>
          <span class="res-tag">Cloud Auditing</span>
          <span class="res-tag">Red Teaming</span>
        </div>
        <a href="https://book.hacktricks.xyz/" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>Visit HackTricks</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- ==========================================
         MALWARE ANALYSIS & REVERSE ENGINEERING
         ========================================== -->

    <!-- 22. 0x7ORVS Research Blog -->
    <article class="res-card" data-category="malware" data-keywords="0x7orvs tarek mostafa malware analysis reverse engineering threat intelligence ransomware nightspire akira triage ida x64dbg">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(168, 85, 247, 0.12); color: #c084fc; border-color: rgba(168, 85, 247, 0.25);">
            <i class="fi fi-br-shield-check"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://7orvs.github.io/" target="_blank" rel="noopener noreferrer">
                  0x70RVS Research Blog (Tarek Mostafa)
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(168, 85, 247, 0.15); color: #c084fc; border: 1px solid rgba(168, 85, 247, 0.3);">Threat Intel</span>
            </div>
            <div class="res-author-row">
              By <a href="https://www.linkedin.com/in/tarek-mostafa-277b911a4/" target="_blank" rel="noopener noreferrer">Tarek Mostafa (@0x7ORVS)</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          High-caliber offensive and defensive security research focusing on advanced threat actor profiling (NightSpire, Akira), ransomware group dissections, static/dynamic reverse engineering, and malware triage.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">Malware Analysis</span>
          <span class="res-tag">Reverse Engineering</span>
          <span class="res-tag">Threat Intel</span>
          <span class="res-tag">Ransomware</span>
        </div>
        <a href="https://7orvs.github.io/" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>Visit Research Blog</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- 23. Nightmare Binary Exploitation -->
    <article class="res-card" data-category="malware" data-keywords="nightmare guyinatuxedo binary exploitation pwn stack buffer overflow rop return oriented programming format string ctf">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(239, 68, 68, 0.12); color: #f87171; border-color: rgba(239, 68, 68, 0.25);">
            <i class="fi fi-br-terminal"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://guyinatuxedo.github.io/" target="_blank" rel="noopener noreferrer">
                  Nightmare: Hands-On Binary Exploitation
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(239, 68, 68, 0.15); color: #f87171; border: 1px solid rgba(239, 68, 68, 0.3);">PWN / Reversing</span>
            </div>
            <div class="res-author-row">
              By <a href="https://guyinatuxedo.github.io" target="_blank" rel="noopener noreferrer">Guyinatuxedo</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          An intuitive, hands-on course covering x86/x64 binary exploitation and reverse engineering through practical CTF problems. Teaches buffer overflows, shellcoding, ROP chains, and heap exploitation.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">Binary Exploitation</span>
          <span class="res-tag">ROP Chains</span>
          <span class="res-tag">Buffer Overflows</span>
          <span class="res-tag">x86/x64 Assembly</span>
        </div>
        <a href="https://guyinatuxedo.github.io/" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>Start Nightmare</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- 24. Ghidra Software Reverse Engineering Suite -->
    <article class="res-card" data-category="malware" data-keywords="ghidra nsa software reverse engineering disassembler decompiler byte code analysis plugins java">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(245, 158, 11, 0.12); color: #fbbf24; border-color: rgba(245, 158, 11, 0.25);">
            <i class="fi fi-br-boxes"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://ghidra-sre.org/" target="_blank" rel="noopener noreferrer">
                  Ghidra SRE Framework (NSA)
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(245, 158, 11, 0.15); color: #fbbf24; border: 1px solid rgba(245, 158, 11, 0.3);">SRE Tool</span>
            </div>
            <div class="res-author-row">
              By <a href="https://nsa.gov" target="_blank" rel="noopener noreferrer">National Security Agency</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          Open-source software reverse engineering suite developed by the NSA Research Directorate. Includes high-end disassemblers, decompilers for diverse architectures, and an extensible API for custom analysis scripts.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">Ghidra</span>
          <span class="res-tag">Decompiler</span>
          <span class="res-tag">Disassembler</span>
          <span class="res-tag">Multi-Architecture</span>
        </div>
        <a href="https://ghidra-sre.org/" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>Download Ghidra</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- 25. MalwareBazaar Sample Hunting -->
    <article class="res-card" data-category="malware" data-keywords="malwarebazaar abuse ch malware samples sha256 hashes threat intelligence sandbox yara rules">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(239, 68, 68, 0.12); color: #f87171; border-color: rgba(239, 68, 68, 0.25);">
            <i class="fi fi-br-bug"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://bazaar.abuse.ch/" target="_blank" rel="noopener noreferrer">
                  MalwareBazaar (abuse.ch)
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(239, 68, 68, 0.15); color: #f87171; border: 1px solid rgba(239, 68, 68, 0.3);">Threat Feeds</span>
            </div>
            <div class="res-author-row">
              By <a href="https://abuse.ch" target="_blank" rel="noopener noreferrer">abuse.ch Project</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          Community-driven project dedicated to sharing live malware samples with security researchers, AV vendors, and threat intelligence teams. Provides API-driven hunting, YARA rules, and sample detonation files.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">MalwareBazaar</span>
          <span class="res-tag">Live Samples</span>
          <span class="res-tag">YARA Hunting</span>
          <span class="res-tag">Threat Intel</span>
        </div>
        <a href="https://bazaar.abuse.ch/" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>Browse Samples</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- ==========================================
         CLOUD SECURITY
         ========================================== -->

    <!-- 26. Hacking the Cloud -->
    <article class="res-card" data-category="cloud" data-keywords="hacking the cloud aws azure gcp cloud security iam escalation s3 bucket metadata service imds serverless lambda">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(6, 182, 212, 0.12); color: #22d3ee; border-color: rgba(6, 182, 212, 0.25);">
            <i class="fi fi-br-cloud"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://hackingthe.cloud/" target="_blank" rel="noopener noreferrer">
                  Hacking the Cloud (Encyclopedia)
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(6, 182, 212, 0.15); color: #22d3ee; border: 1px solid rgba(6, 182, 212, 0.3);">Cloud Pentest</span>
            </div>
            <div class="res-author-row">
              By <a href="https://twitter.com/Frichette_n" target="_blank" rel="noopener noreferrer">Nick Frichette &amp; Community</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          Peer-reviewed encyclopedia of offensive and defensive security tactics for AWS, Azure, and Google Cloud Platform. Details IAM privilege escalation vectors, metadata service abuse (IMDSv1/v2), and container escapes.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">Cloud Security</span>
          <span class="res-tag">AWS Pentest</span>
          <span class="res-tag">Azure &amp; GCP</span>
          <span class="res-tag">IAM Escalation</span>
        </div>
        <a href="https://hackingthe.cloud/" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>Read Encyclopedia</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- 27. CloudFox -->
    <article class="res-card" data-category="cloud" data-keywords="cloudfox bishop fox aws azure attack paths situational awareness iam privilege escalation enumeration">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(249, 115, 22, 0.12); color: #fb923c; border-color: rgba(249, 115, 22, 0.25);">
            <i class="fi fi-br-cloud"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://github.com/BishopFox/cloudfox" target="_blank" rel="noopener noreferrer">
                  CloudFox: Situational Awareness for Cloud Testers
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(249, 115, 22, 0.15); color: #fb923c; border: 1px solid rgba(249, 115, 22, 0.3);">Cloud CLI</span>
            </div>
            <div class="res-author-row">
              By <a href="https://bishopfox.com" target="_blank" rel="noopener noreferrer">Bishop Fox</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          Command-line tool designed to help penetration testers quickly gain situational awareness in unfamiliar cloud environments (AWS &amp; Azure), prioritizing high-value attack paths and misconfigured permissions.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">CloudFox</span>
          <span class="res-tag">Bishop Fox</span>
          <span class="res-tag">Attack Paths</span>
          <span class="res-tag">AWS Enumeration</span>
        </div>
        <a href="https://github.com/BishopFox/cloudfox" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>View on GitHub</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- 28. ScoutSuite Multi-Cloud Auditing -->
    <article class="res-card" data-category="cloud" data-keywords="scoutsuite ncc group multi cloud auditing compliance aws azure gcp alibaba cloud security posture">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(14, 165, 233, 0.12); color: #38bdf8; border-color: rgba(14, 165, 233, 0.25);">
            <i class="fi fi-br-cloud"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://github.com/nccgroup/ScoutSuite" target="_blank" rel="noopener noreferrer">
                  ScoutSuite: Multi-Cloud Security Auditing
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(14, 165, 233, 0.15); color: #38bdf8; border: 1px solid rgba(14, 165, 233, 0.3);">Posture Audit</span>
            </div>
            <div class="res-author-row">
              By <a href="https://nccgroup.com" target="_blank" rel="noopener noreferrer">NCC Group</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          Open-source multi-cloud security auditing tool that queries public APIs across AWS, Microsoft Azure, Google Cloud Platform, and Alibaba Cloud to generate clean HTML risk reports and posture assessments.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">ScoutSuite</span>
          <span class="res-tag">NCC Group</span>
          <span class="res-tag">Multi-Cloud</span>
          <span class="res-tag">Risk Assessment</span>
        </div>
        <a href="https://github.com/nccgroup/ScoutSuite" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>View on GitHub</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- ==========================================
         OSINT & RECONNAISSANCE
         ========================================== -->

    <!-- 29. OSINT Framework -->
    <article class="res-card" data-category="osint" data-keywords="osint framework open source intelligence reconnaissance shodan censys public records darknet social media geolocation">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(245, 158, 11, 0.12); color: #fbbf24; border-color: rgba(245, 158, 11, 0.25);">
            <i class="fi fi-br-eye"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://osintframework.com/" target="_blank" rel="noopener noreferrer">
                  OSINT Framework: Interactive Tools Directory
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(245, 158, 11, 0.15); color: #fbbf24; border: 1px solid rgba(245, 158, 11, 0.3);">OSINT Matrix</span>
            </div>
            <div class="res-author-row">
              By <a href="https://osintframework.com" target="_blank" rel="noopener noreferrer">OSINT Framework Project</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          An interactive web-based mind map of free OSINT resources categorized by entity type: domain names, IP addresses, usernames, social networks, telephone numbers, threat intelligence feeds, and dark web indexes.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">OSINT Framework</span>
          <span class="res-tag">Reconnaissance</span>
          <span class="res-tag">Domain &amp; IP Intel</span>
          <span class="res-tag">Mind Map</span>
        </div>
        <a href="https://osintframework.com/" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>Explore OSINT Tree</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- 30. Bellingcat Investigation Toolkit -->
    <article class="res-card" data-category="osint" data-keywords="bellingcat investigation toolkit satellite imagery flight tracking digital verification open source research">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(99, 102, 241, 0.12); color: #818cf8; border-color: rgba(99, 102, 241, 0.25);">
            <i class="fi fi-br-eye"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="https://www.bellingcat.com/resources/how-tos/2021/04/09/investigating-the-internet-bellingcats-online-investigation-toolkit/" target="_blank" rel="noopener noreferrer">
                  Bellingcat Online Investigation Toolkit
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(99, 102, 241, 0.15); color: #818cf8; border: 1px solid rgba(99, 102, 241, 0.3);">Digital Forensics</span>
            </div>
            <div class="res-author-row">
              By <a href="https://bellingcat.com" target="_blank" rel="noopener noreferrer">Bellingcat Investigative Team</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          Professional open-source investigation guides covering geolocation, image and video verification, satellite imagery extraction, social media archiving, and tracking marine/air traffic.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">Bellingcat</span>
          <span class="res-tag">Geolocation</span>
          <span class="res-tag">Forensics</span>
          <span class="res-tag">Satellite Data</span>
        </div>
        <a href="https://www.bellingcat.com/resources/how-tos/2021/04/09/investigating-the-internet-bellingcats-online-investigation-toolkit/" target="_blank" rel="noopener noreferrer" class="res-btn">
          <span>Read Toolkit</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- 31. HTB CPTS Labs Walkthrough Suite -->
    <article class="res-card" data-category="network" data-keywords="htb academy cpts certified penetration testing specialist full walkthrough solutions 0x3bdo abdulrahman fathi flags">
      <div>
        <div class="res-card-top">
          <div class="res-icon-box" style="background: rgba(56, 189, 248, 0.12); color: #38bdf8; border-color: rgba(56, 189, 248, 0.25);">
            <i class="fi fi-br-cube"></i>
          </div>
          <div class="res-meta-col">
            <div class="res-title-row">
              <h2 class="res-title">
                <a href="/categories/hack-the-box/">
                  HTB CPTS Labs: Complete 41-Module Solutions
                </a>
              </h2>
              <span class="res-category-badge" style="background: rgba(56, 189, 248, 0.15); color: #38bdf8; border: 1px solid rgba(56, 189, 248, 0.3);">Lab Walkthroughs</span>
            </div>
            <div class="res-author-row">
              By <a href="/about/">Abdulrahman M. Fathi (0x3bdo)</a>
            </div>
          </div>
        </div>
        <p class="res-body-desc">
          Comprehensive, production-grade technical walkthroughs and verified flags across all 41 modules of the Certified Penetration Testing Specialist (CPTS) curriculum, featuring interactive copy tools and Fast Solve Cheatsheets.
        </p>
      </div>
      <div class="res-card-bottom">
        <div class="res-tags-wrap">
          <span class="res-tag">HTB CPTS</span>
          <span class="res-tag">Active Directory</span>
          <span class="res-tag">Pivoting</span>
          <span class="res-tag">Web Attacks</span>
        </div>
        <a href="/categories/hack-the-box/" class="res-btn">
          <span>Read Lab Modules</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

  </div>

  <!-- Empty Search State -->
  <div class="res-empty-state" id="res-empty-state">
    <i class="fi fi-br-search" style="font-size: 2.2rem; margin-bottom: 0.5rem; display: inline-block;"></i>
    <h4>No matching resources found</h4>
    <p>Try searching for a different keyword like "Frida", "Nmap", "Active Directory", or click "All Resources".</p>
  </div>

  <!-- Open Slot for Adding Resources -->
  <div class="res-submit-card">
    <i class="fi fi-br-plus"></i>
    <h3 class="res-submit-title">Continuously Curated Vault</h3>
    <p class="res-submit-desc">
      Have a standout methodology, offensive tool, research blog, or cheatsheet to recommend? Drop it here or connect via <a href="/contact-me/">Contact Me</a> to feature it in the knowledge base.
    </p>
  </div>
</div>

<script>
  (function () {
    const searchInput = document.getElementById('res-search-input');
    const filterBtns = Array.from(document.querySelectorAll('#res-filter-bar .res-pill'));
    const cards = Array.from(document.querySelectorAll('#resources-grid .res-card'));
    const countBadge = document.getElementById('res-count-badge');
    const countLabel = document.getElementById('res-count-label');
    const emptyState = document.getElementById('res-empty-state');
    let currentFilter = 'all';

    function applyFilter() {
      const q = (searchInput ? searchInput.value : '').toLowerCase().trim();
      let visibleCount = 0;

      cards.forEach(card => {
        const cat = card.getAttribute('data-category') || '';
        const keywords = (card.getAttribute('data-keywords') || '') + ' ' + card.innerText.toLowerCase();

        const matchCat = (currentFilter === 'all') || (cat === currentFilter);
        const matchSearch = !q || keywords.includes(q);

        if (matchCat && matchSearch) {
          card.style.display = 'flex';
          visibleCount++;
        } else {
          card.style.display = 'none';
        }
      });

      if (countBadge) {
        countBadge.textContent = visibleCount + (visibleCount === 1 ? ' Resource' : ' Resources');
      }

      if (countLabel) {
        if (q) {
          countLabel.textContent = 'Matching \"' + q + '\"';
        } else if (currentFilter !== 'all') {
          countLabel.textContent = 'Filtered by category';
        } else {
          countLabel.textContent = 'Showing all verified resources';
        }
      }

      if (emptyState) {
        emptyState.style.display = visibleCount === 0 ? 'block' : 'none';
      }
    }

    if (searchInput) {
      searchInput.addEventListener('input', applyFilter);
    }

    filterBtns.forEach(btn => {
      btn.addEventListener('click', function () {
        filterBtns.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        currentFilter = btn.getAttribute('data-filter') || 'all';
        applyFilter();
      });
    });
  })();
</script>
