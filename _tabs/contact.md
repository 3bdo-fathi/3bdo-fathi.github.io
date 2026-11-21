---
layout: page
icon: fi fi-br-paper-plane
order: 6
title: Contact Me
permalink: /contact-me/
image: /assets/images/site/preview.jpg
hide_stats: true
description: "Get in touch with Abdulrahman M. Fathi (0x3bdo) about security research, collaboration, corrections or questions on a writeup."
---

<style>
  /* Remove duplicate dynamic page title from layout */
  h1.dynamic-title {
    display: none !important;
  }

  .contact-wrap {
    max-width: 760px;
    margin: 0.5rem auto 3.5rem;
    font-size: 0.95rem;
    line-height: 1.7;
  }

  /* ── Header ── */
  .contact-header {
    text-align: center;
    padding-bottom: 1.75rem;
    margin-bottom: 2rem;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
  }

  html[data-mode="light"] .contact-header,
  html[data-bs-theme="light"] .contact-header {
    border-bottom-color: rgba(0, 0, 0, 0.08);
  }

  .contact-title {
    font-size: 1.85rem;
    font-weight: 800;
    color: #f0f6fc;
    letter-spacing: -0.025em;
    margin-bottom: 0.45rem;
  }

  html[data-mode="light"] .contact-title,
  html[data-bs-theme="light"] .contact-title {
    color: #0f172a;
  }

  .contact-subtitle {
    font-size: 0.94rem;
    color: #94a3b8;
    max-width: 580px;
    margin: 0 auto;
    line-height: 1.6;
  }

  html[data-mode="light"] .contact-subtitle,
  html[data-bs-theme="light"] .contact-subtitle {
    color: #475569;
  }

  /* ── Direct Channels Row ── */
  .channels-row {
    display: grid;
    grid-template-columns: 1fr;
    gap: 0.75rem;
    margin-bottom: 2rem;
  }

  @media (min-width: 540px) {
    .channels-row {
      grid-template-columns: repeat(2, 1fr);
    }
  }

  .channel-pill {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0.85rem 1.15rem;
    border-radius: 9px;
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.07);
    text-decoration: none !important;
    transition: all 0.18s ease;
    gap: 0.75rem;
  }

  .channel-pill:hover {
    background: rgba(255, 255, 255, 0.05);
    border-color: rgba(56, 189, 248, 0.35);
    transform: translateY(-1px);
  }

  html[data-mode="light"] .channel-pill {
    background: #ffffff;
    border-color: #e2e8f0;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.03);
  }

  html[data-mode="light"] .channel-pill:hover {
    border-color: var(--tac-green);
    background: #f8fafc;
    box-shadow: 0 3px 10px color-mix(in srgb, var(--tac-green) 10%, transparent);
  }

  .channel-left {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    min-width: 0;
  }

  .channel-icon {
    font-size: 1.15rem;
    display: flex;
    align-items: center;
    justify-content: center;
    width: 28px;
    height: 28px;
    flex-shrink: 0;
  }

  .channel-icon-gh {
    color: #cbd5e1;
  }

  html[data-mode="light"] .channel-icon-gh,
  html[data-bs-theme="light"] .channel-icon-gh {
    color: #1e293b;
  }

  .channel-meta {
    display: flex;
    flex-direction: column;
    min-width: 0;
  }

  .channel-label {
    font-size: 0.75rem;
    color: #64748b;
    text-transform: uppercase;
    font-weight: 600;
    letter-spacing: 0.03em;
  }

  .channel-value {
    font-size: 0.88rem;
    font-weight: 600;
    color: #f1f5f9;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }

  html[data-mode="light"] .channel-value {
    color: #0f172a;
  }

  .channel-arrow {
    color: #64748b;
    font-size: 0.8rem;
    transition: transform 0.18s ease, color 0.18s ease;
  }

  .channel-pill:hover .channel-arrow {
    color: var(--tac-green, var(--tac-green));
    transform: translateX(2px);
  }

  /* ── Contact Form Card ── */
  .simple-form-card {
    border-radius: 12px;
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.07);
    padding: 1.75rem 1.6rem;
    margin-bottom: 2rem;
  }

  @media (min-width: 640px) {
    .simple-form-card {
      padding: 2rem 2.2rem;
    }
  }

  html[data-mode="light"] .simple-form-card {
    background: #ffffff;
    border-color: #e2e8f0;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.04);
  }

  .form-title {
    font-size: 1.15rem;
    font-weight: 700;
    color: #f1f5f9;
    margin: 0 0 0.35rem 0;
    display: flex;
    align-items: center;
    gap: 0.5rem;
  }

  html[data-mode="light"] .form-title {
    color: #0f172a;
  }

  .form-title i {
    color: var(--tac-green, var(--tac-green));
    font-size: 1rem;
  }

  .form-subtitle {
    font-size: 0.86rem;
    color: #94a3b8;
    margin: 0 0 1.5rem 0;
  }

  html[data-mode="light"] .form-subtitle {
    color: #64748b;
  }

  .form-row-2 {
    display: grid;
    grid-template-columns: 1fr;
    gap: 1rem;
    margin-bottom: 1rem;
  }

  @media (min-width: 600px) {
    .form-row-2 {
      grid-template-columns: 1fr 1fr;
    }
  }

  .form-field {
    display: flex;
    flex-direction: column;
    gap: 0.35rem;
    margin-bottom: 1rem;
  }

  .form-label {
    font-size: 0.82rem;
    font-weight: 600;
    color: #cbd5e1;
  }

  html[data-mode="light"] .form-label {
    color: #334155;
  }

  .form-input,
  .form-textarea {
    width: 100%;
    border-radius: 8px;
    padding: 0.65rem 0.9rem;
    font-size: 0.9rem;
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.1);
    color: #f1f5f9;
    box-sizing: border-box;
    transition: all 0.18s ease;
    font-family: inherit;
  }

  html[data-mode="light"] .form-input,
  html[data-mode="light"] .form-textarea {
    background: #f8fafc;
    border-color: #cbd5e1;
    color: #0f172a;
  }

  .form-input:focus,
  .form-textarea:focus {
    outline: none;
    border-color: var(--tac-green, var(--tac-green));
    background: rgba(255, 255, 255, 0.06);
    box-shadow: 0 0 0 3px color-mix(in srgb, var(--tac-green) 20%, transparent);
  }

  html[data-mode="light"] .form-input:focus,
  html[data-mode="light"] .form-textarea:focus {
    border-color: var(--tac-green);
    background: #ffffff;
    box-shadow: 0 0 0 3px color-mix(in srgb, var(--tac-green) 15%, transparent);
  }

  .form-textarea {
    min-height: 120px;
    resize: vertical;
    line-height: 1.6;
  }

  .form-actions {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 1rem;
    margin-top: 1.25rem;
  }

  .submit-btn {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding: 0.55rem 1.35rem;
    border-radius: 8px;
    font-size: 0.88rem;
    font-weight: 700;
    background: var(--tac-green, var(--tac-green));
    border: 1px solid var(--tac-green, var(--tac-green));
    color: #090c0a;
    cursor: pointer;
    transition: all 0.18s ease;
  }

  .submit-btn:hover {
    background: var(--tac-green);
    border-color: var(--tac-green);
    box-shadow: 0 4px 12px color-mix(in srgb, var(--tac-green) 30%, transparent);
    transform: translateY(-1px);
  }

  html[data-mode="light"] .submit-btn,
  html[data-bs-theme="light"] .submit-btn {
    background: var(--tac-green);
    border-color: var(--tac-green);
    color: #ffffff;
  }

  html[data-mode="light"] .submit-btn:hover,
  html[data-bs-theme="light"] .submit-btn:hover {
    background: #047857;
    border-color: #047857;
  }

  .submit-btn:disabled {
    opacity: 0.6;
    cursor: not-allowed;
    transform: none !important;
  }

  .direct-email-wrap {
    display: inline-flex;
    align-items: center;
    gap: 0.65rem;
    font-size: 0.86rem;
    color: #64748b;
    flex-wrap: wrap;
  }

  .direct-email-link-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding: 0.42rem 0.95rem;
    border-radius: 8px;
    font-size: 0.82rem;
    font-weight: 600;
    color: var(--tac-green, var(--tac-green));
    background: color-mix(in srgb, var(--tac-green) 8%, transparent);
    border: 1px solid color-mix(in srgb, var(--tac-green) 22%, transparent);
    text-decoration: none !important;
    transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1);
  }

  .direct-email-link-pill:hover {
    background: color-mix(in srgb, var(--tac-green) 16%, transparent);
    border-color: color-mix(in srgb, var(--tac-green) 45%, transparent);
    color: #ffffff;
    transform: translateY(-1px);
    box-shadow: 0 4px 14px color-mix(in srgb, var(--tac-green) 20%, transparent);
  }

  .direct-email-link-pill i {
    font-size: 0.8rem;
  }

  html[data-mode="light"] .direct-email-wrap {
    color: #64748b;
  }

  html[data-mode="light"] .direct-email-link-pill {
    background: color-mix(in srgb, var(--tac-green) 8%, transparent);
    border-color: color-mix(in srgb, var(--tac-green) 25%, transparent);
    color: var(--tac-green);
  }

  html[data-mode="light"] .direct-email-link-pill:hover {
    background: var(--tac-green);
    color: #ffffff;
    box-shadow: 0 4px 14px color-mix(in srgb, var(--tac-green) 25%, transparent);
  }

  /* Status Alert */
  .status-alert {
    padding: 0.85rem 1.15rem;
    border-radius: 8px;
    font-size: 0.86rem;
    line-height: 1.5;
    margin-top: 1.25rem;
    display: none;
    align-items: flex-start;
    gap: 0.65rem;
  }

  .status-alert.success {
    background: rgba(34, 197, 94, 0.1);
    border: 1px solid rgba(34, 197, 94, 0.3);
    color: #4ade80;
  }

  .status-alert.error {
    background: rgba(239, 68, 68, 0.1);
    border: 1px solid rgba(239, 68, 68, 0.3);
    color: #f87171;
  }
</style>

<div class="contact-wrap">

  <!-- Header -->
  <header class="contact-header">
    <h1 class="contact-title">Contact Me</h1>
    <p class="contact-subtitle">
      Have a security inquiry, vulnerability report, pentest engagement, or technical question? Reach out through any channel below.
    </p>
  </header>

  <!-- Clean Channels Grid -->
  <div class="channels-row">
    <!-- Direct Email -->
    <a href="mailto:abdulrahmanmohamedfathi@gmail.com" class="channel-pill">
      <div class="channel-left">
        <span class="channel-icon" style="color: var(--tac-green, var(--tac-green));"><i class="fi fi-br-envelope"></i></span>
        <div class="channel-meta">
          <span class="channel-label">Email</span>
          <span class="channel-value">abdulrahmanmohamedfathi@gmail.com</span>
        </div>
      </div>
      <i class="fi fi-br-arrow-right channel-arrow"></i>
    </a>

    <!-- LinkedIn -->
    <a href="https://www.linkedin.com/in/3bdo-fathi" target="_blank" rel="noopener noreferrer" class="channel-pill">
      <div class="channel-left">
        <span class="channel-icon" style="color: #0a66c2;"><i class="fab fa-linkedin"></i></span>
        <div class="channel-meta">
          <span class="channel-label">LinkedIn</span>
          <span class="channel-value">linkedin.com/in/3bdo-fathi</span>
        </div>
      </div>
      <i class="fi fi-br-arrow-up-right channel-arrow"></i>
    </a>

    <!-- GitHub -->
    <a href="https://github.com/3bdo-fathi" target="_blank" rel="noopener noreferrer" class="channel-pill">
      <div class="channel-left">
        <span class="channel-icon channel-icon-gh"><i class="fab fa-github"></i></span>
        <div class="channel-meta">
          <span class="channel-label">GitHub</span>
          <span class="channel-value">github.com/3bdo-fathi</span>
        </div>
      </div>
      <i class="fi fi-br-arrow-up-right channel-arrow"></i>
    </a>

    <!-- Telegram -->
    <a href="https://t.me/abdofathii" target="_blank" rel="noopener noreferrer" class="channel-pill">
      <div class="channel-left">
        <span class="channel-icon" style="color: #24a1de;"><i class="fab fa-telegram"></i></span>
        <div class="channel-meta">
          <span class="channel-label">Telegram</span>
          <span class="channel-value">@abdofathii</span>
        </div>
      </div>
      <i class="fi fi-br-arrow-up-right channel-arrow"></i>
    </a>
  </div>

  <!-- Simple Direct Message Form -->
  <div class="simple-form-card">
    <div class="form-title">
      <i class="fi fi-br-paper-plane"></i>
      <span>Send Direct Message</span>
    </div>
    <p class="form-subtitle">
      Messages are delivered directly to my inbox via encrypted dispatch.
    </p>

    <form id="contact-form" action="https://formsubmit.co/ajax/abdulrahmanmohamedfathi@gmail.com" method="POST">
      <input type="hidden" name="_captcha" value="false">
      <input type="hidden" name="_template" value="table">
      <input type="text" name="_honey" style="display:none">

      <div class="form-row-2">
        <div class="form-field">
          <label for="c-name" class="form-label">Your Name *</label>
          <input type="text" id="c-name" name="name" class="form-input" placeholder="e.g. 0xResearcher" required>
        </div>

        <div class="form-field">
          <label for="c-email" class="form-label">Your Email *</label>
          <input type="email" id="c-email" name="email" class="form-input" placeholder="name@domain.com" required>
        </div>
      </div>

      <div class="form-field">
        <label for="c-subject" class="form-label">Subject *</label>
        <input type="text" id="c-subject" name="subject" class="form-input" placeholder="Brief subject or inquiry topic" required>
      </div>

      <div class="form-field">
        <label for="c-message" class="form-label">Message *</label>
        <textarea id="c-message" name="message" class="form-textarea" placeholder="Detail your project, technical question, or scope..." required></textarea>
      </div>

      <div class="form-actions">
        <button type="submit" id="c-submit-btn" class="submit-btn">
          <i class="fi fi-br-paper-plane"></i>
          <span>Send Message</span>
        </button>

        <div class="direct-email-wrap">
          <span>Prefer mail client?</span>
          <a href="mailto:abdulrahmanmohamedfathi@gmail.com" class="direct-email-link-pill">
            <i class="fi fi-br-envelope"></i>
            <span>Send Email</span>
            <i class="fi fi-br-arrow-right"></i>
          </a>
        </div>
      </div>

      <div id="c-status-alert" class="status-alert"></div>
    </form>
  </div>

</div>

<script>
  (function () {
    const form = document.getElementById('contact-form');
    const submitBtn = document.getElementById('c-submit-btn');
    const alertBox = document.getElementById('c-status-alert');

    if (form) {
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        submitBtn.disabled = true;
        submitBtn.innerHTML = '<i class="fi fi-br-clock"></i> Sending...';
        alertBox.style.display = 'none';

        const formData = new FormData(form);
        const object = {};
        formData.forEach((value, key) => { object[key] = value; });

        fetch(form.action, {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Accept': 'application/json'
          },
          body: JSON.stringify(object)
        })
        .then(res => res.json())
        .then(data => {
          if (data.success === 'true' || data.success === true) {
            alertBox.className = 'status-alert success';
            alertBox.innerHTML = '<i class="fi fi-br-check"></i> <div><strong>Message Sent Successfully!</strong><br>Thank you for reaching out. I will respond to your message shortly.</div>';
            alertBox.style.display = 'flex';
            form.reset();
          } else {
            throw new Error(data.message || 'Submission failed');
          }
        })
        .catch(() => {
          alertBox.className = 'status-alert error';
          alertBox.innerHTML = '<i class="fi fi-br-cross-circle"></i> <div>Failed to route via web form. Please email directly at <a href="mailto:abdulrahmanmohamedfathi@gmail.com" style="color: inherit; text-decoration: underline;">abdulrahmanmohamedfathi@gmail.com</a></div>';
          alertBox.style.display = 'flex';
        })
        .finally(() => {
          submitBtn.disabled = false;
          submitBtn.innerHTML = '<i class="fi fi-br-paper-plane"></i> Send Message';
        });
      });
    }
  })();
</script>
