---
icon: fi fi-br-shield-check
order: 1
title: About Me
permalink: /about/
hide_stats: true
---

<style>
  /* Remove duplicate dynamic page title from layout */
  h1.dynamic-title {
    display: none !important;
  }

  .about-wrap {
    max-width: 880px;
    margin: 0.5rem auto 3.5rem;
    font-size: 0.96rem;
    line-height: 1.7;
  }

  /* ── Hero Photo Showcase (Widescreen 2:1 Aspect Ratio) ── */
  .about-hero-showcase {
    width: 100%;
    margin-bottom: 2.25rem;
  }

  .about-hero-img-box {
    position: relative;
    width: 100%;
    border-radius: 20px;
    overflow: hidden;
    border: 1px solid rgba(255, 255, 255, 0.12);
    box-shadow: 0 14px 40px rgba(0, 0, 0, 0.55);
    background: #090d14;
  }

  html[data-mode="light"] .about-hero-img-box {
    border-color: #e2e8f0;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.08);
    background: #ffffff;
  }

  .about-hero-img {
    width: 100%;
    height: auto;
    aspect-ratio: 2 / 1;
    object-fit: cover;
    display: block;
    transition: transform 0.4s cubic-bezier(0.16, 1, 0.3, 1);
  }

  .about-hero-img-box:hover .about-hero-img {
    transform: scale(1.012);
  }

  /* ── Stacked Profile Identity & Description ── */
  .profile-header-stacked {
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    padding-bottom: 2.25rem;
    margin-bottom: 2.25rem;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
  }

  html[data-mode="light"] .profile-header-stacked {
    border-bottom-color: rgba(0, 0, 0, 0.08);
  }

  .profile-title-row {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 0.75rem;
    margin-bottom: 0.45rem;
  }

  .profile-name {
    font-size: 2.1rem;
    font-weight: 800;
    color: #f0f6fc;
    letter-spacing: -0.025em;
    margin: 0;
    line-height: 1.2;
  }

  html[data-mode="light"] .profile-name {
    color: #0f172a;
  }

  .profile-handle {
    font-size: 0.82rem;
    font-weight: 700;
    color: #38bdf8;
    background: rgba(56, 189, 248, 0.12);
    border: 1px solid rgba(56, 189, 248, 0.25);
    padding: 0.2rem 0.65rem;
    border-radius: 8px;
    font-family: var(--font-family-monospace, monospace);
  }

  .profile-title {
    font-size: 1.15rem;
    font-weight: 600;
    color: #94a3b8;
    margin-bottom: 0.85rem;
    line-height: 1.4;
  }

  html[data-mode="light"] .profile-title {
    color: #475569;
  }

  .profile-meta {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 1rem;
    font-size: 0.88rem;
    color: #64748b;
    margin-bottom: 1.35rem;
  }

  .profile-meta span {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
  }

  .profile-meta i {
    color: #38bdf8;
    font-size: 0.85rem;
  }

  /* Contact Links Row */
  .profile-links-row {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 0.65rem;
    margin-bottom: 1.75rem;
    width: 100%;
  }

  .profile-btn {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    padding: 0.5rem 1.1rem;
    border-radius: 10px;
    font-size: 0.88rem;
    font-weight: 600;
    text-decoration: none !important;
    transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1);
    border: 1px solid rgba(255, 255, 255, 0.1);
    background: rgba(255, 255, 255, 0.04);
    color: #cbd5e1 !important;
    box-sizing: border-box;
  }

  .profile-btn:hover {
    background: rgba(255, 255, 255, 0.08);
    border-color: rgba(255, 255, 255, 0.25);
    color: #ffffff !important;
    transform: translateY(-2px);
    box-shadow: 0 4px 14px rgba(0, 0, 0, 0.3);
  }

  .profile-btn-primary {
    background: #0284c7;
    border-color: #0284c7;
    color: #ffffff !important;
    box-shadow: 0 4px 14px rgba(2, 132, 199, 0.25);
  }

  .profile-btn-primary:hover {
    background: #0369a1;
    border-color: #0369a1;
    box-shadow: 0 6px 18px rgba(2, 132, 199, 0.4);
  }

  html[data-mode="light"] .profile-btn {
    background: #f8fafc;
    border-color: #e2e8f0;
    color: #334155 !important;
  }

  html[data-mode="light"] .profile-btn:hover {
    background: #ffffff;
    border-color: #94a3b8;
    color: #0f172a !important;
  }

  /* Description (الوصف) */
  .profile-bio-block {
    width: 100%;
    margin-top: 0.25rem;
  }

  .bio-text {
    font-size: 1rem;
    line-height: 1.8;
    color: #94a3b8;
    margin-bottom: 1.15rem;
  }

  html[data-mode="light"] .bio-text {
    color: #475569;
  }

  /* ── Section Titles ── */
  .section-heading {
    display: flex;
    align-items: center;
    gap: 0.55rem;
    font-size: 1.15rem;
    font-weight: 700;
    color: #f1f5f9;
    margin: 2.25rem 0 1rem;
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
    font-size: 0.95rem;
    line-height: 1.7;
  }

  html[data-mode="light"] .bio-text,
  html[data-bs-theme="light"] .bio-text {
    color: #475569;
  }

  /* ── Core Technical Focus (Web, Mobile, Network) ── */
  .focus-3col-grid {
    display: grid;
    grid-template-columns: 1fr;
    gap: 1rem;
    margin-bottom: 2.25rem;
  }

  @media (min-width: 768px) {
    .focus-3col-grid {
      grid-template-columns: repeat(3, 1fr);
    }
  }

  .focus-box {
    padding: 1.25rem 1.2rem;
    border-radius: 10px;
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.07);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    transition: transform 0.18s ease, border-color 0.18s ease;
  }

  .focus-box:hover {
    transform: translateY(-2px);
    border-color: rgba(56, 189, 248, 0.35);
  }

  html[data-mode="light"] .focus-box,
  html[data-bs-theme="light"] .focus-box {
    background: #ffffff;
    border-color: #e2e8f0;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.04);
  }

  html[data-mode="light"] .focus-box:hover,
  html[data-bs-theme="light"] .focus-box:hover {
    border-color: #0284c7;
    box-shadow: 0 4px 12px rgba(2, 132, 199, 0.1);
  }

  .focus-box-top {
    display: flex;
    align-items: center;
    gap: 0.55rem;
    margin-bottom: 0.55rem;
  }

  .focus-box-top i {
    font-size: 1.05rem;
    color: #38bdf8;
  }

  .focus-box-title {
    font-size: 0.98rem;
    font-weight: 700;
    color: #f8fafc;
    margin: 0;
  }

  html[data-mode="light"] .focus-box-title,
  html[data-bs-theme="light"] .focus-box-title {
    color: #1e293b;
  }

  .focus-box-desc {
    font-size: 0.84rem;
    line-height: 1.6;
    color: #94a3b8;
    margin: 0 0 0.85rem 0;
    flex-grow: 1;
  }

  html[data-mode="light"] .focus-box-desc,
  html[data-bs-theme="light"] .focus-box-desc {
    color: #64748b;
  }

  .focus-box-pills {
    display: flex;
    flex-wrap: wrap;
    gap: 0.3rem;
  }

  .focus-box-pill {
    font-size: 0.72rem;
    padding: 0.12rem 0.45rem;
    border-radius: 4px;
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid rgba(255, 255, 255, 0.08);
    color: #cbd5e1;
  }

  html[data-mode="light"] .focus-box-pill,
  html[data-bs-theme="light"] .focus-box-pill {
    background: #f1f5f9;
    border-color: #e2e8f0;
    color: #475569;
  }

  /* ── Published Research Series ── */
  .series-list {
    display: flex;
    flex-direction: column;
    gap: 0.7rem;
    margin-bottom: 2.5rem;
  }

  .series-link-card {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0.9rem 1.2rem;
    border-radius: 9px;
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
    font-size: 0.94rem;
    font-weight: 600;
    color: #f1f5f9;
  }

  html[data-mode="light"] .series-card-title,
  html[data-bs-theme="light"] .series-card-title {
    color: #0f172a;
  }

  .series-card-sub {
    font-size: 0.81rem;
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

  /* ── Dedication Box ── */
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

  <!-- Hero Photo Showcase (Widescreen 2:1 Aspect Ratio) -->
  <div class="about-hero-showcase">
    <div class="about-hero-img-box">
      <img src="{{ '/assets/images/site/about-hero.jpg' | relative_url }}" alt="Abdulrahman M. Fathi - Teaching at Coding School" class="about-hero-img" loading="eager">
    </div>
  </div>

  <!-- Profile Identity, Contact & Bio -->
  <header class="profile-header-stacked">
    <div class="profile-title-row">
      <h1 class="profile-name">Abdulrahman M. Fathi</h1>
      <span class="profile-handle">0x3bdo</span>
    </div>

    <div class="profile-title">Offensive Security Practitioner &amp; Penetration Tester</div>

    <div class="profile-meta">
      <span><i class="fi fi-br-marker"></i> Cairo, Egypt</span>
      <span>&bull;</span>
      <span><i class="fi fi-br-shield-check"></i> Offensive Security &amp; Red Teaming</span>
      <span>&bull;</span>
      <span><i class="fi fi-br-book-alt"></i> Technical Research &amp; Mentorship</span>
    </div>

    <!-- Contact Row (أزرار التواصل) -->
    <div class="profile-links-row">
      <a href="https://www.linkedin.com/in/3bdo-fathi" target="_blank" rel="noopener noreferrer" class="profile-btn profile-btn-primary">
        <i class="fab fa-linkedin"></i> LinkedIn
      </a>
      <a href="https://github.com/3bdo-fathi" target="_blank" rel="noopener noreferrer" class="profile-btn">
        <i class="fab fa-github"></i> GitHub
      </a>
      <a href="https://t.me/abdofathii" target="_blank" rel="noopener noreferrer" class="profile-btn">
        <i class="fab fa-telegram"></i> Telegram
      </a>
      <a href="mailto:abdulrahmanmohamedfathi@gmail.com" class="profile-btn">
        <i class="fi fi-br-envelope"></i> Email
      </a>
      <a href="/contact-me/" class="profile-btn">
        <i class="fi fi-br-paper-plane"></i> Contact Form
      </a>
    </div>

    <!-- Description (الوصف المهني) -->
    <div class="profile-bio-block">
      <p class="bio-text">
        I am an Offensive Security Practitioner, Penetration Tester, and Security Researcher based in Cairo, Egypt, passionate about cybersecurity, technology, and understanding how systems work beneath the surface.
      </p>
      <p class="bio-text">
        My work and interests revolve around identifying security weaknesses, understanding potential risks, and exploring how systems can be tested, challenged, and improved. I believe effective security research goes beyond finding vulnerabilities; it requires curiosity, critical thinking, continuous learning, and a deep understanding of the technologies we work with.
      </p>
      <p class="bio-text">
        I am constantly exploring new concepts, developing my technical skills, and expanding my knowledge across different areas of cybersecurity. I also enjoy sharing knowledge, documenting my learning journey, and contributing to the cybersecurity community.
      </p>
      <p class="bio-text">
        This blog is my personal space for sharing technical articles, research, practical experiences, and lessons learned along the way.
      </p>
      <p class="bio-text" style="margin-bottom: 0;">
        My goal is to make knowledge accessible, help others learn, and leave something meaningful behind. I hope every piece of content shared here can be useful to someone and become a form of Sadaqah Jariyah.
      </p>
    </div>
  </header>

  <!-- Technical Focus: Web, Mobile, Network -->
  <div class="section-heading">
    <i class="fi fi-br-crosshair"></i>
    <span>Technical Focus Areas</span>
  </div>
  <div class="focus-3col-grid">
    <!-- Web & API Security -->
    <div class="focus-box">
      <div>
        <div class="focus-box-top">
          <i class="fi fi-br-browser"></i>
          <h3 class="focus-box-title">Web &amp; API Security</h3>
        </div>
        <p class="focus-box-desc">
          Auditing modern web applications, microservices, and API architectures (REST, GraphQL). Focus on Broken Object Level Authorization (BOLA/IDOR), business logic bypasses, complex OAuth 2.0 / JWT flows, SSRF, and source code review.
        </p>
      </div>
      <div class="focus-box-pills">
        <span class="focus-box-pill">OWASP Top 10</span>
        <span class="focus-box-pill">REST &amp; GraphQL</span>
        <span class="focus-box-pill">BOLA / IDOR</span>
        <span class="focus-box-pill">OAuth 2.0 &amp; JWT</span>
      </div>
    </div>

    <!-- Mobile Security -->
    <div class="focus-box">
      <div>
        <div class="focus-box-top">
          <i class="fi fi-br-mobile-button"></i>
          <h3 class="focus-box-title">Mobile Application Security</h3>
        </div>
        <p class="focus-box-desc">
          Comprehensive static and dynamic assessments for Android and iOS following OWASP MASVS. Runtime instrumentation with Frida, SSL/TLS certificate pinning bypasses, root/jailbreak evasion, and native binary reversing.
        </p>
      </div>
      <div class="focus-box-pills">
        <span class="focus-box-pill">Android &amp; iOS</span>
        <span class="focus-box-pill">Frida Hooking</span>
        <span class="focus-box-pill">TLS Pinning</span>
        <span class="focus-box-pill">OWASP MASVS</span>
      </div>
    </div>

    <!-- Network & Active Directory -->
    <div class="focus-box">
      <div>
        <div class="focus-box-top">
          <i class="fi fi-br-network"></i>
          <h3 class="focus-box-title">Network &amp; Active Directory</h3>
        </div>
        <p class="focus-box-desc">
          Enterprise internal penetration testing, Active Directory domain dominance simulation, BloodHound attack path auditing, Kerberos exploitation (Kerberoasting, AS-REP), AD CS abuse, and multi-stage network pivoting via Ligolo-ng.
        </p>
      </div>
      <div class="focus-box-pills">
        <span class="focus-box-pill">Active Directory</span>
        <span class="focus-box-pill">BloodHound</span>
        <span class="focus-box-pill">Kerberos &amp; AD CS</span>
        <span class="focus-box-pill">Ligolo-ng</span>
      </div>
    </div>
  </div>

  <!-- Research & Series on this Blog (100% Dynamic) -->
  <div class="section-heading">
    <i class="fi fi-br-book-bookmark"></i>
    <span>Technical Series &amp; Research Writeups</span>
  </div>

  {% assign all_series_list = "" | split: "" %}
  {% for p in site.posts %}
    {% if p.series and p.series != "" %}
      {% unless all_series_list contains p.series %}
        {% assign all_series_list = all_series_list | push: p.series %}
      {% endunless %}
    {% endif %}
  {% endfor %}

  <div class="series-list">
    {% for s_name in all_series_list %}
      {% assign s_posts = site.posts | where: "series", s_name %}
      {% assign s_count = s_posts.size %}
      {% if s_count == 0 %}{% continue %}{% endif %}

      {% assign first_p = s_posts.last %}
      {% assign latest_p = s_posts.first %}
      {% assign s_meta = site.data.series[s_name] %}

      {%- comment -%} Determine Title & Unit {%- endcomment -%}
      {% assign s_title = s_meta.title | default: s_name %}
      {% assign s_unit = s_meta.unit | default: "Parts" %}

      {%- comment -%} Determine URL {%- endcomment -%}
      {% assign target_url = first_p.url %}
      {% if s_meta.category %}
        {% capture target_url %}/categories/{{ s_meta.category | slugify }}/{% endcapture %}
      {% elsif s_name contains 'Hack The Box' or s_name == 'HTB Labs' %}
        {% assign target_url = '/categories/hack-the-box/' %}
      {% elsif s_name contains 'eCPPT' %}
        {% assign target_url = '/categories/penetration-testing/' %}
      {% elsif s_name contains 'Android' or s_name contains 'Mobile' %}
        {% assign target_url = '/categories/android-security/' %}
      {% elsif s_name contains 'Reverse' %}
        {% assign target_url = '/categories/reverse-engineering/' %}
      {% elsif s_name contains 'Social Engineering' %}
        {% assign target_url = '/categories/social-engineering/' %}
      {% elsif first_p.categories.size > 0 %}
        {% assign candidate = first_p.categories[1] | default: first_p.categories[0] %}
        {% capture target_url %}/categories/{{ candidate | slugify }}/{% endcapture %}
      {% endif %}

      {%- comment -%} Determine Description {%- endcomment -%}
      {% assign s_desc = s_meta.desc | default: first_p.description | default: first_p.excerpt | strip_html | strip_newlines | truncate: 130 %}

      <a href="{{ target_url | relative_url }}" class="series-link-card">
        <div class="series-card-left">
          <span class="series-card-title">{{ s_title }} ({{ s_count }} {{ s_unit }})</span>
          <span class="series-card-sub">{{ s_desc }}</span>
        </div>
        <i class="fi fi-br-arrow-right"></i>
      </a>
    {% endfor %}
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
