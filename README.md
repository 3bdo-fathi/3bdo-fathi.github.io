# 0x3bdo Security

> Personal cybersecurity research blog of **Abdulrahman M. Fathi (0x3bdo)** — Cyber Security Engineer & Penetration Tester.

[![Live Site](https://img.shields.io/badge/live-3bdo--fathi.github.io-1d9bf0?style=flat-square)](https://3bdo-fathi.github.io)
[![Built with Jekyll](https://img.shields.io/badge/built%20with-Jekyll-cc0000?style=flat-square&logo=jekyll)](https://jekyllrb.com/)
[![Deploy](https://github.com/3bdo-fathi/3bdo-fathi.github.io/actions/workflows/pages-deploy.yml/badge.svg)](https://github.com/3bdo-fathi/3bdo-fathi.github.io/actions/workflows/pages-deploy.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue?style=flat-square)](LICENSE)

**🔗 [3bdo-fathi.github.io](https://3bdo-fathi.github.io)**

---

## About

A practical, hands-on security blog with **125+ writeups** covering offensive security, mobile and web exploitation, reverse engineering, and research notes. Content ranges from full lab walkthroughs to multi-part explainer series written to teach the underlying ideas, not just the steps.

## What's Inside

| Topic | Focus |
| --- | --- |
| 🟥 **Hack The Box / HTB Academy** | Machine & module writeups, methodology notes |
| 🌐 **Web Security** | OWASP WSTG, web app exploitation, source-code review |
| 📱 **Android / Mobile Security** | APK analysis, Frida instrumentation, internals |
| 🔍 **OSINT** | Investigation techniques and tradecraft |
| 🎯 **Penetration Testing** | End-to-end engagement writeups |
| 🧠 **Social Engineering** | Human-layer attack analysis |
| ⚙️ **Reverse Engineering** | Binary & malware analysis |
| 🐍 **Scripts** | Python / Bash tooling |

### Featured Series

- **[OWASP WSTG v4.2 Explained](https://3bdo-fathi.github.io)** — a 13-part English series walking through the entire Web Security Testing Guide, each part with worked vulnerable → exploit → fixed code, real-world breach cases, and hands-on lab pointers (PortSwigger Academy, Juice Shop, DVWA, WebGoat, crAPI).

## Tech Stack

- **[Jekyll](https://jekyllrb.com/)** static site generator with the **[Chirpy](https://github.com/cotes2020/jekyll-theme-chirpy)** theme (customized).
- Custom layouts, magazine-style home, docs-style post reading, X/Twitter-inspired dark palette, IBM Plex typography.
- **Mermaid** diagrams, lazy-loaded images, giscus comments, responsive 320–2560px.
- Deployed via **GitHub Pages** (GitHub Actions workflow).

## Running Locally

```bash
# Install dependencies
bundle install

# Serve with live reload at http://127.0.0.1:4000
bundle exec jekyll serve

# Production build
JEKYLL_ENV=production bundle exec jekyll build
```

## Structure

```
.
├── _posts/        # All writeups & series (Markdown)
├── _tabs/         # About, Archives, Categories, Roadmaps, Contact, Thanks
├── _layouts/      # Custom page layouts (home, docs, archives…)
├── _includes/     # Reusable components (mermaid, giscus, cards…)
├── _data/         # Series, duas, and other site data
├── _plugins/      # Jekyll plugins (lazy images, responsive tables)
├── assets/css/    # Custom styling (docs, magazine, responsive…)
└── _config.yml    # Site configuration
```

## Connect

- 🌐 Blog — [3bdo-fathi.github.io](https://3bdo-fathi.github.io)
- 🐦 Twitter/X — [@3bdofathii](https://twitter.com/3bdofathii)
- 💼 LinkedIn — [3bdo-fathi](https://www.linkedin.com/in/3bdo-fathi)

## License

Site code is released under the [MIT License](LICENSE). Blog post content remains © Abdulrahman M. Fathi unless otherwise noted. Third-party content (e.g. OWASP material) is used under its respective license.
