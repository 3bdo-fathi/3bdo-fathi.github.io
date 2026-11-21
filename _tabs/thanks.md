---
layout: page
icon: fas fa-award
order: 3
title: Thanks & Supporters
permalink: /thanks/
hide_stats: true
---

{%- comment -%} Styles: assets/css/thanks.css {%- endcomment -%}
<link rel="stylesheet" href="{{ '/assets/css/thanks.css' | relative_url }}">

<div class="thanks-simple-wrap">

  <!-- ── 1. Header & Narrative ── -->
  <header class="thanks-hero">
    <span class="thanks-badge-pill">Contributors</span>
    <h1 class="thanks-title">Thanks &amp; <em>Wall of Honor</em></h1>
    <p class="thanks-subtitle">Recognizing the mentors, researchers, authors and supporters who keep this notebook going.</p>

    <div class="thanks-intro">
      <p class="intro-text-en">
        This platform is an independent educational initiative built around sharing practical Cybersecurity and Penetration Testing knowledge freely with the community. Behind every article, research project, and lab walkthrough is time, effort, and a continuous commitment to learning and sharing knowledge. This page is dedicated to recognizing the people who contribute to this journey — through technical knowledge, mentorship, research, collaboration, or direct support of the platform's infrastructure. Every contribution matters, and every effort deserves appreciation.
      </p>
      <p class="intro-text-ar" dir="rtl" lang="ar">
        المدونة دي مجهود شخصي هدفه نشر العلم النافع في مجال الـ Cybersecurity والـ Penetration Testing ومشاركة المعرفة مع الجميع مجانًا. الصفحة دي موجودة علشان نشكر كل شخص ساهم بمعلومة أو بحث أو محتوى تعليمي أو دعم ساعد في استمرار المشروع وتطويره. ربنا يبارك في كل شخص ساهم بوقته أو علمه أو مجهوده ويجعل ده في ميزان حسناته.
      </p>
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

      <button type="button" class="sec-action-link trigger-nominate-modal" id="open-suggest-modal-btn">
        <svg class="u-ico u-ico-sm" viewBox="0 0 24 24"><path d="M19 13h-6v6h-2v-6H5v-2h6V5h2v6h6v2z"/></svg>
        <span>Nominate a Contributor</span>
      </button>
    </div>

    <!-- Featured contributor -->
    <div class="spotlight-box">
      <div class="spotlight-top-line">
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
    <div class="cards-grid-2col" data-loop data-loop-speed="28" tabindex="0" role="region" aria-label="Knowledge contributors, scrolls automatically">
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

      <button type="button" class="sec-action-link trigger-nominate-modal" id="open-resource-modal-btn">
        <span>Submit Resource</span>
        <svg class="u-ico u-ico-sm" viewBox="0 0 24 24"><path d="M19 13h-6v6h-2v-6H5v-2h6V5h2v6h6v2z"/></svg>
      </button>
    </div>
  </section>

  <!-- ══════════════════════════════════════════════════════════════════════ -->
  <!-- ── SECTION 02: Infrastructure & Research Support ── -->
  <!-- ══════════════════════════════════════════════════════════════════════ -->
  <section id="sec-infra" aria-label="Infrastructure and Research Support">
    <span id="financial-support" style="position: relative; top: -70px; display: block; visibility: hidden;"></span>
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

    <!-- Unified Single Card for Infrastructure & Research Support -->
    <div class="infra-unified-card">
      <div class="infra-pillars-row">
        <span class="infra-pillar-badge">Servers &amp; Global CDN</span>
        <span class="infra-pillar-badge">Cloud VPS Labs</span>
        <span class="infra-pillar-badge">Active Directory Forests</span>
        <span class="infra-pillar-badge">HTB ProLabs</span>
        <span class="infra-pillar-badge">Domain &amp; Maintenance</span>
      </div>

      <p class="infra-summary-text">
        Contributions directly sustain the independent technical infrastructure behind this platform: cloud staging instances for exploit simulations, bare-metal Active Directory hypervisors, and offensive lab subscriptions (Hack The Box ProLabs) used to author hands-on walkthroughs. Support is 100% voluntary, and all published articles, methodologies, and tools remain permanently free with zero paywalls.
      </p>

      <div class="infra-instapay-strip">
        <div class="instapay-row-top">
          <div>
            <h3 class="instapay-strip-title">Support via InstaPay</h3>
            <span class="instapay-strip-sub">Instant Payment Network (Egypt &bull; IPN)</span>
          </div>

          <a href="https://ipn.eg/S/abduuulrahmanmhamed/instapay/3MSMqx" target="_blank" rel="noopener noreferrer" class="sec-action-link is-instapay">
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
    <div class="supporters-list" data-loop tabindex="0" role="region" aria-label="Supporters list, scrolls automatically">
      {% if site.data.supporters %}
        {% for s in site.data.supporters %}
          <div class="supporter-box">
            <div>
              <div class="supporter-title-row">
                <h4 class="supporter-name-txt" dir="auto">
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
                <p class="supporter-role-txt">{{ s.role }}</p>
              {% endif %}

              {% if s.message %}
                <p class="supporter-dua-txt" dir="auto">"{{ s.message }}"</p>
              {% elsif site.data.duas.size > 0 %}
                {%- comment -%} No personal message: pick a dua from _data/duas.yml.
                  Step 7 is coprime with most list sizes, so neighbouring cards differ. {%- endcomment -%}
                {% assign dua_i = forloop.index | times: 7 | plus: 3 | modulo: site.data.duas.size %}
                <p class="supporter-dua-txt" dir="auto">"{{ site.data.duas[dua_i] }}"</p>
              {% endif %}
            </div>

            <div class="supporter-footer-meta">
              <span>{{ s.date | default: "Nov 2026" }}</span>
              <span class="supporter-verified"><svg class="u-ico u-ico-sm" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 16.17 4.83 12l-1.42 1.41L9 19 21 7l-1.41-1.41z"/></svg>Verified</span>
            </div>
          </div>
        {% endfor %}
      {% endif %}
    </div>

    <!-- Responsive Clean Form -->
    <div class="form-card-simple" id="supporter-confirm-card">
      <div style="margin-bottom: 1rem;">
        <h3 class="sec-title">Submit Contribution Details</h3>
        <p class="form-desc-txt">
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
            <label class="f-label" for="supporter-name-input">
              Name / Public Alias *
            </label>
            <input type="text" id="supporter-name-input" name="supporter_name" class="f-input" placeholder="e.g. Muhab Nasser or Anonymous Benefactor" required>
          </div>

          <div>
            <label class="f-label" for="supporter-instapay-input">
              InstaPay IPA or Phone *
            </label>
            <input type="text" id="supporter-instapay-input" name="instapay_ipa_or_phone" class="f-input" placeholder="e.g. username@instapay or 010xxxxxxxx" required>
          </div>
        </div>

        <div class="f-row">
          <div>
            <label class="f-label-highlight" for="visibility-preference-select">
              <svg class="u-ico u-ico-sm" viewBox="0 0 24 24"><path d="M12 4.5C7 4.5 2.73 7.61 1 12c1.73 4.39 6 7.5 11 7.5s9.27-3.11 11-7.5c-1.73-4.39-6-7.5-11-7.5zM12 17c-2.76 0-5-2.24-5-5s2.24-5 5-5 5 2.24 5 5-2.24 5-5 5zm0-8c-1.66 0-3 1.34-3 3s1.34 3 3 3 3-1.34 3-3-1.34-3-3-3z"/></svg>
              <span>Recognition Type &amp; Visibility</span>
            </label>
            <select id="visibility-preference-select" name="visibility_preference" class="f-select">
              <option value="Community Supporter (Public)" selected>Community Supporter (Public Name)</option>
              <option value="Infrastructure Supporter (Public)">Infrastructure Supporter (Public Name)</option>
              <option value="Anonymous Benefactor">Anonymous Benefactor (فاعل خير)</option>
              <option value="Private Support">Private Support (Do not list on Wall of Honor)</option>
            </select>
          </div>

          <div>
            <label class="f-label" for="supporter-contact-input">
              Contact Method *
            </label>
            <input type="text" id="supporter-contact-input" name="supporter_contact" class="f-input" placeholder="example@email.com or @handle" required>
          </div>
        </div>

        <div style="margin-bottom: 0.75rem;">
          <label class="f-label" for="transfer-ref-input">
            Transaction Reference ID or Time (Optional)
          </label>
          <input type="text" id="transfer-ref-input" name="transfer_reference" class="f-input" placeholder="e.g. Ref #12345678 or Nov 18, 2026 at 4:00 PM">
        </div>

        <div style="margin-bottom: 1rem;">
          <label class="f-label" for="supporter-note-input">
            Message, Feedback or Prayer Note (Optional)
          </label>
          <textarea id="supporter-note-input" name="supporter_note" class="f-textarea" placeholder="Write a message, feedback, or prayer to be displayed alongside your name..."></textarea>
        </div>

        <div class="form-foot">
          <button type="submit" class="f-submit-btn" id="supporter-submit-btn">
            <svg class="u-ico u-ico-sm" viewBox="0 0 24 24"><path d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z"/></svg>
            <span id="submit-btn-text">Submit Details</span>
          </button>

          <span class="form-foot-note">
            Confidential. No passwords or financial secrets collected.
          </span>
        </div>

        <div id="supporter-form-status" style="display: none; padding: 0.75rem 0.85rem; border-radius: 6px; margin-top: 0.85rem; font-size: 0.82rem;"></div>
      </form>
    </div>
  </section>

  <!-- ── 8. Nominate Modal (Cyber Glass Elevated) ── -->
  <div id="suggest-modal-backdrop" class="nominate-modal-backdrop" role="dialog" aria-modal="true" aria-labelledby="nominate-modal-title">
    <div class="nominate-modal-card">
      <div class="nominate-modal-header">
        <div>
          <span class="spotlight-badge">
            <svg class="u-ico u-ico-sm" viewBox="0 0 24 24"><path d="M12 17.27L18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z"/></svg>
            <span>Community Recognition</span>
          </span>
          <h3 id="nominate-modal-title" class="nominate-modal-title">Nominate a Contributor or Resource</h3>
          <p class="nominate-modal-desc">
            Know a researcher, offensive tool author, or mentor making an impact? Submit their details below for inclusion on the Wall of Honor.
          </p>
        </div>
        <button type="button" id="close-suggest-modal-btn" class="nominate-close-btn" aria-label="Close Modal" title="Close (Esc)">
          <svg class="u-ico u-ico-sm" viewBox="0 0 24 24"><path d="M19 6.41L17.59 5 12 10.59 6.41 5 5 6.41 10.59 12 5 17.59 6.41 19 12 13.41 17.59 19 19 17.59 13.41 12z"/></svg>
        </button>
      </div>

      <form id="suggest-resource-form" action="https://formsubmit.co/ajax/abdulrahmanmohamedfathi@gmail.com" method="POST">
        <input type="hidden" name="_subject" value="New Technical Contributor Nomination for 0x3bdo Blog">
        <input type="hidden" name="_captcha" value="false">
        <input type="hidden" name="_template" value="table">
        <input type="text" name="_honey" style="display:none">

        <div class="f-row">
          <div class="nominate-field-group">
            <label class="nominate-label" for="s-name">
              <svg class="u-ico u-ico-sm" viewBox="0 0 24 24"><path d="M12 12c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm0 2c-2.67 0-8 1.34-8 4v2h16v-2c0-2.66-5.33-4-8-4z"/></svg>
              <span>Your Name / Handle *</span>
            </label>
            <input type="text" id="s-name" name="submitted_by" class="nominate-input" placeholder="e.g. 0xHacker or Anonymous" required>
          </div>

          <div class="nominate-field-group">
            <label class="nominate-label" for="s-title">
              <svg class="u-ico u-ico-sm" viewBox="0 0 24 24"><path d="M16 11c1.66 0 2.99-1.34 2.99-3S17.66 5 16 5c-1.66 0-3 1.34-3 3s1.34 3 3 3zm-8 0c1.66 0 2.99-1.34 2.99-3S9.66 5 8 5C6.34 5 5 6.34 5 8s1.34 3 3 3zm0 2c-2.33 0-7 1.17-7 3.5V19h14v-2.5c0-2.33-4.67-3.5-7-3.5zm8 0c-.29 0-.62.02-.97.05 1.16.84 1.97 1.97 1.97 3.45V19h6v-2.5c0-2.33-4.67-3.5-7-3.5z"/></svg>
              <span>Researcher / Resource Name *</span>
            </label>
            <input type="text" id="s-title" name="resource_title" class="nominate-input" placeholder="e.g. Frida Scripts or Researcher Name" required>
          </div>
        </div>

        <div class="nominate-field-group">
          <label class="nominate-label" for="s-url">
            <svg class="u-ico u-ico-sm" viewBox="0 0 24 24"><path d="M3.9 12c0-1.71 1.39-3.1 3.1-3.1h4V7H7c-2.76 0-5 2.24-5 5s2.24 5 5 5h4v-1.9H7c-1.71 0-3.1-1.39-3.1-3.1zM8 13h8v-2H8v2zm9-6h-4v1.9h4c1.71 0 3.1 1.39 3.1 3.1s-1.39 3.1-3.1 3.1h-4V17h4c2.76 0 5-2.24 5-5s-2.24-5-5-5z"/></svg>
            <span>Public Profile / GitHub / Resource URL *</span>
          </label>
          <input type="url" id="s-url" name="resource_url" class="nominate-input" placeholder="https://github.com/... or https://linkedin.com/in/..." required>
        </div>

        <div class="nominate-field-group">
          <label class="nominate-label" for="s-notes">
            <svg class="u-ico u-ico-sm" viewBox="0 0 24 24"><path d="M20 2H4c-1.1 0-1.99.9-1.99 2L2 22l4-4h14c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2zm-7 12h-2v-2h2v2zm0-4h-2V6h2v4z"/></svg>
            <span>Why should this contributor be recognized? (Optional)</span>
          </label>
          <textarea id="s-notes" name="notes" class="nominate-textarea" placeholder="Brief note on their technical contribution, research, or tool impact..."></textarea>
        </div>

        <div class="nominate-btn-row">
          <button type="submit" class="nominate-submit-btn" id="suggest-submit-btn">
            <svg class="u-ico u-ico-sm" viewBox="0 0 24 24"><path d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z"/></svg>
            <span id="suggest-btn-label">Submit Nomination</span>
          </button>
        </div>

        <div id="suggest-form-status" style="display: none; padding: 0.75rem 0.85rem; border-radius: 8px; margin-top: 0.85rem; font-size: 0.82rem; text-align: center;"></div>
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
        .then(function(data) {
          if (data && (data.success === 'true' || data.success === true)) {
            status.style.display = 'block';
            status.style.background = 'rgba(34, 197, 94, 0.12)';
            status.style.border = '1px solid rgba(34, 197, 94, 0.35)';
            status.style.color = '#4ade80';
            status.innerHTML = '<strong>Thank you! جزاك الله خيراً</strong> Your details were received successfully.';
            form.reset();
          } else {
            throw new Error((data && data.message) || 'Submission error');
          }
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
    var closeBtn = document.getElementById('close-suggest-modal-btn');
    var form = document.getElementById('suggest-resource-form');
    var status = document.getElementById('suggest-form-status');
    var submitBtn = document.getElementById('suggest-submit-btn');
    var btnLabel = document.getElementById('suggest-btn-label');
    var triggerBtns = document.querySelectorAll('#open-suggest-modal-btn, #open-resource-modal-btn, .trigger-nominate-modal');

    function openModal() {
      if (!modal) return;
      modal.classList.add('active');
      modal.style.display = 'flex';
      document.body.style.overflow = 'hidden';
      var firstInput = modal.querySelector('input[name="submitted_by"]');
      if (firstInput) {
        setTimeout(function() { firstInput.focus(); }, 120);
      }
    }

    function closeModal() {
      if (!modal) return;
      modal.classList.remove('active');
      modal.style.display = 'none';
      document.body.style.overflow = '';
      if (status) status.style.display = 'none';
    }

    triggerBtns.forEach(function(btn) {
      btn.addEventListener('click', function(e) {
        e.preventDefault();
        openModal();
      });
    });

    if (closeBtn) {
      closeBtn.addEventListener('click', function(e) {
        e.preventDefault();
        closeModal();
      });
    }

    if (modal) {
      modal.addEventListener('click', function(e) {
        if (e.target === modal) {
          closeModal();
        }
      });
    }

    document.addEventListener('keydown', function(e) {
      if (e.key === 'Escape' && modal && modal.classList.contains('active')) {
        closeModal();
      }
    });

    if (form && status && submitBtn) {
      form.addEventListener('submit', function(e) {
        e.preventDefault();

        submitBtn.disabled = true;
        if (btnLabel) btnLabel.textContent = 'Submitting...';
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
        .then(function(data) {
          if (data && (data.success === 'true' || data.success === true)) {
            status.style.display = 'block';
            status.style.background = 'rgba(34, 197, 94, 0.12)';
            status.style.border = '1px solid rgba(34, 197, 94, 0.35)';
            status.style.color = '#4ade80';
            status.innerHTML = '<strong>Thank you!</strong> Nomination successfully received. It will be reviewed and added to the Wall of Honor.';
            form.reset();
            if (btnLabel) btnLabel.textContent = 'Submitted';
            setTimeout(function() {
              closeModal();
              if (btnLabel) btnLabel.textContent = 'Submit Nomination';
            }, 2400);
          } else {
            throw new Error((data && data.message) || 'Submission error');
          }
        })
        .catch(function() {
          status.style.display = 'block';
          status.style.background = 'rgba(239, 68, 68, 0.12)';
          status.style.border = '1px solid rgba(239, 68, 68, 0.35)';
          status.style.color = '#f87171';
          status.innerHTML = '<strong>Submission Error:</strong> Please email details directly to: abdulrahmanmohamedfathi@gmail.com';
        })
        .finally(function() {
          submitBtn.disabled = false;
          if (btnLabel && btnLabel.textContent !== 'Submitted') {
            btnLabel.textContent = 'Submit Nomination';
          }
        });
      });
    }
  })();
</script>

<script>
  /* Endless auto-scroll for the Knowledge Contributors cards and the Wall of
     Honor. Each box's cards are followed by hidden copies, and when the first
     copy reaches the top the scroll position jumps back by exactly one set, so
     the loop has no visible seam or pause. Pauses only while the visitor
     hovers, touches or focuses the box; stays still under "reduce motion".
     Copies are aria-hidden and inert. Add data-loop to any grid to opt in. */
  (function () {
    if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    document.querySelectorAll('[data-loop]').forEach(loopList);

  function loopList(list) {
    const SPEED = Number(list.dataset.loopSpeed) || 24;   // px per second
    const RESUME_MS = 1500;  // wait after the visitor stops interacting
    const originals = Array.from(list.children);
    if (!originals.length) return;

    let period = 0, pos = 0, last = 0, resumeAt = 0, cols = 0, target = null;
    let hovering = false, touching = false, focused = false, visible = true;

    function gcd(a, b) { return b ? gcd(b, a % b) : a; }

    // (Re)build the copies. With an odd number of cards in 2 columns one copy
    // would start mid-row, so repeat until the copy lines up with the grid.
    function build() {
      const c = getComputedStyle(list).gridTemplateColumns.split(' ').filter(Boolean).length || 1;
      if (c === cols && period) return;
      cols = c;
      list.querySelectorAll('.is-loop-clone').forEach(function (n) { n.remove(); });
      list.scrollTop = 0; pos = 0;
      const n = originals.length;
      const perPeriod = cols / gcd(n, cols);           // copies of the set per loop period
      let copies = perPeriod * 2;                       // one period to jump to, one to fill the view
      for (let k = 0; k < copies; k++) {
        originals.forEach(function (el) {
          const cl = el.cloneNode(true);
          cl.classList.add('is-loop-clone');
          cl.setAttribute('aria-hidden', 'true');
          cl.setAttribute('inert', '');
          list.appendChild(cl);
        });
      }
      target = list.children[n * perPeriod];          // first card of the next aligned period
      period = measure();
      // Not enough content to scroll at all: drop the copies, nothing to loop.
      if (list.scrollHeight - list.clientHeight < 2 || period <= 0) {
        list.querySelectorAll('.is-loop-clone').forEach(function (x) { x.remove(); });
        period = 0;
      }
    }

    // Measured live: card heights change after web fonts (Tajawal) load or the
    // text reflows, so a period taken once at startup would make the loop jump.
    function measure() { return target ? target.offsetTop - originals[0].offsetTop : 0; }

    function busy() { return hovering || touching || focused; }

    function step(now) {
      const dt = last ? Math.min(now - last, 100) : 0;
      last = now;
      if (period) period = measure();
      if (period && visible && !document.hidden && !busy() && now >= resumeAt) {
        if (Math.abs(list.scrollTop - pos) > 2) pos = list.scrollTop;   // visitor scrolled by hand
        pos += SPEED * dt / 1000;
        if (pos >= period) pos -= period;
        list.scrollTop = pos;
      } else if (period && list.scrollTop >= period) {
        // keep manual scrolling endless too
        list.scrollTop -= period; pos = list.scrollTop;
      }
      requestAnimationFrame(step);
    }

    function resumeSoon() { resumeAt = performance.now() + RESUME_MS; pos = list.scrollTop; }
    list.addEventListener('mouseenter', function () { hovering = true; });
    list.addEventListener('mouseleave', function () { hovering = false; resumeSoon(); });
    list.addEventListener('touchstart', function () { touching = true; }, { passive: true });
    list.addEventListener('touchend', function () { touching = false; resumeSoon(); }, { passive: true });
    list.addEventListener('focusin', function () { focused = true; });
    list.addEventListener('focusout', function () { focused = false; resumeSoon(); });
    list.addEventListener('wheel', resumeSoon, { passive: true });

    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (e) { visible = e[0].isIntersecting; }).observe(list);
    }
    let rt;
    window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(build, 200); });

    build();
    requestAnimationFrame(step);
  }
  })();
</script>
