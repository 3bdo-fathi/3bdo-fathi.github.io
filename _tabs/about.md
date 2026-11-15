---
icon: fi fi-br-shield-check
order: 6
title: About Me
permalink: /about/
hide_stats: true
---

<style>
  .about-wrap {
    max-width: 860px;
    margin: 0.5rem auto 3rem;
    font-size: 0.96rem;
    line-height: 1.7;
  }

  /* Profile Header */
  .profile-header {
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
    gap: 1.5rem;
    padding-bottom: 2rem;
    margin-bottom: 2rem;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
  }

  @media (min-width: 680px) {
    .profile-header {
      flex-direction: row;
      align-items: center;
      text-align: left;
      gap: 2rem;
    }
  }

  html[data-mode="light"] .profile-header,
  html[data-bs-theme="light"] .profile-header {
    border-bottom-color: rgba(0, 0, 0, 0.08);
  }

  .profile-avatar {
    width: 124px;
    height: 124px;
    min-width: 124px;
    border-radius: 50%;
    object-fit: cover;
    border: 2px solid rgba(56, 189, 248, 0.5);
    box-shadow: 0 4px 16px rgba(0, 0, 0, 0.35);
  }

  .profile-details {
    flex-grow: 1;
  }

  .profile-name-row {
    display: flex;
    align-items: center;
    justify-content: center;
    flex-wrap: wrap;
    gap: 0.6rem;
    margin-bottom: 0.35rem;
  }

  @media (min-width: 680px) {
    .profile-name-row {
      justify-content: flex-start;
    }
  }

  .profile-name {
    font-size: 1.75rem;
    font-weight: 700;
    color: #f0f6fc;
    letter-spacing: -0.02em;
    margin: 0;
  }

  html[data-mode="light"] .profile-name,
  html[data-bs-theme="light"] .profile-name {
    color: #1f2328;
  }

  .profile-handle {
    font-size: 0.8rem;
    font-weight: 600;
    color: #38bdf8;
    background: rgba(56, 189, 248, 0.1);
    border: 1px solid rgba(56, 189, 248, 0.25);
    padding: 0.15rem 0.5rem;
    border-radius: 6px;
    font-family: var(--font-family-monospace, monospace);
  }

  .profile-title {
    font-size: 1rem;
    font-weight: 500;
    color: #94a3b8;
    margin-bottom: 0.85rem;
  }

  html[data-mode="light"] .profile-title,
  html[data-bs-theme="light"] .profile-title {
    color: #475569;
  }

  .profile-meta {
    display: flex;
    align-items: center;
    justify-content: center;
    flex-wrap: wrap;
    gap: 1rem;
    font-size: 0.85rem;
    color: #64748b;
    margin-bottom: 1.1rem;
  }

  @media (min-width: 680px) {
    .profile-meta {
      justify-content: flex-start;
    }
  }

  .profile-meta span {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
  }

  .profile-links {
    display: flex;
    align-items: center;
    justify-content: center;
    flex-wrap: wrap;
    gap: 0.5rem;
  }

  @media (min-width: 680px) {
    .profile-links {
      justify-content: flex-start;
    }
  }

  .profile-btn {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    padding: 0.38rem 0.85rem;
    border-radius: 7px;
    font-size: 0.82rem;
    font-weight: 500;
    text-decoration: none !important;
    transition: all 0.18s ease;
    border: 1px solid rgba(255, 255, 255, 0.1);
    background: rgba(255, 255, 255, 0.03);
    color: #cbd5e1 !important;
  }

  .profile-btn:hover {
    background: rgba(255, 255, 255, 0.08);
    border-color: rgba(255, 255, 255, 0.22);
    color: #ffffff !important;
    transform: translateY(-1px);
  }

  html[data-mode="light"] .profile-btn,
  html[data-bs-theme="light"] .profile-btn {
    background: #f8fafc;
    border-color: #e2e8f0;
    color: #334155 !important;
  }

  html[data-mode="light"] .profile-btn:hover,
  html[data-bs-theme="light"] .profile-btn:hover {
    background: #ffffff;
    border-color: #94a3b8;
    color: #0f172a !important;
  }

  .profile-btn-primary {
    background: #0284c7;
    border-color: #0284c7;
    color: #ffffff !important;
  }

  .profile-btn-primary:hover {
    background: #0369a1;
    border-color: #0369a1;
    box-shadow: 0 4px 12px rgba(2, 132, 199, 0.25);
  }

  /* Section Styles */
  .section-heading {
    display: flex;
    align-items: center;
    gap: 0.55rem;
    font-size: 1.15rem;
    font-weight: 600;
    color: #f1f5f9;
    margin: 2rem 0 1rem;
    letter-spacing: -0.01em;
  }

  html[data-mode="light"] .section-heading,
  html[data-bs-theme="light"] .section-heading {
    color: #0f172a;
  }

  .section-heading i {
    color: #38bdf8;
    font-size: 1rem;
  }

  .bio-text {
    color: #94a3b8;
    margin-bottom: 1.25rem;
  }

  html[data-mode="light"] .bio-text,
  html[data-bs-theme="light"] .bio-text {
    color: #475569;
  }

  /* Simple Clean Grid for Focus Areas */
  .focus-simple-grid {
    display: grid;
    grid-template-columns: 1fr;
    gap: 0.85rem;
    margin-bottom: 2rem;
  }

  @media (min-width: 640px) {
    .focus-simple-grid {
      grid-template-columns: repeat(2, 1fr);
    }
  }

  .focus-item {
    padding: 1rem 1.15rem;
    border-radius: 9px;
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.06);
    transition: border-color 0.18s ease;
  }

  .focus-item:hover {
    border-color: rgba(56, 189, 248, 0.35);
  }

  html[data-mode="light"] .focus-item,
  html[data-bs-theme="light"] .focus-item {
    background: #f8fafc;
    border-color: #e2e8f0;
  }

  html[data-mode="light"] .focus-item:hover,
  html[data-bs-theme="light"] .focus-item:hover {
    border-color: #38bdf8;
  }

  .focus-item-header {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    margin-bottom: 0.4rem;
    font-size: 0.95rem;
    font-weight: 600;
    color: #f8fafc;
  }

  html[data-mode="light"] .focus-item-header,
  html[data-bs-theme="light"] .focus-item-header {
    color: #1e293b;
  }

  .focus-item-header i {
    font-size: 0.9rem;
    color: #38bdf8;
  }

  .focus-item-desc {
    font-size: 0.84rem;
    line-height: 1.55;
    color: #94a3b8;
    margin: 0;
  }

  html[data-mode="light"] .focus-item-desc,
  html[data-bs-theme="light"] .focus-item-desc {
    color: #64748b;
  }

  /* Certifications Badge Cloud */
  .certs-cloud {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    margin-bottom: 2rem;
  }

  .cert-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    padding: 0.35rem 0.75rem;
    border-radius: 6px;
    font-size: 0.82rem;
    font-weight: 500;
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.07);
    color: #cbd5e1;
  }

  html[data-mode="light"] .cert-badge,
  html[data-bs-theme="light"] .cert-badge {
    background: #f1f5f9;
    border-color: #cbd5e1;
    color: #1e293b;
  }

  .cert-badge i {
    color: #38bdf8;
    font-size: 0.78rem;
  }

  /* Publications / Series List */
  .series-list {
    display: flex;
    flex-direction: column;
    gap: 0.65rem;
    margin-bottom: 2.25rem;
  }

  .series-link-card {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0.85rem 1.15rem;
    border-radius: 8px;
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.06);
    text-decoration: none !important;
    transition: all 0.18s ease;
    gap: 1rem;
  }

  .series-link-card:hover {
    background: rgba(255, 255, 255, 0.04);
    border-color: rgba(56, 189, 248, 0.35);
    transform: translateX(3px);
  }

  html[data-mode="light"] .series-link-card,
  html[data-bs-theme="light"] .series-link-card {
    background: #ffffff;
    border-color: #e2e8f0;
  }

  html[data-mode="light"] .series-link-card:hover,
  html[data-bs-theme="light"] .series-link-card:hover {
    border-color: #0284c7;
    background: #f8fafc;
  }

  .series-card-left {
    display: flex;
    flex-direction: column;
    gap: 0.2rem;
  }

  .series-card-title {
    font-size: 0.92rem;
    font-weight: 600;
    color: #f1f5f9;
  }

  html[data-mode="light"] .series-card-title,
  html[data-bs-theme="light"] .series-card-title {
    color: #0f172a;
  }

  .series-card-sub {
    font-size: 0.8rem;
    color: #64748b;
  }

  .series-link-card i.fi-br-arrow-right {
    font-size: 0.8rem;
    color: #64748b;
    transition: transform 0.18s ease, color 0.18s ease;
  }

  .series-link-card:hover i.fi-br-arrow-right {
    color: #38bdf8;
    transform: translateX(2px);
  }

  /* Simple Dedication Box */
  .dedication-card {
    border-radius: 9px;
    background: rgba(56, 189, 248, 0.03);
    border: 1px solid rgba(56, 189, 248, 0.15);
    padding: 1.35rem 1.5rem;
    text-align: center;
    margin-top: 2rem;
  }

  .dedication-card .ar-text {
    font-size: 0.95rem;
    line-height: 1.85;
    color: #e2e8f0;
    margin-bottom: 0.5rem;
  }

  html[data-mode="light"] .dedication-card .ar-text {
    color: #1e293b;
  }

  .dedication-card .en-text {
    font-size: 0.8rem;
    color: #64748b;
    margin: 0;
  }
</style>

<div class="about-wrap">

  <!-- Profile Header -->
  <header class="profile-header">
    <img src="/assets/images/site/preview.jpg" alt="Abdulrahman M. Fathi" class="profile-avatar">
    
    <div class="profile-details">
      <div class="profile-name-row">
        <h1 class="profile-name">Abdulrahman M. Fathi</h1>
        <span class="profile-handle">0x3bdo</span>
      </div>

      <div class="profile-title">Cyber Security Engineer &amp; Penetration Tester</div>

      <div class="profile-meta">
        <span><i class="fi fi-br-marker"></i> Cairo, Egypt</span>
        <span>&bull;</span>
        <span><i class="fi fi-br-shield-check"></i> Offensive Security</span>
        <span>&bull;</span>
        <span><i class="fi fi-br-globe"></i> English &amp; Arabic</span>
      </div>

      <div class="profile-links">
        <a href="https://www.linkedin.com/in/3bdo-fathi" target="_blank" rel="noopener noreferrer" class="profile-btn profile-btn-primary">
          <i class="fab fa-linkedin"></i> LinkedIn
        </a>
        <a href="https://github.com/3bdo-fathi" target="_blank" rel="noopener noreferrer" class="profile-btn">
          <i class="fab fa-github"></i> GitHub
        </a>
        <a href="mailto:abdulrahmanmohamedfathi@gmail.com" class="profile-btn">
          <i class="fi fi-br-envelope"></i> Email
        </a>
        <a href="/contact-me/" class="profile-btn">
          <i class="fi fi-br-paper-plane"></i> Contact Form
        </a>
      </div>
    </div>
  </header>

  <!-- Summary Bio -->
  <div class="section-heading">
    <i class="fi fi-br-user"></i>
    <span>About</span>
  </div>
  <p class="bio-text">
    Offensive security engineer and penetration tester focused on securing modern enterprise environments, web applications, mobile ecosystems, and networked infrastructure. Experienced in identifying complex attack chains, simulating real-world adversary tactics, and delivering actionable, engineering-focused remediation guidance.
  </p>
  <p class="bio-text">
    Active in vulnerability research, responsible disclosure bug bounty programs, and technical authoring, with a passion for decomposing complex systems through in-depth architectural breakdowns and practical exploit analyses.
  </p>

  <!-- Core Focus Areas -->
  <div class="section-heading">
    <i class="fi fi-br-crosshair"></i>
    <span>Technical Focus</span>
  </div>
  <div class="focus-simple-grid">
    <div class="focus-item">
      <div class="focus-item-header">
        <i class="fi fi-br-browser"></i>
        <span>Web &amp; API Security</span>
      </div>
      <p class="focus-item-desc">
        OWASP Top 10, REST &amp; GraphQL APIs, business logic flaws, OAuth/JWT authentication, authorization bypasses (BOLA/IDOR), SSRF, and secure code review.
      </p>
    </div>

    <div class="focus-item">
      <div class="focus-item-header">
        <i class="fi fi-br-mobile-button"></i>
        <span>Mobile Application Security</span>
      </div>
      <p class="focus-item-desc">
        Static and dynamic auditing for Android and iOS, SSL/TLS pinning bypass, root/jailbreak detection bypass, Frida dynamic instrumentation, and OWASP MASVS compliance.
      </p>
    </div>

    <div class="focus-item">
      <div class="focus-item-header">
        <i class="fi fi-br-network"></i>
        <span>Network &amp; Active Directory</span>
      </div>
      <p class="focus-item-desc">
        Internal penetration testing, BloodHound attack path auditing, Kerberos exploitation (Kerberoasting, AS-REP roasting), AD CS misconfigurations, and multi-subnet pivoting.
      </p>
    </div>

    <div class="focus-item">
      <div class="focus-item-header">
        <i class="fi fi-br-terminal"></i>
        <span>Reverse Engineering &amp; Tooling</span>
      </div>
      <p class="focus-item-desc">
        Binary analysis with Ghidra and WinDbg, x86/x64 disassembly, buffer overflow exploitation, and custom automation tooling built with Python and Bash.
      </p>
    </div>
  </div>

  <!-- Certifications & Credentials -->
  <div class="section-heading">
    <i class="fi fi-br-diploma"></i>
    <span>Certifications &amp; Training</span>
  </div>
  <div class="certs-cloud">
    <span class="cert-badge"><i class="fi fi-br-check"></i> eCPPTv3 (Certified Professional Penetration Tester)</span>
    <span class="cert-badge"><i class="fi fi-br-check"></i> eJPTv2 &amp; eJPTv1 (Junior Penetration Tester)</span>
    <span class="cert-badge"><i class="fi fi-br-check"></i> CompTIA Security+</span>
    <span class="cert-badge"><i class="fi fi-br-check"></i> Cisco CCNA v7</span>
    <span class="cert-badge"><i class="fi fi-br-check"></i> Cisco CyberOps Associate</span>
    <span class="cert-badge"><i class="fi fi-br-check"></i> HCIA-Security (Huawei Certified ICT Associate)</span>
    <span class="cert-badge"><i class="fi fi-br-check"></i> Web Application Penetration Testing (Security Meter)</span>
    <span class="cert-badge"><i class="fi fi-br-check"></i> Mobile Application Security (Hextree &amp; GreenArmor)</span>
    <span class="cert-badge"><i class="fi fi-br-check"></i> Network Penetration Testing (Security Meter)</span>
  </div>

  <!-- Published Research Series -->
  <div class="section-heading">
    <i class="fi fi-br-book-bookmark"></i>
    <span>Research &amp; Series on this Blog</span>
  </div>
  <div class="series-list">
    <a href="/categories/hack-the-box/" class="series-link-card">
      <div class="series-card-left">
        <span class="series-card-title">Hack The Box Academy: 41 Modules Solved</span>
        <span class="series-card-sub">Comprehensive step-by-step solutions, command workflows, and verified lab flags.</span>
      </div>
      <i class="fi fi-br-arrow-right"></i>
    </a>

    <a href="/categories/penetration-testing/" class="series-link-card">
      <div class="series-card-left">
        <span class="series-card-title">eCPPTv3 Pentesting Masterclass (10 Parts)</span>
        <span class="series-card-sub">In-depth coverage of buffer overflows, AD attack paths, pivoting with Ligolo-ng, and C2 setup.</span>
      </div>
      <i class="fi fi-br-arrow-right"></i>
    </a>

    <a href="/categories/android-security/" class="series-link-card">
      <div class="series-card-left">
        <span class="series-card-title">Android Security Internals (13 Chapters)</span>
        <span class="series-card-sub">Complete architectural dissection of kernel sandboxing, Binder IPC, SELinux, and KeyStore.</span>
      </div>
      <i class="fi fi-br-arrow-right"></i>
    </a>

    <a href="/categories/reverse-engineering/" class="series-link-card">
      <div class="series-card-left">
        <span class="series-card-title">Practical Reverse Engineering</span>
        <span class="series-card-sub">Disassembly, Windows kernel mechanics, WinDbg debugging, and anti-reversing analysis.</span>
      </div>
      <i class="fi fi-br-arrow-right"></i>
    </a>
  </div>

  <!-- Dedication Box -->
  <div class="dedication-card">
    <div class="ar-text" dir="rtl">
      اللهم اجعل هذا العمل علمًا نافعًا وصدقةً جارية، واكتب لي به الأجر والقبول، وانفع به كل من قرأه أو تعلّمه.<br>
      اللهم احفظ لي والديّ وأهلي، وبارك في أعمارهم وصحتهم، وأدم عليهم نعمة العافية، ولا تريني فيهم بأسًا يبكيني.
    </div>
    <div class="en-text" dir="ltr">
      Dedicated as an ongoing charity (Sadaqah Jariyah) and beneficial knowledge. May Allah bless my parents and family, protect them, and grant them lasting health and wellness.
    </div>
  </div>

</div>
