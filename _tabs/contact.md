---
layout: page
icon: fi fi-br-paper-plane
order: 8
title: Contact Me
permalink: /contact-me/
image: /assets/images/site/preview.jpg
hide_stats: true
---

<style>
  .contact-container {
    max-width: 860px;
    margin: 0.5rem auto 3.5rem;
  }

  /* ── Header Hero ── */
  .contact-hero {
    position: relative;
    padding: 2rem 2.2rem;
    border-radius: 14px;
    background: #000000;
    border: 1px solid #2f3336;
    box-shadow: 0 4px 20px rgba(1, 4, 9, 0.45);
    margin-bottom: 2rem;
  }

  html[data-mode="light"] .contact-hero,
  html[data-bs-theme="light"] .contact-hero {
    background: #ffffff;
    border-color: #d0d7de;
    box-shadow: 0 2px 12px rgba(140, 149, 159, 0.15);
  }

  .contact-hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding: 0.28rem 0.75rem;
    border-radius: 20px;
    font-size: 0.74rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    background: rgba(56, 189, 248, 0.12);
    color: #38bdf8;
    border: 1px solid rgba(56, 189, 248, 0.25);
    margin-bottom: 0.85rem;
  }

  .contact-title {
    font-size: 1.95rem;
    font-weight: 800;
    letter-spacing: -0.025em;
    color: #f0f6fc;
    margin-bottom: 0.55rem;
    line-height: 1.25;
  }

  html[data-mode="light"] .contact-title,
  html[data-bs-theme="light"] .contact-title {
    color: #1f2328 !important;
  }

  .contact-desc {
    font-size: 0.95rem;
    line-height: 1.65;
    color: #8b949e;
    margin: 0;
  }

  html[data-mode="light"] .contact-desc,
  html[data-bs-theme="light"] .contact-desc {
    color: #57606a !important;
  }

  /* ── SLAs & Assurance Row ── */
  .contact-sla-row {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 0.85rem;
    margin-bottom: 2rem;
  }

  @media (max-width: 640px) {
    .contact-sla-row {
      grid-template-columns: 1fr;
    }
  }

  .contact-sla-card {
    border-radius: 10px;
    background: #000000;
    border: 1px solid #2f3336;
    padding: 0.9rem 1rem;
    display: flex;
    align-items: center;
    gap: 0.75rem;
    box-sizing: border-box;
  }

  html[data-mode="light"] .contact-sla-card,
  html[data-bs-theme="light"] .contact-sla-card {
    background: #ffffff;
    border-color: #d0d7de;
  }

  .contact-sla-icon {
    width: 32px;
    height: 32px;
    min-width: 32px;
    border-radius: 8px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.95rem;
  }

  .contact-sla-text h4 {
    font-size: 0.84rem;
    font-weight: 700;
    color: #f0f6fc;
    margin: 0;
  }

  html[data-mode="light"] .contact-sla-text h4 {
    color: #1f2328;
  }

  .contact-sla-text p {
    font-size: 0.74rem;
    color: #8b949e;
    margin: 0;
  }

  /* ── Channels Grid ── */
  .contact-channels-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 1rem;
    margin-bottom: 2rem;
  }

  @media (max-width: 640px) {
    .contact-channels-grid {
      grid-template-columns: 1fr;
    }
  }

  .channel-card {
    border-radius: 12px;
    background: #000000;
    border: 1px solid #2f3336;
    padding: 1.15rem 1.25rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1);
    box-sizing: border-box;
  }

  .channel-card:hover {
    transform: translateY(-2px);
    border-color: #58a6ff;
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.45);
  }

  html[data-mode="light"] .channel-card,
  html[data-bs-theme="light"] .channel-card {
    background: #ffffff;
    border-color: #d0d7de;
  }

  html[data-mode="light"] .channel-card:hover,
  html[data-bs-theme="light"] .channel-card:hover {
    border-color: #0969da;
    box-shadow: 0 4px 14px rgba(9, 105, 218, 0.12);
  }

  .channel-left {
    display: flex;
    align-items: center;
    gap: 0.85rem;
    overflow: hidden;
  }

  .channel-icon {
    width: 40px;
    height: 40px;
    min-width: 40px;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.15rem;
  }

  .channel-info h3 {
    font-size: 0.95rem;
    font-weight: 700;
    color: #f0f6fc;
    margin: 0 0 0.15rem 0;
  }

  html[data-mode="light"] .channel-info h3 {
    color: #1f2328;
  }

  .channel-info span {
    font-size: 0.78rem;
    color: #8b949e;
    display: block;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }

  .channel-actions {
    display: flex;
    align-items: center;
    gap: 0.45rem;
  }

  .channel-action-btn {
    width: 32px;
    height: 32px;
    border-radius: 6px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.1);
    color: #c9d1d9;
    text-decoration: none !important;
    font-size: 0.85rem;
    transition: all 0.18s ease;
    cursor: pointer;
  }

  .channel-action-btn:hover {
    background: #1d9bf0;
    color: #ffffff;
    border-color: #1d9bf0;
    transform: scale(1.05);
  }

  html[data-mode="light"] .channel-action-btn,
  html[data-bs-theme="light"] .channel-action-btn {
    background: #f6f8fa;
    border-color: #d0d7de;
    color: #57606a;
  }

  html[data-mode="light"] .channel-action-btn:hover,
  html[data-bs-theme="light"] .channel-action-btn:hover {
    background: #0969da;
    color: #ffffff;
    border-color: #0969da;
  }

  /* ── Form Card ── */
  .contact-form-card {
    border-radius: 14px;
    background: #000000;
    border: 1px solid #2f3336;
    padding: 2rem 2.2rem;
    box-shadow: 0 4px 20px rgba(1, 4, 9, 0.45);
    box-sizing: border-box;
  }

  html[data-mode="light"] .contact-form-card,
  html[data-bs-theme="light"] .contact-form-card {
    background: #ffffff;
    border-color: #d0d7de;
    box-shadow: 0 2px 12px rgba(140, 149, 159, 0.15);
  }

  .form-header-title {
    font-size: 1.25rem;
    font-weight: 700;
    color: #f0f6fc;
    margin-bottom: 0.35rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
  }

  html[data-mode="light"] .form-header-title {
    color: #1f2328;
  }

  .form-header-subtitle {
    font-size: 0.86rem;
    color: #8b949e;
    margin-bottom: 1.5rem;
  }

  .form-grid-2 {
    display: grid;
    grid-template-columns: 1fr;
    gap: 1.15rem;
    margin-bottom: 1.15rem;
  }

  @media (min-width: 640px) {
    .form-grid-2 {
      grid-template-columns: 1fr 1fr;
    }
  }

  .form-group {
    display: flex;
    flex-direction: column;
    gap: 0.45rem;
    margin-bottom: 1.15rem;
  }

  .form-label {
    font-size: 0.84rem;
    font-weight: 600;
    color: #c9d1d9;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }

  html[data-mode="light"] .form-label {
    color: #24292f;
  }

  .form-hint {
    font-size: 0.72rem;
    font-weight: 400;
    color: #8b949e;
  }

  .form-input,
  .form-select,
  .form-textarea {
    width: 100%;
    padding: 0.7rem 0.95rem;
    border-radius: 8px;
    background: #0d1117;
    border: 1px solid #30363d;
    color: #f0f6fc;
    font-size: 0.9rem;
    font-family: inherit;
    transition: all 0.2s ease;
    box-sizing: border-box;
  }

  .form-input:focus,
  .form-select:focus,
  .form-textarea:focus {
    outline: none;
    border-color: #38bdf8;
    box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.2);
    background: #161b22;
  }

  html[data-mode="light"] .form-input,
  html[data-mode="light"] .form-select,
  html[data-mode="light"] .form-textarea,
  html[data-bs-theme="light"] .form-input,
  html[data-bs-theme="light"] .form-select,
  html[data-bs-theme="light"] .form-textarea {
    background: #ffffff;
    border-color: #d0d7de;
    color: #1f2328;
  }

  html[data-mode="light"] .form-input:focus,
  html[data-mode="light"] .form-select:focus,
  html[data-mode="light"] .form-textarea:focus {
    border-color: #0969da;
    box-shadow: 0 0 0 3px rgba(9, 105, 218, 0.15);
  }

  .form-textarea {
    resize: vertical;
    min-height: 120px;
    line-height: 1.55;
  }

  .char-counter-row {
    display: flex;
    justify-content: flex-end;
    font-size: 0.74rem;
    color: #8b949e;
    margin-top: 0.25rem;
  }

  .form-submit-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 1rem;
    margin-top: 1.5rem;
  }

  .form-submit-btn {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    padding: 0.7rem 1.75rem;
    border-radius: 8px;
    font-size: 0.92rem;
    font-weight: 700;
    color: #ffffff;
    background: #1d9bf0;
    border: none;
    cursor: pointer;
    transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1);
  }

  .form-submit-btn:hover {
    background: #1a8cd8;
    box-shadow: 0 4px 16px rgba(29, 155, 240, 0.4);
    transform: translateY(-1px);
  }

  .form-direct-mail {
    font-size: 0.82rem;
    color: #8b949e;
  }

  .form-direct-mail a {
    color: #58a6ff;
    text-decoration: none;
    font-weight: 600;
  }

  .form-direct-mail a:hover {
    text-decoration: underline;
  }

  /* ── Status Feedback ── */
  .form-status-alert {
    display: none;
    padding: 0.85rem 1.15rem;
    border-radius: 8px;
    margin-top: 1.25rem;
    font-size: 0.86rem;
    line-height: 1.5;
  }

  .form-status-alert.success {
    display: flex;
    align-items: center;
    gap: 0.65rem;
    background: rgba(34, 197, 94, 0.12);
    color: #4ade80;
    border: 1px solid rgba(34, 197, 94, 0.3);
  }

  .form-status-alert.error {
    display: flex;
    align-items: center;
    gap: 0.65rem;
    background: rgba(239, 68, 68, 0.12);
    color: #f87171;
    border: 1px solid rgba(239, 68, 68, 0.3);
  }

  /* Fast Toast Notification */
  .copy-toast {
    position: fixed;
    bottom: 2rem;
    right: 2rem;
    background: #161b22;
    color: #f0f6fc;
    border: 1px solid #30363d;
    padding: 0.65rem 1.15rem;
    border-radius: 8px;
    font-size: 0.85rem;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.6);
    display: none;
    align-items: center;
    gap: 0.5rem;
    z-index: 9999;
  }
</style>

<div class="contact-container">
  <!-- Hero Section -->
  <header class="contact-hero">
    <div class="contact-hero-badge">
      <i class="fi fi-br-paper-plane"></i>
      <span>Secure Communications</span>
    </div>
    <h1 class="contact-title">Let's Connect</h1>
    <p class="contact-desc">
      Have a technical question regarding a writeup, interested in security assessments, or want to discuss offensive research? Reach out through any verified channel below or submit an encrypted inquiry.
    </p>
  </header>

  <!-- SLAs & Guarantees -->
  <section class="contact-sla-row">
    <div class="contact-sla-card">
      <div class="contact-sla-icon" style="background: rgba(56, 189, 248, 0.12); color: #38bdf8;">
        <i class="fi fi-br-clock"></i>
      </div>
      <div class="contact-sla-text">
        <h4>&lt; 12h Response</h4>
        <p>Prompt reply for technical queries</p>
      </div>
    </div>

    <div class="contact-sla-card">
      <div class="contact-sla-icon" style="background: rgba(34, 197, 94, 0.12); color: #4ade80;">
        <i class="fi fi-br-shield-check"></i>
      </div>
      <div class="contact-sla-text">
        <h4>Confidential</h4>
        <p>Vulnerability disclosures respected</p>
      </div>
    </div>

    <div class="contact-sla-card">
      <div class="contact-sla-icon" style="background: rgba(168, 85, 247, 0.12); color: #c084fc;">
        <i class="fi fi-br-lock"></i>
      </div>
      <div class="contact-sla-text">
        <h4>PGP Encrypted</h4>
        <p>Secure channel upon request</p>
      </div>
    </div>
  </section>

  <!-- Direct Channels Grid -->
  <section class="contact-channels-grid">
    <!-- Email Card -->
    <div class="channel-card">
      <div class="channel-left">
        <div class="channel-icon" style="background: rgba(239, 68, 68, 0.12); color: #f87171;">
          <i class="fi fi-br-envelope"></i>
        </div>
        <div class="channel-info">
          <h3>Direct Email</h3>
          <span>abdulrahmanmohamedfathi@gmail.com</span>
        </div>
      </div>
      <div class="channel-actions">
        <button type="button" class="channel-action-btn copy-btn" data-copy="abdulrahmanmohamedfathi@gmail.com" title="Copy Email">
          <i class="fi fi-br-copy"></i>
        </button>
        <a href="mailto:abdulrahmanmohamedfathi@gmail.com" class="channel-action-btn" title="Open Mail Client">
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </div>

    <!-- LinkedIn Card -->
    <div class="channel-card">
      <div class="channel-left">
        <div class="channel-icon" style="background: rgba(10, 102, 194, 0.12); color: #0a66c2;">
          <i class="fab fa-linkedin"></i>
        </div>
        <div class="channel-info">
          <h3>LinkedIn</h3>
          <span>linkedin.com/in/3bdo-fathi</span>
        </div>
      </div>
      <div class="channel-actions">
        <a href="https://www.linkedin.com/in/3bdo-fathi" target="_blank" rel="noopener noreferrer" class="channel-action-btn" title="Visit LinkedIn">
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </div>

    <!-- GitHub Card -->
    <div class="channel-card">
      <div class="channel-left">
        <div class="channel-icon" style="background: rgba(255, 255, 255, 0.08); color: #f0f6fc;">
          <i class="fab fa-github"></i>
        </div>
        <div class="channel-info">
          <h3>GitHub</h3>
          <span>github.com/3bdo-fathi</span>
        </div>
      </div>
      <div class="channel-actions">
        <a href="https://github.com/3bdo-fathi" target="_blank" rel="noopener noreferrer" class="channel-action-btn" title="Visit GitHub">
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </div>

    <!-- Telegram Card -->
    <div class="channel-card">
      <div class="channel-left">
        <div class="channel-icon" style="background: rgba(36, 161, 222, 0.12); color: #24a1de;">
          <i class="fab fa-telegram-plane"></i>
        </div>
        <div class="channel-info">
          <h3>Telegram</h3>
          <span>@x3bdo (Direct Chat)</span>
        </div>
      </div>
      <div class="channel-actions">
        <a href="https://t.me/x3bdo" target="_blank" rel="noopener noreferrer" class="channel-action-btn" title="Open Telegram">
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </div>
  </section>

  <!-- Interactive Contact Form -->
  <section class="contact-form-card">
    <div class="form-header-title">
      <i class="fi fi-br-paper-plane" style="color: #38bdf8;"></i>
      <span>Send Direct Message</span>
    </div>
    <p class="form-header-subtitle">
      Fill out the form below. Messages are routed straight to my primary inbox.
    </p>

    <form id="contact-form" action="https://formsubmit.co/ajax/abdulrahmanmohamedfathi@gmail.com" method="POST">
      <input type="hidden" name="_captcha" value="false">
      <input type="hidden" name="_template" value="table">
      <input type="text" name="_honey" style="display:none">
      <div class="form-grid-2">
        <div class="form-group">
          <label for="c-name" class="form-label">
            <span>Your Name *</span>
          </label>
          <input type="text" id="c-name" name="name" class="form-input" placeholder="e.g. John Doe / 0xResearcher" required>
        </div>

        <div class="form-group">
          <label for="c-email" class="form-label">
            <span>Your Email *</span>
          </label>
          <input type="email" id="c-email" name="email" class="form-input" placeholder="name@domain.com" required>
        </div>
      </div>

      <div class="form-grid-2">
        <div class="form-group">
          <label for="c-type" class="form-label">
            <span>Inquiry Category *</span>
          </label>
          <select id="c-type" name="category" class="form-select" required>
            <option value="Security Consultation">Security Assessment / Pentesting</option>
            <option value="Technical Question">Technical Question on Writeups</option>
            <option value="Vulnerability Report">Vulnerability / Bug Disclosure</option>
            <option value="Collaboration">Collaboration / Hiring</option>
            <option value="General Inquiry">General Feedback / Other</option>
          </select>
        </div>

        <div class="form-group">
          <label for="c-subject" class="form-label">
            <span>Subject *</span>
          </label>
          <input type="text" id="c-subject" name="subject" class="form-input" placeholder="Brief topic summary" required>
        </div>
      </div>

      <div class="form-group">
        <label for="c-message" class="form-label">
          <span>Message *</span>
          <span class="form-hint">Detailed context helps faster turnaround</span>
        </label>
        <textarea id="c-message" name="message" class="form-textarea" placeholder="Detail your project, technical question, or scope..." maxlength="2000" required></textarea>
        <div class="char-counter-row">
          <span id="c-char-count">0 / 2000</span>
        </div>
      </div>

      <div class="form-submit-row">
        <button type="submit" id="c-submit-btn" class="form-submit-btn">
          <i class="fi fi-br-paper-plane"></i>
          <span>Send Message</span>
        </button>

        <div class="form-direct-mail">
          Prefer your email client? <a href="mailto:abdulrahmanmohamedfathi@gmail.com?subject=Security%20Inquiry">Mail Directly &rarr;</a>
        </div>
      </div>

      <div id="c-status-alert" class="form-status-alert"></div>
    </form>
  </section>
</div>

<!-- Fast Toast Notification -->
<div id="copy-toast" class="copy-toast">
  <i class="fi fi-br-check" style="color: #4ade80;"></i>
  <span id="toast-text">Copied to clipboard!</span>
</div>

<script>
  (function () {
    // Copy buttons handler
    const copyBtns = document.querySelectorAll('.copy-btn');
    const toast = document.getElementById('copy-toast');
    const toastText = document.getElementById('toast-text');

    copyBtns.forEach(btn => {
      btn.addEventListener('click', function () {
        const text = btn.getAttribute('data-copy');
        if (text) {
          navigator.clipboard.writeText(text).then(() => {
            if (toast) {
              toastText.textContent = 'Copied ' + text;
              toast.style.display = 'flex';
              setTimeout(() => { toast.style.display = 'none'; }, 2500);
            }
          });
        }
      });
    });

    // Form logic
    const form = document.getElementById('contact-form');
    const msg = document.getElementById('c-message');
    const counter = document.getElementById('c-char-count');
    const submitBtn = document.getElementById('c-submit-btn');
    const alertBox = document.getElementById('c-status-alert');

    if (msg && counter) {
      msg.addEventListener('input', () => {
        counter.textContent = msg.value.length + ' / 2000';
      });
    }

    if (form) {
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        submitBtn.disabled = true;
        submitBtn.innerHTML = '<i class="fi fi-br-clock"></i> Dispatching...';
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
            alertBox.className = 'form-status-alert success';
            alertBox.innerHTML = '<i class="fi fi-br-check"></i> <div><strong>Message Dispatched Successfully!</strong><br>Thank you for reaching out. I will respond to your inquiry shortly.</div>';
            alertBox.style.display = 'flex';
            form.reset();
            if (counter) counter.textContent = '0 / 2000';
          } else {
            throw new Error(data.message || 'Submission failed');
          }
        })
        .catch(() => {
          alertBox.className = 'form-status-alert error';
          alertBox.innerHTML = '<i class="fi fi-br-cross-circle"></i> <div>Failed to route through web form. Please email directly at <a href="mailto:abdulrahmanmohamedfathi@gmail.com" style="color: inherit; text-decoration: underline;">abdulrahmanmohamedfathi@gmail.com</a></div>';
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
