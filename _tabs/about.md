---
icon: fi fi-br-shield-check
order: 6
title: About Me
permalink: /about/
hide_stats: true
---

<style>
  .about-container {
    max-width: 920px;
    margin: 0.5rem auto 3.5rem;
  }

  /* ── Executive Hero ── */
  .about-hero {
    position: relative;
    padding: 2.25rem 2.2rem;
    border-radius: 14px;
    background: #000000;
    border: 1px solid #2f3336;
    box-shadow: 0 6px 24px rgba(1, 4, 9, 0.45);
    margin-bottom: 2rem;
    display: flex;
    flex-direction: column;
    gap: 1.5rem;
  }

  @media (min-width: 768px) {
    .about-hero {
      flex-direction: row;
      align-items: center;
      gap: 2rem;
      padding: 2.5rem 2.5rem;
    }
  }

  html[data-mode="light"] .about-hero,
  html[data-bs-theme="light"] .about-hero {
    background: #ffffff;
    border-color: #d0d7de;
    box-shadow: 0 4px 16px rgba(140, 149, 159, 0.15);
  }

  .about-avatar-wrap {
    position: relative;
    width: 130px;
    height: 130px;
    min-width: 130px;
    margin: 0 auto;
  }

  .about-avatar-img {
    width: 100%;
    height: 100%;
    border-radius: 50%;
    object-fit: cover;
    border: 3px solid #1d9bf0;
    box-shadow: 0 0 20px rgba(29, 155, 240, 0.35);
  }

  .about-badge-verified {
    position: absolute;
    bottom: 4px;
    right: 4px;
    width: 28px;
    height: 28px;
    border-radius: 50%;
    background: #1d9bf0;
    color: #ffffff;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.85rem;
    border: 2px solid #000000;
  }

  html[data-mode="light"] .about-badge-verified,
  html[data-bs-theme="light"] .about-badge-verified {
    border-color: #ffffff;
  }

  .about-info-col {
    flex-grow: 1;
    text-align: center;
  }

  @media (min-width: 768px) {
    .about-info-col {
      text-align: left;
    }
  }

  .about-name-row {
    display: flex;
    align-items: center;
    justify-content: center;
    flex-wrap: wrap;
    gap: 0.65rem;
    margin-bottom: 0.4rem;
  }

  @media (min-width: 768px) {
    .about-name-row {
      justify-content: flex-start;
    }
  }

  .about-name {
    font-size: 1.85rem;
    font-weight: 800;
    color: #f0f6fc;
    letter-spacing: -0.025em;
    margin: 0;
  }

  html[data-mode="light"] .about-name,
  html[data-bs-theme="light"] .about-name {
    color: #1f2328;
  }

  .about-handle-pill {
    padding: 0.2rem 0.55rem;
    border-radius: 6px;
    font-size: 0.8rem;
    font-weight: 700;
    background: rgba(56, 189, 248, 0.12);
    color: #38bdf8;
    border: 1px solid rgba(56, 189, 248, 0.25);
    font-family: var(--font-family-monospace, monospace);
  }

  .about-roles {
    font-size: 0.95rem;
    font-weight: 600;
    color: #8b949e;
    margin-bottom: 0.85rem;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-wrap: wrap;
    gap: 0.5rem;
  }

  @media (min-width: 768px) {
    .about-roles {
      justify-content: flex-start;
    }
  }

  .about-location {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    font-size: 0.82rem;
    color: #7d8590;
  }

  .about-bio-text {
    font-size: 0.94rem;
    line-height: 1.65;
    color: #c9d1d9;
    margin-bottom: 1.25rem;
  }

  html[data-mode="light"] .about-bio-text,
  html[data-bs-theme="light"] .about-bio-text {
    color: #475569;
  }

  .about-cta-row {
    display: flex;
    align-items: center;
    justify-content: center;
    flex-wrap: wrap;
    gap: 0.65rem;
  }

  @media (min-width: 768px) {
    .about-cta-row {
      justify-content: flex-start;
    }
  }

  .about-cta-btn {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding: 0.45rem 1rem;
    border-radius: 8px;
    font-size: 0.84rem;
    font-weight: 600;
    text-decoration: none !important;
    transition: all 0.2s ease;
  }

  .about-cta-primary {
    background: #1d9bf0;
    color: #ffffff !important;
    border: 1px solid #1d9bf0;
  }

  .about-cta-primary:hover {
    background: #1a8cd8;
    box-shadow: 0 4px 14px rgba(29, 155, 240, 0.35);
    transform: translateY(-1px);
  }

  .about-cta-secondary {
    background: rgba(255, 255, 255, 0.05);
    color: #c9d1d9 !important;
    border: 1px solid rgba(255, 255, 255, 0.12);
  }

  .about-cta-secondary:hover {
    background: rgba(255, 255, 255, 0.1);
    color: #ffffff !important;
    border-color: #8b949e;
    transform: translateY(-1px);
  }

  html[data-mode="light"] .about-cta-secondary,
  html[data-bs-theme="light"] .about-cta-secondary {
    background: #f6f8fa;
    color: #24292f !important;
    border-color: #d0d7de;
  }

  html[data-mode="light"] .about-cta-secondary:hover,
  html[data-bs-theme="light"] .about-cta-secondary:hover {
    background: #ffffff;
    border-color: #8c959f;
  }

  /* ── Stats Metric Counter ── */
  .about-stats-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 0.85rem;
    margin-bottom: 2.25rem;
  }

  @media (min-width: 768px) {
    .about-stats-grid {
      grid-template-columns: repeat(4, 1fr);
    }
  }

  .stat-card {
    border-radius: 10px;
    background: #000000;
    border: 1px solid #2f3336;
    padding: 1.15rem 1rem;
    text-align: center;
    box-sizing: border-box;
  }

  html[data-mode="light"] .stat-card,
  html[data-bs-theme="light"] .stat-card {
    background: #ffffff;
    border-color: #d0d7de;
  }

  .stat-number {
    font-size: 1.75rem;
    font-weight: 800;
    line-height: 1.1;
    margin-bottom: 0.25rem;
    letter-spacing: -0.02em;
  }

  .stat-label {
    font-size: 0.76rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: #8b949e;
  }

  /* ── Section Titles ── */
  .about-section-header {
    display: flex;
    align-items: center;
    gap: 0.55rem;
    margin-bottom: 1.15rem;
    font-size: 1.25rem;
    font-weight: 700;
    color: #f0f6fc;
  }

  html[data-mode="light"] .about-section-header,
  html[data-bs-theme="light"] .about-section-header {
    color: #1f2328;
  }

  .about-section-header i {
    color: #38bdf8;
    font-size: 1.15rem;
  }

  /* ── Focus Areas Grid ── */
  .focus-grid {
    display: grid;
    grid-template-columns: 1fr;
    gap: 1rem;
    margin-bottom: 2.5rem;
  }

  @media (min-width: 768px) {
    .focus-grid {
      grid-template-columns: repeat(2, 1fr);
    }
  }

  .focus-card {
    border-radius: 12px;
    background: #000000;
    border: 1px solid #2f3336;
    padding: 1.35rem 1.45rem;
    transition: transform 0.2s ease, border-color 0.2s ease;
  }

  .focus-card:hover {
    transform: translateY(-2px);
    border-color: #58a6ff;
  }

  html[data-mode="light"] .focus-card,
  html[data-bs-theme="light"] .focus-card {
    background: #ffffff;
    border-color: #d0d7de;
  }

  html[data-mode="light"] .focus-card:hover,
  html[data-bs-theme="light"] .focus-card:hover {
    border-color: #0969da;
  }

  .focus-top {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    margin-bottom: 0.65rem;
  }

  .focus-icon {
    width: 36px;
    height: 36px;
    border-radius: 8px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.1rem;
  }

  .focus-title {
    font-size: 1.02rem;
    font-weight: 700;
    color: #f0f6fc;
    margin: 0;
  }

  html[data-mode="light"] .focus-title,
  html[data-bs-theme="light"] .focus-title {
    color: #1f2328;
  }

  .focus-desc {
    font-size: 0.86rem;
    line-height: 1.6;
    color: #8b949e;
    margin-bottom: 0.85rem;
  }

  html[data-mode="light"] .focus-desc,
  html[data-bs-theme="light"] .focus-desc {
    color: #57606a;
  }

  .focus-pills {
    display: flex;
    flex-wrap: wrap;
    gap: 0.35rem;
  }

  .focus-pill {
    font-size: 0.72rem;
    padding: 0.15rem 0.45rem;
    border-radius: 4px;
    background: rgba(255, 255, 255, 0.04);
    color: #8b949e;
    border: 1px solid rgba(255, 255, 255, 0.06);
  }

  html[data-mode="light"] .focus-pill,
  html[data-bs-theme="light"] .focus-pill {
    background: #f6f8fa;
    color: #57606a;
    border-color: #d0d7de;
  }

  /* ── Research Series Grid ── */
  .series-cards-grid {
    display: grid;
    grid-template-columns: 1fr;
    gap: 1rem;
    margin-bottom: 2.5rem;
  }

  @media (min-width: 768px) {
    .series-cards-grid {
      grid-template-columns: repeat(2, 1fr);
    }
  }

  .series-item-card {
    border-radius: 12px;
    background: #000000;
    border: 1px solid #2f3336;
    padding: 1.25rem 1.4rem;
    text-decoration: none !important;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    transition: all 0.2s ease;
  }

  .series-item-card:hover {
    transform: translateY(-2px);
    border-color: #38bdf8;
    box-shadow: 0 4px 16px rgba(56, 189, 248, 0.2);
  }

  html[data-mode="light"] .series-item-card,
  html[data-bs-theme="light"] .series-item-card {
    background: #ffffff;
    border-color: #d0d7de;
  }

  html[data-mode="light"] .series-item-card:hover,
  html[data-bs-theme="light"] .series-item-card:hover {
    border-color: #0969da;
    box-shadow: 0 4px 16px rgba(9, 105, 218, 0.15);
  }

  .series-item-title {
    font-size: 1rem;
    font-weight: 700;
    color: #f0f6fc;
    margin-bottom: 0.35rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }

  html[data-mode="light"] .series-item-title,
  html[data-bs-theme="light"] .series-item-title {
    color: #1f2328;
  }

  .series-item-desc {
    font-size: 0.84rem;
    line-height: 1.55;
    color: #8b949e;
    margin: 0;
  }

  html[data-mode="light"] .series-item-desc,
  html[data-bs-theme="light"] .series-item-desc {
    color: #57606a;
  }

  /* ── Dedication Callout ── */
  .about-dedication-box {
    border-radius: 12px;
    background: rgba(56, 189, 248, 0.04);
    border: 1px solid rgba(56, 189, 248, 0.2);
    padding: 1.45rem 1.6rem;
    text-align: center;
    margin-top: 1.5rem;
  }

  html[data-mode="light"] .about-dedication-box,
  html[data-bs-theme="light"] .about-dedication-box {
    background: rgba(9, 105, 218, 0.04);
    border-color: rgba(9, 105, 218, 0.2);
  }

  .dedication-ar {
    font-size: 0.98rem;
    line-height: 1.85;
    color: #e2e8f0;
    margin-bottom: 0.65rem;
    font-family: inherit;
  }

  html[data-mode="light"] .dedication-ar,
  html[data-bs-theme="light"] .dedication-ar {
    color: #1e293b;
  }

  .dedication-en {
    font-size: 0.82rem;
    color: #8b949e;
    line-height: 1.5;
  }
</style>

<div class="about-container">
  <!-- Executive Profile Hero -->
  <header class="about-hero">
    <div class="about-avatar-wrap">
      <img src="/assets/images/site/avatar.jpg" alt="Abdulrahman M. Fathi" class="about-avatar-img">
      <div class="about-badge-verified" title="Verified Security Engineer">
        <i class="fi fi-br-check"></i>
      </div>
    </div>

    <div class="about-info-col">
      <div class="about-name-row">
        <h1 class="about-name">Abdulrahman M. Fathi</h1>
        <span class="about-handle-pill">0x3bdo</span>
      </div>

      <div class="about-roles">
        <span>Cyber Security Engineer</span>
        <span>&bull;</span>
        <span>Penetration Tester</span>
        <span>&bull;</span>
        <span class="about-location"><i class="fi fi-br-marker"></i> Cairo, Egypt</span>
      </div>

      <p class="about-bio-text">
        Offensive security practitioner specializing in high-impact penetration testing, red teaming, Android reverse engineering, and Active Directory exploitation. Dedicated to publishing production-grade security breakdowns and technical lab architectures.
      </p>

      <div class="about-cta-row">
        <a href="/contact-me/" class="about-cta-btn about-cta-primary">
          <i class="fi fi-br-paper-plane"></i> Get in Touch
        </a>
        <a href="https://github.com/3bdo-fathi" target="_blank" rel="noopener noreferrer" class="about-cta-btn about-cta-secondary">
          <i class="fab fa-github"></i> GitHub
        </a>
        <a href="https://www.linkedin.com/in/3bdo-fathi" target="_blank" rel="noopener noreferrer" class="about-cta-btn about-cta-secondary">
          <i class="fab fa-linkedin"></i> LinkedIn
        </a>
      </div>
    </div>
  </header>

  <!-- Metric Counters -->
  <section class="about-stats-grid">
    <div class="stat-card">
      <div class="stat-number" style="color: #38bdf8;">41+</div>
      <div class="stat-label">CPTS Labs Solved</div>
    </div>
    <div class="stat-card">
      <div class="stat-number" style="color: #c084fc;">4+</div>
      <div class="stat-label">Book Series</div>
    </div>
    <div class="stat-card">
      <div class="stat-number" style="color: #34d399;">100+</div>
      <div class="stat-label">Technical Flags</div>
    </div>
    <div class="stat-card">
      <div class="stat-number" style="color: #fbbf24;">100%</div>
      <div class="stat-label">Offensive Focus</div>
    </div>
  </section>

  <!-- Core Competencies -->
  <div class="about-section-header">
    <i class="fi fi-br-shield-check"></i>
    <span>Core Offensive Competencies</span>
  </div>

  <section class="focus-grid">
    <!-- Web & API Security -->
    <div class="focus-card">
      <div class="focus-top">
        <div class="focus-icon" style="background: rgba(239, 68, 68, 0.12); color: #f87171;">
          <i class="fi fi-br-globe"></i>
        </div>
        <h3 class="focus-title">Web &amp; API Penetration Testing</h3>
      </div>
      <p class="focus-desc">
        Deep assessment of web applications, REST/GraphQL APIs, OAuth/JWT workflows, business logic flaws, SSRF, command injection, and authorization bypasses (BOLA/IDOR).
      </p>
      <div class="focus-pills">
        <span class="focus-pill">Burp Suite Pro</span>
        <span class="focus-pill">OAuth / JWT</span>
        <span class="focus-pill">GraphQL</span>
        <span class="focus-pill">IDOR / BOLA</span>
      </div>
    </div>

    <!-- Mobile Security & RE -->
    <div class="focus-card">
      <div class="focus-top">
        <div class="focus-icon" style="background: rgba(16, 185, 129, 0.12); color: #34d399;">
          <i class="fi fi-br-smartphone"></i>
        </div>
        <h3 class="focus-title">Mobile AppSec &amp; Reverse Engineering</h3>
      </div>
      <p class="focus-desc">
        Static and dynamic auditing of Android and iOS applications, Smali/DEX byte-code patching, Frida dynamic hooking, and cryptographic verification against OWASP MASVS.
      </p>
      <div class="focus-pills">
        <span class="focus-pill">Frida Hooking</span>
        <span class="focus-pill">TLS Pinning</span>
        <span class="focus-pill">JADX / APKTool</span>
        <span class="focus-pill">OWASP MASVS</span>
      </div>
    </div>

    <!-- Active Directory & Internal -->
    <div class="focus-card">
      <div class="focus-top">
        <div class="focus-icon" style="background: rgba(168, 85, 247, 0.12); color: #c084fc;">
          <i class="fi fi-br-network"></i>
        </div>
        <h3 class="focus-title">Active Directory &amp; Enterprise Networks</h3>
      </div>
      <p class="focus-desc">
        Internal enterprise penetration testing: BloodHound attack paths, Kerberos abuse, NTLM relaying, Coerce vectors, AD CS certificate exploitation, and multi-tier network pivoting.
      </p>
      <div class="focus-pills">
        <span class="focus-pill">BloodHound</span>
        <span class="focus-pill">Kerberoasting</span>
        <span class="focus-pill">AD CS</span>
        <span class="focus-pill">Ligolo-ng</span>
      </div>
    </div>

    <!-- Binary & Tooling -->
    <div class="focus-card">
      <div class="focus-top">
        <div class="focus-icon" style="background: rgba(245, 158, 11, 0.12); color: #fbbf24;">
          <i class="fi fi-br-terminal"></i>
        </div>
        <h3 class="focus-title">Binary Analysis &amp; Custom Automation</h3>
      </div>
      <p class="focus-desc">
        x86/x64 assembly disassembly, memory analysis with WinDbg/Ghidra, buffer overflow exploitation, and custom offensive tool development in Python and Bash.
      </p>
      <div class="focus-pills">
        <span class="focus-pill">Ghidra</span>
        <span class="focus-pill">WinDbg</span>
        <span class="focus-pill">x86 Assembly</span>
        <span class="focus-pill">Python Automation</span>
      </div>
    </div>
  </section>

  <!-- Published Research Series -->
  <div class="about-section-header">
    <i class="fi fi-br-book-bookmark"></i>
    <span>Published Technical Breakdowns</span>
  </div>

  <section class="series-cards-grid">
    <a href="/categories/hack-the-box/" class="series-item-card">
      <div>
        <div class="series-item-title">
          <span>HTB CPTS Labs: 41 Modules</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </div>
        <p class="series-item-desc">
          Complete end-to-end write-ups, terminal commands, and verified flags for HackTheBox CPTS certification track.
        </p>
      </div>
    </a>

    <a href="/categories/penetration-testing/" class="series-item-card">
      <div>
        <div class="series-item-title">
          <span>eCPPTv3 Pentesting Masterclass</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </div>
        <p class="series-item-desc">
          Production-grade series covering buffer overflows, multi-subnet pivoting, AMSI evasion, and C2 operations.
        </p>
      </div>
    </a>

    <a href="/categories/android-security/" class="series-item-card">
      <div>
        <div class="series-item-title">
          <span>Android Security Internals</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </div>
        <p class="series-item-desc">
          Chapter-by-chapter deep-dive into Android OS architecture, Binder IPC, sandbox isolation, and permissions.
        </p>
      </div>
    </a>

    <a href="/categories/reverse-engineering/" class="series-item-card">
      <div>
        <div class="series-item-title">
          <span>Practical Reverse Engineering</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </div>
        <p class="series-item-desc">
          Assembly mechanics, Windows kernel internals, WinDbg automation, and anti-reversing countermeasures.
        </p>
      </div>
    </a>
  </section>

  <!-- Heartfelt Dedication -->
  <div class="about-dedication-box">
    <div class="dedication-ar" dir="rtl">
      اللهم اجعل هذا العمل علمًا نافعًا وصدقةً جارية، واكتب لي به الأجر والقبول، وانفع به كل من قرأه أو تعلّمه.<br>
      اللهم احفظ لي والديّ وأهلي، وبارك في أعمارهم وصحتهم، وأدم عليهم نعمة العافية، ولا تريني فيهم بأسًا يبكيني.
    </div>
    <div class="dedication-en" dir="ltr">
      Dedicated as ongoing charity and beneficial knowledge. May Allah bless my parents and family, protect them, and grant them lasting health and happiness.
    </div>
  </div>
</div>
