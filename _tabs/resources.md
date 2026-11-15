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
    max-width: 920px;
    margin: 0.5rem auto 3.5rem;
  }

  /* ── Header Hero ── */
  .resources-hero {
    position: relative;
    padding: 1.75rem 2rem;
    border-radius: 12px;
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
    padding: 0.25rem 0.65rem;
    border-radius: 20px;
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    background: rgba(245, 158, 11, 0.12);
    color: #f59e0b;
    border: 1px solid rgba(245, 158, 11, 0.25);
    margin-bottom: 0.75rem;
  }

  .resources-title {
    font-size: 1.85rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    color: #f0f6fc;
    margin-bottom: 0.5rem;
    line-height: 1.25;
  }

  html[data-mode="light"] .resources-title,
  html[data-bs-theme="light"] .resources-title {
    color: #1f2328 !important;
  }

  .resources-desc {
    font-size: 0.95rem;
    line-height: 1.6;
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
    gap: 1rem;
    margin-bottom: 1.75rem;
  }

  .resources-search-wrap {
    position: relative;
    width: 100%;
  }

  .resources-search-input {
    width: 100%;
    height: 42px;
    padding: 0 1rem 0 2.5rem;
    border-radius: 8px;
    background: #0d1117;
    border: 1px solid #30363d;
    color: #c9d1d9;
    font-size: 0.9rem;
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
    left: 0.85rem;
    top: 50%;
    transform: translateY(-50%);
    color: #8b949e;
    font-size: 0.9rem;
    pointer-events: none;
  }

  .resources-filter-pills {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    align-items: center;
  }

  .res-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    padding: 0.35rem 0.8rem;
    border-radius: 20px;
    font-size: 0.8rem;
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
    background: rgba(245, 158, 11, 0.15);
    color: #fbbf24;
    border-color: #f59e0b;
    box-shadow: 0 2px 8px rgba(245, 158, 11, 0.25);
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
    padding: 1.45rem 1.6rem;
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
    padding: 1.75rem;
    text-align: center;
    margin-top: 1.5rem;
  }

  html[data-mode="light"] .res-submit-card,
  html[data-bs-theme="light"] .res-submit-card {
    border-color: #d0d7de;
    background: #f6f8fa;
  }

  .res-submit-card i {
    font-size: 1.75rem;
    color: #f59e0b;
    margin-bottom: 0.5rem;
    display: inline-block;
  }

  .res-submit-title {
    font-size: 1.1rem;
    font-weight: 700;
    color: #f0f6fc;
    margin-bottom: 0.35rem;
  }

  html[data-mode="light"] .res-submit-title,
  html[data-bs-theme="light"] .res-submit-title {
    color: #1f2328;
  }

  .res-submit-desc {
    font-size: 0.85rem;
    color: #8b949e;
    max-width: 600px;
    margin: 0 auto;
    line-height: 1.55;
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
      A vetted, high-yield collection of offensive security methodologies, malware analysis archives, payload repositories, and interactive cheatsheets curated for penetration testers and researchers.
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
        placeholder="Filter resources by keyword, technology, tool, or author... (e.g., Red Nexus, Nuclei, Malware, Burp)"
        autocomplete="off"
      >
    </div>

    <div class="resources-filter-pills" id="res-filter-bar">
      <button type="button" class="res-pill active" data-filter="all">
        <i class="fi fi-br-apps"></i> All Resources
      </button>
      <button type="button" class="res-pill" data-filter="methodology">
        <i class="fi fi-br-route"></i> Methodologies &amp; Playbooks
      </button>
      <button type="button" class="res-pill" data-filter="malware">
        <i class="fi fi-br-shield-check"></i> Malware &amp; Threat Intel
      </button>
      <button type="button" class="res-pill" data-filter="web">
        <i class="fi fi-br-bullseye"></i> Web &amp; API Security
      </button>
      <button type="button" class="res-pill" data-filter="cheatsheets">
        <i class="fi fi-br-terminal"></i> Cheatsheets &amp; Payloads
      </button>
    </div>
  </div>

  <!-- Resource Cards List -->
  <div class="resources-grid" id="resources-grid">

    <!-- 1. Red Nexus Methodology -->
    <article class="res-card" data-category="methodology" data-keywords="red nexus methodology bug bounty web pentest reconnaissance attack surface subdomain enumeration nuclei injection idor race conditions graphql oauth jwt">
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

    <!-- 2. 0x7ORVS Research Blog -->
    <article class="res-card" data-category="malware" data-keywords="0x7orvs tarek mostafa malware analysis reverse engineering threat intelligence ransomware nightspire akira triage">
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

    <!-- 3. HTB CPTS Full Labs Walkthroughs -->
    <article class="res-card" data-category="web" data-keywords="htb cpts certified penetration testing specialist 0x3bdo hack the box active directory privilege escalation pivoting flags writeups">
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
              <span class="res-category-badge" style="background: rgba(56, 189, 248, 0.15); color: #38bdf8; border: 1px solid rgba(56, 189, 248, 0.3);">Lab Suite</span>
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

    <!-- 4. OWASP Web Security Testing Guide (WSTG) -->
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

    <!-- 5. PayloadsAllTheThings -->
    <article class="res-card" data-category="cheatsheets" data-keywords="payloadsallthethings swissky sqli xss rce ssti csrf lfi rfi bypass cheatsheet git">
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
          A world-renowned open-source list of useful payloads and bypass techniques for Web Application Security and CTFs. Covering SQL injection, SSTI, SSRF, Command Injection, and deserialization vectors.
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

    <!-- 6. HackTricks -->
    <article class="res-card" data-category="methodology" data-keywords="hacktricks carlos polop privilege escalation network pivoting active directory cloud forensics pentesting">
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
              <span class="res-category-badge" style="background: rgba(129, 140, 248, 0.15); color: #a5b4fc; border: 1px solid rgba(129, 140, 248, 0.3);">Knowledge Base</span>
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

  </div>

  <!-- Open Slot for Adding Resources -->
  <div class="res-submit-card">
    <i class="fi fi-br-plus"></i>
    <h3 class="res-submit-title">Continuously Curated Vault</h3>
    <p class="res-submit-desc">
      Have a standout methodology, offensive tool, research blog, or cheatsheet to recommend? Drop it here or connect via <a href="/contact-me/">Contact Me</a> to feature it.
    </p>
  </div>
</div>

<script>
  (function () {
    const searchInput = document.getElementById('res-search-input');
    const filterBtns = Array.from(document.querySelectorAll('#res-filter-bar .res-pill'));
    const cards = Array.from(document.querySelectorAll('#resources-grid .res-card'));
    let currentFilter = 'all';

    function applyFilter() {
      const q = (searchInput ? searchInput.value : '').toLowerCase().trim();

      cards.forEach(card => {
        const cat = card.getAttribute('data-category') || '';
        const keywords = (card.getAttribute('data-keywords') || '') + ' ' + card.innerText.toLowerCase();

        const matchCat = (currentFilter === 'all') || (cat === currentFilter);
        const matchSearch = !q || keywords.includes(q);

        if (matchCat && matchSearch) {
          card.style.display = 'flex';
        } else {
          card.style.display = 'none';
        }
      });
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
