---
layout: page
icon: fas fa-award
order: 3
title: Thanks & Supporters
permalink: /thanks/
hide_stats: true
---

<style>
  /* ── Reset & Typography ── */
  h1.dynamic-title {
    display: none !important;
  }

  .cyber-thanks-container {
    max-width: 900px;
    margin: 0 auto 4rem;
    font-size: 0.94rem;
    line-height: 1.7;
    color: var(--text-color, #e2e8f0);
  }

  /* Universal Vector SVG Icons */
  .c-icon {
    width: 18px;
    height: 18px;
    fill: currentColor;
    display: inline-block;
    vertical-align: middle;
    flex-shrink: 0;
  }
  .c-icon-sm {
    width: 15px;
    height: 15px;
  }
  .c-icon-lg {
    width: 22px;
    height: 22px;
  }

  /* ── 1. Minimalist Page Header (Zero Box Fatigue) ── */
  .thanks-header {
    margin-bottom: 2.75rem;
    padding-bottom: 2rem;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
  }

  html[data-mode="light"] .thanks-header,
  html[data-bs-theme="light"] .thanks-header {
    border-bottom-color: rgba(0, 0, 0, 0.08);
  }

  .thanks-header-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    font-size: 0.72rem;
    font-weight: 800;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #c084fc;
    margin-bottom: 0.85rem;
  }

  html[data-mode="light"] .thanks-header-badge,
  html[data-bs-theme="light"] .thanks-header-badge {
    color: #78206c;
  }

  .thanks-pulse-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #c084fc;
    box-shadow: 0 0 10px rgba(192, 132, 252, 0.8);
  }

  html[data-mode="light"] .thanks-pulse-dot,
  html[data-bs-theme="light"] .thanks-pulse-dot {
    background: #78206c;
    box-shadow: 0 0 8px rgba(120, 32, 108, 0.4);
  }

  .thanks-page-title {
    font-size: 2.25rem;
    font-weight: 850;
    line-height: 1.18;
    color: #f8fafc;
    margin: 0 0 0.65rem 0;
    letter-spacing: -0.03em;
  }

  html[data-mode="light"] .thanks-page-title,
  html[data-bs-theme="light"] .thanks-page-title {
    color: #0f172a;
  }

  .thanks-page-subtitle {
    font-size: 1.05rem;
    color: #94a3b8;
    font-weight: 500;
    margin: 0 0 1.65rem 0;
    line-height: 1.5;
  }

  html[data-mode="light"] .thanks-page-subtitle,
  html[data-bs-theme="light"] .thanks-page-subtitle {
    color: #64748b;
  }

  /* Seamless Manifesto Typography (No Nested Card) */
  .thanks-intro-text-en {
    font-size: 0.95rem;
    line-height: 1.8;
    color: #cbd5e1;
    margin-bottom: 1.25rem;
  }

  html[data-mode="light"] .thanks-intro-text-en,
  html[data-bs-theme="light"] .thanks-intro-text-en {
    color: #334155;
  }

  .thanks-intro-text-ar {
    direction: rtl;
    text-align: right;
    font-family: 'Cairo', 'Noto Sans Arabic', system-ui, sans-serif;
    font-size: 0.98rem;
    line-height: 2;
    color: #94a3b8;
    padding-top: 1.15rem;
    border-top: 1px dashed rgba(255, 255, 255, 0.08);
    margin-bottom: 1.65rem;
  }

  html[data-mode="light"] .thanks-intro-text-ar,
  html[data-bs-theme="light"] .thanks-intro-text-ar {
    color: #475569;
    border-top-color: rgba(0, 0, 0, 0.08);
  }

  /* Minimal Quick Jump Tabs */
  .thanks-nav-bar {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
  }

  .thanks-nav-item {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding: 0.42rem 0.85rem;
    border-radius: 8px;
    font-size: 0.8rem;
    font-weight: 700;
    background: rgba(255, 255, 255, 0.035);
    border: 1px solid rgba(255, 255, 255, 0.08);
    color: #94a3b8 !important;
    text-decoration: none !important;
    transition: all 0.18s ease;
  }

  .thanks-nav-item:hover {
    background: rgba(168, 85, 247, 0.12);
    border-color: rgba(168, 85, 247, 0.35);
    color: #c084fc !important;
  }

  html[data-mode="light"] .thanks-nav-item,
  html[data-bs-theme="light"] .thanks-nav-item {
    background: #f1f5f9;
    border-color: #cbd5e1;
    color: #475569 !important;
  }

  html[data-mode="light"] .thanks-nav-item:hover,
  html[data-bs-theme="light"] .thanks-nav-item:hover {
    background: #f3e8ff;
    border-color: #d8b4fe;
    color: #78206c !important;
  }

  /* ── 2. Minimal Section Headings ── */
  .section-anchor-block {
    margin: 3.5rem 0 1.5rem 0;
  }

  .section-header-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 1rem;
    margin-bottom: 0.5rem;
  }

  .section-tag-num {
    font-family: var(--font-family-monospace, monospace);
    font-size: 0.72rem;
    font-weight: 850;
    letter-spacing: 0.06em;
    color: #c084fc;
    background: rgba(168, 85, 247, 0.1);
    border: 1px solid rgba(168, 85, 247, 0.25);
    padding: 0.15rem 0.5rem;
    border-radius: 6px;
    display: inline-block;
    margin-bottom: 0.4rem;
  }

  html[data-mode="light"] .section-tag-num,
  html[data-bs-theme="light"] .section-tag-num {
    background: #f3e8ff;
    color: #78206c;
    border-color: #d8b4fe;
  }

  .section-main-heading {
    font-size: 1.45rem;
    font-weight: 850;
    color: #f1f5f9;
    margin: 0;
    letter-spacing: -0.02em;
    line-height: 1.25;
  }

  html[data-mode="light"] .section-main-heading,
  html[data-bs-theme="light"] .section-main-heading {
    color: #0f172a;
  }

  .section-sub-desc {
    font-size: 0.88rem;
    color: #94a3b8;
    margin: 0;
    line-height: 1.6;
  }

  html[data-mode="light"] .section-sub-desc,
  html[data-bs-theme="light"] .section-sub-desc {
    color: #64748b;
  }

  .section-action-btn {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    padding: 0.45rem 0.9rem;
    border-radius: 8px;
    font-size: 0.8rem;
    font-weight: 750;
    background: rgba(168, 85, 247, 0.1);
    border: 1px solid rgba(168, 85, 247, 0.28);
    color: #c084fc !important;
    text-decoration: none !important;
    cursor: pointer;
    transition: all 0.18s ease;
  }

  .section-action-btn:hover {
    background: rgba(168, 85, 247, 0.22);
    border-color: #c084fc;
    color: #ffffff !important;
    transform: translateY(-1px);
  }

  html[data-mode="light"] .section-action-btn,
  html[data-bs-theme="light"] .section-action-btn {
    background: #f3e8ff;
    border-color: #d8b4fe;
    color: #78206c !important;
  }

  html[data-mode="light"] .section-action-btn:hover,
  html[data-bs-theme="light"] .section-action-btn:hover {
    background: #78206c;
    border-color: #78206c;
    color: #ffffff !important;
  }

  /* ── 3. Contributor of the Month (Linear Spotlight Style) ── */
  .spotlight-card-linear {
    position: relative;
    border-radius: 12px;
    background: linear-gradient(180deg, rgba(168, 85, 247, 0.08) 0%, rgba(13, 17, 23, 0.4) 100%);
    border: 1px solid rgba(168, 85, 247, 0.35);
    padding: 1.65rem 1.75rem;
    margin: 1.5rem 0 1.75rem 0;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.35);
  }

  html[data-mode="light"] .spotlight-card-linear,
  html[data-bs-theme="light"] .spotlight-card-linear {
    background: linear-gradient(180deg, #faf5ff 0%, #ffffff 100%);
    border-color: #d8b4fe;
    box-shadow: 0 4px 16px rgba(120, 32, 108, 0.06);
  }

  .spotlight-badge-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.65rem;
    margin-bottom: 1rem;
    flex-wrap: wrap;
  }

  .spotlight-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    font-size: 0.72rem;
    font-weight: 800;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: #c084fc;
    background: rgba(168, 85, 247, 0.12);
    border: 1px solid rgba(168, 85, 247, 0.28);
    padding: 0.2rem 0.65rem;
    border-radius: 6px;
  }

  html[data-mode="light"] .spotlight-pill,
  html[data-bs-theme="light"] .spotlight-pill {
    background: #f3e8ff;
    color: #78206c;
    border-color: #d8b4fe;
  }

  .spotlight-profile-head {
    display: flex;
    align-items: center;
    gap: 0.85rem;
    margin-bottom: 0.75rem;
  }

  .spotlight-avatar-box {
    width: 44px;
    height: 44px;
    border-radius: 10px;
    background: rgba(168, 85, 247, 0.15);
    border: 1px solid rgba(168, 85, 247, 0.35);
    color: #c084fc;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
  }

  .spotlight-name {
    font-size: 1.18rem;
    font-weight: 850;
    color: #f8fafc;
    margin: 0;
    line-height: 1.25;
  }

  html[data-mode="light"] .spotlight-name,
  html[data-bs-theme="light"] .spotlight-name {
    color: #0f172a;
  }

  .spotlight-name a {
    color: inherit;
    text-decoration: none;
  }

  .spotlight-name a:hover {
    color: #c084fc;
  }

  html[data-mode="light"] .spotlight-name a:hover {
    color: #78206c;
  }

  .spotlight-title-line {
    font-size: 0.82rem;
    color: #94a3b8;
    margin: 0.2rem 0 0 0;
  }

  .spotlight-desc {
    font-size: 0.92rem;
    line-height: 1.7;
    color: #cbd5e1;
    margin: 0 0 0.85rem 0;
  }

  html[data-mode="light"] .spotlight-desc,
  html[data-bs-theme="light"] .spotlight-desc {
    color: #334155;
  }

  .spotlight-why-line {
    font-size: 0.86rem;
    line-height: 1.6;
    color: #94a3b8;
    padding-left: 0.75rem;
    border-left: 2px solid #c084fc;
    margin: 0 0 1.15rem 0;
  }

  html[data-mode="light"] .spotlight-why-line,
  html[data-bs-theme="light"] .spotlight-why-line {
    color: #475569;
    border-left-color: #78206c;
  }

  /* ── 4. Linear/Vercel Grid for Knowledge Contributors ── */
  .contributors-grid-clean {
    display: grid;
    grid-template-columns: 1fr;
    gap: 1rem;
    margin-bottom: 2rem;
  }

  @media (min-width: 680px) {
    .contributors-grid-clean {
      grid-template-columns: repeat(2, 1fr);
    }
  }

  .contributor-card-clean {
    border-radius: 10px;
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.07);
    padding: 1.35rem 1.45rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 1rem;
    transition: all 0.18s ease;
  }

  .contributor-card-clean:hover {
    background: rgba(255, 255, 255, 0.04);
    border-color: rgba(168, 85, 247, 0.35);
    transform: translateY(-2px);
  }

  html[data-mode="light"] .contributor-card-clean,
  html[data-bs-theme="light"] .contributor-card-clean {
    background: #ffffff;
    border-color: rgba(0, 0, 0, 0.08);
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.03);
  }

  html[data-mode="light"] .contributor-card-clean:hover,
  html[data-bs-theme="light"] .contributor-card-clean:hover {
    border-color: #cbd5e1;
    box-shadow: 0 6px 16px rgba(0, 0, 0, 0.06);
  }

  .cc-top-row {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 0.65rem;
    margin-bottom: 0.65rem;
  }

  .cc-name {
    font-size: 1.05rem;
    font-weight: 850;
    color: #f1f5f9;
    margin: 0;
    line-height: 1.3;
  }

  html[data-mode="light"] .cc-name,
  html[data-bs-theme="light"] .cc-name {
    color: #0f172a;
  }

  .cc-name a {
    color: inherit;
    text-decoration: none;
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
  }

  .cc-name a:hover {
    color: #c084fc;
  }

  html[data-mode="light"] .cc-name a:hover {
    color: #78206c;
  }

  .cc-title {
    font-size: 0.78rem;
    color: #94a3b8;
    margin: 0.15rem 0 0 0;
    font-weight: 500;
  }

  html[data-mode="light"] .cc-title,
  html[data-bs-theme="light"] .cc-title {
    color: #64748b;
  }

  .cc-category-badge {
    font-size: 0.68rem;
    font-weight: 750;
    padding: 0.15rem 0.5rem;
    border-radius: 4px;
    background: rgba(255, 255, 255, 0.05);
    color: #cbd5e1;
    border: 1px solid rgba(255, 255, 255, 0.1);
    white-space: nowrap;
  }

  html[data-mode="light"] .cc-category-badge,
  html[data-bs-theme="light"] .cc-category-badge {
    background: #f1f5f9;
    color: #475569;
    border-color: #cbd5e1;
  }

  .cc-contribution {
    font-size: 0.88rem;
    line-height: 1.65;
    color: #cbd5e1;
    margin: 0 0 0.65rem 0;
  }

  html[data-mode="light"] .cc-contribution,
  html[data-bs-theme="light"] .cc-contribution {
    color: #334155;
  }

  .cc-impact {
    font-size: 0.82rem;
    line-height: 1.55;
    color: #94a3b8;
    padding-left: 0.65rem;
    border-left: 2px solid rgba(168, 85, 247, 0.5);
    margin: 0;
  }

  html[data-mode="light"] .cc-impact,
  html[data-bs-theme="light"] .cc-impact {
    color: #475569;
    border-left-color: #78206c;
  }

  .cc-bottom-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 0.65rem;
    padding-top: 0.75rem;
    border-top: 1px solid rgba(255, 255, 255, 0.05);
  }

  html[data-mode="light"] .cc-bottom-row,
  html[data-bs-theme="light"] .cc-bottom-row {
    border-top-color: rgba(0, 0, 0, 0.05);
  }

  .cc-tags {
    display: flex;
    flex-wrap: wrap;
    gap: 0.35rem;
  }

  .cc-tag-pill {
    font-size: 0.7rem;
    font-weight: 600;
    padding: 0.1rem 0.45rem;
    border-radius: 4px;
    background: rgba(255, 255, 255, 0.035);
    color: #94a3b8;
  }

  html[data-mode="light"] .cc-tag-pill,
  html[data-bs-theme="light"] .cc-tag-pill {
    background: #f1f5f9;
    color: #64748b;
  }

  .cc-link-btn {
    font-size: 0.78rem;
    font-weight: 700;
    color: #c084fc !important;
    text-decoration: none !important;
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
  }

  .cc-link-btn:hover {
    text-decoration: underline !important;
  }

  html[data-mode="light"] .cc-link-btn,
  html[data-bs-theme="light"] .cc-link-btn {
    color: #78206c !important;
  }

  /* Community Resource Inline Banner */
  .resource-callout-banner {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 1rem;
    padding: 1.15rem 1.35rem;
    border-radius: 10px;
    background: rgba(168, 85, 247, 0.04);
    border: 1px dashed rgba(168, 85, 247, 0.28);
    margin-bottom: 2.5rem;
  }

  html[data-mode="light"] .resource-callout-banner,
  html[data-bs-theme="light"] .resource-callout-banner {
    background: #faf5ff;
    border-color: #d8b4fe;
  }

  .rcb-text {
    font-size: 0.86rem;
    line-height: 1.6;
    color: #cbd5e1;
    max-width: 620px;
    margin: 0;
  }

  html[data-mode="light"] .rcb-text,
  html[data-bs-theme="light"] .rcb-text {
    color: #475569;
  }

  /* ── 5. Section 02: Infrastructure & Expenses ── */
  .infra-grid-5 {
    display: grid;
    grid-template-columns: 1fr;
    gap: 0.85rem;
    margin-bottom: 2rem;
  }

  @media (min-width: 600px) {
    .infra-grid-5 {
      grid-template-columns: repeat(2, 1fr);
    }
  }

  @media (min-width: 820px) {
    .infra-grid-5 {
      grid-template-columns: repeat(3, 1fr);
    }
  }

  .infra-card-mini {
    border-radius: 8px;
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.06);
    padding: 1.15rem 1.25rem;
  }

  html[data-mode="light"] .infra-card-mini,
  html[data-bs-theme="light"] .infra-card-mini {
    background: #ffffff;
    border-color: rgba(0, 0, 0, 0.08);
  }

  .infra-card-title {
    font-size: 0.95rem;
    font-weight: 800;
    color: #f1f5f9;
    margin: 0 0 0.2rem 0;
  }

  html[data-mode="light"] .infra-card-title,
  html[data-bs-theme="light"] .infra-card-title {
    color: #0f172a;
  }

  .infra-card-sub {
    font-size: 0.74rem;
    font-weight: 700;
    color: #c084fc;
    margin-bottom: 0.45rem;
  }

  html[data-mode="light"] .infra-card-sub,
  html[data-bs-theme="light"] .infra-card-sub {
    color: #78206c;
  }

  .infra-card-desc {
    font-size: 0.82rem;
    line-height: 1.55;
    color: #94a3b8;
    margin: 0;
  }

  html[data-mode="light"] .infra-card-desc,
  html[data-bs-theme="light"] .infra-card-desc {
    color: #475569;
  }

  /* Clean Transparency & Expenses Layout */
  .transparency-wrap {
    margin: 2rem 0;
    padding: 1.65rem 1.75rem;
    border-radius: 12px;
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.07);
  }

  html[data-mode="light"] .transparency-wrap,
  html[data-bs-theme="light"] .transparency-wrap {
    background: #ffffff;
    border-color: rgba(0, 0, 0, 0.08);
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.02);
  }

  .transparency-qna-row {
    display: grid;
    grid-template-columns: 1fr;
    gap: 1rem;
    margin-bottom: 1.5rem;
  }

  @media (min-width: 680px) {
    .transparency-qna-row {
      grid-template-columns: 1fr 1fr;
    }
  }

  .t-qna-box {
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.05);
    border-radius: 8px;
    padding: 1rem 1.15rem;
  }

  html[data-mode="light"] .t-qna-box,
  html[data-bs-theme="light"] .t-qna-box {
    background: #f8fafc;
    border-color: #cbd5e1;
  }

  .t-qna-q {
    font-size: 0.88rem;
    font-weight: 800;
    color: #f1f5f9;
    margin: 0 0 0.35rem 0;
  }

  html[data-mode="light"] .t-qna-q,
  html[data-bs-theme="light"] .t-qna-q {
    color: #0f172a;
  }

  .t-qna-a {
    font-size: 0.82rem;
    line-height: 1.6;
    color: #94a3b8;
    margin: 0;
  }

  html[data-mode="light"] .t-qna-a,
  html[data-bs-theme="light"] .t-qna-a {
    color: #475569;
  }

  /* Minimal Expenses Table */
  .clean-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.84rem;
    text-align: left;
  }

  .clean-table th {
    padding: 0.75rem 0.85rem;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
    color: #94a3b8;
    font-weight: 700;
    font-size: 0.76rem;
    text-transform: uppercase;
    letter-spacing: 0.04em;
  }

  html[data-mode="light"] .clean-table th {
    border-bottom-color: rgba(0, 0, 0, 0.08);
    color: #64748b;
  }

  .clean-table td {
    padding: 0.75rem 0.85rem;
    border-bottom: 1px solid rgba(255, 255, 255, 0.04);
    color: #cbd5e1;
  }

  html[data-mode="light"] .clean-table td {
    border-bottom-color: rgba(0, 0, 0, 0.04);
    color: #334155;
  }

  .clean-table tr:last-child td {
    border-bottom: none;
  }

  /* Sleek InstaPay Row */
  .instapay-strip-card {
    border-radius: 12px;
    background: rgba(120, 32, 108, 0.12);
    border: 1px solid rgba(168, 85, 247, 0.3);
    padding: 1.45rem 1.65rem;
    margin: 2rem 0;
  }

  html[data-mode="light"] .instapay-strip-card,
  html[data-bs-theme="light"] .instapay-strip-card {
    background: #faf5ff;
    border-color: #d8b4fe;
  }

  .instapay-strip-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 1rem;
    margin-bottom: 1.15rem;
  }

  .instapay-brand-title {
    font-size: 1.15rem;
    font-weight: 850;
    color: #f1f5f9;
    margin: 0;
  }

  html[data-mode="light"] .instapay-brand-title {
    color: #0f172a;
  }

  .instapay-app-btn {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding: 0.55rem 1.15rem;
    border-radius: 8px;
    font-size: 0.84rem;
    font-weight: 750;
    background: #78206c;
    color: #ffffff !important;
    text-decoration: none !important;
    transition: all 0.18s ease;
  }

  .instapay-app-btn:hover {
    background: #8b267d;
    transform: translateY(-1px);
  }

  .ipa-box-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 0.65rem;
    background: rgba(0, 0, 0, 0.35);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 8px;
    padding: 0.65rem 0.95rem;
  }

  html[data-mode="light"] .ipa-box-row {
    background: #ffffff;
    border-color: #cbd5e1;
  }

  .ipa-val-txt {
    font-family: var(--font-family-monospace, monospace);
    font-size: 0.9rem;
    font-weight: 750;
    color: #38bdf8;
  }

  html[data-mode="light"] .ipa-val-txt {
    color: #0284c7;
  }

  .ipa-copy-btn {
    background: rgba(168, 85, 247, 0.15);
    border: 1px solid rgba(168, 85, 247, 0.3);
    color: #c084fc;
    font-size: 0.78rem;
    font-weight: 750;
    padding: 0.35rem 0.75rem;
    border-radius: 6px;
    cursor: pointer;
    transition: all 0.15s ease;
  }

  .ipa-copy-btn:hover {
    background: rgba(168, 85, 247, 0.28);
    color: #ffffff;
  }

  /* ── 6. Section 03: Supporters & Wall of Honor ── */
  .rec-legend-strip {
    display: flex;
    flex-wrap: wrap;
    gap: 0.65rem;
    margin-bottom: 1.5rem;
  }

  .rec-pill-sample {
    font-size: 0.74rem;
    font-weight: 700;
    padding: 0.2rem 0.6rem;
    border-radius: 6px;
    background: rgba(255, 255, 255, 0.035);
    border: 1px solid rgba(255, 255, 255, 0.08);
    color: #cbd5e1;
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
  }

  .rec-pill-sample span.sub-ar {
    font-size: 0.72rem;
    color: #94a3b8;
    font-family: 'Cairo', system-ui, sans-serif;
  }

  /* Clean Supporters Grid */
  .supporters-clean-grid {
    display: grid;
    grid-template-columns: 1fr;
    gap: 1rem;
    margin-bottom: 2.5rem;
  }

  @media (min-width: 680px) {
    .supporters-clean-grid {
      grid-template-columns: repeat(2, 1fr);
    }
  }

  .supporter-clean-card {
    border-radius: 10px;
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.07);
    padding: 1.35rem 1.45rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    transition: all 0.18s ease;
  }

  .supporter-clean-card:hover {
    border-color: rgba(168, 85, 247, 0.35);
    transform: translateY(-2px);
  }

  html[data-mode="light"] .supporter-clean-card,
  html[data-bs-theme="light"] .supporter-clean-card {
    background: #ffffff;
    border-color: rgba(0, 0, 0, 0.08);
  }

  .sc-name {
    font-size: 1.05rem;
    font-weight: 850;
    color: #f1f5f9;
    margin: 0;
  }

  html[data-mode="light"] .sc-name {
    color: #0f172a;
  }

  .sc-name a {
    color: inherit;
    text-decoration: none;
  }

  .sc-name a:hover {
    color: #c084fc;
  }

  .sc-badge {
    font-size: 0.7rem;
    font-weight: 750;
    padding: 0.15rem 0.55rem;
    border-radius: 4px;
    background: rgba(168, 85, 247, 0.12);
    color: #c084fc;
    border: 1px solid rgba(168, 85, 247, 0.25);
  }

  html[data-mode="light"] .sc-badge {
    background: #f3e8ff;
    color: #78206c;
    border-color: #d8b4fe;
  }

  .sc-msg {
    direction: rtl;
    text-align: right;
    font-family: 'Cairo', system-ui, sans-serif;
    font-size: 0.92rem;
    line-height: 1.8;
    color: #cbd5e1;
    margin: 0.85rem 0 1rem 0;
  }

  html[data-mode="light"] .sc-msg {
    color: #475569;
  }

  .sc-footer {
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-size: 0.74rem;
    color: #64748b;
    padding-top: 0.65rem;
    border-top: 1px solid rgba(255, 255, 255, 0.05);
  }

  /* ── 7. Clean Form ── */
  .clean-form-card {
    border-radius: 12px;
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.08);
    padding: 1.85rem 2rem;
    margin-bottom: 2.75rem;
  }

  html[data-mode="light"] .clean-form-card,
  html[data-bs-theme="light"] .clean-form-card {
    background: #ffffff;
    border-color: rgba(0, 0, 0, 0.08);
  }

  .form-grid-2 {
    display: grid;
    grid-template-columns: 1fr;
    gap: 1rem;
    margin-bottom: 1rem;
  }

  @media (min-width: 680px) {
    .form-grid-2 {
      grid-template-columns: 1fr 1fr;
    }
  }

  .clean-input,
  .clean-select,
  .clean-textarea {
    width: 100%;
    border-radius: 8px;
    padding: 0.65rem 0.95rem;
    font-size: 0.88rem;
    background: rgba(255, 255, 255, 0.035);
    border: 1px solid rgba(255, 255, 255, 0.1);
    color: #f1f5f9;
    box-sizing: border-box;
    transition: border-color 0.15s ease;
  }

  html[data-mode="light"] .clean-input,
  html[data-mode="light"] .clean-select,
  html[data-mode="light"] .clean-textarea {
    background: #f8fafc;
    border-color: #cbd5e1;
    color: #0f172a;
  }

  .clean-input:focus,
  .clean-select:focus,
  .clean-textarea:focus {
    outline: none;
    border-color: #c084fc;
  }

  html[data-mode="light"] .clean-input:focus,
  html[data-mode="light"] .clean-select:focus,
  html[data-mode="light"] .clean-textarea:focus {
    border-color: #78206c;
  }

  .clean-textarea {
    min-height: 90px;
    resize: vertical;
  }

  .clean-submit-btn {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding: 0.65rem 1.45rem;
    border-radius: 8px;
    font-size: 0.88rem;
    font-weight: 750;
    background: #78206c;
    border: 1px solid #78206c;
    color: #ffffff;
    cursor: pointer;
    transition: all 0.15s ease;
  }

  .clean-submit-btn:hover {
    background: #8b267d;
  }

  /* Modal */
  .modal-backdrop-clean {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: rgba(0, 0, 0, 0.8);
    backdrop-filter: blur(4px);
    z-index: 1050;
    display: none;
    align-items: center;
    justify-content: center;
    padding: 1rem;
  }

  .modal-backdrop-clean.active {
    display: flex;
  }

  .modal-card-clean {
    position: relative;
    width: 100%;
    max-width: 500px;
    border-radius: 12px;
    background: #0d1117;
    border: 1px solid rgba(168, 85, 247, 0.3);
    padding: 1.85rem 2rem;
    box-shadow: 0 16px 40px rgba(0, 0, 0, 0.7);
  }

  html[data-mode="light"] .modal-card-clean {
    background: #ffffff;
    border-color: #cbd5e1;
  }

  .modal-close-x {
    position: absolute;
    top: 1rem;
    right: 1.15rem;
    background: transparent;
    border: none;
    font-size: 1.4rem;
    color: #94a3b8;
    cursor: pointer;
    line-height: 1;
  }

  /* Dua Ending */
  .clean-dua-footer {
    text-align: center;
    padding: 2rem 1rem 0;
    border-top: 1px solid rgba(255, 255, 255, 0.06);
    margin-top: 3rem;
  }

  .clean-dua-ar {
    font-size: 1.05rem;
    font-weight: 700;
    line-height: 2;
    color: #f1f5f9;
    font-family: 'Cairo', 'Noto Sans Arabic', system-ui, sans-serif;
    direction: rtl;
    margin-bottom: 0.5rem;
  }

  html[data-mode="light"] .clean-dua-ar {
    color: #0f172a;
  }

  .clean-dua-en {
    font-size: 0.82rem;
    color: #64748b;
    margin: 0;
  }
</style>

<div class="cyber-thanks-container">

  <!-- ── 1. Minimal Header (Clean, Breathing Room) ── -->
  <header class="thanks-header">
    <div class="thanks-header-badge">
      <span class="thanks-pulse-dot"></span>
      <span>Special Thanks &amp; Wall of Honor</span>
    </div>

    <h1 class="thanks-page-title">Special Thanks &amp; Wall of Honor</h1>
    <p class="thanks-page-subtitle">Recognizing technical mentors, security researchers, authors &amp; dedicated community supporters.</p>

    <!-- Introductory Narrative (English & Arabic) -->
    <div class="thanks-intro-text-en">
      This platform is an independent educational initiative built around sharing practical Cybersecurity and Penetration Testing knowledge freely with the community. Behind every article, research project, and lab walkthrough is time, effort, and a continuous commitment to learning and sharing knowledge. This page is dedicated to recognizing the people who contribute to this journey — through technical knowledge, mentorship, research, collaboration, or direct support of the platform's infrastructure. Every contribution matters, and every effort deserves appreciation.
    </div>

    <div class="thanks-intro-text-ar">
      المدونة دي مجهود شخصي هدفه نشر العلم النافع في مجال الـ Cybersecurity والـ Penetration Testing ومشاركة المعرفة مع الجميع مجانًا. الصفحة دي موجودة علشان نشكر كل شخص ساهم بمعلومة أو بحث أو محتوى تعليمي أو دعم ساعد في استمرار المشروع وتطويره. ربنا يبارك في كل شخص ساهم بوقته أو علمه أو مجهوده ويجعل ده في ميزان حسناته.
    </div>

    <!-- Quick Navigation Jump Tabs -->
    <div class="thanks-nav-bar">
      <a href="#section-knowledge" class="thanks-nav-item">
        <svg class="c-icon c-icon-sm" viewBox="0 0 24 24"><path d="M12 3L1 9l4 2.18v6L12 21l7-3.82v-6l2-1.09V17h2V9L12 3zm6.82 6L12 12.72 5.18 9 12 5.28 18.82 9z"/></svg>
        <span>01 Knowledge Contributors</span>
      </a>

      <a href="#section-infrastructure" class="thanks-nav-item">
        <svg class="c-icon c-icon-sm" viewBox="0 0 24 24"><path d="M21 18v1c0 1.1-.9 2-2 2H5c-1.11 0-2-.9-2-2V5c0-1.1.89-2 2-2h14c1.1 0 2 .9 2 2v1h-9c-1.11 0-2 .9-2 2v8c0 1.1.89 2 2 2h9zm-9-2h10V8H12v8z"/></svg>
        <span>02 Infrastructure &amp; Support</span>
      </a>

      <a href="#section-supporters" class="thanks-nav-item">
        <svg class="c-icon c-icon-sm" viewBox="0 0 24 24"><path d="M12 17.27L18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z"/></svg>
        <span>03 Wall of Honor</span>
      </a>

      <a href="#section-transparency" class="thanks-nav-item">
        <svg class="c-icon c-icon-sm" viewBox="0 0 24 24"><path d="M19 3H5c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zm-7 14h-2v-4h2v4zm0-6h-2V7h2v4z"/></svg>
        <span>Project Transparency</span>
      </a>
    </div>
  </header>

  <!-- ══════════════════════════════════════════════════════════════════════ -->
  <!-- ── SECTION 01: Knowledge Contributors ── -->
  <!-- ══════════════════════════════════════════════════════════════════════ -->
  <section id="section-knowledge" class="section-anchor-block" aria-label="Knowledge Contributors">
    <div class="section-header-row">
      <div>
        <span class="section-tag-num">01 / KNOWLEDGE</span>
        <h2 class="section-main-heading">Knowledge Contributors</h2>
        <p class="section-sub-desc">Special recognition for researchers, mentors, authors, and technical contributors who helped enrich the cybersecurity community.</p>
      </div>

      <button type="button" class="section-action-btn" id="open-suggest-modal-btn">
        <svg class="c-icon c-icon-sm" viewBox="0 0 24 24"><path d="M19 13h-6v6h-2v-6H5v-2h6V5h2v6h6v2z"/></svg>
        <span>Nominate a Contributor</span>
      </button>
    </div>

    <!-- Contributor of the Month (Linear Spotlight) -->
    <div class="spotlight-card-linear">
      <div class="spotlight-badge-row">
        <span class="spotlight-pill">
          <svg class="c-icon c-icon-sm" viewBox="0 0 24 24"><path d="M12 17.27L18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z"/></svg>
          <span>Contributor of the Month &bull; November 2026</span>
        </span>
        <span class="cc-category-badge">Security Researchers</span>
      </div>

      <div class="spotlight-profile-head">
        <div class="spotlight-avatar-box">
          <svg class="c-icon c-icon-lg" viewBox="0 0 24 24"><path d="M12 1L3 5v6c0 5.55 3.84 10.74 9 12 5.16-1.26 9-6.45 9-12V5l-9-4zm-2 16l-4-4 1.41-1.41L10 14.17l6.59-6.59L18 9l-8 8z"/></svg>
        </div>
        <div>
          <h3 class="spotlight-name">
            <a href="https://www.linkedin.com/in/tarek-mostafa-277b911a4/" target="_blank" rel="noopener noreferrer">
              Tarek Mostafa (@0x7ORVS)
            </a>
          </h3>
          <p class="spotlight-title-line">Malware Analyst &amp; Security Researcher</p>
        </div>
      </div>

      <p class="spotlight-desc">
        Authoring deep-dive malware analysis and reverse engineering research papers on advanced threat actors and ransomware families (NightSpire, Akira).
      </p>

      <p class="spotlight-why-line">
        <strong>Why It Matters:</strong> Provides the offensive and defensive community with granular decompilation workflows, IoC threat extraction, and advanced binary triage methodologies.
      </p>

      <div class="cc-bottom-row">
        <div class="cc-tags">
          <span class="cc-tag-pill">Malware Analysis</span>
          <span class="cc-tag-pill">Ransomware</span>
          <span class="cc-tag-pill">Reverse Engineering</span>
          <span class="cc-tag-pill">Binary Triage</span>
        </div>
        <a href="https://7orvs.github.io/" target="_blank" rel="noopener noreferrer" class="cc-link-btn">
          <span>0x70RVS Research Blog</span>
          <svg class="c-icon c-icon-sm" viewBox="0 0 24 24"><path d="M19 19H5V5h7V3H5c-1.11 0-2 .9-2 2v14c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2v-7h-2v7zM14 3v2h3.59l-9.83 9.83 1.41 1.41L19 6.41V10h2V3h-7z"/></svg>
        </a>
      </div>
    </div>

    <!-- Contributors Grid (Linear Style) -->
    <div class="contributors-grid-clean">
      {% if site.data.contributors %}
        {% for c in site.data.contributors %}
          {% unless c.spotlight %}
            <article class="contributor-card-clean">
              <div>
                <div class="cc-top-row">
                  <div>
                    <h3 class="cc-name">
                      {% if c.profile_link %}
                        <a href="{{ c.profile_link }}" target="_blank" rel="noopener noreferrer">
                          <span>{{ c.name }}</span>
                          {% if c.handle %}
                            <span style="font-weight: 500; opacity: 0.7; font-size: 0.82rem;">({{ c.handle }})</span>
                          {% endif %}
                          <svg class="c-icon c-icon-sm" viewBox="0 0 24 24"><path d="M19 19H5V5h7V3H5c-1.11 0-2 .9-2 2v14c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2v-7h-2v7zM14 3v2h3.59l-9.83 9.83 1.41 1.41L19 6.41V10h2V3h-7z"/></svg>
                        </a>
                      {% else %}
                        <span>{{ c.name }}</span>
                      {% endif %}
                    </h3>
                    <p class="cc-title">{{ c.title }}</p>
                  </div>

                  <span class="cc-category-badge">{{ c.category | default: "Security Researchers" }}</span>
                </div>

                <p class="cc-contribution">{{ c.contribution }}</p>

                {% if c.why_it_matters %}
                  <p class="cc-impact">
                    <strong>Why It Matters:</strong> {{ c.why_it_matters }}
                  </p>
                {% endif %}
              </div>

              <div class="cc-bottom-row">
                <div class="cc-tags">
                  {% for t in c.topics %}
                    <span class="cc-tag-pill">{{ t }}</span>
                  {% endfor %}
                </div>

                {% if c.resource_url %}
                  <a href="{{ c.resource_url }}" target="_blank" rel="noopener noreferrer" class="cc-link-btn">
                    <span>{{ c.resource_title | default: "View Resource" }}</span>
                    <svg class="c-icon c-icon-sm" viewBox="0 0 24 24"><path d="M19 19H5V5h7V3H5c-1.11 0-2 .9-2 2v14c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2v-7h-2v7zM14 3v2h3.59l-9.83 9.83 1.41 1.41L19 6.41V10h2V3h-7z"/></svg>
                  </a>
                {% endif %}
              </div>
            </article>
          {% endunless %}
        {% endfor %}
      {% endif %}
    </div>

    <!-- Community Resources Callout -->
    <div class="resource-callout-banner">
      <p class="rcb-text">
        <strong>Community Resources:</strong> Have an offensive tool, technical paper, or penetration testing guide that benefits the community? Submit it for review to be featured and credited.
      </p>

      <button type="button" class="section-action-btn" onclick="document.getElementById('suggest-modal-backdrop').classList.add('active');">
        <span>Submit a Resource</span>
        <svg class="c-icon c-icon-sm" viewBox="0 0 24 24"><path d="M19 13h-6v6h-2v-6H5v-2h6V5h2v6h6v2z"/></svg>
      </button>
    </div>
  </section>

  <!-- ══════════════════════════════════════════════════════════════════════ -->
  <!-- ── SECTION 02: Infrastructure & Research Support ── -->
  <!-- ══════════════════════════════════════════════════════════════════════ -->
  <section id="section-infrastructure" class="section-anchor-block" aria-label="Infrastructure and Research Support">
    <div class="section-header-row">
      <div>
        <span class="section-tag-num">02 / INFRASTRUCTURE</span>
        <h2 class="section-main-heading">Infrastructure &amp; Research Support</h2>
        <p class="section-sub-desc">Supporting hosting, servers, research environments, lab subscriptions, and the technical infrastructure behind the platform.</p>
      </div>

      <a href="#supporter-confirm-card" class="section-action-btn">
        <svg class="c-icon c-icon-sm" viewBox="0 0 24 24"><path d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z"/></svg>
        <span>Submit Contribution Details</span>
      </a>
    </div>

    <!-- 5 Infrastructure Pillars (Clean Mini Grid) -->
    <div class="infra-grid-5">
      <div class="infra-card-mini">
        <h4 class="infra-card-title">Hosting &amp; Servers</h4>
        <div class="infra-card-sub">Global CDN &amp; High Availability</div>
        <p class="infra-card-desc">High-performance edge servers and caching layers ensuring fast, frictionless access to articles globally.</p>
      </div>

      <div class="infra-card-mini">
        <h4 class="infra-card-title">Cloud Infrastructure</h4>
        <div class="infra-card-sub">Attack Testing &amp; Sandbox Staging</div>
        <p class="infra-card-desc">Dedicated cloud VPS nodes used for deploying vulnerable target machines and fuzzing experiments.</p>
      </div>

      <div class="infra-card-mini">
        <h4 class="infra-card-title">Research Labs</h4>
        <div class="infra-card-sub">Active Directory &amp; Virtual Forests</div>
        <p class="infra-card-desc">Virtualization hypervisors hosting multi-domain Active Directory forests and enterprise trust simulations.</p>
      </div>

      <div class="infra-card-mini">
        <h4 class="infra-card-title">HTB ProLabs &amp; Subscriptions</h4>
        <div class="infra-card-sub">Hands-On Offensive Certifications</div>
        <p class="infra-card-desc">Subsidizing professional offensive lab access (Hack The Box ProLabs) for authoring comprehensive walkthroughs.</p>
      </div>

      <div class="infra-card-mini">
        <h4 class="infra-card-title">Domain &amp; Maintenance</h4>
        <div class="infra-card-sub">Security, SSL &amp; Automated Pipeline</div>
        <p class="infra-card-desc">Annual top-level domain reservation, security certificates, and automated CI/CD deployment pipelines.</p>
      </div>
    </div>

    <!-- Transparency & Operating Expenses Card -->
    <div class="transparency-wrap" id="section-transparency">
      <div style="margin-bottom: 1.25rem;">
        <span class="section-tag-num">TRANSPARENCY &amp; ETHICS</span>
        <h3 class="section-main-heading" style="font-size: 1.25rem;">Operating Clarity &amp; Estimated Expenses</h3>
      </div>

      <div class="transparency-qna-row">
        <div class="t-qna-box">
          <div class="t-qna-q">What do contributions cover?</div>
          <p class="t-qna-a">Recurring infrastructure: cloud testbeds, domains, hypervisors, and offensive lab subscriptions (e.g. HTB ProLabs) used directly to author walkthroughs.</p>
        </div>

        <div class="t-qna-box">
          <div class="t-qna-q">Is support entirely voluntary?</div>
          <p class="t-qna-a">Yes, 100% voluntary. All published tutorials, research articles, tools, and writeups permanently remain free with zero paywalls.</p>
        </div>

        <div class="t-qna-box">
          <div class="t-qna-q">Is there a minimum contribution?</div>
          <p class="t-qna-a">None. Every single contribution, recommendation, or sincere prayer is deeply appreciated and honored equally.</p>
        </div>

        <div class="t-qna-box">
          <div class="t-qna-q">How is privacy handled?</div>
          <p class="t-qna-a">Form submission is optional solely to match transactions. We never ask for passwords, PINs, or sensitive banking records.</p>
        </div>
      </div>

      <table class="clean-table">
        <thead>
          <tr>
            <th>Resource</th>
            <th>Purpose</th>
            <th>Estimated Cost</th>
            <th>Status</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>Domain &amp; DNS</strong></td>
            <td>Top-level domain reservation and SSL renewals</td>
            <td>~$15 / Year</td>
            <td><span style="color: #22c55e; font-weight: 700;">Active</span></td>
          </tr>
          <tr>
            <td><strong>Cloud VPS Nodes</strong></td>
            <td>Attack staging instances and CVE feeds</td>
            <td>~$20 - $35 / Month</td>
            <td><span style="color: #22c55e; font-weight: 700;">Active</span></td>
          </tr>
          <tr>
            <td><strong>Offensive Labs</strong></td>
            <td>Hack The Box ProLabs &amp; research tiers</td>
            <td>~$30 - $50 / Month</td>
            <td><span style="color: #38bdf8; font-weight: 700;">Ongoing</span></td>
          </tr>
          <tr>
            <td><strong>Educational Content</strong></td>
            <td>All articles, methodologies &amp; tools</td>
            <td><strong>$0.00 (Free)</strong></td>
            <td><span style="color: #c084fc; font-weight: 700;">Open Access</span></td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Support via InstaPay Strip -->
    <div class="instapay-strip-card">
      <div class="instapay-strip-top">
        <div>
          <h3 class="instapay-brand-title">Support via InstaPay</h3>
          <span style="font-size: 0.8rem; color: #94a3b8;">Instant Payment Network (Egypt &bull; IPN)</span>
        </div>

        <a href="https://ipn.eg/S/abduuulrahmanmhamed/instapay/3MSMqx" target="_blank" rel="noopener noreferrer" class="instapay-app-btn">
          <span>Open InstaPay App Link</span>
          <svg class="c-icon c-icon-sm" viewBox="0 0 24 24"><path d="M19 19H5V5h7V3H5c-1.11 0-2 .9-2 2v14c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2v-7h-2v7zM14 3v2h3.59l-9.83 9.83 1.41 1.41L19 6.41V10h2V3h-7z"/></svg>
        </a>
      </div>

      <div class="ipa-box-row">
        <div>
          <span style="font-size: 0.78rem; color: #94a3b8; margin-right: 0.5rem;">InstaPay Address (IPA):</span>
          <code class="ipa-val-txt" id="supporters-ipa-val">abduuulrahmanmhamed@instapay</code>
        </div>
        <button type="button" class="ipa-copy-btn" id="supporters-copy-ipa-btn">
          <span id="supporters-copy-ipa-text">Copy IPA</span>
        </button>
      </div>
    </div>
  </section>

  <!-- ══════════════════════════════════════════════════════════════════════ -->
  <!-- ── SECTION 03: Supporters & Wall of Honor ── -->
  <!-- ══════════════════════════════════════════════════════════════════════ -->
  <section id="section-supporters" class="section-anchor-block" aria-label="Supporters and Wall of Honor">
    <div class="section-header-row">
      <div>
        <span class="section-tag-num">03 / RECOGNITION</span>
        <h2 class="section-main-heading">Supporters &amp; Wall of Honor</h2>
        <p class="section-sub-desc">Recognizing everyone who contributed to keeping this educational initiative running.</p>
      </div>

      <a href="#supporter-confirm-card" class="section-action-btn">
        <svg class="c-icon c-icon-sm" viewBox="0 0 24 24"><path d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z"/></svg>
        <span>Submit Contribution Details</span>
      </a>
    </div>

    <!-- Recognition Typology Strip -->
    <div class="rec-legend-strip">
      <div class="rec-pill-sample">
        <span>Knowledge Contributor</span>
        <span class="sub-ar">مشاركة بحث أو محتوى</span>
      </div>
      <div class="rec-pill-sample">
        <span>Technical Mentor</span>
        <span class="sub-ar">مساعدة وتوجيه تقني</span>
      </div>
      <div class="rec-pill-sample">
        <span>Infrastructure Supporter</span>
        <span class="sub-ar">دعم الاستضافة والمعامل</span>
      </div>
      <div class="rec-pill-sample">
        <span>Community Supporter</span>
        <span class="sub-ar">دعم استمرار المشروع</span>
      </div>
      <div class="rec-pill-sample">
        <span>Anonymous Benefactor</span>
        <span class="sub-ar">مساهمة بدون إظهار الاسم</span>
      </div>
    </div>

    <!-- Clean Supporters Cards -->
    <div class="supporters-clean-grid">
      {% if site.data.supporters %}
        {% for s in site.data.supporters %}
          <div class="supporter-clean-card">
            <div>
              <div style="display: flex; align-items: center; justify-content: space-between; gap: 0.5rem; margin-bottom: 0.5rem;">
                <h4 class="sc-name">
                  {% if s.anonymous %}
                    <span>{{ s.name | default: "Anonymous Benefactor" }}</span>
                  {% elsif s.link %}
                    <a href="{{ s.link }}" target="_blank" rel="noopener noreferrer">
                      <span>{{ s.name }}</span>
                    </a>
                  {% else %}
                    <span>{{ s.name }}</span>
                  {% endif %}
                </h4>
                <span class="sc-badge">{{ s.recognition | default: "Community Supporter" }}</span>
              </div>

              {% if s.role %}
                <p style="font-size: 0.78rem; color: #94a3b8; margin: 0;">{{ s.role }}</p>
              {% endif %}

              {% if s.message %}
                <p class="sc-msg">"{{ s.message }}"</p>
              {% endif %}
            </div>

            <div class="sc-footer">
              <span>{{ s.date | default: "Nov 2026" }}</span>
              <span style="color: #22c55e; font-weight: 700; display: inline-flex; align-items: center; gap: 0.25rem;">
                <svg class="c-icon c-icon-sm" viewBox="0 0 24 24"><path d="M9 16.17L4.83 12l-1.42 1.41L9 19 21 7l-1.41-1.41z"/></svg>
                <span>Verified</span>
              </span>
            </div>
          </div>
        {% endfor %}
      {% endif %}
    </div>

    <!-- Submit Contribution Details Form (Clean Minimalist) -->
    <div class="clean-form-card" id="supporter-confirm-card">
      <div style="margin-bottom: 1.25rem;">
        <span class="section-tag-num">SUBMIT DETAILS</span>
        <h3 class="section-main-heading" style="font-size: 1.25rem; margin-top: 0.25rem;">Submit Contribution Details</h3>
        <p style="font-size: 0.86rem; color: #94a3b8; margin: 0.35rem 0 0 0;">
          If you contributed via InstaPay, please share your transfer details below so we can verify the transaction against our incoming records. We strictly respect privacy: we never ask for passwords or financial secrets, and you can choose to be displayed anonymously as <strong>Anonymous Benefactor (فاعل خير)</strong>.
        </p>
      </div>

      <form id="supporter-confirm-form" action="https://formsubmit.co/ajax/abdulrahmanmohamedfathi@gmail.com" method="POST">
        <input type="hidden" name="_captcha" value="false">
        <input type="hidden" name="_template" value="table">
        <input type="hidden" name="_subject" value="[0x3bdo Blog] New Contribution Submission (InstaPay)">
        <input type="text" name="_honey" style="display:none">

        <div class="form-grid-2">
          <div>
            <label style="font-size: 0.82rem; font-weight: 700; color: #cbd5e1; display: block; margin-bottom: 0.35rem;" for="supporter-name-input">
              Name / Public Alias *
            </label>
            <input type="text" id="supporter-name-input" name="supporter_name" class="clean-input" placeholder="e.g. Muhab Nasser or Anonymous Benefactor" required>
          </div>

          <div>
            <label style="font-size: 0.82rem; font-weight: 700; color: #cbd5e1; display: block; margin-bottom: 0.35rem;" for="supporter-instapay-input">
              InstaPay IPA or Phone *
            </label>
            <input type="text" id="supporter-instapay-input" name="instapay_ipa_or_phone" class="clean-input" placeholder="e.g. username@instapay or 010xxxxxxxx" required>
          </div>
        </div>

        <div class="form-grid-2">
          <div>
            <label style="font-size: 0.82rem; font-weight: 700; color: #cbd5e1; display: block; margin-bottom: 0.35rem;" for="visibility-preference-select">
              Recognition Type &amp; Visibility
            </label>
            <select id="visibility-preference-select" name="visibility_preference" class="clean-select">
              <option value="Community Supporter (Public)" selected>Community Supporter (Public Name)</option>
              <option value="Infrastructure Supporter (Public)">Infrastructure Supporter (Public Name)</option>
              <option value="Anonymous Benefactor">Anonymous Benefactor (فاعل خير)</option>
              <option value="Private Support">Private Support (Do not list on Wall of Honor)</option>
            </select>
          </div>

          <div>
            <label style="font-size: 0.82rem; font-weight: 700; color: #cbd5e1; display: block; margin-bottom: 0.35rem;" for="supporter-contact-input">
              Contact Method *
            </label>
            <input type="text" id="supporter-contact-input" name="supporter_contact" class="clean-input" placeholder="example@email.com or @handle" required>
          </div>
        </div>

        <div style="margin-bottom: 1rem;">
          <label style="font-size: 0.82rem; font-weight: 700; color: #cbd5e1; display: block; margin-bottom: 0.35rem;" for="transfer-ref-input">
            Transaction Reference ID or Time (Optional)
          </label>
          <input type="text" id="transfer-ref-input" name="transfer_reference" class="clean-input" placeholder="e.g. Ref #12345678 or Nov 18, 2026 at 4:00 PM">
        </div>

        <div style="margin-bottom: 1.25rem;">
          <label style="font-size: 0.82rem; font-weight: 700; color: #cbd5e1; display: block; margin-bottom: 0.35rem;" for="supporter-note-input">
            Message, Feedback or Prayer Note (Optional)
          </label>
          <textarea id="supporter-note-input" name="supporter_note" class="clean-textarea" placeholder="Write a message, feedback, or prayer to be displayed alongside your name..."></textarea>
        </div>

        <div style="display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 1rem;">
          <button type="submit" class="clean-submit-btn" id="supporter-submit-btn">
            <svg class="c-icon c-icon-sm" viewBox="0 0 24 24"><path d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z"/></svg>
            <span id="submit-btn-text">Submit Contribution Details</span>
          </button>

          <span style="font-size: 0.78rem; color: #94a3b8; display: inline-flex; align-items: center; gap: 0.35rem;">
            <svg class="c-icon c-icon-sm" viewBox="0 0 24 24" style="color: #22c55e;"><path d="M12 1L3 5v6c0 5.55 3.84 10.74 9 12 5.16-1.26 9-6.45 9-12V5l-9-4zm-2 16l-4-4 1.41-1.41L10 14.17l6.59-6.59L18 9l-8 8z"/></svg>
            <span>Confidential &amp; secure. No passwords or banking codes collected.</span>
          </span>
        </div>

        <div id="supporter-form-status" style="display: none; padding: 0.85rem 1rem; border-radius: 8px; margin-top: 1rem; font-size: 0.86rem;"></div>
      </form>
    </div>
  </section>

  <!-- ── 8. Nominate Contributor Modal ── -->
  <div id="suggest-modal-backdrop" class="modal-backdrop-clean">
    <div class="modal-card-clean">
      <button type="button" class="modal-close-x" id="close-suggest-modal-btn" aria-label="Close modal">&times;</button>
      
      <h3 style="font-size: 1.25rem; font-weight: 850; color: #f1f5f9; margin: 0 0 0.4rem 0;">Nominate a Contributor or Resource</h3>
      <p style="font-size: 0.84rem; color: #94a3b8; line-height: 1.6; margin: 0 0 1.25rem 0;">
        Know a researcher, offensive tool, cheatsheet, or peer who deserves recognition? Submit their details below for review.
      </p>

      <form id="suggest-resource-form" action="https://formsubmit.co/ajax/abdulrahmanmohamedfathi@gmail.com" method="POST">
        <input type="hidden" name="_subject" value="New Technical Contributor Nomination for 0x3bdo Blog">
        <input type="hidden" name="_captcha" value="false">
        <input type="hidden" name="_template" value="table">
        <input type="text" name="_honey" style="display:none">

        <div style="margin-bottom: 0.85rem;">
          <label style="font-size: 0.8rem; font-weight: 700; color: #cbd5e1; display: block; margin-bottom: 0.25rem;" for="s-name">Your Name / Handle *</label>
          <input type="text" id="s-name" name="submitted_by" class="clean-input" placeholder="e.g. 0xHacker or Anonymous" required>
        </div>

        <div style="margin-bottom: 0.85rem;">
          <label style="font-size: 0.8rem; font-weight: 700; color: #cbd5e1; display: block; margin-bottom: 0.25rem;" for="s-title">Researcher or Resource Name *</label>
          <input type="text" id="s-title" name="resource_title" class="clean-input" placeholder="e.g. Frida Scripts Vault / Researcher Name" required>
        </div>

        <div style="margin-bottom: 0.85rem;">
          <label style="font-size: 0.8rem; font-weight: 700; color: #cbd5e1; display: block; margin-bottom: 0.25rem;" for="s-url">Link / URL *</label>
          <input type="url" id="s-url" name="resource_url" class="clean-input" placeholder="https://github.com/... or https://..." required>
        </div>

        <div style="margin-bottom: 1.15rem;">
          <label style="font-size: 0.8rem; font-weight: 700; color: #cbd5e1; display: block; margin-bottom: 0.25rem;" for="s-notes">Why they should be recognized</label>
          <textarea id="s-notes" name="notes" class="clean-textarea" placeholder="Brief context on their work or research impact..."></textarea>
        </div>

        <button type="submit" class="clean-submit-btn" id="suggest-submit-btn">
          <svg class="c-icon c-icon-sm" viewBox="0 0 24 24"><path d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z"/></svg>
          <span id="suggest-btn-text">Submit Nomination</span>
        </button>

        <div id="suggest-form-status" style="display: none; padding: 0.85rem 1rem; border-radius: 8px; margin-top: 1rem; font-size: 0.86rem;"></div>
      </form>
    </div>
  </div>

  <!-- ── 9. Dua Ending ── -->
  <div class="clean-dua-footer">
    <div class="clean-dua-ar">
      اللهم اجعل هذا العمل علماً نافعاً وصدقة جارية لكل من ساهم ودعم وتعلّم ونشر، واكتب لنا به الأجر والقبول في الدنيا والآخرة.
    </div>
    <p class="clean-dua-en">
      "When a person dies, all their deeds end except three: an ongoing charity, beneficial knowledge, or a righteous child who prays for them." (Prophetic Tradition)
    </p>
  </div>

</div>

<script>
  /* 1-Click Copy InstaPay Address */
  (function() {
    var copyBtn = document.getElementById('supporters-copy-ipa-btn');
    var codeVal = document.getElementById('supporters-ipa-val');
    var copyText = document.getElementById('supporters-copy-ipa-text');

    if (copyBtn && codeVal && copyText) {
      copyBtn.addEventListener('click', function() {
        var text = codeVal.textContent.trim();
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text).then(function() {
            showCopied();
          }).catch(function() {
            fallbackCopy(text);
          });
        } else {
          fallbackCopy(text);
        }
      });
    }

    function showCopied() {
      var orig = copyText.textContent;
      copyText.textContent = 'Copied!';
      copyBtn.style.background = 'rgba(34, 197, 94, 0.25)';
      copyBtn.style.borderColor = '#22c55e';
      copyBtn.style.color = '#22c55e';

      setTimeout(function() {
        copyText.textContent = orig;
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
        btnText.innerHTML = 'Sending Details...';
        status.style.display = 'none';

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
          status.style.display = 'block';
          status.style.background = 'rgba(34, 197, 94, 0.12)';
          status.style.border = '1px solid rgba(34, 197, 94, 0.35)';
          status.style.color = '#4ade80';
          status.innerHTML = '<strong>Thank you! جزاك الله خيراً</strong> Your details were received successfully. We will verify the transaction and update the Wall of Honor soon.';
          form.reset();
        })
        .catch(function() {
          status.style.display = 'block';
          status.style.background = 'rgba(239, 68, 68, 0.12)';
          status.style.border = '1px solid rgba(239, 68, 68, 0.35)';
          status.style.color = '#f87171';
          status.innerHTML = '<strong>Submission Error:</strong> Unable to deliver details. Please email me directly at: abdulrahmanmohamedfathi@gmail.com';
        })
        .finally(function() {
          submitBtn.disabled = false;
          btnText.innerHTML = originalBtnHtml;
        });
      });
    }
  })();

  /* Nominate Contributor Modal Logic */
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
        btnText.innerHTML = 'Submitting Nomination...';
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
          status.style.display = 'block';
          status.style.background = 'rgba(34, 197, 94, 0.12)';
          status.style.border = '1px solid rgba(34, 197, 94, 0.35)';
          status.style.color = '#4ade80';
          status.innerHTML = '<strong>Thank you!</strong> Your nomination was received and will be reviewed for the Wall of Honor.';
          form.reset();
          setTimeout(function() {
            modal.classList.remove('active');
            status.style.display = 'none';
          }, 3000);
        })
        .catch(function() {
          status.style.display = 'block';
          status.style.background = 'rgba(239, 68, 68, 0.12)';
          status.style.border = '1px solid rgba(239, 68, 68, 0.35)';
          status.style.color = '#f87171';
          status.innerHTML = '<strong>Error:</strong> Unable to send nomination. Please try again later.';
        })
        .finally(function() {
          submitBtn.disabled = false;
          btnText.innerHTML = originalBtnHtml;
        });
      });
    }
  })();
</script>
