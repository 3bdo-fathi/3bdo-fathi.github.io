---
layout: page
icon: fas fa-award
order: 3
title: Thanks & Supporters
permalink: /thanks/
hide_stats: true
---

<style>
  /* Remove duplicate dynamic page title from layout */
  h1.dynamic-title {
    display: none !important;
  }

  .unified-thanks-wrap {
    max-width: 920px;
    margin: 0.5rem auto 3.5rem;
    font-size: 0.95rem;
    line-height: 1.7;
  }

  /* Universal SVG Vector Icons */
  .u-icon {
    width: 20px;
    height: 20px;
    fill: currentColor;
    display: inline-block;
    vertical-align: middle;
    flex-shrink: 0;
  }
  .u-icon-lg {
    width: 24px;
    height: 24px;
  }
  .u-icon-sm {
    width: 16px;
    height: 16px;
  }

  /* ── 1. Unified Hero Header ── */
  .unified-hero-card {
    position: relative;
    padding: 2.6rem 2.5rem 2.25rem;
    border-radius: 20px;
    background: #090d14;
    border: 1px solid rgba(168, 85, 247, 0.28);
    box-shadow: 0 12px 38px rgba(0, 0, 0, 0.65), 0 0 24px rgba(168, 85, 247, 0.08);
    margin-bottom: 2.75rem;
    overflow: hidden;
  }

  html[data-mode="light"] .unified-hero-card,
  html[data-bs-theme="light"] .unified-hero-card {
    background: #ffffff;
    border-color: #e9d5ff;
    box-shadow: 0 8px 28px rgba(120, 32, 108, 0.08);
  }

  .unified-hero-card::before {
    content: "";
    position: absolute;
    top: -90px;
    right: -90px;
    width: 260px;
    height: 260px;
    background: radial-gradient(circle, rgba(168, 85, 247, 0.18) 0%, transparent 70%);
    pointer-events: none;
  }

  .unified-hero-badge {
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

  html[data-mode="light"] .unified-hero-badge,
  html[data-bs-theme="light"] .unified-hero-badge {
    background: #f3e8ff;
    color: #78206c;
    border-color: #d8b4fe;
  }

  .unified-hero-title {
    font-size: 2.3rem;
    font-weight: 850;
    letter-spacing: -0.025em;
    color: #f0f6fc;
    margin-bottom: 0.35rem;
    line-height: 1.25;
  }

  html[data-mode="light"] .unified-hero-title,
  html[data-bs-theme="light"] .unified-hero-title {
    color: #0f172a !important;
  }

  .unified-hero-sub {
    font-size: 0.95rem;
    font-weight: 600;
    color: #a855f7;
    margin-bottom: 1.5rem;
    letter-spacing: 0.04em;
    text-transform: uppercase;
  }

  html[data-mode="light"] .unified-hero-sub,
  html[data-bs-theme="light"] .unified-hero-sub {
    color: #78206c;
  }

  .unified-manifesto-box {
    padding: 1.45rem 1.65rem;
    border-radius: 14px;
    background: rgba(255, 255, 255, 0.025);
    border: 1px solid rgba(255, 255, 255, 0.08);
    margin-bottom: 1.5rem;
  }

  html[data-mode="light"] .unified-manifesto-box,
  html[data-bs-theme="light"] .unified-manifesto-box {
    background: #faf5ff;
    border-color: #e9d5ff;
  }

  .unified-desc-en {
    font-size: 1rem;
    line-height: 1.75;
    color: #f1f5f9;
    margin: 0 0 0.85rem 0;
    font-weight: 500;
  }

  html[data-mode="light"] .unified-desc-en,
  html[data-bs-theme="light"] .unified-desc-en {
    color: #0f172a;
  }

  .unified-desc-ar {
    font-size: 0.95rem;
    line-height: 1.9;
    color: #cbd5e1;
    margin: 0;
    font-family: 'Cairo', 'Noto Sans Arabic', system-ui, sans-serif;
    text-align: right;
    direction: rtl;
    border-top: 1px solid rgba(255, 255, 255, 0.08);
    padding-top: 0.85rem;
  }

  html[data-mode="light"] .unified-desc-ar,
  html[data-bs-theme="light"] .unified-desc-ar {
    color: #475569;
    border-top-color: #e2e8f0;
  }

  /* Quick Navigation Jump Pills */
  .hero-nav-pills {
    display: flex;
    flex-wrap: wrap;
    gap: 0.75rem;
    padding-top: 1.15rem;
    border-top: 1px solid rgba(255, 255, 255, 0.08);
  }

  html[data-mode="light"] .hero-nav-pills,
  html[data-bs-theme="light"] .hero-nav-pills {
    border-top-color: #e2e8f0;
  }

  .hero-nav-pill-btn {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    padding: 0.55rem 1.2rem;
    border-radius: 9px;
    font-size: 0.86rem;
    font-weight: 650;
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid rgba(255, 255, 255, 0.12);
    color: #cbd5e1 !important;
    text-decoration: none !important;
    transition: all 0.18s ease;
  }

  .hero-nav-pill-btn:hover {
    background: rgba(168, 85, 247, 0.18);
    border-color: rgba(168, 85, 247, 0.4);
    color: #ffffff !important;
  }

  html[data-mode="light"] .hero-nav-pill-btn,
  html[data-bs-theme="light"] .hero-nav-pill-btn {
    background: #f1f5f9;
    border-color: #cbd5e1;
    color: #334155 !important;
  }

  html[data-mode="light"] .hero-nav-pill-btn:hover,
  html[data-bs-theme="light"] .hero-nav-pill-btn:hover {
    background: #f3e8ff;
    border-color: #d8b4fe;
    color: #78206c !important;
  }

  /* ── Section Dividers & Headings ── */
  .pillar-section-heading {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 1rem;
    margin: 3.25rem 0 1.5rem;
    padding-bottom: 0.85rem;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
  }

  html[data-mode="light"] .pillar-section-heading,
  html[data-bs-theme="light"] .pillar-section-heading {
    border-bottom-color: rgba(0, 0, 0, 0.08);
  }

  .pillar-heading-left {
    display: flex;
    align-items: center;
    gap: 0.85rem;
  }

  .pillar-icon-badge {
    width: 42px;
    height: 42px;
    border-radius: 12px;
    background: rgba(168, 85, 247, 0.12);
    border: 1px solid rgba(168, 85, 247, 0.3);
    color: #c084fc;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
  }

  html[data-mode="light"] .pillar-icon-badge,
  html[data-bs-theme="light"] .pillar-icon-badge {
    background: #f3e8ff;
    color: #78206c;
    border-color: #d8b4fe;
  }

  .pillar-title-text {
    font-size: 1.45rem;
    font-weight: 850;
    color: #f1f5f9;
    margin: 0;
    line-height: 1.25;
  }

  html[data-mode="light"] .pillar-title-text,
  html[data-bs-theme="light"] .pillar-title-text {
    color: #0f172a;
  }

  .pillar-sub-text {
    font-size: 0.82rem;
    color: #94a3b8;
    font-weight: 600;
    margin: 0;
    letter-spacing: 0.02em;
  }

  html[data-mode="light"] .pillar-sub-text,
  html[data-bs-theme="light"] .pillar-sub-text {
    color: #64748b;
  }

  /* ── 2. Track 1: Technical & Knowledge Contributors ── */
  .knowledge-grid {
    display: grid;
    grid-template-columns: 1fr;
    gap: 1.35rem;
  }

  .knowledge-card {
    padding: 1.6rem 1.75rem;
    border-radius: 14px;
    background: #0d1117;
    border: 1px solid rgba(255, 255, 255, 0.08);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
  }

  .knowledge-card:hover {
    transform: translateY(-2px);
    border-color: rgba(168, 85, 247, 0.35);
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.45);
  }

  html[data-mode="light"] .knowledge-card,
  html[data-bs-theme="light"] .knowledge-card {
    background: #ffffff;
    border-color: #e2e8f0;
    box-shadow: 0 4px 14px rgba(0, 0, 0, 0.04);
  }

  html[data-mode="light"] .knowledge-card:hover,
  html[data-bs-theme="light"] .knowledge-card:hover {
    border-color: #78206c;
    box-shadow: 0 8px 20px rgba(120, 32, 108, 0.1);
  }

  .knowledge-card-top {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 1rem;
    margin-bottom: 1rem;
  }

  .knowledge-profile {
    display: flex;
    align-items: center;
    gap: 0.85rem;
  }

  .knowledge-avatar-box {
    width: 44px;
    height: 44px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
  }

  .knowledge-name-col {
    display: flex;
    flex-direction: column;
  }

  .knowledge-name {
    font-size: 1.2rem;
    font-weight: 800;
    color: #f1f5f9;
    margin: 0;
    line-height: 1.3;
  }

  html[data-mode="light"] .knowledge-name,
  html[data-bs-theme="light"] .knowledge-name {
    color: #0f172a;
  }

  .knowledge-role-line {
    font-size: 0.82rem;
    color: #94a3b8;
    margin: 0;
  }

  .knowledge-role-line a {
    color: #38bdf8;
    text-decoration: none;
    font-weight: 600;
  }

  .knowledge-role-line a:hover {
    text-decoration: underline;
  }

  .knowledge-tier-pill {
    padding: 0.25rem 0.75rem;
    border-radius: 14px;
    font-size: 0.74rem;
    font-weight: 700;
    white-space: nowrap;
  }

  .knowledge-quote {
    font-size: 0.94rem;
    line-height: 1.75;
    color: #cbd5e1;
    margin: 0 0 1.25rem 0;
  }

  html[data-mode="light"] .knowledge-quote,
  html[data-bs-theme="light"] .knowledge-quote {
    color: #475569;
  }

  .knowledge-bottom-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 0.75rem;
    padding-top: 1rem;
    border-top: 1px solid rgba(255, 255, 255, 0.06);
  }

  html[data-mode="light"] .knowledge-bottom-row,
  html[data-bs-theme="light"] .knowledge-bottom-row {
    border-top-color: #f1f5f9;
  }

  .knowledge-tags-group {
    display: flex;
    flex-wrap: wrap;
    gap: 0.45rem;
  }

  .knowledge-tag {
    font-size: 0.74rem;
    padding: 0.15rem 0.55rem;
    border-radius: 6px;
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid rgba(255, 255, 255, 0.08);
    color: #94a3b8;
  }

  html[data-mode="light"] .knowledge-tag,
  html[data-bs-theme="light"] .knowledge-tag {
    background: #f8fafc;
    border-color: #e2e8f0;
    color: #64748b;
  }

  .knowledge-btn {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding: 0.45rem 0.95rem;
    border-radius: 8px;
    font-size: 0.82rem;
    font-weight: 700;
    background: rgba(168, 85, 247, 0.12);
    border: 1px solid rgba(168, 85, 247, 0.3);
    color: #c084fc !important;
    text-decoration: none !important;
    transition: all 0.18s ease;
    cursor: pointer;
  }

  .knowledge-btn:hover {
    background: rgba(168, 85, 247, 0.22);
    border-color: #c084fc;
    color: #ffffff !important;
  }

  html[data-mode="light"] .knowledge-btn,
  html[data-bs-theme="light"] .knowledge-btn {
    background: #f3e8ff;
    border-color: #d8b4fe;
    color: #78206c !important;
  }

  /* ── 3. Track 2: Financial & Lab Support ── */
  .covers-grid-4 {
    display: grid;
    grid-template-columns: 1fr;
    gap: 1.25rem;
    margin-bottom: 2rem;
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

  .cover-card-h-en {
    font-size: 1.05rem;
    font-weight: 750;
    color: #f1f5f9;
    margin: 0 0 0.2rem 0;
    line-height: 1.35;
  }

  html[data-mode="light"] .cover-card-h-en,
  html[data-bs-theme="light"] .cover-card-h-en {
    color: #0f172a;
  }

  .cover-card-h-sub {
    font-size: 0.76rem;
    font-weight: 650;
    color: #94a3b8;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    margin: 0 0 0.75rem 0;
  }

  html[data-mode="light"] .cover-card-h-sub,
  html[data-bs-theme="light"] .cover-card-h-sub {
    color: #64748b;
  }

  .cover-card-text {
    font-size: 0.88rem;
    line-height: 1.6;
    color: #cbd5e1;
    margin: 0;
  }

  html[data-mode="light"] .cover-card-text,
  html[data-bs-theme="light"] .cover-card-text {
    color: #475569;
  }

  /* Interactive InstaPay Hub */
  .instapay-hub-card {
    border-radius: 18px;
    background: linear-gradient(135deg, rgba(120, 32, 108, 0.16) 0%, rgba(30, 41, 59, 0.3) 100%);
    border: 1px solid rgba(168, 85, 247, 0.35);
    padding: 2.2rem 2.4rem;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.55);
    margin-bottom: 2.75rem;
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
  }

  .instapay-direct-btn:hover {
    background: #8b267d;
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(120, 32, 108, 0.55);
  }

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
    font-size: 0.88rem;
    font-weight: 700;
    color: #cbd5e1;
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
    line-height: 1.75;
    color: #cbd5e1;
    margin: 0;
  }

  html[data-mode="light"] .instapay-hub-note,
  html[data-bs-theme="light"] .instapay-hub-note {
    color: #475569;
  }

  /* Wall of Supporters Grid */
  .supporters-wall-grid {
    display: grid;
    grid-template-columns: 1fr;
    gap: 1.25rem;
    margin-bottom: 2.75rem;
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
  }

  html[data-mode="light"] .supporter-name,
  html[data-bs-theme="light"] .supporter-name {
    color: #0f172a;
  }

  .supporter-name-link {
    color: inherit;
    text-decoration: none;
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    transition: color 0.18s ease;
  }

  .supporter-name-link:hover {
    color: #c084fc;
    text-decoration: underline;
  }

  html[data-mode="light"] .supporter-name-link:hover,
  html[data-bs-theme="light"] .supporter-name-link:hover {
    color: #78206c;
  }

  .supporter-name-link .link-ext-icon {
    width: 13px;
    height: 13px;
    opacity: 0.65;
    transition: opacity 0.18s ease, transform 0.18s ease;
  }

  .supporter-name-link:hover .link-ext-icon {
    opacity: 1;
    transform: translate(1px, -1px);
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
    margin: 0 0 1.25rem 0;
    direction: rtl;
    text-align: right;
    font-family: 'Cairo', system-ui, sans-serif;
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

  /* ── 4. Supporter Confirmation Form ── */
  .confirm-form-card {
    border-radius: 18px;
    background: #090d14;
    border: 1px solid rgba(168, 85, 247, 0.28);
    padding: 2.4rem 2.4rem;
    box-shadow: 0 8px 30px rgba(0, 0, 0, 0.55);
    margin-bottom: 2.75rem;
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
  }

  html[data-mode="light"] .form-title,
  html[data-bs-theme="light"] .form-title {
    color: #0f172a;
  }

  .form-subtitle {
    font-size: 0.94rem;
    line-height: 1.75;
    color: #cbd5e1;
    margin-bottom: 1.75rem;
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
  }

  .privacy-reassurance svg {
    color: #22c55e;
  }

  .status-alert {
    padding: 1rem 1.35rem;
    border-radius: 11px;
    font-size: 0.92rem;
    line-height: 1.7;
    margin-top: 1.45rem;
    display: none;
    align-items: flex-start;
    gap: 0.75rem;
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

  /* ── 5. Modal for Suggesting Contributor ── */
  .suggest-modal-backdrop {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: rgba(0, 0, 0, 0.75);
    backdrop-filter: blur(4px);
    z-index: 1050;
    display: none;
    align-items: center;
    justify-content: center;
    padding: 1rem;
  }

  .suggest-modal-backdrop.active {
    display: flex;
  }

  .suggest-modal-card {
    position: relative;
    width: 100%;
    max-width: 520px;
    border-radius: 16px;
    background: #0d1117;
    border: 1px solid rgba(168, 85, 247, 0.3);
    padding: 2rem 2.2rem;
    box-shadow: 0 16px 40px rgba(0, 0, 0, 0.7);
  }

  html[data-mode="light"] .suggest-modal-card,
  html[data-bs-theme="light"] .suggest-modal-card {
    background: #ffffff;
    border-color: #cbd5e1;
    box-shadow: 0 12px 32px rgba(0, 0, 0, 0.12);
  }

  .modal-close-btn {
    position: absolute;
    top: 1.25rem;
    right: 1.25rem;
    background: transparent;
    border: none;
    font-size: 1.5rem;
    color: #94a3b8;
    cursor: pointer;
    line-height: 1;
    padding: 0.25rem;
  }

  .modal-close-btn:hover {
    color: #f1f5f9;
  }

  html[data-mode="light"] .modal-close-btn:hover {
    color: #0f172a;
  }

  .modal-title {
    font-size: 1.35rem;
    font-weight: 800;
    color: #f1f5f9;
    margin: 0 0 0.5rem 0;
  }

  html[data-mode="light"] .modal-title {
    color: #0f172a;
  }

  .modal-desc {
    font-size: 0.88rem;
    color: #94a3b8;
    line-height: 1.6;
    margin-bottom: 1.5rem;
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
    font-size: 0.88rem;
    color: #8b949e;
    margin: 0;
    line-height: 1.6;
  }
</style>

<div class="unified-thanks-wrap">

  <!-- 1. Unified Hero Header -->
  <header class="unified-hero-card">
    <div class="unified-hero-badge">
      <svg class="u-icon u-icon-sm" viewBox="0 0 24 24"><path d="M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z"/></svg>
      <span>Special Thanks &amp; Wall of Honor</span>
    </div>

    <h1 class="unified-hero-title">Special Thanks &amp; Dedicated Supporters</h1>
    <div class="unified-hero-sub">Honoring Technical Mentors, Security Researchers &amp; Lab Backers</div>

    <div class="unified-manifesto-box">
      <p class="unified-desc-en">
        This platform is built as an independent, ongoing technical effort dedicated for the sake of Allah to share authentic, hands-on Cybersecurity and Penetration Testing knowledge. Everything here is and will remain free for the global research community with zero paywalls or subscriptions. This page honors the mentors who shared their wisdom and the supporters who sustain our offensive infrastructure.
      </p>
      <div class="unified-desc-ar">
        المدونة قائمة بالكامل كجهد شخصي وتطوعي لوجه الله تعالى لنشر العلم النافع في الـ Cybersecurity والـ Penetration Testing مجاناً دون أي اشتراكات أو قيود. هذا القسم مخصص لرد الجميل لكل من ساهم في إثراء المحتوى أو دعم تكاليف الـ Servers والمعامل (صدقة جارية).
      </div>
    </div>

    <!-- Quick Navigation Jump Pills -->
    <div class="hero-nav-pills">
      <a href="#knowledge-contributors" class="hero-nav-pill-btn">
        <svg class="u-icon u-icon-sm" viewBox="0 0 24 24"><path d="M12 3L1 9l4 2.18v6L12 21l7-3.82v-6l2-1.09V17h2V9L12 3zm6.82 6L12 12.72 5.18 9 12 5.28 18.82 9zM17 15.99l-5 2.73-5-2.73v-3.72L12 15l5-2.73v3.72z"/></svg>
        <span>Knowledge &amp; Technical Contributors</span>
      </a>

      <a href="#financial-support" class="hero-nav-pill-btn">
        <svg class="u-icon u-icon-sm" viewBox="0 0 24 24"><path d="M21 18v1c0 1.1-.9 2-2 2H5c-1.11 0-2-.9-2-2V5c0-1.1.89-2 2-2h14c1.1 0 2 .9 2 2v1h-9c-1.11 0-2 .9-2 2v8c0 1.1.89 2 2 2h9zm-9-2h10V8H12v8zm4-2.5c-.83 0-1.5-.67-1.5-1.5s.67-1.5 1.5-1.5 1.5.67 1.5 1.5-.67 1.5-1.5 1.5z"/></svg>
        <span>Lab &amp; Infrastructure Support</span>
      </a>

      <a href="#supporter-confirm-card" class="hero-nav-pill-btn">
        <svg class="u-icon u-icon-sm" viewBox="0 0 24 24"><path d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z"/></svg>
        <span>Confirm InstaPay Support</span>
      </a>
    </div>
  </header>

  <!-- ── 2. Track 1: Knowledge & Technical Contributors ── -->
  <section id="knowledge-contributors" aria-label="Knowledge and Technical Contributors">
    <div class="pillar-section-heading">
      <div class="pillar-heading-left">
        <div class="pillar-icon-badge">
          <svg class="u-icon" viewBox="0 0 24 24"><path d="M12 3L1 9l4 2.18v6L12 21l7-3.82v-6l2-1.09V17h2V9L12 3zm6.82 6L12 12.72 5.18 9 12 5.28 18.82 9z"/></svg>
        </div>
        <div>
          <h2 class="pillar-title-text">Technical &amp; Knowledge Contributors</h2>
          <span class="pillar-sub-text">Mentorship, Research Dissections &amp; Technical Collaboration</span>
        </div>
      </div>

      <button type="button" class="knowledge-btn" id="open-suggest-modal-btn">
        <svg class="u-icon u-icon-sm" viewBox="0 0 24 24"><path d="M19 13h-6v6h-2v-6H5v-2h6V5h2v6h6v2z"/></svg>
        <span>Recommend a Contributor</span>
      </button>
    </div>

    <div class="knowledge-grid">
      <!-- 1. Tarek Mostafa (@0x7ORVS) -->
      <article class="knowledge-card">
        <div>
          <div class="knowledge-card-top">
            <div class="knowledge-profile">
              <div class="knowledge-avatar-box" style="background: rgba(168, 85, 247, 0.12); color: #c084fc; border: 1px solid rgba(168, 85, 247, 0.25);">
                <svg class="u-icon" viewBox="0 0 24 24"><path d="M12 1L3 5v6c0 5.55 3.84 10.74 9 12 5.16-1.26 9-6.45 9-12V5l-9-4zm-2 16l-4-4 1.41-1.41L10 14.17l6.59-6.59L18 9l-8 8z"/></svg>
              </div>
              <div class="knowledge-name-col">
                <h3 class="knowledge-name">Tarek Mostafa (@0x7ORVS)</h3>
                <p class="knowledge-role-line">
                  Malware Analyst &amp; Security Researcher &bull; <a href="https://7orvs.github.io/" target="_blank" rel="noopener noreferrer">0x70RVS Research Blog</a>
                </p>
              </div>
            </div>
            <span class="knowledge-tier-pill" style="background: rgba(168, 85, 247, 0.15); color: #c084fc; border: 1px solid rgba(168, 85, 247, 0.3);">
              Malware &amp; RE
            </span>
          </div>

          <p class="knowledge-quote">
            Deepest gratitude and special recognition for exceptional security research in Malware Analysis, Ransomware group dissections (NightSpire, Akira), and continuous dedication to elevating the offensive and Reverse Engineering community.
          </p>
        </div>

        <div class="knowledge-bottom-row">
          <div class="knowledge-tags-group">
            <span class="knowledge-tag">Malware Analysis</span>
            <span class="knowledge-tag">Ransomware</span>
            <span class="knowledge-tag">Reverse Engineering</span>
          </div>
          <a href="https://7orvs.github.io/" target="_blank" rel="noopener noreferrer" class="knowledge-btn">
            <span>Visit Research Blog</span>
            <svg class="u-icon u-icon-sm" viewBox="0 0 24 24"><path d="M19 19H5V5h7V3H5c-1.11 0-2 .9-2 2v14c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2v-7h-2v7zM14 3v2h3.59l-9.83 9.83 1.41 1.41L19 6.41V10h2V3h-7z"/></svg>
          </a>
        </div>
      </article>

      <!-- 2. Muhab Nasser (@Muhabzz) -->
      <article class="knowledge-card">
        <div>
          <div class="knowledge-card-top">
            <div class="knowledge-profile">
              <div class="knowledge-avatar-box" style="background: rgba(56, 189, 248, 0.12); color: #38bdf8; border: 1px solid rgba(56, 189, 248, 0.25);">
                <svg class="u-icon" viewBox="0 0 24 24"><path d="M12 2l-5.5 9h11zM12 22l5.5-9h-11z"/></svg>
              </div>
              <div class="knowledge-name-col">
                <h3 class="knowledge-name">Muhab Nasser (@Muhabzz)</h3>
                <p class="knowledge-role-line">
                  Security Researcher &bull; <a href="https://www.linkedin.com/in/mohabnasser/" target="_blank" rel="noopener noreferrer">LinkedIn</a> &bull; <a href="https://github.com/Muhabzz/CPTS-Arabic-Explanation" target="_blank" rel="noopener noreferrer">CPTS Arabic Explanation</a>
                </p>
              </div>
            </div>
            <span class="knowledge-tier-pill" style="background: rgba(56, 189, 248, 0.15); color: #38bdf8; border: 1px solid rgba(56, 189, 248, 0.3);">
              HTB CPTS
            </span>
          </div>

          <p class="knowledge-quote">
            Tremendous appreciation for building the comprehensive community guide for Hack The Box CPTS modules, breaking down complex Pivoting and Active Directory concepts, and inspiring hundreds of aspiring penetration testers.
          </p>
        </div>

        <div class="knowledge-bottom-row">
          <div class="knowledge-tags-group">
            <span class="knowledge-tag">CPTS Curriculum</span>
            <span class="knowledge-tag">Active Directory</span>
            <span class="knowledge-tag">Pivoting</span>
            <span class="knowledge-tag">Community Guide</span>
          </div>
          <a href="https://github.com/Muhabzz/CPTS-Arabic-Explanation" target="_blank" rel="noopener noreferrer" class="knowledge-btn">
            <span>View GitHub Guide</span>
            <svg class="u-icon u-icon-sm" viewBox="0 0 24 24"><path d="M19 19H5V5h7V3H5c-1.11 0-2 .9-2 2v14c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2v-7h-2v7zM14 3v2h3.59l-9.83 9.83 1.41 1.41L19 6.41V10h2V3h-7z"/></svg>
          </a>
        </div>
      </article>

      <!-- 3. Hossam Shady & Red Nexus Academy -->
      <article class="knowledge-card">
        <div>
          <div class="knowledge-card-top">
            <div class="knowledge-profile">
              <div class="knowledge-avatar-box" style="background: rgba(239, 68, 68, 0.12); color: #f87171; border: 1px solid rgba(239, 68, 68, 0.25);">
                <svg class="u-icon" viewBox="0 0 24 24"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm1 17.93c-3.95-.49-7-3.85-7-7.93 0-.62.08-1.21.21-1.79L9 15v1c0 1.1.9 2 2 2v1.93zm6.9-2.54c-.26-.81-1-1.39-1.9-1.39h-1v-3c0-.55-.45-1-1-1H8v-2h2c.55 0 1-.45 1-1V7h2c1.1 0 2-.9 2-2v-.41c2.93 1.19 5 4.06 5 7.41 0 2.08-.8 3.97-2.1 5.39z"/></svg>
              </div>
              <div class="knowledge-name-col">
                <h3 class="knowledge-name">Hossam Shady &bull; Red Nexus Academy</h3>
                <p class="knowledge-role-line">
                  Founder, <a href="https://rednexus.academy/" target="_blank" rel="noopener noreferrer">Red Nexus Academy</a> &bull; <a href="https://www.linkedin.com/in/hossam-shady-123330193/" target="_blank" rel="noopener noreferrer">LinkedIn Profile</a>
                </p>
              </div>
            </div>
            <span class="knowledge-tier-pill" style="background: rgba(239, 68, 68, 0.15); color: #f87171; border: 1px solid rgba(239, 68, 68, 0.3);">
              Methodology &amp; Web
            </span>
          </div>

          <p class="knowledge-quote">
            Deep gratitude to <strong>Hossam Shady</strong> and <strong>Red Nexus Academy</strong> for architecting and publishing the modular 8-phase interactive Bug Bounty and Web Pentest Methodology, empowering ethical hackers with structured reconnaissance and vulnerability validation workflows.
          </p>
        </div>

        <div class="knowledge-bottom-row">
          <div class="knowledge-tags-group">
            <span class="knowledge-tag">Hossam Shady</span>
            <span class="knowledge-tag">Bug Bounty</span>
            <span class="knowledge-tag">Web Methodology</span>
            <span class="knowledge-tag">Red Nexus</span>
          </div>
          <div style="display: flex; gap: 0.5rem; flex-wrap: wrap;">
            <a href="https://www.linkedin.com/in/hossam-shady-123330193/" target="_blank" rel="noopener noreferrer" class="knowledge-btn" style="background: rgba(10, 102, 194, 0.15); color: #38bdf8; border-color: rgba(10, 102, 194, 0.35);">
              <span>Hossam Shady</span>
            </a>
            <a href="https://rednexus.academy/ar/methodology" target="_blank" rel="noopener noreferrer" class="knowledge-btn">
              <span>View Methodology</span>
              <svg class="u-icon u-icon-sm" viewBox="0 0 24 24"><path d="M19 19H5V5h7V3H5c-1.11 0-2 .9-2 2v14c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2v-7h-2v7zM14 3v2h3.59l-9.83 9.83 1.41 1.41L19 6.41V10h2V3h-7z"/></svg>
            </a>
          </div>
        </div>
      </article>

      <!-- 4. Mohamed Matter (@Matter0x00) -->
      <article class="knowledge-card">
        <div>
          <div class="knowledge-card-top">
            <div class="knowledge-profile">
              <div class="knowledge-avatar-box" style="background: rgba(16, 185, 129, 0.12); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.25);">
                <svg class="u-icon" viewBox="0 0 24 24"><path d="M12 4C7.31 4 3.07 5.9 0 8.98L12 21 24 8.98C20.93 5.9 16.69 4 12 4zm0 3.5c3.5 0 6.67 1.41 8.98 3.7L12 18.2 3.02 11.2C5.33 8.91 8.5 7.5 12 7.5z"/></svg>
              </div>
              <div class="knowledge-name-col">
                <h3 class="knowledge-name">Mohamed Matter (@Matter0x00)</h3>
                <p class="knowledge-role-line">
                  Security Researcher &bull; <a href="https://github.com/Matter0x00/AWESOME-Wifi-Pentest" target="_blank" rel="noopener noreferrer">AWESOME-Wifi-Pentest</a>
                </p>
              </div>
            </div>
            <span class="knowledge-tier-pill" style="background: rgba(16, 185, 129, 0.15); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.3);">
              Wireless PenTest
            </span>
          </div>

          <p class="knowledge-quote">
            Sincere appreciation and recognition for authoring <strong>Awesome Wi-Fi Pentest (Wireless PenTest Notes - The Attacker's Playbook)</strong>, an invaluable, highly structured offensive field reference breaking down 802.11 standards, WPA3 security, 802.1X enterprise audits, and practical red-team wireless tradecraft.
          </p>
        </div>

        <div class="knowledge-bottom-row">
          <div class="knowledge-tags-group">
            <span class="knowledge-tag">Wireless PenTest</span>
            <span class="knowledge-tag">Wi-Fi Security</span>
            <span class="knowledge-tag">WPA3</span>
            <span class="knowledge-tag">802.1X</span>
            <span class="knowledge-tag">Attacker Playbook</span>
          </div>
          <a href="https://github.com/Matter0x00/AWESOME-Wifi-Pentest" target="_blank" rel="noopener noreferrer" class="knowledge-btn">
            <span>View GitHub Notes</span>
            <svg class="u-icon u-icon-sm" viewBox="0 0 24 24"><path d="M19 19H5V5h7V3H5c-1.11 0-2 .9-2 2v14c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2v-7h-2v7zM14 3v2h3.59l-9.83 9.83 1.41 1.41L19 6.41V10h2V3h-7z"/></svg>
          </a>
        </div>
      </article>
    </div>
  </section>

  <!-- ── 3. Track 2: Financial & Lab Support ── -->
  <section id="financial-support" aria-label="Financial and Lab Infrastructure Support">
    <div class="pillar-section-heading">
      <div class="pillar-heading-left">
        <div class="pillar-icon-badge">
          <svg class="u-icon" viewBox="0 0 24 24"><path d="M21 18v1c0 1.1-.9 2-2 2H5c-1.11 0-2-.9-2-2V5c0-1.1.89-2 2-2h14c1.1 0 2 .9 2 2v1h-9c-1.11 0-2 .9-2 2v8c0 1.1.89 2 2 2h9zm-9-2h10V8H12v8zm4-2.5c-.83 0-1.5-.67-1.5-1.5s.67-1.5 1.5-1.5 1.5.67 1.5 1.5-.67 1.5-1.5 1.5z"/></svg>
        </div>
        <div>
          <h2 class="pillar-title-text">Lab &amp; Infrastructure Support</h2>
          <span class="pillar-sub-text">Servers, Cloud VPS, HTB ProLabs &amp; Continuous Upkeep</span>
        </div>
      </div>

      <a href="#supporter-confirm-card" class="hero-nav-pill-btn">
        <svg class="u-icon u-icon-sm" viewBox="0 0 24 24"><path d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z"/></svg>
        <span>Confirm Support</span>
      </a>
    </div>

    <!-- 4-Card What Support Covers Grid -->
    <div class="covers-grid-4">
      <!-- Card 1: Servers -->
      <div class="cover-box-card">
        <div class="cover-card-icon-wrap">
          <svg class="u-icon u-icon-lg" viewBox="0 0 24 24"><path d="M4 3h16c.55 0 1 .45 1 1v4c0 .55-.45 1-1 1H4c-.55 0-1-.45-1-1V4c0-.55.45-1 1-1zm1 3h2v1H5V6zm4 0h2v1H9V6zm10 0h-2v1h2V6zM4 10h16c.55 0 1 .45 1 1v4c0 .55-.45 1-1 1H4c-.55 0-1-.45-1-1v-4c0-.55.45-1 1-1zm1 3h2v1H5v-1zm4 0h2v1H9v-1zm10 0h-2v1h2v-1zM4 17h16c.55 0 1 .45 1 1v4c0 .55-.45 1-1 1H4c-.55 0-1-.45-1-1v-4c0-.55.45-1 1-1zm1 3h2v1H5v-1zm4 0h2v1H9v-1zm10 0h-2v1h2v-1z"/></svg>
        </div>
        <div class="cover-card-h-en">Servers &amp; Hosting</div>
        <div class="cover-card-h-sub">Domain, CDN &amp; High Availability</div>
        <p class="cover-card-text">Annual server hosting, domain reservation, and global CDN caching to ensure ultra-fast content delivery.</p>
      </div>

      <!-- Card 2: Cloud VPS -->
      <div class="cover-box-card">
        <div class="cover-card-icon-wrap">
          <svg class="u-icon u-icon-lg" viewBox="0 0 24 24"><path d="M19.35 10.04C18.67 6.59 15.64 4 12 4 9.11 4 6.6 5.64 5.35 8.04 2.34 8.36 0 10.91 0 14c0 3.31 2.69 6 6 6h13c2.76 0 5-2.24 5-5 0-2.64-2.05-4.78-4.65-4.96zM10 17l-4-4 1.41-1.41L10 14.17l6.59-6.59L18 9l-8 8z"/></svg>
        </div>
        <div class="cover-card-h-en">Cloud VPS &amp; Labs</div>
        <div class="cover-card-h-sub">Exploit Testing &amp; Simulations</div>
        <p class="cover-card-text">Dedicated cloud instances for live vulnerability simulations, automated fuzzing, and isolated malware lab environments.</p>
      </div>

      <!-- Card 3: HTB ProLabs -->
      <div class="cover-box-card">
        <div class="cover-card-icon-wrap">
          <svg class="u-icon u-icon-lg" viewBox="0 0 24 24"><path d="M12 1L3 5v6c0 5.55 3.84 10.74 9 12 5.16-1.26 9-6.45 9-12V5l-9-4zm-2 16l-4-4 1.41-1.41L10 14.17l6.59-6.59L18 9l-8 8z"/></svg>
        </div>
        <div class="cover-card-h-en">HTB ProLabs &amp; Exams</div>
        <div class="cover-card-h-sub">Advanced Offensive Labs</div>
        <p class="cover-card-text">Renewing professional platform subscriptions (Hack The Box ProLabs, specialized red-team tiers) for comprehensive walkthroughs.</p>
      </div>

      <!-- Card 4: Upkeep -->
      <div class="cover-box-card">
        <div class="cover-card-icon-wrap">
          <svg class="u-icon u-icon-lg" viewBox="0 0 24 24"><path d="M22.7 19l-9.1-9.1c.9-2.3.4-5-1.5-6.9-2-2-5-2.4-7.4-1.3L9 6 6 9 1.6 4.7C.4 7.1.9 10.1 2.9 12.1c1.9 1.9 4.6 2.4 6.9 1.5l9.1 9.1c.4.4 1 .4 1.4 0l2.3-2.3c.5-.4.5-1.1.1-1.4z"/></svg>
        </div>
        <div class="cover-card-h-en">Continuous Upkeep</div>
        <div class="cover-card-h-sub">Tooling &amp; Article Updates</div>
        <p class="cover-card-text">Regular research updates, CVE intelligence feeds, and automated scripts engineered to support students and offensive researchers.</p>
      </div>
    </div>

    <!-- Interactive InstaPay Transfer Hub -->
    <div class="instapay-hub-card">
      <div class="instapay-hub-top">
        <div class="instapay-brand-col">
          <div class="instapay-logo-badge">
            <svg class="u-icon u-icon-lg" viewBox="0 0 24 24"><path d="M21 18v1c0 1.1-.9 2-2 2H5c-1.11 0-2-.9-2-2V5c0-1.1.89-2 2-2h14c1.1 0 2 .9 2 2v1h-9c-1.11 0-2 .9-2 2v8c0 1.1.89 2 2 2h9zm-9-2h10V8H12v8zm4-2.5c-.83 0-1.5-.67-1.5-1.5s.67-1.5 1.5-1.5 1.5.67 1.5 1.5-.67 1.5-1.5 1.5z"/></svg>
          </div>
          <div>
            <h3 class="instapay-brand-title">Support via InstaPay</h3>
            <span class="instapay-brand-sub">Instant Payment Network (Egypt &bull; IPN)</span>
          </div>
        </div>

        <a href="https://ipn.eg/S/abduuulrahmanmhamed/instapay/3MSMqx" target="_blank" rel="noopener noreferrer" class="instapay-direct-btn">
          <svg class="u-icon u-icon-sm" viewBox="0 0 24 24"><path d="M19 19H5V5h7V3H5c-1.11 0-2 .9-2 2v14c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2v-7h-2v7zM14 3v2h3.59l-9.83 9.83 1.41 1.41L19 6.41V10h2V3h-7z"/></svg>
          <span>Pay via InstaPay App Link</span>
        </a>
      </div>

      <!-- 1-Click Copy Box -->
      <div class="ipa-copy-container">
        <div class="ipa-info-group">
          <span class="ipa-label">InstaPay Address (IPA):</span>
          <code class="ipa-code" id="supporters-ipa-val">abduuulrahmanmhamed@instapay</code>
        </div>
        <button type="button" class="ipa-copy-action-btn" id="supporters-copy-ipa-btn" title="Click to copy IPA address">
          <svg class="u-icon u-icon-sm" viewBox="0 0 24 24"><path d="M16 1H4c-1.1 0-2 .9-2 2v14h2V3h12V1zm3 4H8c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h11c1.1 0 2-.9 2-2V7c0-1.1-.9-2-2-2zm0 16H8V7h11v14z"/></svg>
          <span id="supporters-copy-ipa-text">Copy IPA</span>
        </button>
      </div>

      <p class="instapay-hub-note">
        You can contribute directly by opening the app link on your mobile, or sending via your banking app to the IPA address above. After completing your transfer, please register your details via the form below so we can verify the transaction and honor your name or prayer on the Wall of Honor.
      </p>
    </div>

    <!-- Wall of Supporters -->
    <h3 class="pillar-title-text" style="font-size: 1.25rem; margin-bottom: 1.15rem; display: flex; align-items: center; gap: 0.5rem;">
      <svg class="u-icon" viewBox="0 0 24 24" style="color: #f59e0b;"><path d="M12 17.27L18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z"/></svg>
      <span>Supporters &amp; Wall of Honor</span>
    </h3>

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
                      <svg class="u-icon" viewBox="0 0 24 24"><path d="M12 1L3 5v6c0 5.55 3.84 10.74 9 12 5.16-1.26 9-6.45 9-12V5l-9-4zm-2 16l-4-4 1.41-1.41L10 14.17l6.59-6.59L18 9l-8 8z"/></svg>
                    {% else %}
                      <svg class="u-icon" viewBox="0 0 24 24"><path d="M12 12c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm0 2c-2.67 0-8 1.34-8 4v2h16v-2c0-2.66-5.33-4-8-4z"/></svg>
                    {% endif %}
                  </div>
                  <div class="supporter-name-col">
                    <h4 class="supporter-name">
                      {% if s.link %}
                        <a href="{{ s.link }}" target="_blank" rel="noopener noreferrer" class="supporter-name-link" title="{{ s.name }} Profile">
                          <span>{{ s.name }}</span>
                          <svg class="u-icon link-ext-icon" viewBox="0 0 24 24"><path d="M19 19H5V5h7V3H5c-1.11 0-2 .9-2 2v14c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2v-7h-2v7zM14 3v2h3.59l-9.83 9.83 1.41 1.41L19 6.41V10h2V3h-7z"/></svg>
                        </a>
                      {% else %}
                        {{ s.name }}
                      {% endif %}
                    </h4>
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
                <svg class="u-icon u-icon-sm" viewBox="0 0 24 24"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-2 15l-5-5 1.41-1.41L10 14.17l7.59-7.59L19 8l-9 9z"/></svg>
                <span>Verified</span>
              </span>
            </div>
          </div>
        {% endfor %}
      {% endif %}
    </div>

    <!-- 4. Interactive Supporter Confirmation Form -->
    <div class="confirm-form-card" id="supporter-confirm-card">
      <div class="form-header-badge">
        <svg class="u-icon u-icon-sm" viewBox="0 0 24 24"><path d="M12 1L3 5v6c0 5.55 3.84 10.74 9 12 5.16-1.26 9-6.45 9-12V5l-9-4zm-2 16l-4-4 1.41-1.41L10 14.17l6.59-6.59L18 9l-8 8z"/></svg>
        <span>Supporter Recognition &amp; Verification</span>
      </div>

      <h3 class="form-title">
        <svg class="u-icon" viewBox="0 0 24 24" style="color: #c084fc;"><path d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z"/></svg>
        <span>Confirm Contribution &amp; Join Wall of Honor</span>
      </h3>

      <p class="form-subtitle">
        If you transferred via InstaPay, please provide your InstaPay IPA username or mobile phone number so we can verify the transaction against our incoming records. You can always choose to be listed publicly or anonymously as <strong>Anonymous Benefactor (فاعل خير)</strong>.
      </p>

      <form id="supporter-confirm-form" action="https://formsubmit.co/ajax/abdulrahmanmohamedfathi@gmail.com" method="POST">
        <input type="hidden" name="_captcha" value="false">
        <input type="hidden" name="_template" value="table">
        <input type="hidden" name="_subject" value="[0x3bdo Blog] New Supporter Confirmation (InstaPay)">
        <input type="text" name="_honey" style="display:none">

        <div class="form-row-2">
          <!-- Supporter Name -->
          <div class="form-field">
            <label class="form-label" for="supporter-name-input">
              <span>Name / Public Alias</span>
              <span class="form-label-hint">Display name on Wall of Honor</span>
            </label>
            <input type="text" id="supporter-name-input" name="supporter_name" class="form-input" placeholder="e.g. Muhab Nasser or Anonymous Benefactor" required>
          </div>

          <!-- InstaPay Username or Mobile Number (Required) -->
          <div class="form-field">
            <label class="form-label" for="supporter-instapay-input">
              <span>InstaPay Username (IPA) or Phone *</span>
              <span class="form-label-hint">Required to match transfer in app</span>
            </label>
            <input type="text" id="supporter-instapay-input" name="instapay_ipa_or_phone" class="form-input" placeholder="e.g. username@instapay or 010xxxxxxxx" required>
          </div>
        </div>

        <div class="form-row-2">
          <!-- Visibility Preference -->
          <div class="form-field">
            <label class="form-label" for="visibility-preference-select">
              <span>Wall of Honor Visibility</span>
              <span class="form-label-hint">Your privacy is respected</span>
            </label>
            <select id="visibility-preference-select" name="visibility_preference" class="form-select">
              <option value="public_name" selected>Display my public name / alias</option>
              <option value="anonymous">Display as "Anonymous Benefactor" (فاعل خير)</option>
              <option value="private">Private support (do not list on Wall of Honor)</option>
            </select>
          </div>

          <!-- Contact Method -->
          <div class="form-field">
            <label class="form-label" for="supporter-contact-input">
              <span>Contact Method</span>
              <span class="form-label-hint">Email or LinkedIn / Telegram handle</span>
            </label>
            <input type="text" id="supporter-contact-input" name="supporter_contact" class="form-input" placeholder="example@email.com or @handle" required>
          </div>
        </div>

        <!-- Transaction Reference / Date -->
        <div class="form-field">
          <label class="form-label" for="transfer-ref-input">
            <span>Transaction Reference ID or Time (Optional)</span>
            <span class="form-label-hint">Reference ID or approximate transfer timestamp</span>
          </label>
          <input type="text" id="transfer-ref-input" name="transfer_reference" class="form-input" placeholder="e.g. Ref #12345678 or Nov 18, 2026 at 4:00 PM">
        </div>

        <!-- Message / Prayer Note -->
        <div class="form-field">
          <label class="form-label" for="supporter-note-input">
            <span>Message, Feedback or Prayer Note (Optional)</span>
            <span class="form-label-hint">Displayed alongside your entry</span>
          </label>
          <textarea id="supporter-note-input" name="supporter_note" class="form-textarea" placeholder="Write a message, feedback, or prayer to be displayed alongside your name..."></textarea>
        </div>

        <!-- Actions -->
        <div class="form-actions">
          <button type="submit" class="submit-btn" id="supporter-submit-btn">
            <svg class="u-icon u-icon-sm" viewBox="0 0 24 24"><path d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z"/></svg>
            <span id="submit-btn-text">Submit Confirmation</span>
          </button>

          <span class="privacy-reassurance">
            <svg class="u-icon u-icon-sm" viewBox="0 0 24 24"><path d="M12 1L3 5v6c0 5.55 3.84 10.74 9 12 5.16-1.26 9-6.45 9-12V5l-9-4zm-2 16l-4-4 1.41-1.41L10 14.17l6.59-6.59L18 9l-8 8z"/></svg>
            <span>Your data is confidential. We never disclose financial records.</span>
          </span>
        </div>

        <!-- Feedback Alert -->
        <div id="supporter-form-status" class="status-alert" role="alert"></div>
      </form>
    </div>
  </section>

  <!-- ── 5. Suggest Contributor / Resource Modal ── -->
  <div id="suggest-modal-backdrop" class="suggest-modal-backdrop">
    <div class="suggest-modal-card">
      <button type="button" class="modal-close-btn" id="close-suggest-modal-btn" aria-label="Close modal">&times;</button>
      
      <h3 class="modal-title">Recommend a Contributor or Technical Resource</h3>
      <p class="modal-desc">
        Know a standout research blog, offensive tool, cheatsheet, or peer who deserves recognition? Submit their details below; it will be emailed directly to me and reviewed for addition to the Wall of Honor.
      </p>

      <form id="suggest-resource-form" action="https://formsubmit.co/ajax/abdulrahmanmohamedfathi@gmail.com" method="POST">
        <input type="hidden" name="_subject" value="New Technical Contributor Recommendation for 0x3bdo Blog">
        <input type="hidden" name="_captcha" value="false">
        <input type="hidden" name="_template" value="table">
        <input type="text" name="_honey" style="display:none">

        <div class="form-field">
          <label class="form-label" for="s-name">Your Name / Handle *</label>
          <input type="text" id="s-name" name="submitted_by" class="form-input" placeholder="e.g. 0xHacker or Anonymous" required>
        </div>

        <div class="form-field">
          <label class="form-label" for="s-title">Researcher or Resource Name *</label>
          <input type="text" id="s-title" name="resource_title" class="form-input" placeholder="e.g. Frida Scripts Vault / Researcher Name" required>
        </div>

        <div class="form-field">
          <label class="form-label" for="s-url">Link / URL *</label>
          <input type="url" id="s-url" name="resource_url" class="form-input" placeholder="https://github.com/... or https://..." required>
        </div>

        <div class="form-field">
          <label class="form-label" for="s-notes">Notes / Why they should be recognized</label>
          <textarea id="s-notes" name="notes" class="form-textarea" placeholder="Brief context on their work or research impact..."></textarea>
        </div>

        <div class="form-actions">
          <button type="submit" class="submit-btn" id="suggest-submit-btn">
            <svg class="u-icon u-icon-sm" viewBox="0 0 24 24"><path d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z"/></svg>
            <span id="suggest-btn-text">Submit Recommendation</span>
          </button>
        </div>

        <div id="suggest-form-status" class="status-alert" role="alert"></div>
      </form>
    </div>
  </div>

  <!-- ── 6. Dedication & Dua Footer ── -->
  <div class="supporters-dedication">
    <div class="ar-dua">
      اللهم اجعل هذا العمل علماً نافعاً وصدقة جارية لكل من ساهم ودعم وتعلّم ونشر، واكتب لنا به الأجر والقبول في الدنيا والآخرة.
    </div>
    <p class="en-dua">
      "When a person dies, all their deeds end except three: an ongoing charity, beneficial knowledge, or a righteous child who prays for them." (Prophetic Tradition)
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
      copyText.textContent = 'Copied!';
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

  /* Supporter Confirmation AJAX Form */
  (function() {
    var form = document.getElementById('supporter-confirm-form');
    var status = document.getElementById('supporter-form-status');
    var submitBtn = document.getElementById('supporter-submit-btn');
    var btnText = document.getElementById('submit-btn-text');

    if (form && status && submitBtn) {
      form.addEventListener('submit', function(e) {
        e.preventDefault();

        submitBtn.disabled = true;
        var originalBtnHtml = btnText.innerHTML;
        btnText.innerHTML = 'Sending Confirmation...';
        status.style.display = 'none';
        status.className = 'status-alert';

        var formData = new FormData(form);

        fetch(form.action, {
          method: 'POST',
          body: formData,
          headers: { 'Accept': 'application/json' }
        })
        .then(function(response) {
          if (response.ok) return response.json();
          throw new Error('Network error');
        })
        .then(function() {
          status.className = 'status-alert success';
          status.style.display = 'flex';
          status.innerHTML = '<div><strong>Thank you! جزاك الله خيراً</strong> Your confirmation was received successfully. We will verify the InstaPay transaction and update the Wall of Honor soon.</div>';
          form.reset();
        })
        .catch(function() {
          status.className = 'status-alert error';
          status.style.display = 'flex';
          status.innerHTML = '<div><strong>Submission Error:</strong> Unable to deliver confirmation. Please verify your connection or email me directly at: abdulrahmanmohamedfathi@gmail.com</div>';
        })
        .finally(function() {
          submitBtn.disabled = false;
          btnText.innerHTML = originalBtnHtml;
        });
      });
    }
  })();

  /* Suggest Contributor Modal Logic */
  (function() {
    var modal = document.getElementById('suggest-modal-backdrop');
    var openBtn = document.getElementById('open-suggest-modal-btn');
    var closeBtn = document.getElementById('close-suggest-modal-btn');
    var form = document.getElementById('suggest-resource-form');
    var status = document.getElementById('suggest-form-status');
    var submitBtn = document.getElementById('suggest-submit-btn');
    var btnText = document.getElementById('suggest-btn-text');

    if (openBtn && modal) {
      openBtn.addEventListener('click', function() {
        modal.classList.add('active');
      });
    }

    if (closeBtn && modal) {
      closeBtn.addEventListener('click', function() {
        modal.classList.remove('active');
      });
    }

    if (modal) {
      modal.addEventListener('click', function(e) {
        if (e.target === modal) {
          modal.classList.remove('active');
        }
      });
    }

    if (form && status && submitBtn) {
      form.addEventListener('submit', function(e) {
        e.preventDefault();

        submitBtn.disabled = true;
        var originalBtnHtml = btnText.innerHTML;
        btnText.innerHTML = 'Submitting Recommendation...';
        status.style.display = 'none';

        var formData = new FormData(form);

        fetch(form.action, {
          method: 'POST',
          body: formData,
          headers: { 'Accept': 'application/json' }
        })
        .then(function(res) {
          if (res.ok) return res.json();
          throw new Error('Failed');
        })
        .then(function() {
          status.className = 'status-alert success';
          status.style.display = 'flex';
          status.innerHTML = '<div><strong>Thank you!</strong> Your recommendation was received and will be reviewed for the Wall of Honor.</div>';
          form.reset();
          setTimeout(function() {
            modal.classList.remove('active');
            status.style.display = 'none';
          }, 3000);
        })
        .catch(function() {
          status.className = 'status-alert error';
          status.style.display = 'flex';
          status.innerHTML = '<div><strong>Error:</strong> Unable to send recommendation. Please try again later.</div>';
        })
        .finally(function() {
          submitBtn.disabled = false;
          btnText.innerHTML = originalBtnHtml;
        });
      });
    }
  })();
</script>
