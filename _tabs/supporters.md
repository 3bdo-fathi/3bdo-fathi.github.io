---
layout: page
icon: fas fa-hand-holding-heart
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
    max-width: 920px;
    margin: 0.5rem auto 3.5rem;
    font-size: 0.95rem;
    line-height: 1.7;
  }

  /* SVG Icons Helper */
  .svg-icon {
    width: 20px;
    height: 20px;
    fill: currentColor;
    display: inline-block;
    vertical-align: middle;
    flex-shrink: 0;
  }
  .svg-icon-lg {
    width: 24px;
    height: 24px;
  }
  .svg-icon-sm {
    width: 16px;
    height: 16px;
  }

  /* ── 1. Hero Header Showcase ── */
  .supporters-hero-card {
    position: relative;
    padding: 2.5rem 2.5rem 2.25rem;
    border-radius: 20px;
    background: #090d14;
    border: 1px solid rgba(168, 85, 247, 0.28);
    box-shadow: 0 12px 38px rgba(0, 0, 0, 0.65), 0 0 24px rgba(168, 85, 247, 0.08);
    margin-bottom: 2.75rem;
    overflow: hidden;
  }

  html[data-mode="light"] .supporters-hero-card,
  html[data-bs-theme="light"] .supporters-hero-card {
    background: #ffffff;
    border-color: #e9d5ff;
    box-shadow: 0 8px 28px rgba(120, 32, 108, 0.08);
  }

  .supporters-hero-card::before {
    content: "";
    position: absolute;
    top: -80px;
    right: -80px;
    width: 240px;
    height: 240px;
    background: radial-gradient(circle, rgba(168, 85, 247, 0.18) 0%, transparent 70%);
    pointer-events: none;
  }

  .hero-top-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    padding: 0.3rem 0.85rem;
    border-radius: 20px;
    font-size: 0.82rem;
    font-weight: 650;
    letter-spacing: 0.02em;
    background: rgba(168, 85, 247, 0.12);
    color: #c084fc;
    border: 1px solid rgba(168, 85, 247, 0.3);
    margin-bottom: 1.25rem;
  }

  html[data-mode="light"] .hero-top-badge,
  html[data-bs-theme="light"] .hero-top-badge {
    background: #f3e8ff;
    color: #78206c;
    border-color: #d8b4fe;
  }

  .supporters-hero-title {
    font-size: 2.25rem;
    font-weight: 850;
    letter-spacing: -0.025em;
    color: #f0f6fc;
    margin-bottom: 0.35rem;
    line-height: 1.25;
  }

  html[data-mode="light"] .supporters-hero-title,
  html[data-bs-theme="light"] .supporters-hero-title {
    color: #0f172a !important;
  }

  .supporters-hero-sub {
    font-size: 0.95rem;
    font-weight: 600;
    color: #a855f7;
    margin-bottom: 1.5rem;
    letter-spacing: 0.04em;
    text-transform: uppercase;
  }

  html[data-mode="light"] .supporters-hero-sub,
  html[data-bs-theme="light"] .supporters-hero-sub {
    color: #78206c;
  }

  .hero-manifesto-box {
    padding: 1.35rem 1.65rem;
    border-radius: 14px;
    background: rgba(255, 255, 255, 0.025);
    border: 1px solid rgba(255, 255, 255, 0.08);
    margin-bottom: 1.25rem;
  }

  html[data-mode="light"] .hero-manifesto-box,
  html[data-bs-theme="light"] .hero-manifesto-box {
    background: #faf5ff;
    border-color: #e9d5ff;
  }

  .hero-desc-ar {
    font-size: 1.15rem;
    line-height: 1.95;
    color: #f1f5f9;
    margin-bottom: 0.75rem;
    font-family: 'Cairo', 'Noto Sans Arabic', system-ui, sans-serif;
    font-weight: 700;
    text-align: right;
    direction: rtl;
  }

  html[data-mode="light"] .hero-desc-ar,
  html[data-bs-theme="light"] .hero-desc-ar {
    color: #0f172a;
  }

  .hero-desc-en {
    font-size: 0.92rem;
    line-height: 1.65;
    color: #94a3b8;
    margin: 0;
  }

  html[data-mode="light"] .hero-desc-en,
  html[data-bs-theme="light"] .hero-desc-en {
    color: #64748b;
  }

  .hero-philosophy-note {
    font-size: 0.95rem;
    line-height: 1.8;
    color: #cbd5e1;
    text-align: right;
    direction: rtl;
    font-family: 'Cairo', system-ui, sans-serif;
    margin: 1.25rem 0 0;
    padding-top: 1.15rem;
    border-top: 1px solid rgba(255, 255, 255, 0.08);
  }

  html[data-mode="light"] .hero-philosophy-note,
  html[data-bs-theme="light"] .hero-philosophy-note {
    color: #334155;
    border-top-color: #f1f5f9;
  }

  /* ── 2. What Support Covers (Dedicated 4-Card Section) ── */
  .covers-section {
    margin-bottom: 3.25rem;
  }

  .covers-header-wrap {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    margin-bottom: 1.45rem;
  }

  .covers-icon-pill {
    width: 38px;
    height: 38px;
    border-radius: 10px;
    background: rgba(168, 85, 247, 0.12);
    border: 1px solid rgba(168, 85, 247, 0.3);
    color: #c084fc;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
  }

  html[data-mode="light"] .covers-icon-pill,
  html[data-bs-theme="light"] .covers-icon-pill {
    background: #f3e8ff;
    color: #78206c;
    border-color: #d8b4fe;
  }

  .covers-heading-group {
    display: flex;
    flex-direction: column;
  }

  .covers-main-title {
    font-size: 1.35rem;
    font-weight: 800;
    color: #f1f5f9;
    margin: 0;
    line-height: 1.3;
  }

  html[data-mode="light"] .covers-main-title,
  html[data-bs-theme="light"] .covers-main-title {
    color: #0f172a;
  }

  .covers-sub-title {
    font-size: 0.82rem;
    font-weight: 600;
    color: #94a3b8;
    margin: 0;
    letter-spacing: 0.02em;
  }

  html[data-mode="light"] .covers-sub-title,
  html[data-bs-theme="light"] .covers-sub-title {
    color: #64748b;
  }

  /* Responsive 4-Card Grid */
  .covers-grid-4 {
    display: grid;
    grid-template-columns: 1fr;
    gap: 1.25rem;
  }

  @media (min-width: 580px) {
    .covers-grid-4 {
      grid-template-columns: repeat(2, 1fr);
    }
  }

  @media (min-width: 900px) {
    .covers-grid-4 {
      grid-template-columns: repeat(4, 1fr);
    }
  }

  .cover-box-card {
    position: relative;
    padding: 1.5rem 1.35rem;
    border-radius: 14px;
    background: #0d1117;
    border: 1px solid rgba(255, 255, 255, 0.08);
    box-shadow: 0 4px 18px rgba(0, 0, 0, 0.35);
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
    transition: transform 0.22s ease, border-color 0.22s ease, box-shadow 0.22s ease;
  }

  .cover-box-card:hover {
    transform: translateY(-3px);
    border-color: rgba(168, 85, 247, 0.4);
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.5), 0 0 16px rgba(168, 85, 247, 0.12);
  }

  html[data-mode="light"] .cover-box-card,
  html[data-bs-theme="light"] .cover-box-card {
    background: #ffffff;
    border-color: #e2e8f0;
    box-shadow: 0 4px 14px rgba(0, 0, 0, 0.04);
  }

  html[data-mode="light"] .cover-box-card:hover,
  html[data-bs-theme="light"] .cover-box-card:hover {
    border-color: #78206c;
    box-shadow: 0 8px 22px rgba(120, 32, 108, 0.12);
  }

  .cover-card-icon-wrap {
    width: 44px;
    height: 44px;
    border-radius: 11px;
    background: rgba(168, 85, 247, 0.1);
    border: 1px solid rgba(168, 85, 247, 0.25);
    color: #c084fc;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-bottom: 1.15rem;
  }

  html[data-mode="light"] .cover-card-icon-wrap,
  html[data-bs-theme="light"] .cover-card-icon-wrap {
    background: #f3e8ff;
    border-color: #d8b4fe;
    color: #78206c;
  }

  .cover-card-h-ar {
    font-size: 1.05rem;
    font-weight: 750;
    color: #f1f5f9;
    margin: 0 0 0.15rem 0;
    font-family: 'Cairo', system-ui, sans-serif;
    line-height: 1.35;
  }

  html[data-mode="light"] .cover-card-h-ar,
  html[data-bs-theme="light"] .cover-card-h-ar {
    color: #0f172a;
  }

  .cover-card-h-en {
    font-size: 0.76rem;
    font-weight: 650;
    color: #94a3b8;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    margin: 0 0 0.75rem 0;
  }

  html[data-mode="light"] .cover-card-h-en,
  html[data-bs-theme="light"] .cover-card-h-en {
    color: #64748b;
  }

  .cover-card-text {
    font-size: 0.88rem;
    line-height: 1.6;
    color: #cbd5e1;
    margin: 0;
    font-family: 'Cairo', system-ui, sans-serif;
    direction: rtl;
    text-align: right;
  }

  html[data-mode="light"] .cover-card-text,
  html[data-bs-theme="light"] .cover-card-text {
    color: #475569;
  }

  /* ── 3. Interactive InstaPay Hub ── */
  .instapay-hub-card {
    border-radius: 18px;
    background: linear-gradient(135deg, rgba(120, 32, 108, 0.16) 0%, rgba(30, 41, 59, 0.3) 100%);
    border: 1px solid rgba(168, 85, 247, 0.35);
    padding: 2.2rem 2.4rem;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.55);
    margin-bottom: 3.25rem;
    position: relative;
    overflow: hidden;
  }

  html[data-mode="light"] .instapay-hub-card,
  html[data-bs-theme="light"] .instapay-hub-card {
    background: linear-gradient(135deg, #faf5ff 0%, #f1f5f9 100%);
    border-color: #d8b4fe;
    box-shadow: 0 6px 22px rgba(120, 32, 108, 0.08);
  }

  .instapay-hub-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 1.15rem;
    margin-bottom: 1.5rem;
  }

  .instapay-brand-col {
    display: flex;
    align-items: center;
    gap: 0.95rem;
  }

  .instapay-logo-badge {
    width: 48px;
    height: 48px;
    border-radius: 13px;
    background: #78206c;
    color: #ffffff;
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 4px 16px rgba(120, 32, 108, 0.45);
    flex-shrink: 0;
  }

  .instapay-brand-title {
    font-size: 1.35rem;
    font-weight: 850;
    color: #f1f5f9;
    margin: 0;
    line-height: 1.25;
  }

  html[data-mode="light"] .instapay-brand-title,
  html[data-bs-theme="light"] .instapay-brand-title {
    color: #0f172a;
  }

  .instapay-brand-sub {
    font-size: 0.85rem;
    color: #c084fc;
    font-weight: 600;
    margin: 0;
    font-family: 'Cairo', system-ui, sans-serif;
  }

  html[data-mode="light"] .instapay-brand-sub,
  html[data-bs-theme="light"] .instapay-brand-sub {
    color: #78206c;
  }

  .instapay-direct-btn {
    display: inline-flex;
    align-items: center;
    gap: 0.6rem;
    padding: 0.7rem 1.45rem;
    border-radius: 11px;
    font-size: 0.92rem;
    font-weight: 750;
    background: #78206c;
    color: #ffffff !important;
    text-decoration: none !important;
    white-space: nowrap;
    transition: all 0.2s ease;
    box-shadow: 0 4px 16px rgba(120, 32, 108, 0.4);
    font-family: 'Cairo', system-ui, sans-serif;
  }

  .instapay-direct-btn:hover {
    background: #8b267d;
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(120, 32, 108, 0.55);
  }

  /* 1-Click Copy Box */
  .ipa-copy-container {
    background: rgba(0, 0, 0, 0.45);
    border: 1px solid rgba(168, 85, 247, 0.28);
    border-radius: 12px;
    padding: 0.95rem 1.25rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 0.85rem;
    margin-bottom: 1.25rem;
  }

  html[data-mode="light"] .ipa-copy-container,
  html[data-bs-theme="light"] .ipa-copy-container {
    background: #ffffff;
    border-color: #cbd5e1;
  }

  .ipa-info-group {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 0.65rem;
  }

  .ipa-label {
    font-size: 0.85rem;
    font-weight: 700;
    color: #cbd5e1;
    font-family: 'Cairo', system-ui, sans-serif;
  }

  html[data-mode="light"] .ipa-label,
  html[data-bs-theme="light"] .ipa-label {
    color: #334155;
  }

  .ipa-code {
    font-family: var(--font-family-monospace, monospace);
    font-size: 0.98rem;
    font-weight: 700;
    color: #38bdf8;
    background: rgba(56, 189, 248, 0.1);
    padding: 0.25rem 0.65rem;
    border-radius: 6px;
    border: 1px solid rgba(56, 189, 248, 0.2);
    user-select: all;
  }

  html[data-mode="light"] .ipa-code,
  html[data-bs-theme="light"] .ipa-code {
    background: #e0f2fe;
    color: #0284c7;
    border-color: #bae6fd;
  }

  .ipa-copy-action-btn {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding: 0.5rem 1.15rem;
    border-radius: 8px;
    font-size: 0.84rem;
    font-weight: 700;
    background: rgba(168, 85, 247, 0.16);
    border: 1px solid rgba(168, 85, 247, 0.35);
    color: #c084fc;
    cursor: pointer;
    transition: all 0.18s ease;
    font-family: 'Cairo', system-ui, sans-serif;
  }

  .ipa-copy-action-btn:hover {
    background: rgba(168, 85, 247, 0.28);
    border-color: #c084fc;
    color: #ffffff;
  }

  html[data-mode="light"] .ipa-copy-action-btn,
  html[data-bs-theme="light"] .ipa-copy-action-btn {
    background: #f3e8ff;
    border-color: #d8b4fe;
    color: #78206c;
  }

  html[data-mode="light"] .ipa-copy-action-btn:hover,
  html[data-bs-theme="light"] .ipa-copy-action-btn:hover {
    background: #78206c;
    color: #ffffff;
  }

  .instapay-hub-note {
    font-size: 0.92rem;
    line-height: 1.8;
    color: #cbd5e1;
    margin: 0;
    direction: rtl;
    text-align: right;
    font-family: 'Cairo', system-ui, sans-serif;
  }

  html[data-mode="light"] .instapay-hub-note,
  html[data-bs-theme="light"] .instapay-hub-note {
    color: #475569;
  }

  /* ── 4. Wall of Honor ── */
  .section-title-wrap {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 1rem;
    margin-bottom: 1.45rem;
    padding-bottom: 0.75rem;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
  }

  html[data-mode="light"] .section-title-wrap,
  html[data-bs-theme="light"] .section-title-wrap {
    border-bottom-color: rgba(0, 0, 0, 0.08);
  }

  .section-title {
    font-size: 1.45rem;
    font-weight: 850;
    color: #f1f5f9;
    margin: 0;
    display: inline-flex;
    align-items: center;
    gap: 0.65rem;
  }

  html[data-mode="light"] .section-title,
  html[data-bs-theme="light"] .section-title {
    color: #0f172a;
  }

  .scroll-to-form-btn {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding: 0.45rem 1rem;
    border-radius: 8px;
    font-size: 0.84rem;
    font-weight: 650;
    background: rgba(168, 85, 247, 0.12);
    border: 1px solid rgba(168, 85, 247, 0.3);
    color: #c084fc !important;
    text-decoration: none !important;
    transition: all 0.18s ease;
    font-family: 'Cairo', system-ui, sans-serif;
  }

  .scroll-to-form-btn:hover {
    background: rgba(168, 85, 247, 0.22);
    border-color: #c084fc;
    color: #ffffff !important;
  }

  html[data-mode="light"] .scroll-to-form-btn,
  html[data-bs-theme="light"] .scroll-to-form-btn {
    background: #f3e8ff;
    border-color: #d8b4fe;
    color: #78206c !important;
  }

  .supporters-wall-grid {
    display: grid;
    grid-template-columns: 1fr;
    gap: 1.25rem;
    margin-bottom: 3.25rem;
  }

  @media (min-width: 720px) {
    .supporters-wall-grid {
      grid-template-columns: repeat(2, 1fr);
    }
  }

  .supporter-card {
    padding: 1.5rem 1.6rem;
    border-radius: 14px;
    background: #0d1117;
    border: 1px solid rgba(255, 255, 255, 0.08);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    transition: transform 0.2s ease, border-color 0.2s ease;
  }

  .supporter-card:hover {
    transform: translateY(-2px);
    border-color: rgba(168, 85, 247, 0.35);
  }

  html[data-mode="light"] .supporter-card,
  html[data-bs-theme="light"] .supporter-card {
    background: #ffffff;
    border-color: #e2e8f0;
    box-shadow: 0 4px 14px rgba(0, 0, 0, 0.04);
  }

  .supporter-card-top {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 0.85rem;
    margin-bottom: 1rem;
  }

  .supporter-identity {
    display: flex;
    align-items: center;
    gap: 0.75rem;
  }

  .supporter-avatar-shield {
    width: 44px;
    height: 44px;
    border-radius: 12px;
    background: rgba(168, 85, 247, 0.12);
    border: 1px solid rgba(168, 85, 247, 0.3);
    color: #c084fc;
    display: flex;
    align-items: center;
    justify-content: center;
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
    font-size: 1.12rem;
    font-weight: 800;
    color: #f1f5f9;
    margin: 0;
    line-height: 1.3;
    font-family: 'Cairo', system-ui, sans-serif;
  }

  html[data-mode="light"] .supporter-name,
  html[data-bs-theme="light"] .supporter-name {
    color: #0f172a;
  }

  .supporter-role {
    font-size: 0.76rem;
    color: #94a3b8;
    font-weight: 500;
    margin: 0;
  }

  .supporter-tier-pill {
    padding: 0.2rem 0.65rem;
    border-radius: 14px;
    font-size: 0.74rem;
    font-weight: 700;
    background: rgba(168, 85, 247, 0.15);
    color: #c084fc;
    border: 1px solid rgba(168, 85, 247, 0.3);
    white-space: nowrap;
  }

  html[data-mode="light"] .supporter-tier-pill,
  html[data-bs-theme="light"] .supporter-tier-pill {
    background: #f3e8ff;
    color: #78206c;
    border-color: #d8b4fe;
  }

  .supporter-message {
    font-size: 0.94rem;
    line-height: 1.8;
    color: #cbd5e1;
    font-family: 'Cairo', system-ui, sans-serif;
    margin: 0 0 1.25rem 0;
    direction: rtl;
    text-align: right;
    font-style: normal;
  }

  html[data-mode="light"] .supporter-message,
  html[data-bs-theme="light"] .supporter-message {
    color: #475569;
  }

  .supporter-card-footer {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding-top: 0.85rem;
    border-top: 1px solid rgba(255, 255, 255, 0.06);
    font-size: 0.76rem;
    color: #64748b;
  }

  html[data-mode="light"] .supporter-card-footer,
  html[data-bs-theme="light"] .supporter-card-footer {
    border-top-color: #f1f5f9;
    color: #94a3b8;
  }

  .verified-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    color: #22c55e;
    font-weight: 650;
  }

  /* ── 5. Supporter Confirmation Form ── */
  .confirm-form-card {
    border-radius: 18px;
    background: #090d14;
    border: 1px solid rgba(168, 85, 247, 0.28);
    padding: 2.4rem 2.4rem;
    box-shadow: 0 8px 30px rgba(0, 0, 0, 0.55);
    margin-bottom: 3.25rem;
  }

  html[data-mode="light"] .confirm-form-card,
  html[data-bs-theme="light"] .confirm-form-card {
    background: #ffffff;
    border-color: #e2e8f0;
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.05);
  }

  .form-header-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding: 0.25rem 0.75rem;
    border-radius: 16px;
    font-size: 0.78rem;
    font-weight: 650;
    background: rgba(168, 85, 247, 0.1);
    color: #c084fc;
    border: 1px solid rgba(168, 85, 247, 0.25);
    margin-bottom: 1rem;
  }

  html[data-mode="light"] .form-header-badge,
  html[data-bs-theme="light"] .form-header-badge {
    background: #f3e8ff;
    color: #78206c;
    border-color: #d8b4fe;
  }

  .form-title {
    font-size: 1.45rem;
    font-weight: 850;
    color: #f1f5f9;
    margin: 0 0 0.65rem 0;
    display: flex;
    align-items: center;
    gap: 0.65rem;
    font-family: 'Cairo', system-ui, sans-serif;
  }

  html[data-mode="light"] .form-title,
  html[data-bs-theme="light"] .form-title {
    color: #0f172a;
  }

  .form-subtitle {
    font-size: 0.94rem;
    line-height: 1.85;
    color: #cbd5e1;
    margin-bottom: 1.75rem;
    font-family: 'Cairo', system-ui, sans-serif;
    text-align: right;
    direction: rtl;
  }

  html[data-mode="light"] .form-subtitle,
  html[data-bs-theme="light"] .form-subtitle {
    color: #475569;
  }

  .form-row-2 {
    display: grid;
    grid-template-columns: 1fr;
    gap: 1.15rem;
  }

  @media (min-width: 680px) {
    .form-row-2 {
      grid-template-columns: 1fr 1fr;
    }
  }

  .form-field {
    display: flex;
    flex-direction: column;
    gap: 0.4rem;
    margin-bottom: 1.25rem;
  }

  .form-label {
    font-size: 0.88rem;
    font-weight: 700;
    color: #cbd5e1;
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-family: 'Cairo', system-ui, sans-serif;
  }

  html[data-mode="light"] .form-label {
    color: #334155;
  }

  .form-label-hint {
    font-size: 0.74rem;
    font-weight: 500;
    color: #94a3b8;
  }

  .form-input,
  .form-select,
  .form-textarea {
    width: 100%;
    border-radius: 10px;
    padding: 0.75rem 1rem;
    font-size: 0.92rem;
    background: rgba(255, 255, 255, 0.035);
    border: 1px solid rgba(255, 255, 255, 0.12);
    color: #f1f5f9;
    box-sizing: border-box;
    transition: all 0.18s ease;
    font-family: 'Cairo', system-ui, sans-serif;
  }

  html[data-mode="light"] .form-input,
  html[data-mode="light"] .form-select,
  html[data-mode="light"] .form-textarea {
    background: #f8fafc;
    border-color: #cbd5e1;
    color: #0f172a;
  }

  .form-input:focus,
  .form-select:focus,
  .form-textarea:focus {
    outline: none;
    border-color: #c084fc;
    background: rgba(255, 255, 255, 0.06);
    box-shadow: 0 0 0 3px rgba(168, 85, 247, 0.2);
  }

  html[data-mode="light"] .form-input:focus,
  html[data-mode="light"] .form-select:focus,
  html[data-mode="light"] .form-textarea:focus {
    border-color: #78206c;
    background: #ffffff;
    box-shadow: 0 0 0 3px rgba(120, 32, 108, 0.15);
  }

  .form-select {
    cursor: pointer;
  }

  .form-select option {
    background: #0d1117;
    color: #f1f5f9;
  }

  html[data-mode="light"] .form-select option {
    background: #ffffff;
    color: #0f172a;
  }

  .form-textarea {
    min-height: 100px;
    resize: vertical;
    line-height: 1.6;
  }

  .form-actions {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 1.15rem;
    margin-top: 1.45rem;
  }

  .submit-btn {
    display: inline-flex;
    align-items: center;
    gap: 0.6rem;
    padding: 0.75rem 1.65rem;
    border-radius: 10px;
    font-size: 0.94rem;
    font-weight: 750;
    background: #78206c;
    border: 1px solid #78206c;
    color: #ffffff;
    cursor: pointer;
    transition: all 0.18s ease;
    box-shadow: 0 4px 16px rgba(120, 32, 108, 0.35);
    font-family: 'Cairo', system-ui, sans-serif;
  }

  .submit-btn:hover {
    background: #8b267d;
    border-color: #8b267d;
    box-shadow: 0 6px 20px rgba(120, 32, 108, 0.5);
    transform: translateY(-1px);
  }

  .submit-btn:disabled {
    opacity: 0.6;
    cursor: not-allowed;
    transform: none !important;
  }

  .privacy-reassurance {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    font-size: 0.82rem;
    color: #94a3b8;
    font-family: 'Cairo', system-ui, sans-serif;
  }

  .privacy-reassurance svg {
    color: #22c55e;
  }

  /* Status Alert */
  .status-alert {
    padding: 1rem 1.35rem;
    border-radius: 11px;
    font-size: 0.92rem;
    line-height: 1.7;
    margin-top: 1.45rem;
    display: none;
    align-items: flex-start;
    gap: 0.75rem;
    font-family: 'Cairo', system-ui, sans-serif;
    direction: rtl;
    text-align: right;
  }

  .status-alert.success {
    background: rgba(34, 197, 94, 0.12);
    border: 1px solid rgba(34, 197, 94, 0.35);
    color: #4ade80;
  }

  .status-alert.error {
    background: rgba(239, 68, 68, 0.12);
    border: 1px solid rgba(239, 68, 68, 0.35);
    color: #f87171;
  }

  /* ── 6. Dedication & Dua Footer ── */
  .supporters-dedication {
    border-radius: 14px;
    background: rgba(168, 85, 247, 0.035);
    border: 1px solid rgba(168, 85, 247, 0.2);
    padding: 1.75rem 2rem;
    text-align: center;
    margin-top: 2rem;
  }

  .supporters-dedication .ar-dua {
    font-size: 1.12rem;
    line-height: 2;
    color: #f1f5f9;
    margin-bottom: 0.65rem;
    font-family: 'Cairo', 'Noto Sans Arabic', system-ui, sans-serif;
    font-weight: 700;
    direction: rtl;
  }

  html[data-mode="light"] .supporters-dedication .ar-dua {
    color: #0f172a;
  }

  .supporters-dedication .en-dua {
    font-size: 0.86rem;
    color: #8b949e;
    margin: 0;
  }
</style>

<div class="supporters-wrap">

  <!-- 1. Header Hero Showcase -->
  <header class="supporters-hero-card">
    <div class="hero-top-badge">
      <svg class="svg-icon svg-icon-sm" viewBox="0 0 24 24"><path d="M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z"/></svg>
      <span>مجاني دائماً · Free Forever</span>
    </div>

    <h1 class="supporters-hero-title">داعمو المدونة ولوحة الشرف</h1>
    <div class="supporters-hero-sub">Supporters &amp; Wall of Honor</div>

    <div class="hero-manifesto-box">
      <div class="hero-desc-ar">
        المدونة قائمة بالكامل كجهد شخصي لوجه الله تعالى، لنشر العلم النافع في مجالات الأمن السيبراني واختبار الاختراق. كل الشروحات والمقالات والسكربتات مجانية ومتاحة للجميع دون أي اشتراك أو جدار دفع.
      </div>
      <p class="hero-desc-en">
        Written for the sake of Allah. Every write-up, article, and script is and will remain free, with no subscription or paywall.
      </p>
    </div>

    <p class="hero-philosophy-note">
      الهدف من الدعم هو ضمان استمرارية هذا المحتوى مجاناً للجميع، تغطية تكاليف الخوادم وتجارب المعامل السحابية، وتقديم شروحات احترافية تفيد الباحثين وطلاب العلم (صدقة جارية عن كل من يساهم أو ينتفع بها).
    </p>
  </header>

  <!-- 2. What Support Covers (Dedicated 4-Card Section) -->
  <section class="covers-section" aria-label="What Support Covers">
    <div class="covers-header-wrap">
      <div class="covers-icon-pill">
        <svg class="svg-icon" viewBox="0 0 24 24"><path d="M4 6H2v14c0 1.1.9 2 2 2h14v-2H4V6zm16-4H8c-1.1 0-2 .9-2 2v12c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2zm0 14H8V4h12v12z"/></svg>
      </div>
      <div class="covers-heading-group">
        <h2 class="covers-main-title">أوجه الدعم وتطوير المدونة</h2>
        <span class="covers-sub-title">What Support Covers &amp; Sustains</span>
      </div>
    </div>

    <div class="covers-grid-4">
      <!-- Card 1: Servers -->
      <div class="cover-box-card">
        <div class="cover-card-icon-wrap">
          <svg class="svg-icon svg-icon-lg" viewBox="0 0 24 24"><path d="M4 3h16c.55 0 1 .45 1 1v4c0 .55-.45 1-1 1H4c-.55 0-1-.45-1-1V4c0-.55.45-1 1-1zm1 3h2v1H5V6zm4 0h2v1H9V6zm10 0h-2v1h2V6zM4 10h16c.55 0 1 .45 1 1v4c0 .55-.45 1-1 1H4c-.55 0-1-.45-1-1v-4c0-.55.45-1 1-1zm1 3h2v1H5v-1zm4 0h2v1H9v-1zm10 0h-2v1h2v-1zM4 17h16c.55 0 1 .45 1 1v4c0 .55-.45 1-1 1H4c-.55 0-1-.45-1-1v-4c0-.55.45-1 1-1zm1 3h2v1H5v-1zm4 0h2v1H9v-1zm10 0h-2v1h2v-1z"/></svg>
        </div>
        <div class="cover-card-h-ar">الخوادم والاستضافة</div>
        <div class="cover-card-h-en">Servers &amp; Domain</div>
        <p class="cover-card-text">استضافة المدونة، حجز النطاق، وسرعة استجابة المحتوى عالمياً.</p>
      </div>

      <!-- Card 2: Cloud VPS -->
      <div class="cover-box-card">
        <div class="cover-card-icon-wrap">
          <svg class="svg-icon svg-icon-lg" viewBox="0 0 24 24"><path d="M19.35 10.04C18.67 6.59 15.64 4 12 4 9.11 4 6.6 5.64 5.35 8.04 2.34 8.36 0 10.91 0 14c0 3.31 2.69 6 6 6h13c2.76 0 5-2.24 5-5 0-2.64-2.05-4.78-4.65-4.96zM10 17l-4-4 1.41-1.41L10 14.17l6.59-6.59L18 9l-8 8z"/></svg>
        </div>
        <div class="cover-card-h-ar">سيرفرات الاختبار</div>
        <div class="cover-card-h-en">Cloud VPS &amp; Labs</div>
        <p class="cover-card-text">خوادم سحابية مخصصة لتجربة الثغرات الحقيقية في بيئات معزولة وآمنة.</p>
      </div>

      <!-- Card 3: HTB ProLabs -->
      <div class="cover-box-card">
        <div class="cover-card-icon-wrap">
          <svg class="svg-icon svg-icon-lg" viewBox="0 0 24 24"><path d="M12 1L3 5v6c0 5.55 3.84 10.74 9 12 5.16-1.26 9-6.45 9-12V5l-9-4zm-2 16l-4-4 1.41-1.41L10 14.17l6.59-6.59L18 9l-8 8z"/></svg>
        </div>
        <div class="cover-card-h-ar">معامل الاختراق</div>
        <div class="cover-card-h-en">HTB ProLabs &amp; Exams</div>
        <p class="cover-card-text">تجديد اشتراكات المنصات الاحترافية لتقديم شروحات حصرية مفصلة.</p>
      </div>

      <!-- Card 4: Upkeep -->
      <div class="cover-box-card">
        <div class="cover-card-icon-wrap">
          <svg class="svg-icon svg-icon-lg" viewBox="0 0 24 24"><path d="M22.7 19l-9.1-9.1c.9-2.3.4-5-1.5-6.9-2-2-5-2.4-7.4-1.3L9 6 6 9 1.6 4.7C.4 7.1.9 10.1 2.9 12.1c1.9 1.9 4.6 2.4 6.9 1.5l9.1 9.1c.4.4 1 .4 1.4 0l2.3-2.3c.5-.4.5-1.1.1-1.4z"/></svg>
        </div>
        <div class="cover-card-h-ar">الصيانة والتطوير</div>
        <div class="cover-card-h-en">Upkeep &amp; Continuous Dev</div>
        <p class="cover-card-text">تحديث المقالات باستمرار وتوفير أدوات فنية تخدم كل طالب علم وباحث.</p>
      </div>
    </div>
  </section>

  <!-- 3. Interactive InstaPay Transfer Hub -->
  <section class="instapay-hub-card" aria-label="Support via InstaPay">
    <div class="instapay-hub-top">
      <div class="instapay-brand-col">
        <div class="instapay-logo-badge">
          <svg class="svg-icon svg-icon-lg" viewBox="0 0 24 24"><path d="M21 18v1c0 1.1-.9 2-2 2H5c-1.11 0-2-.9-2-2V5c0-1.1.89-2 2-2h14c1.1 0 2 .9 2 2v1h-9c-1.11 0-2 .9-2 2v8c0 1.1.89 2 2 2h9zm-9-2h10V8H12v8zm4-2.5c-.83 0-1.5-.67-1.5-1.5s.67-1.5 1.5-1.5 1.5.67 1.5 1.5-.67 1.5-1.5 1.5z"/></svg>
        </div>
        <div>
          <h2 class="instapay-brand-title">Support via InstaPay</h2>
          <span class="instapay-brand-sub">شبكة المدفوعات اللحظية (مصر · IPN)</span>
        </div>
      </div>

      <a href="https://ipn.eg/S/abduuulrahmanmhamed/instapay/3MSMqx" target="_blank" rel="noopener noreferrer" class="instapay-direct-btn">
        <svg class="svg-icon svg-icon-sm" viewBox="0 0 24 24"><path d="M19 19H5V5h7V3H5c-1.11 0-2 .9-2 2v14c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2v-7h-2v7zM14 3v2h3.59l-9.83 9.83 1.41 1.41L19 6.41V10h2V3h-7z"/></svg>
        <span>التحويل عبر رابط إنستاباي المباشر</span>
      </a>
    </div>

    <!-- 1-Click Copy IPA Box -->
    <div class="ipa-copy-container">
      <div class="ipa-info-group">
        <span class="ipa-label">عنوان الدفع اللحظي (IPA):</span>
        <code class="ipa-code" id="supporters-ipa-val">abduuulrahmanmhamed@instapay</code>
      </div>
      <button type="button" class="ipa-copy-action-btn" id="supporters-copy-ipa-btn" title="Click to copy IPA address">
        <svg class="svg-icon svg-icon-sm" viewBox="0 0 24 24"><path d="M16 1H4c-1.1 0-2 .9-2 2v14h2V3h12V1zm3 4H8c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h11c1.1 0 2-.9 2-2V7c0-1.1-.9-2-2-2zm0 16H8V7h11v14z"/></svg>
        <span id="supporters-copy-ipa-text">نسخ الـ IPA</span>
      </button>
    </div>

    <p class="instapay-hub-note">
      يمكنك التحويل عبر فتح الرابط المباشر في تطبيق إنستاباي، أو إرسال أي مساهمة إلى عنوان الـ IPA الموضح أعلاه. بعد إتمام التحويل، يُسعدنا تسجيل بياناتك عبر النموذج أدناه لإضافة اسمك ودعائك إلى لوحة الشرف.
    </p>
  </section>

  <!-- 4. Wall of Honor -->
  <div class="section-title-wrap">
    <h2 class="section-title">
      <svg class="svg-icon" viewBox="0 0 24 24" style="color: #f59e0b;"><path d="M12 17.27L18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z"/></svg>
      <span>لوحة الشرف والاعتراف بالفضل</span>
    </h2>

    <a href="#supporter-confirm-card" class="scroll-to-form-btn">
      <svg class="svg-icon svg-icon-sm" viewBox="0 0 24 24"><path d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z"/></svg>
      <span>تأكيد التحويل والانضمام للوحة الشرف</span>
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
                    <svg class="svg-icon" viewBox="0 0 24 24"><path d="M12 1L3 5v6c0 5.55 3.84 10.74 9 12 5.16-1.26 9-6.45 9-12V5l-9-4zm-2 16l-4-4 1.41-1.41L10 14.17l6.59-6.59L18 9l-8 8z"/></svg>
                  {% else %}
                    <svg class="svg-icon" viewBox="0 0 24 24"><path d="M12 12c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm0 2c-2.67 0-8 1.34-8 4v2h16v-2c0-2.66-5.33-4-8-4z"/></svg>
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
            <span>{{ s.date | default: "Nov 2026" }}</span>
            <span class="verified-badge">
              <svg class="svg-icon svg-icon-sm" viewBox="0 0 24 24"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-2 15l-5-5 1.41-1.41L10 14.17l7.59-7.59L19 8l-9 9z"/></svg>
              <span>Verified</span>
            </span>
          </div>
        </div>
      {% endfor %}
    {% else %}
      <div class="supporter-card">
        <div>
          <div class="supporter-card-top">
            <div class="supporter-identity">
              <div class="supporter-avatar-shield">
                <svg class="svg-icon" viewBox="0 0 24 24"><path d="M12 12c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm0 2c-2.67 0-8 1.34-8 4v2h16v-2c0-2.66-5.33-4-8-4z"/></svg>
              </div>
              <div class="supporter-name-col">
                <h3 class="supporter-name">مهاب ناصر</h3>
                <span class="supporter-role">Early Supporter &amp; Colleague</span>
              </div>
            </div>
            <span class="supporter-tier-pill">Champion</span>
          </div>
          <p class="supporter-message">"كل الدعم لاستمرار هذا المحتوى القيم ونشر العلم النافع ومساندة المعامل والمحتوى المجاني."</p>
        </div>
        <div class="supporter-card-footer">
          <span>Nov 2026</span>
          <span class="verified-badge">
            <svg class="svg-icon svg-icon-sm" viewBox="0 0 24 24"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-2 15l-5-5 1.41-1.41L10 14.17l7.59-7.59L19 8l-9 9z"/></svg>
            <span>Verified</span>
          </span>
        </div>
      </div>
    {% endif %}
  </div>

  <!-- 5. Interactive Supporter Confirmation Form -->
  <section class="confirm-form-card" id="supporter-confirm-card" aria-label="Confirm Support Form">
    <div class="form-header-badge">
      <svg class="svg-icon svg-icon-sm" viewBox="0 0 24 24"><path d="M12 1L3 5v6c0 5.55 3.84 10.74 9 12 5.16-1.26 9-6.45 9-12V5l-9-4zm-2 16l-4-4 1.41-1.41L10 14.17l6.59-6.59L18 9l-8 8z"/></svg>
      <span>Supporter Recognition &amp; Verification</span>
    </div>

    <h3 class="form-title">
      <svg class="svg-icon" viewBox="0 0 24 24" style="color: #c084fc;"><path d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z"/></svg>
      <span>تأكيد المساهمة والانضمام للوحة الشرف</span>
    </h3>

    <p class="form-subtitle">
      إذا قمت بالتحويل عبر إنستاباي، يُرجى تسجيل بيانات التحويل وتزويدنا باسم المستخدم على إنستاباي (IPA) أو رقم الهاتف المُحوّل منه لنتمكن من مطابقة العملية في التطبيق، وإضافة اسمك أو دعائك إلى لوحة الشرف. يمكنك دائماً اختيار الظهور باسم <strong>فاعل خير</strong> إذا أردت إبقاء المساهمة في الخفاء.
    </p>

    <form id="supporter-confirm-form" action="https://formsubmit.co/ajax/abdulrahmanmohamedfathi@gmail.com" method="POST">
      <!-- FormSubmit Configuration Fields -->
      <input type="hidden" name="_captcha" value="false">
      <input type="hidden" name="_template" value="table">
      <input type="hidden" name="_subject" value="[0x3bdo Blog] New Supporter Confirmation (InstaPay)">
      <input type="text" name="_honey" style="display:none">

      <div class="form-row-2">
        <!-- Supporter Name -->
        <div class="form-field">
          <label class="form-label" for="supporter-name-input">
            <span>الاسم أو اللقب</span>
            <span class="form-label-hint">الاسم المراد عرضه في لوحة الشرف</span>
          </label>
          <input type="text" id="supporter-name-input" name="supporter_name" class="form-input" placeholder="مثال: مهاب ناصر أو فاعل خير" required>
        </div>

        <!-- InstaPay Username or Mobile Number (Required) -->
        <div class="form-field">
          <label class="form-label" for="supporter-instapay-input">
            <span>اسم المستخدم في إنستاباي أو رقم الهاتف</span>
            <span class="form-label-hint">مطلوب لمطابقة التحويل في التطبيق</span>
          </label>
          <input type="text" id="supporter-instapay-input" name="instapay_ipa_or_phone" class="form-input" placeholder="مثال: username@instapay أو 010xxxxxxxx" required>
        </div>
      </div>

      <div class="form-row-2">
        <!-- Visibility Preference -->
        <div class="form-field">
          <label class="form-label" for="visibility-preference-select">
            <span>طريقة الظهور في لوحة الشرف</span>
            <span class="form-label-hint">خصوصيتك مضمونة بالكامل</span>
          </label>
          <select id="visibility-preference-select" name="visibility_preference" class="form-select">
            <option value="public_name" selected>إظهار اسمي الحقيقي أو اللقب</option>
            <option value="anonymous">الظهور باسم "فاعل خير" فقط (مخفي)</option>
            <option value="private">دعم خاص بدون ذكر في لوحة الشرف</option>
          </select>
        </div>

        <!-- Contact Method -->
        <div class="form-field">
          <label class="form-label" for="supporter-contact-input">
            <span>وسيلة التواصل</span>
            <span class="form-label-hint">البريد الإلكتروني أو حساب لينكدإن / تيليجرام</span>
          </label>
          <input type="text" id="supporter-contact-input" name="supporter_contact" class="form-input" placeholder="example@email.com أو @handle" required>
        </div>
      </div>

      <!-- Transaction Reference / Date -->
      <div class="form-field">
        <label class="form-label" for="transfer-ref-input">
          <span>الرقم المرجعي للتحويل أو وقت العملية (اختياري)</span>
          <span class="form-label-hint">Reference ID أو تاريخ ووقت التحويل التقريبي</span>
        </label>
        <input type="text" id="transfer-ref-input" name="transfer_reference" class="form-input" placeholder="مثال: Ref #12345678 أو تم التحويل اليوم الساعة 4 مساءً">
      </div>

      <!-- Message / Prayer Note -->
      <div class="form-field">
        <label class="form-label" for="supporter-note-input">
          <span>دعاء أو كلمة للمدونة وزوارها (اختياري)</span>
          <span class="form-label-hint">ستظهر كرسالة في لوحة الشرف</span>
        </label>
        <textarea id="supporter-note-input" name="supporter_note" class="form-textarea" placeholder="اكتب دعاءً أو رسالة قصيرة تود تخليدها بجانب اسمك..."></textarea>
      </div>

      <!-- Actions -->
      <div class="form-actions">
        <button type="submit" class="submit-btn" id="supporter-submit-btn">
          <svg class="svg-icon svg-icon-sm" viewBox="0 0 24 24"><path d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z"/></svg>
          <span id="submit-btn-text">إرسال وتأكيد المساهمة</span>
        </button>

        <span class="privacy-reassurance">
          <svg class="svg-icon svg-icon-sm" viewBox="0 0 24 24"><path d="M12 1L3 5v6c0 5.55 3.84 10.74 9 12 5.16-1.26 9-6.45 9-12V5l-9-4zm-2 16l-4-4 1.41-1.41L10 14.17l6.59-6.59L18 9l-8 8z"/></svg>
          <span>بياناتك محمية ومحفوظة، ولا نشارك أي تفاصيل مالية إطلاقاً.</span>
        </span>
      </div>

      <!-- Feedback Alert -->
      <div id="supporter-form-status" class="status-alert" role="alert"></div>
    </form>
  </section>

  <!-- 6. Ongoing Charity Tribute & Dua -->
  <div class="supporters-dedication">
    <div class="ar-dua">
      اللهم اجعل هذا العمل علماً نافعاً وصدقة جارية لكل من ساهم ودعم وتعلّم ونشر، واكتب لنا به الأجر والقبول في الدنيا والآخرة.
    </div>
    <p class="en-dua">
      "When a person dies, all their deeds end except three: an ongoing charity, beneficial knowledge, or a righteous child who prays for them." (Hadith)
    </p>
  </div>

</div>

<script>
  /* 1-Click Copy InstaPay Address */
  (function() {
    var copyBtn = document.getElementById('supporters-copy-ipa-btn');
    var ipaVal = document.getElementById('supporters-ipa-val');
    var copyText = document.getElementById('supporters-copy-ipa-text');

    if (copyBtn && ipaVal && copyText) {
      copyBtn.addEventListener('click', function() {
        var textToCopy = ipaVal.textContent.trim();
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(textToCopy).then(function() {
            showCopied();
          }).catch(function() {
            fallbackCopy(textToCopy);
          });
        } else {
          fallbackCopy(textToCopy);
        }
      });
    }

    function showCopied() {
      var original = copyText.textContent;
      copyText.textContent = 'تم النسخ بنجاح!';
      copyBtn.style.background = 'rgba(34, 197, 94, 0.25)';
      copyBtn.style.borderColor = '#22c55e';
      copyBtn.style.color = '#4ade80';

      setTimeout(function() {
        copyText.textContent = original;
        copyBtn.removeAttribute('style');
      }, 2500);
    }

    function fallbackCopy(text) {
      var textarea = document.createElement('textarea');
      textarea.value = text;
      textarea.style.position = 'fixed';
      textarea.style.opacity = '0';
      document.body.appendChild(textarea);
      textarea.select();
      try {
        document.execCommand('copy');
        showCopied();
      } catch (err) {
        console.error('Copy failed', err);
      }
      document.body.removeChild(textarea);
    }
  })();

  /* AJAX Form Submission to FormSubmit */
  (function() {
    var form = document.getElementById('supporter-confirm-form');
    var status = document.getElementById('supporter-form-status');
    var submitBtn = document.getElementById('supporter-submit-btn');
    var btnText = document.getElementById('submit-btn-text');

    if (form && status && submitBtn) {
      form.addEventListener('submit', function(e) {
        e.preventDefault();

        // Loading state
        submitBtn.disabled = true;
        var originalBtnHtml = btnText.innerHTML;
        btnText.innerHTML = 'جاري الإرسال والتسجيل...';
        status.style.display = 'none';
        status.className = 'status-alert';

        var formData = new FormData(form);

        fetch(form.action, {
          method: 'POST',
          body: formData,
          headers: {
            'Accept': 'application/json'
          }
        })
        .then(function(response) {
          if (response.ok) {
            return response.json();
          } else {
            throw new Error('Network error or server rejected');
          }
        })
        .then(function(data) {
          status.className = 'status-alert success';
          status.style.display = 'flex';
          status.innerHTML = '<div><strong>جزاك الله خيراً!</strong> تم إرسال بياناتك بنجاح. سنقوم بمطابقة التحويل في إنستاباي وإضافة اسمك ودعائك إلى لوحة الشرف قريباً إن شاء الله.</div>';
          form.reset();
        })
        .catch(function(error) {
          status.className = 'status-alert error';
          status.style.display = 'flex';
          status.innerHTML = '<div><strong>عذراً، حدث خطأ أثناء الإرسال!</strong> يُرجى التأكد من اتصال الإنترنت أو مراسلتي مباشرة عبر البريد: abdulrahmanmohamedfathi@gmail.com</div>';
        })
        .finally(function() {
          submitBtn.disabled = false;
          btnText.innerHTML = originalBtnHtml;
        });
      });
    }
  })();
</script>
