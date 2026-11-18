---
layout: page
icon: fas fa-award
order: 3
title: Thanks & Supporters
permalink: /thanks/
hide_stats: true
---

<style>
  /* ── 1. Page Root & Zero-Overflow Safety ── */
  h1.dynamic-title {
    display: none !important;
  }

  .thanks-simple-wrap {
    width: 100%;
    max-width: 840px;
    margin: 0 auto 3.5rem;
    padding: 0 0.25rem;
    box-sizing: border-box;
    overflow-x: hidden;
    font-size: 0.92rem;
    line-height: 1.65;
    color: var(--text-color, #e2e8f0);
  }

  /* Universal Minimal Icons */
  .u-ico {
    width: 16px;
    height: 16px;
    fill: currentColor;
    display: inline-block;
    vertical-align: middle;
    flex-shrink: 0;
  }
  .u-ico-sm {
    width: 13px;
    height: 13px;
  }

  /* ── 2. Simplified Clean Header ── */
  .thanks-hero {
    margin-bottom: 2.25rem;
    padding-bottom: 1.75rem;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
  }

  html[data-mode="light"] .thanks-hero,
  html[data-bs-theme="light"] .thanks-hero {
    border-bottom-color: rgba(0, 0, 0, 0.08);
  }

  .thanks-badge-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    font-size: 0.72rem;
    font-weight: 750;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: #c084fc;
    margin-bottom: 0.65rem;
  }

  html[data-mode="light"] .thanks-badge-pill,
  html[data-bs-theme="light"] .thanks-badge-pill {
    color: #78206c;
  }

  .pulse-dot-sm {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: #c084fc;
    box-shadow: 0 0 8px rgba(192, 132, 252, 0.7);
  }

  html[data-mode="light"] .pulse-dot-sm,
  html[data-bs-theme="light"] .pulse-dot-sm {
    background: #78206c;
  }

  .thanks-title {
    font-size: clamp(1.6rem, 4vw, 2.15rem);
    font-weight: 850;
    line-height: 1.2;
    color: #f8fafc;
    margin: 0 0 0.5rem 0;
    letter-spacing: -0.02em;
    word-break: break-word;
  }

  html[data-mode="light"] .thanks-title,
  html[data-bs-theme="light"] .thanks-title {
    color: #0f172a;
  }

  .thanks-subtitle {
    font-size: clamp(0.88rem, 2.5vw, 0.98rem);
    color: #94a3b8;
    margin: 0 0 1.25rem 0;
    line-height: 1.5;
  }

  html[data-mode="light"] .thanks-subtitle,
  html[data-bs-theme="light"] .thanks-subtitle {
    color: #64748b;
  }

  .intro-text-en {
    font-size: 0.9rem;
    line-height: 1.7;
    color: #cbd5e1;
    margin-bottom: 0.85rem;
  }

  html[data-mode="light"] .intro-text-en,
  html[data-bs-theme="light"] .intro-text-en {
    color: #334155;
  }

  .intro-text-ar {
    direction: rtl;
    text-align: right;
    font-family: 'Cairo', 'Noto Sans Arabic', system-ui, sans-serif;
    font-size: 0.92rem;
    line-height: 1.9;
    color: #94a3b8;
    padding-top: 0.85rem;
    border-top: 1px dashed rgba(255, 255, 255, 0.08);
    margin-bottom: 1.25rem;
  }

  html[data-mode="light"] .intro-text-ar,
  html[data-bs-theme="light"] .intro-text-ar {
    color: #475569;
    border-top-color: rgba(0, 0, 0, 0.08);
  }

  /* Responsive Quick-Jump Pills */
  .quick-nav-row {
    display: flex;
    flex-wrap: wrap;
    gap: 0.45rem;
  }

  .nav-pill-link {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    padding: 0.35rem 0.75rem;
    border-radius: 6px;
    font-size: 0.76rem;
    font-weight: 700;
    background: rgba(255, 255, 255, 0.035);
    border: 1px solid rgba(255, 255, 255, 0.08);
    color: #94a3b8 !important;
    text-decoration: none !important;
    transition: all 0.15s ease;
  }

  .nav-pill-link:hover {
    background: rgba(168, 85, 247, 0.12);
    border-color: rgba(168, 85, 247, 0.35);
    color: #c084fc !important;
  }

  html[data-mode="light"] .nav-pill-link,
  html[data-bs-theme="light"] .nav-pill-link {
    background: #f1f5f9;
    border-color: #cbd5e1;
    color: #475569 !important;
  }

  /* ── 3. Section Titles ── */
  .sec-heading-group {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 0.75rem;
    margin: 2.75rem 0 1.25rem 0;
  }

  .sec-tag {
    font-family: var(--font-family-monospace, monospace);
    font-size: 0.68rem;
    font-weight: 800;
    letter-spacing: 0.05em;
    color: #c084fc;
    background: rgba(168, 85, 247, 0.1);
    border: 1px solid rgba(168, 85, 247, 0.25);
    padding: 0.12rem 0.45rem;
    border-radius: 4px;
    margin-bottom: 0.3rem;
    display: inline-block;
  }

  html[data-mode="light"] .sec-tag,
  html[data-bs-theme="light"] .sec-tag {
    background: #f3e8ff;
    color: #78206c;
    border-color: #d8b4fe;
  }

  .sec-title {
    font-size: clamp(1.2rem, 3vw, 1.4rem);
    font-weight: 850;
    color: #f1f5f9;
    margin: 0;
    line-height: 1.25;
  }

  html[data-mode="light"] .sec-title,
  html[data-bs-theme="light"] .sec-title {
    color: #0f172a;
  }

  .sec-desc {
    font-size: 0.82rem;
    color: #94a3b8;
    margin: 0.2rem 0 0 0;
  }

  html[data-mode="light"] .sec-desc,
  html[data-bs-theme="light"] .sec-desc {
    color: #64748b;
  }

  .sec-action-link {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    padding: 0.35rem 0.8rem;
    border-radius: 6px;
    font-size: 0.76rem;
    font-weight: 750;
    background: rgba(168, 85, 247, 0.1);
    border: 1px solid rgba(168, 85, 247, 0.28);
    color: #c084fc !important;
    text-decoration: none !important;
    cursor: pointer;
    transition: all 0.15s ease;
  }

  .sec-action-link:hover {
    background: rgba(168, 85, 247, 0.22);
    color: #ffffff !important;
  }

  html[data-mode="light"] .sec-action-link,
  html[data-bs-theme="light"] .sec-action-link {
    background: #f3e8ff;
    border-color: #d8b4fe;
    color: #78206c !important;
  }

  /* ── 4. Contributor of the Month (Compact Spotlight) ── */
  .spotlight-box {
    border-radius: 10px;
    background: rgba(168, 85, 247, 0.05);
    border: 1px solid rgba(168, 85, 247, 0.3);
    padding: 1.25rem 1.35rem;
    margin-bottom: 1.25rem;
  }

  html[data-mode="light"] .spotlight-box,
  html[data-bs-theme="light"] .spotlight-box {
    background: #faf5ff;
    border-color: #d8b4fe;
  }

  .spotlight-top-line {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 0.45rem;
    margin-bottom: 0.65rem;
  }

  .spotlight-badge {
    font-size: 0.68rem;
    font-weight: 800;
    text-transform: uppercase;
    color: #c084fc;
    display: inline-flex;
    align-items: center;
    gap: 0.3rem;
  }

  html[data-mode="light"] .spotlight-badge,
  html[data-bs-theme="light"] .spotlight-badge {
    color: #78206c;
  }

  .spotlight-name-text {
    font-size: 1.05rem;
    font-weight: 850;
    color: #f8fafc;
    margin: 0;
  }

  html[data-mode="light"] .spotlight-name-text,
  html[data-bs-theme="light"] .spotlight-name-text {
    color: #0f172a;
  }

  .spotlight-name-text a {
    color: inherit;
    text-decoration: none;
  }

  .spotlight-role-text {
    font-size: 0.78rem;
    color: #94a3b8;
    margin: 0.15rem 0 0.55rem 0;
  }

  .spotlight-body-p {
    font-size: 0.86rem;
    line-height: 1.6;
    color: #cbd5e1;
    margin: 0 0 0.65rem 0;
  }

  html[data-mode="light"] .spotlight-body-p,
  html[data-bs-theme="light"] .spotlight-body-p {
    color: #334155;
  }

  .spotlight-impact-p {
    font-size: 0.8rem;
    line-height: 1.5;
    color: #94a3b8;
    padding-left: 0.65rem;
    border-left: 2px solid #c084fc;
    margin: 0 0 0.85rem 0;
  }

  html[data-mode="light"] .spotlight-impact-p,
  html[data-bs-theme="light"] .spotlight-impact-p {
    color: #475569;
    border-left-color: #78206c;
  }

  /* ── 5. Responsive Contributors Grid (1-col on mobile, 2-col on desktop) ── */
  .cards-grid-2col {
    display: grid;
    grid-template-columns: 1fr;
    gap: 0.85rem;
    margin-bottom: 1.5rem;
  }

  @media (min-width: 680px) {
    .cards-grid-2col {
      grid-template-columns: repeat(2, 1fr);
    }
  }

  .person-card {
    border-radius: 8px;
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.06);
    padding: 1.15rem 1.25rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    transition: all 0.15s ease;
    word-break: break-word;
  }

  .person-card:hover {
    border-color: rgba(168, 85, 247, 0.35);
  }

  html[data-mode="light"] .person-card,
  html[data-bs-theme="light"] .person-card {
    background: #ffffff;
    border-color: rgba(0, 0, 0, 0.08);
  }

  .card-top-header {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 0.5rem;
    margin-bottom: 0.45rem;
  }

  .card-person-name {
    font-size: 0.98rem;
    font-weight: 850;
    color: #f1f5f9;
    margin: 0;
    line-height: 1.3;
  }

  html[data-mode="light"] .card-person-name,
  html[data-bs-theme="light"] .card-person-name {
    color: #0f172a;
  }

  .card-person-name a {
    color: inherit;
    text-decoration: none;
    display: inline;
  }

  .card-person-name a svg {
    display: inline-block;
    vertical-align: -1px;
    margin-left: 0.25rem;
  }

  .card-person-name a:hover {
    color: #c084fc;
  }

  html[data-mode="light"] .card-person-name a:hover {
    color: #78206c;
  }

  .card-category-tag {
    font-size: 0.65rem;
    font-weight: 750;
    padding: 0.1rem 0.4rem;
    border-radius: 4px;
    background: rgba(255, 255, 255, 0.04);
    color: #cbd5e1;
    border: 1px solid rgba(255, 255, 255, 0.08);
    white-space: nowrap;
    flex-shrink: 0;
  }

  html[data-mode="light"] .card-category-tag,
  html[data-bs-theme="light"] .card-category-tag {
    background: #f1f5f9;
    color: #475569;
    border-color: #cbd5e1;
  }

  .card-person-role {
    font-size: 0.75rem;
    color: #94a3b8;
    margin: 0.1rem 0 0.5rem 0;
  }

  html[data-mode="light"] .card-person-role,
  html[data-bs-theme="light"] .card-person-role {
    color: #64748b;
  }

  .card-body-text {
    font-size: 0.84rem;
    line-height: 1.55;
    color: #cbd5e1;
    margin: 0 0 0.55rem 0;
  }

  html[data-mode="light"] .card-body-text,
  html[data-bs-theme="light"] .card-body-text {
    color: #334155;
  }

  .card-impact-text {
    font-size: 0.78rem;
    line-height: 1.5;
    color: #94a3b8;
    padding-left: 0.55rem;
    border-left: 2px solid rgba(168, 85, 247, 0.4);
    margin: 0 0 0.75rem 0;
  }

  html[data-mode="light"] .card-impact-text,
  html[data-bs-theme="light"] .card-impact-text {
    color: #475569;
    border-left-color: #78206c;
  }

  .card-footer-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 0.45rem;
    padding-top: 0.55rem;
    border-top: 1px solid rgba(255, 255, 255, 0.04);
  }

  html[data-mode="light"] .card-footer-row,
  html[data-bs-theme="light"] .card-footer-row {
    border-top-color: rgba(0, 0, 0, 0.05);
  }

  .card-tag-pills {
    display: flex;
    flex-wrap: wrap;
    gap: 0.3rem;
  }

  .tag-micro {
    font-size: 0.68rem;
    padding: 0.08rem 0.4rem;
    border-radius: 3px;
    background: rgba(255, 255, 255, 0.03);
    color: #94a3b8;
  }

  html[data-mode="light"] .tag-micro,
  html[data-bs-theme="light"] .tag-micro {
    background: #f1f5f9;
    color: #64748b;
  }

  .card-action-url {
    font-size: 0.75rem;
    font-weight: 700;
    color: #c084fc !important;
    text-decoration: none !important;
    display: inline-flex;
    align-items: center;
    gap: 0.25rem;
  }

  .card-action-url:hover {
    text-decoration: underline !important;
  }

  html[data-mode="light"] .card-action-url,
  html[data-bs-theme="light"] .card-action-url {
    color: #78206c !important;
  }

  /* Community Resource Inline Strip */
  .resource-strip {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 0.65rem;
    padding: 0.85rem 1.15rem;
    border-radius: 8px;
    background: rgba(168, 85, 247, 0.035);
    border: 1px dashed rgba(168, 85, 247, 0.25);
    margin-bottom: 2rem;
  }

  html[data-mode="light"] .resource-strip,
  html[data-bs-theme="light"] .resource-strip {
    background: #faf5ff;
    border-color: #d8b4fe;
  }

  .resource-strip p {
    font-size: 0.82rem;
    color: #cbd5e1;
    margin: 0;
    max-width: 580px;
  }

  html[data-mode="light"] .resource-strip p {
    color: #475569;
  }

  /* ── 6. Section 02: Infrastructure & Transparency (Unified & Responsive) ── */
  .infra-grid-3 {
    display: grid;
    grid-template-columns: 1fr;
    gap: 0.65rem;
    margin-bottom: 1.5rem;
  }

  @media (min-width: 540px) {
    .infra-grid-3 {
      grid-template-columns: repeat(2, 1fr);
    }
  }

  @media (min-width: 760px) {
    .infra-grid-3 {
      grid-template-columns: repeat(3, 1fr);
    }
  }

  .infra-tile {
    border-radius: 6px;
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.06);
    padding: 0.85rem 1rem;
  }

  html[data-mode="light"] .infra-tile,
  html[data-bs-theme="light"] .infra-tile {
    background: #ffffff;
    border-color: rgba(0, 0, 0, 0.08);
  }

  .infra-tile-title {
    font-size: 0.88rem;
    font-weight: 800;
    color: #f1f5f9;
    margin: 0 0 0.15rem 0;
  }

  html[data-mode="light"] .infra-tile-title {
    color: #0f172a;
  }

  .infra-tile-sub {
    font-size: 0.7rem;
    font-weight: 700;
    color: #c084fc;
    margin-bottom: 0.35rem;
  }

  html[data-mode="light"] .infra-tile-sub {
    color: #78206c;
  }

  .infra-tile-desc {
    font-size: 0.78rem;
    line-height: 1.45;
    color: #94a3b8;
    margin: 0;
  }

  html[data-mode="light"] .infra-tile-desc {
    color: #475569;
  }

  /* Transparency Hub (Responsive & Clean) */
  .transparency-card {
    border-radius: 8px;
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.06);
    padding: 1.25rem 1.35rem;
    margin-bottom: 1.5rem;
  }

  html[data-mode="light"] .transparency-card,
  html[data-bs-theme="light"] .transparency-card {
    background: #ffffff;
    border-color: rgba(0, 0, 0, 0.08);
  }

  .qna-list {
    display: grid;
    grid-template-columns: 1fr;
    gap: 0.75rem;
    margin-bottom: 1.25rem;
  }

  @media (min-width: 600px) {
    .qna-list {
      grid-template-columns: 1fr 1fr;
    }
  }

  .qna-item-clean {
    font-size: 0.8rem;
    line-height: 1.5;
    color: #94a3b8;
  }

  .qna-item-clean strong {
    color: #f1f5f9;
    display: block;
    margin-bottom: 0.15rem;
  }

  html[data-mode="light"] .qna-item-clean strong {
    color: #0f172a;
  }

  html[data-mode="light"] .qna-item-clean {
    color: #475569;
  }

  /* Responsive Expenses Table (No overflow) */
  .table-responsive-box {
    width: 100%;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
    margin: 0;
  }

  .exp-table {
    width: 100%;
    min-width: 480px;
    border-collapse: collapse;
    font-size: 0.8rem;
  }

  .exp-table th {
    text-align: left;
    padding: 0.55rem 0.65rem;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
    color: #94a3b8;
    font-weight: 700;
    font-size: 0.72rem;
  }

  html[data-mode="light"] .exp-table th {
    border-bottom-color: rgba(0, 0, 0, 0.08);
    color: #64748b;
  }

  .exp-table td {
    padding: 0.55rem 0.65rem;
    border-bottom: 1px solid rgba(255, 255, 255, 0.04);
    color: #cbd5e1;
  }

  html[data-mode="light"] .exp-table td {
    border-bottom-color: rgba(0, 0, 0, 0.04);
    color: #334155;
  }

  /* InstaPay Strip Card (Fully Responsive, Wrap-Safe) */
  .instapay-box {
    border-radius: 8px;
    background: rgba(120, 32, 108, 0.1);
    border: 1px solid rgba(168, 85, 247, 0.28);
    padding: 1.15rem 1.25rem;
    margin-bottom: 2rem;
  }

  html[data-mode="light"] .instapay-box,
  html[data-bs-theme="light"] .instapay-box {
    background: #faf5ff;
    border-color: #d8b4fe;
  }

  .instapay-row-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 0.65rem;
    margin-bottom: 0.85rem;
  }

  .ipa-copy-flex {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 0.5rem;
    background: rgba(0, 0, 0, 0.35);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 6px;
    padding: 0.55rem 0.75rem;
  }

  html[data-mode="light"] .ipa-copy-flex {
    background: #ffffff;
    border-color: #cbd5e1;
  }

  .ipa-address-text {
    font-family: var(--font-family-monospace, monospace);
    font-size: clamp(0.78rem, 2.5vw, 0.88rem);
    font-weight: 750;
    color: #38bdf8;
    word-break: break-all;
  }

  html[data-mode="light"] .ipa-address-text {
    color: #0284c7;
  }

  .copy-btn-sm {
    background: rgba(168, 85, 247, 0.15);
    border: 1px solid rgba(168, 85, 247, 0.3);
    color: #c084fc;
    font-size: 0.74rem;
    font-weight: 750;
    padding: 0.25rem 0.65rem;
    border-radius: 4px;
    cursor: pointer;
    flex-shrink: 0;
  }

  .copy-btn-sm:hover {
    background: rgba(168, 85, 247, 0.28);
    color: #ffffff;
  }

  /* ── 7. Section 03: Supporters & Form ── */
  .supporters-list {
    display: grid;
    grid-template-columns: 1fr;
    gap: 0.85rem;
    margin-bottom: 1.5rem;
  }

  @media (min-width: 600px) {
    .supporters-list {
      grid-template-columns: repeat(2, 1fr);
    }
  }

  .supporter-box {
    border-radius: 8px;
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.06);
    padding: 1.15rem 1.25rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    word-break: break-word;
  }

  html[data-mode="light"] .supporter-box,
  html[data-bs-theme="light"] .supporter-box {
    background: #ffffff;
    border-color: rgba(0, 0, 0, 0.08);
  }

  .supporter-title-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.45rem;
    margin-bottom: 0.35rem;
  }

  .supporter-name-txt {
    font-size: 0.96rem;
    font-weight: 850;
    color: #f1f5f9;
    margin: 0;
  }

  html[data-mode="light"] .supporter-name-txt {
    color: #0f172a;
  }

  .supporter-name-txt a {
    color: inherit;
    text-decoration: none;
  }

  .supporter-name-txt a:hover {
    color: #c084fc;
  }

  .supporter-tag-pill {
    font-size: 0.65rem;
    font-weight: 750;
    padding: 0.1rem 0.45rem;
    border-radius: 4px;
    background: rgba(168, 85, 247, 0.12);
    color: #c084fc;
    border: 1px solid rgba(168, 85, 247, 0.25);
    white-space: nowrap;
  }

  html[data-mode="light"] .supporter-tag-pill {
    background: #f3e8ff;
    color: #78206c;
    border-color: #d8b4fe;
  }

  .supporter-dua-txt {
    direction: rtl;
    text-align: right;
    font-family: 'Cairo', system-ui, sans-serif;
    font-size: 0.88rem;
    line-height: 1.75;
    color: #cbd5e1;
    margin: 0.55rem 0 0.85rem 0;
  }

  html[data-mode="light"] .supporter-dua-txt {
    color: #475569;
  }

  /* Responsive Clean Form */
  .form-card-simple {
    border-radius: 8px;
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.06);
    padding: 1.35rem 1.45rem;
    margin-bottom: 2rem;
  }

  html[data-mode="light"] .form-card-simple,
  html[data-bs-theme="light"] .form-card-simple {
    background: #ffffff;
    border-color: rgba(0, 0, 0, 0.08);
  }

  .f-row {
    display: grid;
    grid-template-columns: 1fr;
    gap: 0.75rem;
    margin-bottom: 0.75rem;
  }

  @media (min-width: 600px) {
    .f-row {
      grid-template-columns: 1fr 1fr;
    }
  }

  .f-input,
  .f-select,
  .f-textarea {
    width: 100%;
    border-radius: 6px;
    padding: 0.55rem 0.75rem;
    font-size: 0.84rem;
    background: rgba(255, 255, 255, 0.035);
    border: 1px solid rgba(255, 255, 255, 0.1);
    color: #f1f5f9;
    box-sizing: border-box;
  }

  html[data-mode="light"] .f-input,
  html[data-mode="light"] .f-select,
  html[data-mode="light"] .f-textarea {
    background: #f8fafc;
    border-color: #cbd5e1;
    color: #0f172a;
  }

  .f-textarea {
    min-height: 75px;
    resize: vertical;
  }

  .f-submit-btn {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    padding: 0.55rem 1.25rem;
    border-radius: 6px;
    font-size: 0.82rem;
    font-weight: 750;
    background: #78206c;
    border: 1px solid #78206c;
    color: #ffffff;
    cursor: pointer;
    transition: all 0.15s ease;
  }

  .f-submit-btn:hover {
    background: #8b267d;
  }

  /* Dua Ending */
  .dua-end-block {
    text-align: center;
    padding: 1.5rem 0.5rem 0;
    border-top: 1px solid rgba(255, 255, 255, 0.06);
    margin-top: 2rem;
  }

  .dua-end-ar {
    font-size: 0.98rem;
    font-weight: 700;
    line-height: 1.9;
    color: #f1f5f9;
    font-family: 'Cairo', system-ui, sans-serif;
    direction: rtl;
    margin-bottom: 0.35rem;
  }

  html[data-mode="light"] .dua-end-ar {
    color: #0f172a;
  }

  .dua-end-en {
    font-size: 0.78rem;
    color: #64748b;
    margin: 0;
  }
</style>

<div class="thanks-simple-wrap">

  <!-- ── 1. Header & Narrative ── -->
  <header class="thanks-hero">
    <div class="thanks-badge-pill">
      <span class="pulse-dot-sm"></span>
      <span>Special Thanks &amp; Wall of Honor</span>
    </div>

    <h1 class="thanks-title">Special Thanks &amp; Wall of Honor</h1>
    <p class="thanks-subtitle">Recognizing technical mentors, security researchers, authors &amp; dedicated community supporters.</p>

    <!-- Narrative Intro -->
    <div class="intro-text-en">
      This platform is an independent educational initiative built around sharing practical Cybersecurity and Penetration Testing knowledge freely with the community. Behind every article, research project, and lab walkthrough is time, effort, and a continuous commitment to learning and sharing knowledge. This page is dedicated to recognizing the people who contribute to this journey — through technical knowledge, mentorship, research, collaboration, or direct support of the platform's infrastructure. Every contribution matters, and every effort deserves appreciation.
    </div>

    <div class="intro-text-ar">
      المدونة دي مجهود شخصي هدفه نشر العلم النافع في مجال الـ Cybersecurity والـ Penetration Testing ومشاركة المعرفة مع الجميع مجانًا. الصفحة دي موجودة علشان نشكر كل شخص ساهم بمعلومة أو بحث أو محتوى تعليمي أو دعم ساعد في استمرار المشروع وتطويره. ربنا يبارك في كل شخص ساهم بوقته أو علمه أو مجهوده ويجعل ده في ميزان حسناته.
    </div>

    <!-- Quick Navigation Pills -->
    <div class="quick-nav-row">
      <a href="#sec-knowledge" class="nav-pill-link">
        <svg class="u-ico u-ico-sm" viewBox="0 0 24 24"><path d="M12 3L1 9l4 2.18v6L12 21l7-3.82v-6l2-1.09V17h2V9L12 3zm6.82 6L12 12.72 5.18 9 12 5.28 18.82 9z"/></svg>
        <span>01 Knowledge Contributors</span>
      </a>

      <a href="#sec-infra" class="nav-pill-link">
        <svg class="u-ico u-ico-sm" viewBox="0 0 24 24"><path d="M21 18v1c0 1.1-.9 2-2 2H5c-1.11 0-2-.9-2-2V5c0-1.1.89-2 2-2h14c1.1 0 2 .9 2 2v1h-9c-1.11 0-2 .9-2 2v8c0 1.1.89 2 2 2h9zm-9-2h10V8H12v8z"/></svg>
        <span>02 Infrastructure &amp; Support</span>
      </a>

      <a href="#sec-supporters" class="nav-pill-link">
        <svg class="u-ico u-ico-sm" viewBox="0 0 24 24"><path d="M12 17.27L18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z"/></svg>
        <span>03 Wall of Honor</span>
      </a>

      <a href="#sec-transparency" class="nav-pill-link">
        <svg class="u-ico u-ico-sm" viewBox="0 0 24 24"><path d="M19 3H5c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zm-7 14h-2v-4h2v4zm0-6h-2V7h2v4z"/></svg>
        <span>Project Transparency</span>
      </a>
    </div>
  </header>

  <!-- ══════════════════════════════════════════════════════════════════════ -->
  <!-- ── SECTION 01: Knowledge Contributors ── -->
  <!-- ══════════════════════════════════════════════════════════════════════ -->
  <section id="sec-knowledge" aria-label="Knowledge Contributors">
    <div class="sec-heading-group">
      <div>
        <span class="sec-tag">01 / KNOWLEDGE</span>
        <h2 class="sec-title">Knowledge Contributors</h2>
        <p class="sec-desc">Special recognition for researchers, mentors, authors, and technical contributors.</p>
      </div>

      <button type="button" class="sec-action-link" id="open-suggest-modal-btn">
        <svg class="u-ico u-ico-sm" viewBox="0 0 24 24"><path d="M19 13h-6v6h-2v-6H5v-2h6V5h2v6h6v2z"/></svg>
        <span>Nominate a Contributor</span>
      </button>
    </div>

    <!-- Contributor of the Month (Compact Spotlight) -->
    <div class="spotlight-box">
      <div class="spotlight-top-line">
        <span class="spotlight-badge">
          <svg class="u-ico u-ico-sm" viewBox="0 0 24 24"><path d="M12 17.27L18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z"/></svg>
          <span>Contributor of the Month &bull; November 2026</span>
        </span>
        <span class="card-category-tag">Security Researchers</span>
      </div>

      <h3 class="spotlight-name-text">
        <a href="https://www.linkedin.com/in/tarek-mostafa-277b911a4/" target="_blank" rel="noopener noreferrer">
          Tarek Mostafa (@0x7ORVS)
        </a>
      </h3>
      <p class="spotlight-role-text">Malware Analyst &amp; Security Researcher</p>

      <p class="spotlight-body-p">
        Authoring deep-dive malware analysis and reverse engineering research papers on advanced threat actors and ransomware families (NightSpire, Akira).
      </p>

      <p class="spotlight-impact-p">
        <strong>Why It Matters:</strong> Provides granular decompilation workflows, IoC extraction, and advanced binary triage methodologies.
      </p>

      <div class="card-footer-row">
        <div class="card-tag-pills">
          <span class="tag-micro">Malware Analysis</span>
          <span class="tag-micro">Ransomware</span>
          <span class="tag-micro">Reverse Engineering</span>
        </div>
        <a href="https://7orvs.github.io/" target="_blank" rel="noopener noreferrer" class="card-action-url">
          <span>0x70RVS Research Blog</span>
          <svg class="u-ico u-ico-sm" viewBox="0 0 24 24"><path d="M19 19H5V5h7V3H5c-1.11 0-2 .9-2 2v14c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2v-7h-2v7zM14 3v2h3.59l-9.83 9.83 1.41 1.41L19 6.41V10h2V3h-7z"/></svg>
        </a>
      </div>
    </div>

    <!-- Responsive Grid of Contributors -->
    <div class="cards-grid-2col">
      {% if site.data.contributors %}
        {% for c in site.data.contributors %}
          {% unless c.spotlight %}
            <article class="person-card">
              <div>
                <div class="card-top-header">
                  <div>
                    <h3 class="card-person-name">
                      {% if c.profile_link %}
                        <a href="{{ c.profile_link }}" target="_blank" rel="noopener noreferrer">
                          <span>{{ c.name }}</span>
                          {% if c.handle %}
                            <span style="font-weight: 500; opacity: 0.7; font-size: 0.78rem;">({{ c.handle }})</span>
                          {% endif %}
                          <svg class="u-ico u-ico-sm" viewBox="0 0 24 24"><path d="M19 19H5V5h7V3H5c-1.11 0-2 .9-2 2v14c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2v-7h-2v7zM14 3v2h3.59l-9.83 9.83 1.41 1.41L19 6.41V10h2V3h-7z"/></svg>
                        </a>
                      {% else %}
                        <span>{{ c.name }}</span>
                      {% endif %}
                    </h3>
                    <p class="card-person-role">{{ c.title }}</p>
                  </div>

                  <span class="card-category-tag">{{ c.category | default: "Security Researchers" }}</span>
                </div>

                <p class="card-body-text">{{ c.contribution }}</p>

                {% if c.why_it_matters %}
                  <p class="card-impact-text">
                    <strong>Impact:</strong> {{ c.why_it_matters }}
                  </p>
                {% endif %}
              </div>

              <div class="card-footer-row">
                <div class="card-tag-pills">
                  {% for t in c.topics %}
                    <span class="tag-micro">{{ t }}</span>
                  {% endfor %}
                </div>

                {% if c.resource_url %}
                  <a href="{{ c.resource_url }}" target="_blank" rel="noopener noreferrer" class="card-action-url">
                    <span>{{ c.resource_title | default: "Resource" }}</span>
                    <svg class="u-ico u-ico-sm" viewBox="0 0 24 24"><path d="M19 19H5V5h7V3H5c-1.11 0-2 .9-2 2v14c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2v-7h-2v7zM14 3v2h3.59l-9.83 9.83 1.41 1.41L19 6.41V10h2V3h-7z"/></svg>
                  </a>
                {% endif %}
              </div>
            </article>
          {% endunless %}
        {% endfor %}
      {% endif %}
    </div>

    <!-- Community Resources Callout -->
    <div class="resource-strip">
      <p>
        <strong>Community Resources:</strong> Have an offensive tool or penetration testing guide that benefits the community? Submit it for review to be featured.
      </p>

      <button type="button" class="sec-action-link" onclick="document.getElementById('suggest-modal-backdrop').classList.add('active');">
        <span>Submit Resource</span>
        <svg class="u-ico u-ico-sm" viewBox="0 0 24 24"><path d="M19 13h-6v6h-2v-6H5v-2h6V5h2v6h6v2z"/></svg>
      </button>
    </div>
  </section>

  <!-- ══════════════════════════════════════════════════════════════════════ -->
  <!-- ── SECTION 02: Infrastructure & Research Support ── -->
  <!-- ══════════════════════════════════════════════════════════════════════ -->
  <section id="sec-infra" aria-label="Infrastructure and Research Support">
    <div class="sec-heading-group">
      <div>
        <span class="sec-tag">02 / INFRASTRUCTURE</span>
        <h2 class="sec-title">Infrastructure &amp; Research Support</h2>
        <p class="sec-desc">Supporting hosting, servers, research environments, lab subscriptions, and platform upkeep.</p>
      </div>

      <a href="#supporter-confirm-card" class="sec-action-link">
        <svg class="u-ico u-ico-sm" viewBox="0 0 24 24"><path d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z"/></svg>
        <span>Submit Details</span>
      </a>
    </div>

    <!-- 5 Infrastructure Tiles (Clean & Responsive) -->
    <div class="infra-grid-3">
      <div class="infra-tile">
        <div class="infra-tile-title">Hosting &amp; Servers</div>
        <div class="infra-tile-sub">Global CDN &amp; High Availability</div>
        <p class="infra-tile-desc">High-performance edge servers ensuring fast, frictionless access globally.</p>
      </div>

      <div class="infra-tile">
        <div class="infra-tile-title">Cloud Infrastructure</div>
        <div class="infra-tile-sub">Attack Testing &amp; Sandbox</div>
        <p class="infra-tile-desc">Dedicated cloud VPS nodes used for deploying vulnerable target machines.</p>
      </div>

      <div class="infra-tile">
        <div class="infra-tile-title">Research Labs</div>
        <div class="infra-tile-sub">Active Directory &amp; Forests</div>
        <p class="infra-tile-desc">Hypervisors hosting multi-domain Active Directory simulations.</p>
      </div>

      <div class="infra-tile">
        <div class="infra-tile-title">HTB ProLabs &amp; Subs</div>
        <div class="infra-tile-sub">Hands-On Certifications</div>
        <p class="infra-tile-desc">Subsidizing offensive lab access (Hack The Box ProLabs) for walkthroughs.</p>
      </div>

      <div class="infra-tile">
        <div class="infra-tile-title">Domain &amp; Maintenance</div>
        <div class="infra-tile-sub">SSL &amp; CI/CD Pipelines</div>
        <p class="infra-tile-desc">Domain reservations, security certificates, and automated deployment pipelines.</p>
      </div>
    </div>

    <!-- Transparency & Operating Expenses Card -->
    <div class="transparency-card" id="sec-transparency">
      <div style="margin-bottom: 0.85rem;">
        <span class="sec-tag">TRANSPARENCY</span>
        <h3 class="sec-title" style="font-size: 1.15rem;">Operating Clarity &amp; Expenses</h3>
      </div>

      <div class="qna-list">
        <div class="qna-item-clean">
          <strong>What does support cover?</strong>
          Cloud testbeds, domain fees, and offensive lab subscriptions used directly for walkthroughs.
        </div>
        <div class="qna-item-clean">
          <strong>Is support voluntary?</strong>
          100% voluntary. All tutorials, research articles, and tools permanently remain free.
        </div>
        <div class="qna-item-clean">
          <strong>Is there a minimum?</strong>
          None. Every single contribution or prayer is deeply valued and honored equally.
        </div>
        <div class="qna-item-clean">
          <strong>How is privacy handled?</strong>
          Details are used solely to match transactions. We never ask for passwords or PINs.
        </div>
      </div>

      <div class="table-responsive-box">
        <table class="exp-table">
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
              <td>~$20 - $35 / Mo</td>
              <td><span style="color: #22c55e; font-weight: 700;">Active</span></td>
            </tr>
            <tr>
              <td><strong>Offensive Labs</strong></td>
              <td>Hack The Box ProLabs &amp; research tiers</td>
              <td>~$30 - $50 / Mo</td>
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
    </div>

    <!-- Support via InstaPay (Clean & Wrap-Safe) -->
    <div class="instapay-box">
      <div class="instapay-row-top">
        <div>
          <h3 style="font-size: 1.05rem; font-weight: 850; color: #f1f5f9; margin: 0;">Support via InstaPay</h3>
          <span style="font-size: 0.74rem; color: #94a3b8;">Instant Payment Network (Egypt &bull; IPN)</span>
        </div>

        <a href="https://ipn.eg/S/abduuulrahmanmhamed/instapay/3MSMqx" target="_blank" rel="noopener noreferrer" class="sec-action-link" style="background: #78206c; color: #ffffff !important; border-color: #78206c;">
          <span>Open InstaPay Link</span>
          <svg class="u-ico u-ico-sm" viewBox="0 0 24 24"><path d="M19 19H5V5h7V3H5c-1.11 0-2 .9-2 2v14c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2v-7h-2v7zM14 3v2h3.59l-9.83 9.83 1.41 1.41L19 6.41V10h2V3h-7z"/></svg>
        </a>
      </div>

      <div class="ipa-copy-flex">
        <code class="ipa-address-text" id="supporters-ipa-val">abduuulrahmanmhamed@instapay</code>
        <button type="button" class="copy-btn-sm" id="supporters-copy-ipa-btn">
          <span id="supporters-copy-ipa-text">Copy IPA</span>
        </button>
      </div>
    </div>
  </section>

  <!-- ══════════════════════════════════════════════════════════════════════ -->
  <!-- ── SECTION 03: Supporters & Wall of Honor ── -->
  <!-- ══════════════════════════════════════════════════════════════════════ -->
  <section id="sec-supporters" aria-label="Supporters and Wall of Honor">
    <div class="sec-heading-group">
      <div>
        <span class="sec-tag">03 / RECOGNITION</span>
        <h2 class="sec-title">Supporters &amp; Wall of Honor</h2>
        <p class="sec-desc">Recognizing everyone who contributed to keeping this educational initiative running.</p>
      </div>

      <a href="#supporter-confirm-card" class="sec-action-link">
        <svg class="u-ico u-ico-sm" viewBox="0 0 24 24"><path d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z"/></svg>
        <span>Submit Details</span>
      </a>
    </div>

    <!-- Responsive Clean Supporters Grid -->
    <div class="supporters-list">
      {% if site.data.supporters %}
        {% for s in site.data.supporters %}
          <div class="supporter-box">
            <div>
              <div class="supporter-title-row">
                <h4 class="supporter-name-txt">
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
                <span class="supporter-tag-pill">{{ s.recognition | default: "Community Supporter" }}</span>
              </div>

              {% if s.role %}
                <p style="font-size: 0.74rem; color: #94a3b8; margin: 0;">{{ s.role }}</p>
              {% endif %}

              {% if s.message %}
                <p class="supporter-dua-txt">"{{ s.message }}"</p>
              {% endif %}
            </div>

            <div style="display: flex; align-items: center; justify-content: space-between; font-size: 0.72rem; color: #64748b; padding-top: 0.45rem; border-top: 1px solid rgba(255, 255, 255, 0.04);">
              <span>{{ s.date | default: "Nov 2026" }}</span>
              <span style="color: #22c55e; font-weight: 700;">Verified</span>
            </div>
          </div>
        {% endfor %}
      {% endif %}
    </div>

    <!-- Responsive Clean Form -->
    <div class="form-card-simple" id="supporter-confirm-card">
      <div style="margin-bottom: 1rem;">
        <h3 class="sec-title" style="font-size: 1.15rem;">Submit Contribution Details</h3>
        <p style="font-size: 0.8rem; color: #94a3b8; margin: 0.25rem 0 0 0;">
          If you contributed via InstaPay, please share your transfer details below so we can verify the transaction against our incoming records. Confidentiality is guaranteed: we never collect passwords or PINs.
        </p>
      </div>

      <form id="supporter-confirm-form" action="https://formsubmit.co/ajax/abdulrahmanmohamedfathi@gmail.com" method="POST">
        <input type="hidden" name="_captcha" value="false">
        <input type="hidden" name="_template" value="table">
        <input type="hidden" name="_subject" value="[0x3bdo Blog] New Contribution Submission (InstaPay)">
        <input type="text" name="_honey" style="display:none">

        <div class="f-row">
          <div>
            <label style="font-size: 0.76rem; font-weight: 700; color: #cbd5e1; display: block; margin-bottom: 0.25rem;" for="supporter-name-input">
              Name / Public Alias *
            </label>
            <input type="text" id="supporter-name-input" name="supporter_name" class="f-input" placeholder="e.g. Muhab Nasser or Anonymous Benefactor" required>
          </div>

          <div>
            <label style="font-size: 0.76rem; font-weight: 700; color: #cbd5e1; display: block; margin-bottom: 0.25rem;" for="supporter-instapay-input">
              InstaPay IPA or Phone *
            </label>
            <input type="text" id="supporter-instapay-input" name="instapay_ipa_or_phone" class="f-input" placeholder="e.g. username@instapay or 010xxxxxxxx" required>
          </div>
        </div>

        <div class="f-row">
          <div>
            <label style="font-size: 0.76rem; font-weight: 700; color: #cbd5e1; display: block; margin-bottom: 0.25rem;" for="visibility-preference-select">
              Recognition Type &amp; Visibility
            </label>
            <select id="visibility-preference-select" name="visibility_preference" class="f-select">
              <option value="Community Supporter (Public)" selected>Community Supporter (Public Name)</option>
              <option value="Infrastructure Supporter (Public)">Infrastructure Supporter (Public Name)</option>
              <option value="Anonymous Benefactor">Anonymous Benefactor (فاعل خير)</option>
              <option value="Private Support">Private Support (Do not list on Wall of Honor)</option>
            </select>
          </div>

          <div>
            <label style="font-size: 0.76rem; font-weight: 700; color: #cbd5e1; display: block; margin-bottom: 0.25rem;" for="supporter-contact-input">
              Contact Method *
            </label>
            <input type="text" id="supporter-contact-input" name="supporter_contact" class="f-input" placeholder="example@email.com or @handle" required>
          </div>
        </div>

        <div style="margin-bottom: 0.75rem;">
          <label style="font-size: 0.76rem; font-weight: 700; color: #cbd5e1; display: block; margin-bottom: 0.25rem;" for="transfer-ref-input">
            Transaction Reference ID or Time (Optional)
          </label>
          <input type="text" id="transfer-ref-input" name="transfer_reference" class="f-input" placeholder="e.g. Ref #12345678 or Nov 18, 2026 at 4:00 PM">
        </div>

        <div style="margin-bottom: 1rem;">
          <label style="font-size: 0.76rem; font-weight: 700; color: #cbd5e1; display: block; margin-bottom: 0.25rem;" for="supporter-note-input">
            Message, Feedback or Prayer Note (Optional)
          </label>
          <textarea id="supporter-note-input" name="supporter_note" class="f-textarea" placeholder="Write a message, feedback, or prayer to be displayed alongside your name..."></textarea>
        </div>

        <div style="display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 0.75rem;">
          <button type="submit" class="f-submit-btn" id="supporter-submit-btn">
            <svg class="u-ico u-ico-sm" viewBox="0 0 24 24"><path d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z"/></svg>
            <span id="submit-btn-text">Submit Details</span>
          </button>

          <span style="font-size: 0.74rem; color: #94a3b8;">
            Confidential. No passwords or financial secrets collected.
          </span>
        </div>

        <div id="supporter-form-status" style="display: none; padding: 0.75rem 0.85rem; border-radius: 6px; margin-top: 0.85rem; font-size: 0.82rem;"></div>
      </form>
    </div>
  </section>

  <!-- ── 8. Nominate Modal ── -->
  <div id="suggest-modal-backdrop" style="position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0, 0, 0, 0.8); z-index: 1050; display: none; align-items: center; justify-content: center; padding: 1rem;">
    <div style="position: relative; width: 100%; max-width: 460px; border-radius: 8px; background: #0d1117; border: 1px solid rgba(168, 85, 247, 0.3); padding: 1.5rem 1.65rem;">
      <button type="button" id="close-suggest-modal-btn" style="position: absolute; top: 0.85rem; right: 1rem; background: transparent; border: none; font-size: 1.3rem; color: #94a3b8; cursor: pointer;">&times;</button>
      
      <h3 style="font-size: 1.15rem; font-weight: 850; color: #f1f5f9; margin: 0 0 0.35rem 0;">Nominate a Contributor or Resource</h3>
      <p style="font-size: 0.78rem; color: #94a3b8; margin: 0 0 1rem 0;">
        Know a researcher, offensive tool, or peer who deserves recognition? Submit their details below for review.
      </p>

      <form id="suggest-resource-form" action="https://formsubmit.co/ajax/abdulrahmanmohamedfathi@gmail.com" method="POST">
        <input type="hidden" name="_subject" value="New Technical Contributor Nomination for 0x3bdo Blog">
        <input type="hidden" name="_captcha" value="false">
        <input type="hidden" name="_template" value="table">
        <input type="text" name="_honey" style="display:none">

        <div style="margin-bottom: 0.65rem;">
          <label style="font-size: 0.76rem; font-weight: 700; color: #cbd5e1; display: block; margin-bottom: 0.2rem;" for="s-name">Your Name / Handle *</label>
          <input type="text" id="s-name" name="submitted_by" class="f-input" placeholder="e.g. 0xHacker or Anonymous" required>
        </div>

        <div style="margin-bottom: 0.65rem;">
          <label style="font-size: 0.76rem; font-weight: 700; color: #cbd5e1; display: block; margin-bottom: 0.2rem;" for="s-title">Researcher or Resource Name *</label>
          <input type="text" id="s-title" name="resource_title" class="f-input" placeholder="e.g. Frida Scripts Vault / Researcher Name" required>
        </div>

        <div style="margin-bottom: 0.65rem;">
          <label style="font-size: 0.76rem; font-weight: 700; color: #cbd5e1; display: block; margin-bottom: 0.2rem;" for="s-url">Link / URL *</label>
          <input type="url" id="s-url" name="resource_url" class="f-input" placeholder="https://github.com/... or https://..." required>
        </div>

        <div style="margin-bottom: 0.85rem;">
          <label style="font-size: 0.76rem; font-weight: 700; color: #cbd5e1; display: block; margin-bottom: 0.2rem;" for="s-notes">Why they should be recognized</label>
          <textarea id="s-notes" name="notes" class="f-textarea" placeholder="Brief context on their work..."></textarea>
        </div>

        <button type="submit" class="f-submit-btn" id="suggest-submit-btn">
          <span>Submit Nomination</span>
        </button>

        <div id="suggest-form-status" style="display: none; padding: 0.75rem 0.85rem; border-radius: 6px; margin-top: 0.85rem; font-size: 0.82rem;"></div>
      </form>
    </div>
  </div>

  <!-- ── 9. Dua Ending ── -->
  <div class="dua-end-block">
    <div class="dua-end-ar">
      اللهم اجعل هذا العمل علماً نافعاً وصدقة جارية لكل من ساهم ودعم وتعلّم ونشر، واكتب لنا به الأجر والقبول في الدنيا والآخرة.
    </div>
    <p class="dua-end-en">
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
        btnText.innerHTML = 'Sending...';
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
          status.innerHTML = '<strong>Thank you! جزاك الله خيراً</strong> Your details were received successfully.';
          form.reset();
        })
        .catch(function() {
          status.style.display = 'block';
          status.style.background = 'rgba(239, 68, 68, 0.12)';
          status.style.border = '1px solid rgba(239, 68, 68, 0.35)';
          status.style.color = '#f87171';
          status.innerHTML = '<strong>Submission Error:</strong> Please email me directly at: abdulrahmanmohamedfathi@gmail.com';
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

    if (openBtn && modal) {
      openBtn.addEventListener('click', function() {
        modal.style.display = 'flex';
      });
    }

    if (closeBtn && modal) {
      closeBtn.addEventListener('click', function() {
        modal.style.display = 'none';
      });
    }

    if (modal) {
      modal.addEventListener('click', function(e) {
        if (e.target === modal) {
          modal.style.display = 'none';
        }
      });
    }

    if (form && status && submitBtn) {
      form.addEventListener('submit', function(e) {
        e.preventDefault();

        submitBtn.disabled = true;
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
          status.innerHTML = '<strong>Thank you!</strong> Nomination received.';
          form.reset();
          setTimeout(function() {
            modal.style.display = 'none';
            status.style.display = 'none';
          }, 2500);
        })
        .catch(function() {
          status.style.display = 'block';
          status.style.background = 'rgba(239, 68, 68, 0.12)';
          status.style.border = '1px solid rgba(239, 68, 68, 0.35)';
          status.style.color = '#f87171';
          status.innerHTML = '<strong>Error:</strong> Please try again later.';
        })
        .finally(function() {
          submitBtn.disabled = false;
        });
      });
    }
  })();
</script>
