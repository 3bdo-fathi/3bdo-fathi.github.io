---
layout: page
icon: fi fi-br-hand-heart
order: 4
title: Supporters
permalink: /supporters/
hide_stats: true
---

<style>
  /* Remove duplicate dynamic page title from layout */
  h1.dynamic-title {
    display: none !important;
  }

  .supporters-wrap {
    max-width: 880px;
    margin: 0.5rem auto 3.5rem;
    font-size: 0.95rem;
    line-height: 1.7;
  }

  /* ── Header Hero ── */
  .supporters-hero {
    position: relative;
    padding: 2.2rem 2.2rem;
    border-radius: 16px;
    background: #090d14;
    border: 1px solid rgba(168, 85, 247, 0.25);
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.65), 0 0 20px rgba(168, 85, 247, 0.08);
    margin-bottom: 2.25rem;
    overflow: hidden;
  }

  html[data-mode="light"] .supporters-hero,
  html[data-bs-theme="light"] .supporters-hero {
    background: #ffffff;
    border-color: #e9d5ff;
    box-shadow: 0 6px 24px rgba(120, 32, 108, 0.08);
  }

  .supporters-hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding: 0.28rem 0.8rem;
    border-radius: 20px;
    font-size: 0.74rem;
    font-weight: 750;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    background: rgba(168, 85, 247, 0.12);
    color: #c084fc;
    border: 1px solid rgba(168, 85, 247, 0.3);
    margin-bottom: 0.85rem;
  }

  html[data-mode="light"] .supporters-hero-badge,
  html[data-bs-theme="light"] .supporters-hero-badge {
    background: #f3e8ff;
    color: #78206c;
    border-color: #d8b4fe;
  }

  .supporters-title {
    font-size: 2.1rem;
    font-weight: 800;
    letter-spacing: -0.025em;
    color: #f0f6fc;
    margin-bottom: 0.65rem;
    line-height: 1.25;
  }

  html[data-mode="light"] .supporters-title,
  html[data-bs-theme="light"] .supporters-title {
    color: #0f172a !important;
  }

  .supporters-desc-ar {
    font-size: 1.05rem;
    line-height: 1.85;
    color: #e2e8f0;
    margin-bottom: 0.85rem;
    font-family: 'Cairo', 'Noto Sans Arabic', system-ui, sans-serif;
    font-weight: 500;
    text-align: right;
    direction: rtl;
  }

  html[data-mode="light"] .supporters-desc-ar,
  html[data-bs-theme="light"] .supporters-desc-ar {
    color: #1e293b;
  }

  .supporters-desc-en {
    font-size: 0.9rem;
    line-height: 1.6;
    color: #94a3b8;
    margin: 0;
  }

  html[data-mode="light"] .supporters-desc-en,
  html[data-bs-theme="light"] .supporters-desc-en {
    color: #64748b;
  }

  /* ── 3-Column Pillars of Support ── */
  .pillars-grid {
    display: grid;
    grid-template-columns: 1fr;
    gap: 1.15rem;
    margin-bottom: 2.5rem;
  }

  @media (min-width: 768px) {
    .pillars-grid {
      grid-template-columns: repeat(3, 1fr);
    }
  }

  .pillar-card {
    padding: 1.35rem 1.3rem;
    border-radius: 12px;
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.08);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    transition: transform 0.2s ease, border-color 0.2s ease;
  }

  .pillar-card:hover {
    transform: translateY(-2px);
    border-color: rgba(168, 85, 247, 0.4);
  }

  html[data-mode="light"] .pillar-card,
  html[data-bs-theme="light"] .pillar-card {
    background: #ffffff;
    border-color: #e2e8f0;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
  }

  html[data-mode="light"] .pillar-card:hover,
  html[data-bs-theme="light"] .pillar-card:hover {
    border-color: #78206c;
    box-shadow: 0 4px 14px rgba(120, 32, 108, 0.1);
  }

  .pillar-icon-box {
    width: 42px;
    height: 42px;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.15rem;
    margin-bottom: 0.85rem;
  }

  .pillar-icon-free {
    background: rgba(34, 197, 94, 0.12);
    color: #4ade80;
    border: 1px solid rgba(34, 197, 94, 0.3);
  }

  .pillar-icon-infra {
    background: rgba(56, 189, 248, 0.12);
    color: #38bdf8;
    border: 1px solid rgba(56, 189, 248, 0.3);
  }

  .pillar-icon-charity {
    background: rgba(245, 158, 11, 0.12);
    color: #fbbf24;
    border: 1px solid rgba(245, 158, 11, 0.3);
  }

  .pillar-title {
    font-size: 1.02rem;
    font-weight: 750;
    color: #f1f5f9;
    margin-bottom: 0.45rem;
    line-height: 1.35;
  }

  html[data-mode="light"] .pillar-title,
  html[data-bs-theme="light"] .pillar-title {
    color: #0f172a;
  }

  .pillar-text {
    font-size: 0.86rem;
    color: #94a3b8;
    line-height: 1.6;
    margin: 0;
  }

  html[data-mode="light"] .pillar-text,
  html[data-bs-theme="light"] .pillar-text {
    color: #475569;
  }

  /* ── Interactive InstaPay Box ── */
  .instapay-hub-card {
    border-radius: 16px;
    background: linear-gradient(135deg, rgba(120, 32, 108, 0.15) 0%, rgba(59, 130, 246, 0.05) 100%);
    border: 1px solid rgba(168, 85, 247, 0.35);
    padding: 2rem 2.2rem;
    box-shadow: 0 8px 30px rgba(0, 0, 0, 0.5);
    margin-bottom: 2.75rem;
    position: relative;
    overflow: hidden;
  }

  html[data-mode="light"] .instapay-hub-card,
  html[data-bs-theme="light"] .instapay-hub-card {
    background: #faf5ff;
    border-color: #d8b4fe;
    box-shadow: 0 6px 20px rgba(120, 32, 108, 0.08);
  }

  .instapay-hub-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 1rem;
    margin-bottom: 1.25rem;
  }

  .instapay-brand-col {
    display: flex;
    align-items: center;
    gap: 0.85rem;
  }

  .instapay-logo-badge {
    width: 48px;
    height: 48px;
    border-radius: 12px;
    background: #78206c;
    color: #ffffff;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.45rem;
    box-shadow: 0 4px 14px rgba(120, 32, 108, 0.4);
    flex-shrink: 0;
  }

  .instapay-brand-title {
    font-size: 1.25rem;
    font-weight: 800;
    color: #f1f5f9;
    margin: 0;
    line-height: 1.25;
  }

  html[data-mode="light"] .instapay-brand-title,
  html[data-bs-theme="light"] .instapay-brand-title {
    color: #0f172a;
  }

  .instapay-brand-sub {
    font-size: 0.82rem;
    color: #c084fc;
    font-weight: 600;
    margin: 0;
  }

  html[data-mode="light"] .instapay-brand-sub,
  html[data-bs-theme="light"] .instapay-brand-sub {
    color: #78206c;
  }

  .instapay-direct-btn {
    display: inline-flex;
    align-items: center;
    gap: 0.55rem;
    padding: 0.65rem 1.35rem;
    border-radius: 10px;
    font-size: 0.9rem;
    font-weight: 700;
    background: #78206c;
    color: #ffffff !important;
    text-decoration: none !important;
    white-space: nowrap;
    transition: all 0.2s ease;
    box-shadow: 0 4px 16px rgba(120, 32, 108, 0.35);
  }

  .instapay-direct-btn:hover {
    background: #8b267d;
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(120, 32, 108, 0.55);
    color: #ffffff !important;
  }

  .ipa-copy-container {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 0.75rem;
    padding: 0.9rem 1.2rem;
    border-radius: 10px;
    background: rgba(0, 0, 0, 0.45);
    border: 1px solid rgba(255, 255, 255, 0.1);
    margin-bottom: 1.15rem;
  }

  html[data-mode="light"] .ipa-copy-container,
  html[data-bs-theme="light"] .ipa-copy-container {
    background: #ffffff;
    border-color: #cbd5e1;
  }

  .ipa-label {
    font-size: 0.78rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    color: #94a3b8;
  }

  .ipa-code {
    font-family: ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, monospace;
    font-size: 0.96rem;
    font-weight: 700;
    color: #38bdf8;
    user-select: all;
    flex: 1;
    min-width: 220px;
  }

  html[data-mode="light"] .ipa-code,
  html[data-bs-theme="light"] .ipa-code {
    color: #0969da;
  }

  .ipa-copy-action-btn {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding: 0.4rem 0.9rem;
    border-radius: 7px;
    font-size: 0.82rem;
    font-weight: 700;
    background: rgba(56, 189, 248, 0.12);
    border: 1px solid rgba(56, 189, 248, 0.3);
    color: #38bdf8;
    cursor: pointer;
    transition: all 0.18s ease;
    outline: none;
  }

  .ipa-copy-action-btn:hover {
    background: #0284c7;
    border-color: #0284c7;
    color: #ffffff;
  }

  html[data-mode="light"] .ipa-copy-action-btn,
  html[data-bs-theme="light"] .ipa-copy-action-btn {
    background: #eef6fc;
    border-color: #c7e1f7;
    color: #0969da;
  }

  html[data-mode="light"] .ipa-copy-action-btn:hover,
  html[data-bs-theme="light"] .ipa-copy-action-btn:hover {
    background: #0969da;
    border-color: #0969da;
    color: #ffffff;
  }

  .instapay-hub-note {
    font-size: 0.82rem;
    color: #94a3b8;
    line-height: 1.55;
    margin: 0;
  }

  html[data-mode="light"] .instapay-hub-note,
  html[data-bs-theme="light"] .instapay-hub-note {
    color: #64748b;
  }

  /* ── Section Title ── */
  .section-title-wrap {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 0.75rem;
    margin-bottom: 1.35rem;
    padding-bottom: 0.65rem;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
  }

  html[data-mode="light"] .section-title-wrap,
  html[data-bs-theme="light"] .section-title-wrap {
    border-bottom-color: rgba(0, 0, 0, 0.08);
  }

  .section-title {
    font-size: 1.35rem;
    font-weight: 800;
    color: #f1f5f9;
    margin: 0;
    display: inline-flex;
    align-items: center;
    gap: 0.55rem;
  }

  html[data-mode="light"] .section-title,
  html[data-bs-theme="light"] .section-title {
    color: #0f172a;
  }

  .section-title i {
    color: #c084fc;
    font-size: 1.15rem;
  }

  .submit-name-btn {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    padding: 0.35rem 0.85rem;
    border-radius: 7px;
    font-size: 0.8rem;
    font-weight: 600;
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid rgba(255, 255, 255, 0.1);
    color: #94a3b8 !important;
    text-decoration: none !important;
    transition: all 0.18s ease;
  }

  .submit-name-btn:hover {
    background: rgba(255, 255, 255, 0.08);
    color: #ffffff !important;
    border-color: rgba(255, 255, 255, 0.25);
  }

  html[data-mode="light"] .submit-name-btn,
  html[data-bs-theme="light"] .submit-name-btn {
    background: #f1f5f9;
    border-color: #cbd5e1;
    color: #334155 !important;
  }

  /* ── Wall of Supporters Grid ── */
  .supporters-wall-grid {
    display: grid;
    grid-template-columns: 1fr;
    gap: 1.15rem;
    margin-bottom: 2.75rem;
  }

  @media (min-width: 680px) {
    .supporters-wall-grid {
      grid-template-columns: repeat(2, 1fr);
    }
  }

  .supporter-card {
    padding: 1.3rem 1.4rem;
    border-radius: 12px;
    background: #090d14;
    border: 1px solid rgba(255, 255, 255, 0.08);
    box-shadow: 0 4px 18px rgba(0, 0, 0, 0.4);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
  }

  .supporter-card:hover {
    transform: translateY(-2px);
    border-color: rgba(168, 85, 247, 0.35);
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.6);
  }

  html[data-mode="light"] .supporter-card,
  html[data-bs-theme="light"] .supporter-card {
    background: #ffffff;
    border-color: #e2e8f0;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.04);
  }

  html[data-mode="light"] .supporter-card:hover,
  html[data-bs-theme="light"] .supporter-card:hover {
    border-color: #d8b4fe;
    box-shadow: 0 4px 16px rgba(120, 32, 108, 0.08);
  }

  .supporter-card-top {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 0.75rem;
    margin-bottom: 0.65rem;
  }

  .supporter-identity {
    display: flex;
    align-items: center;
    gap: 0.75rem;
  }

  .supporter-avatar-shield {
    width: 38px;
    height: 38px;
    border-radius: 9px;
    background: rgba(168, 85, 247, 0.12);
    border: 1px solid rgba(168, 85, 247, 0.25);
    color: #c084fc;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1rem;
    flex-shrink: 0;
  }

  html[data-mode="light"] .supporter-avatar-shield,
  html[data-bs-theme="light"] .supporter-avatar-shield {
    background: #f3e8ff;
    color: #78206c;
    border-color: #d8b4fe;
  }

  .supporter-name-col {
    display: flex;
    flex-direction: column;
  }

  .supporter-name {
    font-size: 0.98rem;
    font-weight: 750;
    color: #f1f5f9;
    margin: 0;
    line-height: 1.3;
  }

  html[data-mode="light"] .supporter-name,
  html[data-bs-theme="light"] .supporter-name {
    color: #0f172a;
  }

  .supporter-role {
    font-size: 0.78rem;
    color: #94a3b8;
  }

  .supporter-tier-pill {
    font-size: 0.7rem;
    font-weight: 750;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    padding: 0.18rem 0.55rem;
    border-radius: 6px;
    background: rgba(168, 85, 247, 0.12);
    color: #c084fc;
    border: 1px solid rgba(168, 85, 247, 0.25);
  }

  html[data-mode="light"] .supporter-tier-pill,
  html[data-bs-theme="light"] .supporter-tier-pill {
    background: #f3e8ff;
    color: #78206c;
    border-color: #d8b4fe;
  }

  .supporter-message {
    font-size: 0.85rem;
    line-height: 1.55;
    color: #cbd5e1;
    margin: 0.35rem 0 0.85rem 0;
    font-style: italic;
  }

  html[data-mode="light"] .supporter-message,
  html[data-bs-theme="light"] .supporter-message {
    color: #475569;
  }

  .supporter-card-footer {
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-size: 0.76rem;
    color: #64748b;
    padding-top: 0.55rem;
    border-top: 1px dashed rgba(255, 255, 255, 0.06);
  }

  html[data-mode="light"] .supporter-card-footer,
  html[data-bs-theme="light"] .supporter-card-footer {
    border-top-color: #e2e8f0;
  }

  /* ── Dedication Box ── */
  .supporters-dedication {
    border-radius: 12px;
    background: rgba(168, 85, 247, 0.03);
    border: 1px solid rgba(168, 85, 247, 0.18);
    padding: 1.6rem 1.8rem;
    text-align: center;
    margin-top: 2rem;
  }

  .supporters-dedication .ar-dua {
    font-size: 1rem;
    line-height: 1.85;
    color: #f1f5f9;
    margin-bottom: 0.5rem;
    font-family: 'Cairo', 'Noto Sans Arabic', system-ui, sans-serif;
    font-weight: 600;
    direction: rtl;
  }

  html[data-mode="light"] .supporters-dedication .ar-dua {
    color: #0f172a;
  }

  .supporters-dedication .en-dua {
    font-size: 0.82rem;
    color: #8b949e;
    margin: 0;
  }
</style>

<div class="supporters-wrap">

  <!-- Header Hero -->
  <header class="supporters-hero">
    <div class="supporters-hero-badge">
      <i class="fi fi-br-hand-heart"></i>
      <span>Community &amp; Ongoing Charity</span>
    </div>

    <h1 class="supporters-title">Supporters &amp; Wall of Honor</h1>

    <div class="supporters-desc-ar">
      جميع المقالات، والشروحات، والسكربتات المنشورة على هذه المدونة مجانية بالكامل ومتاحة للجميع دون أي مقابل. المساهمة في دعم المدونة تُمثل <strong>صدقة جارية وشراكة في الأجر</strong>، حيث تُخصص بالكامل لتغطية تكاليف صيانة البنية التحتية، وخوادم الاختبار، وتجديد اشتراكات المعامل التقنية (مثل منصات Hack The Box و Cloud VPS) لخدمة كل طالب علم وباحث أمني.
    </div>

    <p class="supporters-desc-en">
      Everything on this blog is 100% free, public, and open. Supporting the infrastructure directly funds virtual lab environments, cloud testing nodes, and maintenance — fueling independent research as ongoing knowledge sharing.
    </p>
  </header>

  <!-- 3-Column Pillars of Support -->
  <div class="pillars-grid">
    <!-- Pillar 1: 100% Free Forever -->
    <div class="pillar-card">
      <div>
        <div class="pillar-icon-box pillar-icon-free">
          <i class="fi fi-br-unlock"></i>
        </div>
        <h3 class="pillar-title">100% Free Knowledge</h3>
        <p class="pillar-text">
          No paywalls, no sponsored gates, and no restricted writeups. All breakdowns and security tools are freely accessible to every researcher.
        </p>
      </div>
    </div>

    <!-- Pillar 2: Infrastructure & Labs -->
    <div class="pillar-card">
      <div>
        <div class="pillar-icon-box pillar-icon-infra">
          <i class="fi fi-br-server"></i>
        </div>
        <h3 class="pillar-title">Lab &amp; Compute Upkeep</h3>
        <p class="pillar-text">
          Funding VPS servers, test environments, domain renewals, and platform lab tiers (Hack The Box ProLabs &amp; CPTS tracks).
        </p>
      </div>
    </div>

    <!-- Pillar 3: Ongoing Charity -->
    <div class="pillar-card">
      <div>
        <div class="pillar-icon-box pillar-icon-charity">
          <i class="fi fi-br-heart"></i>
        </div>
        <h3 class="pillar-title">صدقة جارية وأجر ممتد</h3>
        <p class="pillar-text" dir="rtl" style="font-family: 'Cairo', system-ui, sans-serif; text-align: right;">
          شراكة في أجر كل معلومة، وشرح، ولاب ينتفع به مهندس أو طالب، بنية الصدقة الجارية لوجه الله تعالى.
        </p>
      </div>
    </div>
  </div>

  <!-- Interactive InstaPay Transfer Hub -->
  <section class="instapay-hub-card" aria-label="Support via InstaPay">
    <div class="instapay-hub-top">
      <div class="instapay-brand-col">
        <div class="instapay-logo-badge">
          <i class="fi fi-br-wallet"></i>
        </div>
        <div>
          <h2 class="instapay-brand-title">Support via InstaPay</h2>
          <span class="instapay-brand-sub">شبكة المدفوعات اللحظية (مصر)</span>
        </div>
      </div>

      <a href="https://ipn.eg/S/abduuulrahmanmhamed/instapay/3MSMqx" target="_blank" rel="noopener noreferrer" class="instapay-direct-btn">
        <i class="fi fi-br-arrow-up-right"></i>
        <span>Pay via App Link</span>
      </a>
    </div>

    <!-- 1-Click Copy IPA Box -->
    <div class="ipa-copy-container">
      <span class="ipa-label">InstaPay Address (IPA):</span>
      <code class="ipa-code" id="supporters-ipa-val">abduuulrahmanmhamed@instapay</code>
      <button type="button" class="ipa-copy-action-btn" id="supporters-copy-ipa-btn" title="Click to copy IPA address">
        <i class="fi fi-br-copy"></i>
        <span id="supporters-copy-ipa-text">Copy IPA</span>
      </button>
    </div>

    <p class="instapay-hub-note">
      يمكنك التحويل عبر فتح الرابط المباشر في تطبيق إنستاباي، أو تحويل أي مساهمة يدوياً إلى عنوان الـ IPA الموضح أعلاه.
    </p>
  </section>

  <!-- Section Title: Wall of Supporters -->
  <div class="section-title-wrap">
    <h2 class="section-title">
      <i class="fi fi-br-award"></i>
      <span>Wall of Honor</span>
    </h2>

    <a href="https://t.me/abdofathii" target="_blank" rel="noopener noreferrer" class="submit-name-btn" title="Message on Telegram to feature your name or prayer">
      <i class="fab fa-telegram"></i>
      <span>Submit Name / Anonymous Note</span>
    </a>
  </div>

  <!-- Wall of Supporters Grid -->
  <div class="supporters-wall-grid">
    {% assign supporters_list = site.data.supporters %}
    {% if supporters_list and supporters_list.size > 0 %}
      {% for s in supporters_list %}
        <div class="supporter-card">
          <div>
            <div class="supporter-card-top">
              <div class="supporter-identity">
                <div class="supporter-avatar-shield">
                  {% if s.anonymous %}
                    <i class="fi fi-br-shield-check"></i>
                  {% else %}
                    <i class="fi fi-br-user"></i>
                  {% endif %}
                </div>
                <div class="supporter-name-col">
                  <h3 class="supporter-name">
                    {% if s.link %}
                      <a href="{{ s.link }}" target="_blank" rel="noopener noreferrer" style="color: inherit; text-decoration: none;">{{ s.name }}</a>
                    {% else %}
                      {{ s.name }}
                    {% endif %}
                  </h3>
                  {% if s.role %}
                    <span class="supporter-role">{{ s.role }}</span>
                  {% endif %}
                </div>
              </div>

              <span class="supporter-tier-pill">{{ s.tier | default: "Supporter" }}</span>
            </div>

            {% if s.message %}
              <p class="supporter-message">"{{ s.message }}"</p>
            {% endif %}
          </div>

          <div class="supporter-card-footer">
            <span>{{ s.date | default: "2026" }}</span>
            <span><i class="fi fi-br-check-circle" style="color: #22c55e;"></i> Verified</span>
          </div>
        </div>
      {% endfor %}
    {% else %}
      <div class="supporter-card">
        <div>
          <div class="supporter-card-top">
            <div class="supporter-identity">
              <div class="supporter-avatar-shield">
                <i class="fi fi-br-shield-check"></i>
              </div>
              <div class="supporter-name-col">
                <h3 class="supporter-name">فاعل خير (Anonymous Benefactor)</h3>
                <span class="supporter-role">Community Backer</span>
              </div>
            </div>
            <span class="supporter-tier-pill">Benefactor</span>
          </div>
          <p class="supporter-message">"صدقة جارية لوجه الله تعالى عن كل من ينتفع بهذا العلم"</p>
        </div>
        <div class="supporter-card-footer">
          <span>Nov 2026</span>
          <span><i class="fi fi-br-check-circle" style="color: #22c55e;"></i> Verified</span>
        </div>
      </div>
    {% endif %}
  </div>

  <!-- Dedication & Dua Box -->
  <div class="supporters-dedication">
    <div class="ar-dua">
      اللهم اجعل كل من ساند وشارك في دعم نشر هذا العلم شريكاً في الأجر والثواب، واكتبها له صدقةً جارية مقبولة، وبارك له في رزقه وأهله وصحته.
    </div>
    <div class="en-dua">
      May Allah bless, protect, and reward every contributor who supports the spread of beneficial technical knowledge.
    </div>
  </div>

</div>

<!-- 1-Click IPA Copy Script -->
<script>
  (function () {
    var copyBtn = document.getElementById('supporters-copy-ipa-btn');
    var copyText = document.getElementById('supporters-copy-ipa-text');
    var ipaVal = document.getElementById('supporters-ipa-val');

    if (copyBtn && ipaVal) {
      copyBtn.addEventListener('click', function () {
        var text = ipaVal.textContent.trim();
        if (navigator.clipboard && window.isSecureContext) {
          navigator.clipboard.writeText(text).then(triggerSuccess).catch(fallback);
        } else {
          fallback();
        }

        function triggerSuccess() {
          if (copyText) copyText.textContent = 'Copied!';
          copyBtn.style.background = '#22c55e';
          copyBtn.style.borderColor = '#22c55e';
          copyBtn.style.color = '#ffffff';

          setTimeout(function () {
            if (copyText) copyText.textContent = 'Copy IPA';
            copyBtn.style.background = '';
            copyBtn.style.borderColor = '';
            copyBtn.style.color = '';
          }, 2000);
        }

        function fallback() {
          var ta = document.createElement('textarea');
          ta.value = text;
          ta.style.position = 'fixed';
          ta.style.opacity = '0';
          document.body.appendChild(ta);
          ta.select();
          try {
            document.execCommand('copy');
            triggerSuccess();
          } catch (e) {}
          document.body.removeChild(ta);
        }
      });
    }
  })();
</script>
