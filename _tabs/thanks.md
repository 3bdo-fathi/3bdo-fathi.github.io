---
layout: page
icon: fi fi-br-award
order: 7
title: Thanks & Recognition
permalink: /thanks/
hide_stats: true
---

<style>
  /* Remove duplicate dynamic page title from layout */
  h1.dynamic-title {
    display: none !important;
  }

  .thanks-container {
    max-width: 880px;
    margin: 0.5rem auto 3.5rem;
  }

  /* ── Header Hero ── */
  .thanks-hero {
    position: relative;
    padding: 2rem 2.2rem;
    border-radius: 14px;
    background: #000000;
    border: 1px solid #2f3336;
    box-shadow: 0 4px 20px rgba(1, 4, 9, 0.45);
    margin-bottom: 2rem;
    display: flex;
    flex-direction: column;
    gap: 1.25rem;
  }

  @media (min-width: 768px) {
    .thanks-hero {
      flex-direction: row;
      align-items: center;
      justify-content: space-between;
    }
  }

  html[data-mode="light"] .thanks-hero,
  html[data-bs-theme="light"] .thanks-hero {
    background: #ffffff;
    border-color: #d0d7de;
    box-shadow: 0 2px 12px rgba(140, 149, 159, 0.15);
  }

  .thanks-hero-left {
    max-width: 540px;
  }

  .thanks-hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding: 0.28rem 0.75rem;
    border-radius: 20px;
    font-size: 0.74rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    background: rgba(251, 113, 133, 0.12);
    color: #fb7185;
    border: 1px solid rgba(251, 113, 133, 0.25);
    margin-bottom: 0.85rem;
  }

  .thanks-title {
    font-size: 1.95rem;
    font-weight: 800;
    letter-spacing: -0.025em;
    color: #f0f6fc;
    margin-bottom: 0.55rem;
    line-height: 1.25;
  }

  html[data-mode="light"] .thanks-title,
  html[data-bs-theme="light"] .thanks-title {
    color: #1f2328 !important;
  }

  .thanks-desc {
    font-size: 0.95rem;
    line-height: 1.6;
    color: #8b949e;
    margin: 0;
  }

  html[data-mode="light"] .thanks-desc,
  html[data-bs-theme="light"] .thanks-desc {
    color: #57606a !important;
  }

  .thanks-suggest-btn {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    padding: 0.75rem 1.45rem;
    border-radius: 8px;
    font-size: 0.9rem;
    font-weight: 700;
    color: #ffffff !important;
    background: linear-gradient(135deg, #e11d48 0%, #be123c 100%);
    border: 1px solid rgba(251, 113, 133, 0.3);
    cursor: pointer;
    text-decoration: none !important;
    white-space: nowrap;
    transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1);
    box-shadow: 0 4px 16px rgba(225, 29, 72, 0.35);
  }

  .thanks-suggest-btn:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 22px rgba(225, 29, 72, 0.5);
    background: linear-gradient(135deg, #f43f5e 0%, #e11d48 100%);
  }

  /* ── Compact Recognition Grid ── */
  .honors-grid {
    display: flex;
    flex-direction: column;
    gap: 1.15rem;
    margin-bottom: 2rem;
  }

  .honor-card {
    border-radius: 12px;
    background: #000000;
    border: 1px solid #2f3336;
    padding: 1.35rem 1.6rem;
    transition: transform 0.2s ease, border-color 0.2s ease;
    box-sizing: border-box;
  }

  .honor-card:hover {
    transform: translateY(-2px);
    border-color: #fb7185;
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.45);
  }

  html[data-mode="light"] .honor-card,
  html[data-bs-theme="light"] .honor-card {
    background: #ffffff;
    border-color: #d0d7de;
    box-shadow: 0 2px 8px rgba(140, 149, 159, 0.1);
  }

  html[data-mode="light"] .honor-card:hover,
  html[data-bs-theme="light"] .honor-card:hover {
    border-color: #e11d48;
    box-shadow: 0 4px 14px rgba(225, 29, 72, 0.15);
  }

  .honor-top {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 1rem;
    margin-bottom: 0.65rem;
  }

  .honor-profile {
    display: flex;
    align-items: center;
    gap: 0.85rem;
  }

  .honor-icon-box {
    width: 42px;
    height: 42px;
    min-width: 42px;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.15rem;
  }

  .honor-name-col h2 {
    font-size: 1.1rem;
    font-weight: 700;
    color: #f0f6fc;
    margin: 0;
    line-height: 1.3;
  }

  html[data-mode="light"] .honor-name-col h2 {
    color: #1f2328;
  }

  .honor-role-row {
    font-size: 0.82rem;
    color: #8b949e;
  }

  .honor-role-row a {
    color: #58a6ff;
    text-decoration: none;
    font-weight: 600;
  }

  .honor-role-row a:hover {
    text-decoration: underline;
  }

  .honor-pill {
    padding: 0.2rem 0.55rem;
    border-radius: 6px;
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
  }

  .honor-quote {
    font-size: 0.88rem;
    line-height: 1.6;
    color: #c9d1d9;
    margin: 0 0 0.85rem 0;
  }

  html[data-mode="light"] .honor-quote,
  html[data-bs-theme="light"] .honor-quote {
    color: #475569;
  }

  .honor-bottom-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 0.75rem;
    padding-top: 0.75rem;
    border-top: 1px solid rgba(255, 255, 255, 0.06);
  }

  html[data-mode="light"] .honor-bottom-row,
  html[data-bs-theme="light"] .honor-bottom-row {
    border-top-color: #d0d7de;
  }

  .honor-tags {
    display: flex;
    flex-wrap: wrap;
    gap: 0.35rem;
  }

  .honor-tag {
    font-size: 0.72rem;
    padding: 0.15rem 0.45rem;
    border-radius: 4px;
    background: rgba(255, 255, 255, 0.04);
    color: #8b949e;
    border: 1px solid rgba(255, 255, 255, 0.06);
  }

  html[data-mode="light"] .honor-tag,
  html[data-bs-theme="light"] .honor-tag {
    background: #f6f8fa;
    color: #57606a;
    border-color: #d0d7de;
  }

  .honor-link-btn {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    padding: 0.35rem 0.85rem;
    border-radius: 6px;
    font-size: 0.8rem;
    font-weight: 600;
    text-decoration: none !important;
    background: rgba(251, 113, 133, 0.1);
    color: #fb7185;
    border: 1px solid rgba(251, 113, 133, 0.25);
    transition: all 0.18s ease;
  }

  .honor-link-btn:hover {
    background: #fb7185;
    color: #ffffff;
    transform: translateY(-1px);
  }

  html[data-mode="light"] .honor-link-btn,
  html[data-bs-theme="light"] .honor-link-btn {
    background: rgba(225, 29, 72, 0.08);
    color: #e11d48;
    border-color: rgba(225, 29, 72, 0.25);
  }

  html[data-mode="light"] .honor-link-btn:hover,
  html[data-bs-theme="light"] .honor-link-btn:hover {
    background: #e11d48;
    color: #ffffff;
  }

  /* ── Interactive Suggestion Modal ── */
  .suggest-modal-backdrop {
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: 100vh;
    background: rgba(0, 0, 0, 0.75);
    backdrop-filter: blur(8px);
    -webkit-backdrop-filter: blur(8px);
    z-index: 99999;
    display: none;
    align-items: center;
    justify-content: center;
    padding: 1.25rem;
    box-sizing: border-box;
  }

  .suggest-modal-card {
    position: relative;
    width: 100%;
    max-width: 540px;
    border-radius: 14px;
    background: #000000;
    border: 1px solid #2f3336;
    padding: 2rem 2.2rem;
    box-shadow: 0 10px 35px rgba(0, 0, 0, 0.8);
    box-sizing: border-box;
    max-height: 90vh;
    overflow-y: auto;
  }

  html[data-mode="light"] .suggest-modal-card,
  html[data-bs-theme="light"] .suggest-modal-card {
    background: #ffffff;
    border-color: #d0d7de;
    box-shadow: 0 8px 30px rgba(0, 0, 0, 0.2);
  }

  .modal-close-btn {
    position: absolute;
    top: 1.25rem;
    right: 1.25rem;
    width: 32px;
    height: 32px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    border: 1px solid #30363d;
    background: #161b22;
    color: #8b949e;
    cursor: pointer;
    font-size: 1.1rem;
    transition: all 0.18s ease;
  }

  .modal-close-btn:hover {
    color: #ffffff;
    border-color: #f87171;
    background: rgba(239, 68, 68, 0.2);
  }

  html[data-mode="light"] .modal-close-btn {
    background: #f6f8fa;
    border-color: #d0d7de;
    color: #57606a;
  }

  .modal-title {
    font-size: 1.3rem;
    font-weight: 800;
    color: #f0f6fc;
    margin: 0 0 0.4rem 0;
  }

  html[data-mode="light"] .modal-title {
    color: #1f2328;
  }

  .modal-desc {
    font-size: 0.85rem;
    color: #8b949e;
    margin-bottom: 1.4rem;
    line-height: 1.55;
  }

  .modal-form-group {
    display: flex;
    flex-direction: column;
    gap: 0.35rem;
    margin-bottom: 1rem;
  }

  .modal-form-group label {
    font-size: 0.82rem;
    font-weight: 600;
    color: #c9d1d9;
  }

  html[data-mode="light"] .modal-form-group label {
    color: #24292f;
  }

  .modal-input,
  .modal-select,
  .modal-textarea {
    width: 100%;
    padding: 0.65rem 0.85rem;
    border-radius: 8px;
    background: #0d1117;
    border: 1px solid #30363d;
    color: #f0f6fc;
    font-size: 0.88rem;
    font-family: inherit;
    box-sizing: border-box;
    transition: all 0.2s ease;
  }

  .modal-input:focus,
  .modal-select:focus,
  .modal-textarea:focus {
    outline: none;
    border-color: #fb7185;
    box-shadow: 0 0 0 3px rgba(251, 113, 133, 0.2);
    background: #161b22;
  }

  html[data-mode="light"] .modal-input,
  html[data-mode="light"] .modal-select,
  html[data-mode="light"] .modal-textarea {
    background: #ffffff;
    border-color: #d0d7de;
    color: #1f2328;
  }

  .modal-submit-btn {
    width: 100%;
    padding: 0.75rem;
    border-radius: 8px;
    background: #e11d48;
    color: #ffffff;
    font-size: 0.92rem;
    font-weight: 700;
    border: none;
    cursor: pointer;
    transition: all 0.2s ease;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 0.5rem;
    margin-top: 0.5rem;
  }

  .modal-submit-btn:hover {
    background: #be123c;
    box-shadow: 0 4px 14px rgba(225, 29, 72, 0.4);
  }

  .modal-status-msg {
    display: none;
    padding: 0.75rem 1rem;
    border-radius: 8px;
    margin-top: 1rem;
    font-size: 0.84rem;
    line-height: 1.5;
  }

  .modal-status-msg.success {
    display: block;
    background: rgba(34, 197, 94, 0.12);
    color: #4ade80;
    border: 1px solid rgba(34, 197, 94, 0.3);
  }

  .modal-status-msg.error {
    display: block;
    background: rgba(239, 68, 68, 0.12);
    color: #f87171;
    border: 1px solid rgba(239, 68, 68, 0.3);
  }
</style>

<div class="thanks-container">
  <!-- Concise Honorable Hero -->
  <header class="thanks-hero">
    <div class="thanks-hero-left">
      <div class="thanks-hero-badge">
        <i class="fi fi-br-award"></i>
        <span>Community &amp; Recognition</span>
      </div>
      <h1 class="thanks-title">Special Thanks</h1>
      <p class="thanks-desc">
        Offensive security thrives on shared knowledge. This space honors mentors, outstanding researchers, and peers whose contributions directly inspire and advance our community.
      </p>
    </div>

    <div>
      <button type="button" class="thanks-suggest-btn" id="open-suggest-modal-btn">
        <i class="fi fi-br-plus"></i>
        <span>Suggest Resource / Contributor</span>
      </button>
    </div>
  </header>

  <!-- Focused Honors List -->
  <section class="honors-grid">

    <!-- 1. Tarek Mostafa (@0x7ORVS) -->
    <article class="honor-card">
      <div class="honor-top">
        <div class="honor-profile">
          <div class="honor-icon-box" style="background: rgba(168, 85, 247, 0.12); color: #c084fc; border: 1px solid rgba(168, 85, 247, 0.25);">
            <i class="fi fi-br-shield-check"></i>
          </div>
          <div class="honor-name-col">
            <h2>Tarek Mostafa (@0x7ORVS)</h2>
            <div class="honor-role-row">
              Malware Analyst &amp; Security Researcher &bull; <a href="https://7orvs.github.io/" target="_blank" rel="noopener noreferrer">0x70RVS Research Blog</a>
            </div>
          </div>
        </div>
        <span class="honor-pill" style="background: rgba(168, 85, 247, 0.15); color: #c084fc; border: 1px solid rgba(168, 85, 247, 0.3);">
          Malware &amp; RE
        </span>
      </div>
      <p class="honor-quote">
        Deepest gratitude and special recognition for exceptional security research in malware analysis, ransomware group dissections (NightSpire, Akira), and continuous dedication to elevating the offensive and reverse engineering community.
      </p>
      <div class="honor-bottom-row">
        <div class="honor-tags">
          <span class="honor-tag">Malware Analysis</span>
          <span class="honor-tag">Ransomware</span>
          <span class="honor-tag">Reverse Engineering</span>
        </div>
        <a href="https://7orvs.github.io/" target="_blank" rel="noopener noreferrer" class="honor-link-btn">
          <span>Visit Research</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- 2. Muhab Nasser (@Muhabzz) -->
    <article class="honor-card">
      <div class="honor-top">
        <div class="honor-profile">
          <div class="honor-icon-box" style="background: rgba(56, 189, 248, 0.12); color: #38bdf8; border: 1px solid rgba(56, 189, 248, 0.25);">
            <i class="fi fi-br-cube"></i>
          </div>
          <div class="honor-name-col">
            <h2>Muhab Nasser (@Muhabzz)</h2>
            <div class="honor-role-row">
              Security Researcher &bull; <a href="https://github.com/Muhabzz/CPTS-Arabic-Explanation" target="_blank" rel="noopener noreferrer">CPTS Arabic Explanation</a>
            </div>
          </div>
        </div>
        <span class="honor-pill" style="background: rgba(56, 189, 248, 0.15); color: #38bdf8; border: 1px solid rgba(56, 189, 248, 0.3);">
          HTB CPTS
        </span>
      </div>
      <p class="honor-quote">
        Tremendous appreciation for building the Arabic community guide for HackTheBox CPTS modules, breaking down complex pivoting, active directory concepts, and inspiring hundreds of aspiring penetration testers.
      </p>
      <div class="honor-bottom-row">
        <div class="honor-tags">
          <span class="honor-tag">CPTS Curriculum</span>
          <span class="honor-tag">Open Source</span>
          <span class="honor-tag">Community Guide</span>
        </div>
        <a href="https://github.com/Muhabzz/CPTS-Arabic-Explanation" target="_blank" rel="noopener noreferrer" class="honor-link-btn">
          <span>View GitHub</span>
          <i class="fi fi-br-arrow-up-right"></i>
        </a>
      </div>
    </article>

    <!-- 3. Red Nexus Academy & Hossam Shady -->
    <article class="honor-card">
      <div class="honor-top">
        <div class="honor-profile">
          <div class="honor-icon-box" style="background: rgba(239, 68, 68, 0.12); color: #f87171; border: 1px solid rgba(239, 68, 68, 0.25);">
            <i class="fi fi-br-bullseye"></i>
          </div>
          <div class="honor-name-col">
            <h2>Hossam Shady &bull; Red Nexus Academy</h2>
            <div class="honor-role-row">
              Founder, <a href="https://rednexus.academy/" target="_blank" rel="noopener noreferrer">Red Nexus Academy</a> &bull; <a href="https://www.linkedin.com/in/hossam-shady-123330193/" target="_blank" rel="noopener noreferrer"><i class="fab fa-linkedin"></i> Hossam Shady</a>
            </div>
          </div>
        </div>
        <span class="honor-pill" style="background: rgba(239, 68, 68, 0.15); color: #f87171; border: 1px solid rgba(239, 68, 68, 0.3);">
          Platform &amp; Methodology
        </span>
      </div>
      <p class="honor-quote">
        Deep gratitude to <strong>Hossam Shady</strong> and <strong>Red Nexus Academy</strong> for architecting and publishing the modular 8-phase interactive Bug Bounty and Web Pentest Methodology, empowering ethical hackers with structured reconnaissance and vulnerability validation workflows.
      </p>
      <div class="honor-bottom-row">
        <div class="honor-tags">
          <span class="honor-tag">Hossam Shady</span>
          <span class="honor-tag">Bug Bounty</span>
          <span class="honor-tag">Web Methodology</span>
          <span class="honor-tag">Red Nexus</span>
        </div>
        <div style="display: flex; gap: 0.5rem; flex-wrap: wrap;">
          <a href="https://www.linkedin.com/in/hossam-shady-123330193/" target="_blank" rel="noopener noreferrer" class="honor-link-btn" style="background: rgba(10, 102, 194, 0.15); color: #38bdf8; border-color: rgba(10, 102, 194, 0.35);">
            <i class="fab fa-linkedin"></i>
            <span>Hossam Shady</span>
          </a>
          <a href="https://rednexus.academy/ar/methodology" target="_blank" rel="noopener noreferrer" class="honor-link-btn">
            <span>View Methodology</span>
            <i class="fi fi-br-arrow-up-right"></i>
          </a>
        </div>
      </div>
    </article>

  </section>
</div>

<!-- Interactive Suggestion Modal -->
<div id="suggest-modal-backdrop" class="suggest-modal-backdrop">
  <div class="suggest-modal-card">
    <button type="button" class="modal-close-btn" id="close-suggest-modal-btn" aria-label="Close modal">&times;</button>
    
    <h3 class="modal-title">Recommend a Resource or Contributor</h3>
    <p class="modal-desc">
      Know a standout research blog, offensive tool, cheatsheet, or peer who deserves recognition? Submit their details below; it will be emailed directly to me and added to the Curated Vault.
    </p>

    <form id="suggest-resource-form" action="https://formsubmit.co/ajax/abdulrahmanmohamedfathi@gmail.com" method="POST">
      <input type="hidden" name="_subject" value="New Resource Recommendation for 0x3bdo Blog">
      <input type="hidden" name="_captcha" value="false">
      <input type="hidden" name="_template" value="table">
      <input type="text" name="_honey" style="display:none">

      <div class="modal-form-group">
        <label for="s-name">Your Name / Handle *</label>
        <input type="text" id="s-name" name="submitted_by" class="modal-input" placeholder="e.g. 0xHacker / Anonymous" required>
      </div>

      <div class="modal-form-group">
        <label for="s-title">Resource or Researcher Name *</label>
        <input type="text" id="s-title" name="resource_title" class="modal-input" placeholder="e.g. Frida Scripts Vault / Researcher Name" required>
      </div>

      <div class="modal-form-group">
        <label for="s-url">Link / URL *</label>
        <input type="url" id="s-url" name="resource_url" class="modal-input" placeholder="https://github.com/... or https://..." required>
      </div>

      <div class="modal-form-group">
        <label for="s-cat">Category *</label>
        <select id="s-cat" name="resource_category" class="modal-select" required>
          <option value="Web & API Security">Web &amp; API Security</option>
          <option value="Android & Mobile">Android &amp; Mobile</option>
          <option value="Network & Active Directory">Network &amp; Active Directory</option>
          <option value="Privilege Escalation">Privilege Escalation</option>
          <option value="Malware & RE">Malware Analysis &amp; RE</option>
          <option value="Other">Other Community Reference</option>
        </select>
      </div>

      <div class="modal-form-group">
        <label for="s-notes">Why do you recommend it? (Short note)</label>
        <textarea id="s-notes" name="notes" class="modal-textarea" rows="3" placeholder="Briefly describe what makes this reference valuable..."></textarea>
      </div>

      <button type="submit" id="s-submit-btn" class="modal-submit-btn">
        <i class="fi fi-br-paper-plane"></i>
        <span>Send Recommendation</span>
      </button>

      <div id="modal-status-msg" class="modal-status-msg"></div>
    </form>
  </div>
</div>

<script>
  (function () {
    const openBtn = document.getElementById('open-suggest-modal-btn');
    const closeBtn = document.getElementById('close-suggest-modal-btn');
    const backdrop = document.getElementById('suggest-modal-backdrop');
    const form = document.getElementById('suggest-resource-form');
    const submitBtn = document.getElementById('s-submit-btn');
    const statusMsg = document.getElementById('modal-status-msg');

    function openModal() {
      if (backdrop) {
        backdrop.style.display = 'flex';
        document.body.style.overflow = 'hidden';
      }
    }

    function closeModal() {
      if (backdrop) {
        backdrop.style.display = 'none';
        document.body.style.overflow = '';
      }
    }

    if (openBtn) openBtn.addEventListener('click', openModal);
    if (closeBtn) closeBtn.addEventListener('click', closeModal);

    if (backdrop) {
      backdrop.addEventListener('click', function (e) {
        if (e.target === backdrop) closeModal();
      });
    }

    // Escape key closes modal
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && backdrop && backdrop.style.display === 'flex') {
        closeModal();
      }
    });

    if (form) {
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        submitBtn.disabled = true;
        submitBtn.innerHTML = '<i class="fi fi-br-clock"></i> Sending...';
        statusMsg.style.display = 'none';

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
            statusMsg.className = 'modal-status-msg success';
            statusMsg.innerHTML = '<i class="fi fi-br-check"></i> <strong>Thank you!</strong> Your recommendation has been emailed to Abdulrahman and will be reviewed shortly.';
            statusMsg.style.display = 'block';
            form.reset();
            setTimeout(() => {
              closeModal();
              statusMsg.style.display = 'none';
            }, 3000);
          } else {
            throw new Error(data.message || 'Submission failed');
          }
        })
        .catch(() => {
          statusMsg.className = 'modal-status-msg error';
          statusMsg.innerHTML = '<i class="fi fi-br-cross-circle"></i> Failed to submit via web form. Please email directly to <a href="mailto:abdulrahmanmohamedfathi@gmail.com" style="color: inherit; text-decoration: underline;">abdulrahmanmohamedfathi@gmail.com</a>';
          statusMsg.style.display = 'block';
        })
        .finally(() => {
          submitBtn.disabled = false;
          submitBtn.innerHTML = '<i class="fi fi-br-paper-plane"></i> Send Recommendation';
        });
      });
    }
  })();
</script>
