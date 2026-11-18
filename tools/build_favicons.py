#!/usr/bin/env python3
"""
Master Favicon Generator for 0x3bdo Security Blog.
Generates:
- assets/img/favicons/favicon.svg
- assets/img/favicons/favicon-96x96.png
- assets/img/favicons/apple-touch-icon.png (180x180)
- assets/img/favicons/favicon-32x32.png
- assets/img/favicons/favicon-16x16.png
- assets/img/favicons/favicon.ico (Multi-size: 16, 32, 48)
- assets/img/favicons/site.webmanifest
"""

import os
import subprocess
from PIL import Image

TARGET_DIR = "assets/img/favicons"
os.makedirs(TARGET_DIR, exist_ok=True)

SVG_CONTENT = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="100%" height="100%">
  <defs>
    <!-- Background Gradient (Deep Obsidian / Charcoal) -->
    <linearGradient id="bg-grad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0b1120"/>
      <stop offset="50%" stop-color="#070a12"/>
      <stop offset="100%" stop-color="#020408"/>
    </linearGradient>

    <!-- Radiant Cyber Neon Border (Cyan to Purple) -->
    <linearGradient id="neon-border" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#38bdf8"/>
      <stop offset="45%" stop-color="#818cf8"/>
      <stop offset="100%" stop-color="#c084fc"/>
    </linearGradient>

    <!-- Core Brand Glyph Gradient (Cyber Cyan to Hacker Green) -->
    <linearGradient id="core-glyph" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#38bdf8"/>
      <stop offset="50%" stop-color="#22d3ee"/>
      <stop offset="100%" stop-color="#9fef00"/>
    </linearGradient>

    <!-- Shield Fill (Tactical Matte Slate) -->
    <linearGradient id="shield-body" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#1e293b"/>
      <stop offset="100%" stop-color="#090d16"/>
    </linearGradient>

    <!-- Ambient Core Glow -->
    <radialGradient id="center-aura" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.32"/>
      <stop offset="55%" stop-color="#a855f7" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <!-- Ambient Glow Behind Icon -->
  <circle cx="256" cy="256" r="235" fill="url(#center-aura)"/>

  <!-- Base Rounded Squircle Container -->
  <rect x="22" y="22" width="468" height="468" rx="118" fill="url(#bg-grad)" stroke="url(#neon-border)" stroke-width="16"/>

  <!-- Tactical Corner Circuit Accents -->
  <path d="M 64 135 L 64 88 L 115 88" fill="none" stroke="#38bdf8" stroke-width="7" stroke-linecap="round"/>
  <path d="M 448 135 L 448 88 L 397 88" fill="none" stroke="#c084fc" stroke-width="7" stroke-linecap="round"/>
  <path d="M 64 377 L 64 424 L 115 424" fill="none" stroke="#38bdf8" stroke-width="7" stroke-linecap="round"/>
  <path d="M 448 377 L 448 424 L 397 424" fill="none" stroke="#c084fc" stroke-width="7" stroke-linecap="round"/>

  <!-- Cyber Defense Shield -->
  <path d="M 256 86 
           L 388 138 
           L 388 252 
           C 388 348 256 416 256 416 
           C 256 416 124 348 124 252 
           L 124 138 Z" 
        fill="url(#shield-body)" 
        stroke="url(#neon-border)" 
        stroke-width="14" 
        stroke-linejoin="round"/>

  <!-- Inner High-Tech Shield Contour -->
  <path d="M 256 114 
           L 362 156 
           L 362 246 
           C 362 322 256 382 256 382 
           C 256 382 150 322 150 246 
           L 150 156 Z" 
        fill="none" 
        stroke="rgba(56, 189, 248, 0.28)" 
        stroke-width="4" 
        stroke-linejoin="round"/>

  <!-- ==============================================
       CENTRAL BRAND GLYPH: BOLD CYBER '0x'
       ============================================== -->
  
  <!-- '0' Outer Hex-Ring -->
  <path d="M 220 196 
           L 220 264 
           L 190 298 
           L 160 264 
           L 160 196 
           L 190 162 Z" 
        fill="none" 
        stroke="url(#core-glyph)" 
        stroke-width="22" 
        stroke-linejoin="round"/>

  <!-- Center Core Pixel in '0' -->
  <circle cx="190" cy="230" r="8" fill="#38bdf8"/>

  <!-- 'x' Intersecting Beams -->
  <path d="M 258 184 L 330 276" stroke="url(#core-glyph)" stroke-width="22" stroke-linecap="round"/>
  <path d="M 330 184 L 258 276" stroke="url(#core-glyph)" stroke-width="22" stroke-linecap="round"/>

  <!-- Tactical Terminal Prompt '>_' below 0x inside the shield -->
  <path d="M 224 330 L 240 344 L 224 358" fill="none" stroke="#9fef00" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
  <line x1="254" y1="358" x2="284" y2="358" stroke="#9fef00" stroke-width="7" stroke-linecap="round"/>
</svg>"""

def main():
    print("Generating official favicons in assets/img/favicons/...")
    
    # 1. Write favicon.svg
    svg_path = os.path.join(TARGET_DIR, "favicon.svg")
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(SVG_CONTENT.strip() + "\n")
    print(f"[+] Created {svg_path}")

    # 2. Render master 512x512 PNG using ImageMagick
    master_png = os.path.join(TARGET_DIR, "favicon-512x512.png")
    subprocess.run(["convert", "-background", "none", svg_path, "-resize", "512x512", master_png], check=True)
    print(f"[+] Rendered master {master_png}")

    # 3. Generate PNG sizes
    sizes = {
        "apple-touch-icon.png": (180, 180),
        "favicon-96x96.png": (96, 96),
        "favicon-32x32.png": (32, 32),
        "favicon-16x16.png": (16, 16)
    }

    im_master = Image.open(master_png)

    for name, sz in sizes.items():
        out_path = os.path.join(TARGET_DIR, name)
        resized = im_master.resize(sz, Image.Resampling.LANCZOS)
        resized.save(out_path, "PNG", optimize=True)
        print(f"[+] Generated {out_path} ({sz[0]}x{sz[1]})")

    # 4. Generate multi-size favicon.ico (16, 32, 48)
    ico_path = os.path.join(TARGET_DIR, "favicon.ico")
    im_master.save(ico_path, format="ICO", sizes=[(16, 16), (32, 32), (48, 48)])
    print(f"[+] Generated {ico_path} (Multi-Size ICO: 16, 32, 48)")

    # 5. Generate site.webmanifest
    manifest_content = """{
  "name": "0x3bdo Security",
  "short_name": "0x3bdo",
  "icons": [
    {
      "src": "/assets/img/favicons/favicon-96x96.png",
      "sizes": "96x96",
      "type": "image/png"
    },
    {
      "src": "/assets/img/favicons/apple-touch-icon.png",
      "sizes": "180x180",
      "type": "image/png"
    },
    {
      "src": "/assets/img/favicons/favicon-512x512.png",
      "sizes": "512x512",
      "type": "image/png"
    }
  ],
  "theme_color": "#070a12",
  "background_color": "#070a12",
  "display": "standalone"
}
"""
    manifest_path = os.path.join(TARGET_DIR, "site.webmanifest")
    with open(manifest_path, "w", encoding="utf-8") as f:
        f.write(manifest_content.strip() + "\n")
    print(f"[+] Created {manifest_path}")

    print("\nFavicon suite built successfully!")

if __name__ == "__main__":
    main()

# Also generate web-app-manifest-192x192 and web-app-manifest-512x512
im_master = Image.open("assets/img/favicons/favicon-512x512.png")
im_master.resize((192, 192), Image.Resampling.LANCZOS).save("assets/img/favicons/web-app-manifest-192x192.png", "PNG", optimize=True)
im_master.resize((512, 512), Image.Resampling.LANCZOS).save("assets/img/favicons/web-app-manifest-512x512.png", "PNG", optimize=True)
print("[+] Generated web-app-manifest icons (192 and 512)")
