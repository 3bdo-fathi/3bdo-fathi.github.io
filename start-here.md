---
layout: page
title: Start Here
permalink: /start-here/
hide_stats: true
description: "New to the blog? Start here: pick a learning path by goal or by level, and see exactly which series and writeups to read first across web, AD, mobile, OSINT and reverse engineering."
---

<div class="sh-hero">
  <span class="sh-eyebrow">New here?</span>
  <h1 class="sh-title">Start Here</h1>
  <p class="sh-lede">This blog is a hands-on cybersecurity notebook — book breakdowns, lab walkthroughs and multi-part series. Pick a path below by what you want to learn, or jump straight in by your level.</p>
</div>

<h2 class="sh-h2">Choose a path by goal</h2>
<div class="sh-grid">
  <a class="sh-card" href="/archives/?topic=web%20security">
    <span class="sh-card-ico">🌐</span>
    <span class="sh-card-name">Web &amp; Application Security</span>
    <span class="sh-card-desc">Start with the <strong>OWASP WSTG</strong> series, then <strong>Application Security &amp; DevSecOps</strong> to learn to build security in.</span>
    <span class="sh-card-go">Explore web security &rarr;</span>
  </a>
  <a class="sh-card" href="/archives/?topic=hack%20the%20box">
    <span class="sh-card-ico">🟥</span>
    <span class="sh-card-name">Hack The Box &amp; Pentesting</span>
    <span class="sh-card-desc">Machine and module walkthroughs via the <strong>HTB Academy</strong> series, plus the <strong>eCPPT</strong> pentesting guide.</span>
    <span class="sh-card-go">Explore HTB &amp; pentesting &rarr;</span>
  </a>
  <a class="sh-card" href="/archives/?topic=android%20security">
    <span class="sh-card-ico">📱</span>
    <span class="sh-card-name">Mobile &amp; Android Security</span>
    <span class="sh-card-desc"><strong>Android Security Internals</strong> for the fundamentals, then the <strong>Mobile Pentesting</strong> guides for hands-on testing.</span>
    <span class="sh-card-go">Explore mobile security &rarr;</span>
  </a>
  <a class="sh-card" href="/archives/?topic=osint">
    <span class="sh-card-ico">🔍</span>
    <span class="sh-card-name">OSINT &amp; Intelligence</span>
    <span class="sh-card-desc">Investigation tradecraft, people and network lookups, and reporting — the <strong>OSINT Techniques</strong> series.</span>
    <span class="sh-card-go">Explore OSINT &rarr;</span>
  </a>
  <a class="sh-card" href="/archives/?topic=reverse%20engineering">
    <span class="sh-card-ico">⚙️</span>
    <span class="sh-card-name">Reverse Engineering</span>
    <span class="sh-card-desc">x86/x64 assembly, Windows internals and anti-reversing — the <strong>Practical Reverse Engineering</strong> series.</span>
    <span class="sh-card-go">Explore reverse engineering &rarr;</span>
  </a>
  <a class="sh-card" href="/archives/?topic=social%20engineering">
    <span class="sh-card-ico">🧠</span>
    <span class="sh-card-name">Social Engineering</span>
    <span class="sh-card-desc">The human attack surface: elicitation, influence and pretexting — the <strong>Human Hacking</strong> series.</span>
    <span class="sh-card-go">Explore social engineering &rarr;</span>
  </a>
</div>

<h2 class="sh-h2">Or start by your level</h2>
<div class="sh-levels">
  <div class="sh-level">
    <span class="sh-level-tag sh-beg">Beginner</span>
    <p>New to security? Get the foundations first, then follow one series end to end.</p>
    <ul>
      <li><a href="/roadmaps/">Roadmaps &amp; Resources</a> — pick a learning roadmap</li>
      <li><a href="/posts/owasp-wstg-part-1-introduction-and-methodology/">OWASP WSTG — Part 1</a></li>
      <li><a href="/archives/">Browse all writeups</a></li>
    </ul>
  </div>
  <div class="sh-level">
    <span class="sh-level-tag sh-int">Intermediate</span>
    <p>Comfortable with the basics? Go deep on a domain with a full series.</p>
    <ul>
      <li><a href="/posts/appsec-devsecops-part-1-introduction-and-roadmap/">Application Security &amp; DevSecOps</a></li>
      <li><a href="/archives/?topic=hack%20the%20box">Hack The Box walkthroughs</a></li>
      <li><a href="/archives/?topic=android%20security">Android security</a></li>
    </ul>
  </div>
  <div class="sh-level">
    <span class="sh-level-tag sh-adv">Advanced</span>
    <p>Looking for depth? Threat modeling, exploitation and internals.</p>
    <ul>
      <li><a href="/posts/appsec-devsecops-part-2-threat-modeling/">Threat modeling with STRIDE</a></li>
      <li><a href="/archives/?topic=reverse%20engineering">Reverse engineering</a></li>
      <li><a href="/archives/?topic=penetration%20testing">Penetration testing</a></li>
    </ul>
  </div>
</div>

<h2 class="sh-h2">How to use this site</h2>
<div class="sh-grid sh-grid-sm">
  <div class="sh-mini">
    <span class="sh-mini-k">⌘ Search</span>
    <p>Press <kbd>Ctrl</kbd> + <kbd>K</kbd> anywhere to jump to any writeup, series or tag.</p>
  </div>
  <div class="sh-mini">
    <span class="sh-mini-k">Filter</span>
    <p>On <a href="/archives/">All writeups</a> you can filter by topic and search by title, series or tag.</p>
  </div>
  <div class="sh-mini">
    <span class="sh-mini-k">Series</span>
    <p>Multi-part guides are listed at the top of <a href="/archives/#series">All writeups</a> — read them front to back.</p>
  </div>
  <div class="sh-mini">
    <span class="sh-mini-k">Roadmaps</span>
    <p><a href="/roadmaps/">Roadmaps &amp; Resources</a> collects curated learning paths and hand-picked tools.</p>
  </div>
</div>

<style>
  h1.dynamic-title { display: none; }
  .sh-hero { margin: 0 0 2.5rem; }
  .sh-eyebrow { display: inline-block; font-family: var(--tac-mono); font-size: 0.74rem; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; color: var(--tac-green); margin-bottom: 0.6rem; }
  .sh-title { font-size: clamp(2rem, 5vw, 2.8rem); font-weight: 800; letter-spacing: -0.03em; margin: 0 0 0.6rem; color: var(--tac-text); }
  .sh-lede { max-width: 54ch; color: var(--tac-muted); font-size: 1.02rem; line-height: 1.7; margin: 0; }

  .sh-h2 { font-size: 1.35rem; font-weight: 800; letter-spacing: -0.01em; margin: 2.8rem 0 1.1rem; color: var(--tac-text); }

  .sh-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 290px), 1fr)); gap: 1rem; }
  .sh-card { display: flex; flex-direction: column; gap: 0.4rem; padding: 1.2rem 1.25rem; border: 1px solid var(--tac-border); border-top: 2px solid transparent; border-radius: 14px; background: var(--tac-surface); text-decoration: none; transition: border-color 0.15s ease, transform 0.15s ease, box-shadow 0.15s ease; }
  .sh-card:hover { border-color: var(--tac-border-strong); border-top-color: var(--tac-green); transform: translateY(-3px); box-shadow: 0 10px 24px rgba(0,0,0,0.22); text-decoration: none; }
  .sh-card-ico { font-size: 1.6rem; line-height: 1; }
  .sh-card-name { font-size: 1.08rem; font-weight: 750; color: var(--tac-text); margin-top: 0.15rem; }
  .sh-card-desc { font-size: 0.9rem; line-height: 1.55; color: var(--tac-muted); }
  .sh-card-desc strong { color: var(--tac-text); font-weight: 650; }
  .sh-card-go { margin-top: auto; padding-top: 0.5rem; font-size: 0.86rem; font-weight: 650; color: var(--tac-green); }

  .sh-levels { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 260px), 1fr)); gap: 1rem; }
  .sh-level { border: 1px solid var(--tac-border); border-radius: 14px; background: var(--tac-surface); padding: 1.2rem 1.25rem; }
  .sh-level p { color: var(--tac-muted); font-size: 0.9rem; line-height: 1.55; margin: 0.6rem 0 0.8rem; }
  .sh-level ul { margin: 0; padding-left: 1.1rem; display: grid; gap: 0.35rem; }
  .sh-level li { font-size: 0.9rem; line-height: 1.5; }
  .sh-level li::marker { color: var(--tac-green); }
  .sh-level-tag { display: inline-block; font-size: 0.72rem; font-weight: 700; letter-spacing: 0.04em; text-transform: uppercase; padding: 0.2rem 0.6rem; border-radius: 999px; }
  .sh-beg { background: rgba(0,186,124,0.12); color: #00ba7c; border: 1px solid rgba(0,186,124,0.3); }
  .sh-int { background: rgba(224,161,6,0.12); color: #e0a106; border: 1px solid rgba(224,161,6,0.3); }
  .sh-adv { background: rgba(244,33,46,0.12); color: #f4212e; border: 1px solid rgba(244,33,46,0.3); }

  .sh-grid-sm { grid-template-columns: repeat(auto-fit, minmax(min(100%, 230px), 1fr)); }
  .sh-mini { border: 1px solid var(--tac-border); border-radius: 12px; background: var(--tac-surface); padding: 1rem 1.1rem; }
  .sh-mini-k { display: inline-block; font-family: var(--tac-mono); font-size: 0.8rem; font-weight: 600; color: var(--tac-green); margin-bottom: 0.4rem; }
  .sh-mini p { margin: 0; font-size: 0.88rem; line-height: 1.55; color: var(--tac-muted); }
  .sh-mini kbd { font-family: var(--tac-mono); font-size: 0.8em; background: var(--tac-elevated); border: 1px solid var(--tac-border-strong); border-radius: 4px; padding: 0.05em 0.35em; }
</style>
