#!/usr/bin/env python3
"""
Generate high-fidelity, cyber-aesthetic topic banners for both Dark Mode and Light Mode.
Covers all 9 topics featured on the blog:
1. Hack The Box (htb-cpts)
2. Android Security (android-security)
3. Penetration Testing (ecppt-v3)
4. Social Engineering (social-engineering)
5. Reverse Engineering (reverse-engineering)
6. Network Security (network-security)
7. Application Security (application-security)
8. OSINT (osint)
9. Offensive Tooling (offensive-tooling)
"""

import os
import math
from PIL import Image, ImageDraw, ImageFont

OUTPUT_DIR = "assets/images/topics"
os.makedirs(OUTPUT_DIR, exist_ok=True)

WIDTH, HEIGHT = 800, 400
CX, CY = 600, 200

# Try to find a clean sans / mono font
FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONO_FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

try:
    font_badge = ImageFont.truetype(MONO_FONT_PATH, 13)
    font_title = ImageFont.truetype(FONT_PATH, 20)
    font_small = ImageFont.truetype(MONO_FONT_PATH, 11)
except Exception:
    font_badge = font_title = font_small = ImageFont.load_default()

TOPICS = [
    {
        "id": "htb-cpts",
        "title": "HACK THE BOX",
        "subtitle": "OFFENSIVE RECON & CPTS",
        "accent": (159, 239, 0),        # #9FEF00
        "type": "cube"
    },
    {
        "id": "android-security",
        "title": "ANDROID SECURITY",
        "subtitle": "INTERNALS & FRIDA HOOKING",
        "accent": (61, 220, 132),       # #3DDC84
        "type": "android"
    },
    {
        "id": "ecppt-v3",
        "title": "PENETRATION TESTING",
        "subtitle": "PRACTICAL NETWORK DEFENSE",
        "accent": (249, 115, 22),       # #F97316
        "type": "crosshair"
    },
    {
        "id": "social-engineering",
        "title": "SOCIAL ENGINEERING",
        "subtitle": "HUMAN HACKING & PRETEXTING",
        "accent": (168, 85, 247),       # #A855F7
        "type": "eye_iris"
    },
    {
        "id": "reverse-engineering",
        "title": "REVERSE ENGINEERING",
        "subtitle": "BINARY ANALYSIS & DISASSEMBLY",
        "accent": (245, 158, 11),       # #F59E0B
        "type": "chip_gear"
    },
    {
        "id": "network-security",
        "title": "NETWORK SECURITY",
        "subtitle": "PACKET FLOW & ARCHITECTURE",
        "accent": (59, 130, 246),       # #3B82F6
        "type": "network_mesh"
    },
    {
        "id": "application-security",
        "title": "APPLICATION SECURITY",
        "subtitle": "WEB VULNERABILITIES & APPSEC",
        "accent": (6, 182, 212),        # #06B6D4
        "type": "shield_code"
    },
    {
        "id": "osint",
        "title": "OPEN SOURCE INTELLIGENCE",
        "subtitle": "DIGITAL RECON & SURVEILLANCE",
        "accent": (99, 102, 241),       # #6366F1
        "type": "radar"
    },
    {
        "id": "offensive-tooling",
        "title": "OFFENSIVE TOOLING",
        "subtitle": "PYTHON & BASH EXPLOIT AUTOMATION",
        "accent": (16, 185, 129),       # #10B981
        "type": "terminal_gear"
    }
]

def draw_background(draw, is_dark, accent):
    bg_color = (9, 13, 20) if is_dark else (248, 250, 252)
    grid_color = (18, 26, 38) if is_dark else (226, 232, 240)
    
    # 1. Base Fill
    draw.rectangle([(0, 0), (WIDTH, HEIGHT)], fill=bg_color)
    
    # 2. Ambient radial glow centered at (CX, CY)
    max_radius = 220
    for r in range(max_radius, 0, -3):
        frac = (1.0 - (r / max_radius)) ** 1.8
        if is_dark:
            alpha = frac * 0.28
            col = (
                int(bg_color[0] + (accent[0] - bg_color[0]) * alpha),
                int(bg_color[1] + (accent[1] - bg_color[1]) * alpha),
                int(bg_color[2] + (accent[2] - bg_color[2]) * alpha)
            )
        else:
            alpha = frac * 0.16
            col = (
                int(bg_color[0] + (accent[0] - bg_color[0]) * alpha),
                int(bg_color[1] + (accent[1] - bg_color[1]) * alpha),
                int(bg_color[2] + (accent[2] - bg_color[2]) * alpha)
            )
        draw.ellipse([CX - r, CY - r, CX + r, CY + r], fill=col)
        
    # 3. Fine cyber grid on the right half (x >= 320)
    step = 32
    for x in range(320, WIDTH, step):
        draw.line([(x, 0), (x, HEIGHT)], fill=grid_color, width=1)
    for y in range(0, HEIGHT, step):
        draw.line([(320, y), (WIDTH, y)], fill=grid_color, width=1)

def draw_concentric_rings(draw, is_dark, accent):
    ring_color = accent if is_dark else (accent[0]//2, accent[1]//2, accent[2]//2)
    dim_ring = (accent[0]//3, accent[1]//3, accent[2]//3) if is_dark else (203, 213, 225)
    
    # Outer dashed-style circle
    draw.ellipse([CX - 150, CY - 150, CX + 150, CY + 150], outline=dim_ring, width=1)
    
    # Mid technical circle
    draw.ellipse([CX - 120, CY - 120, CX + 120, CY + 120], outline=ring_color, width=2)
    
    # Inner circle
    draw.ellipse([CX - 90, CY - 90, CX + 90, CY + 90], outline=dim_ring, width=1)
    
    # Crosshair tick marks
    cross_len = 16
    ticks = [
        (CX - 120 - cross_len, CY, CX - 120 + cross_len, CY),
        (CX + 120 - cross_len, CY, CX + 120 + cross_len, CY),
        (CX, CY - 120 - cross_len, CX, CY - 120 + cross_len),
        (CX, CY + 120 - cross_len, CX, CY + 120 + cross_len)
    ]
    for x1, y1, x2, y2 in ticks:
        draw.line([(x1, y1), (x2, y2)], fill=accent, width=2)
        
    # Degree angle ticks around circle (every 45 degrees)
    for deg in range(0, 360, 45):
        rad = math.radians(deg)
        r_inner = 120
        r_outer = 128
        p1 = (CX + int(r_inner * math.cos(rad)), CY + int(r_inner * math.sin(rad)))
        p2 = (CX + int(r_outer * math.cos(rad)), CY + int(r_outer * math.sin(rad)))
        draw.line([p1, p2], fill=accent, width=2)

def draw_emblem(draw, emblem_type, is_dark, accent):
    primary = accent
    fill_inner = (accent[0], accent[1], accent[2], 50)
    stroke_dark = (15, 23, 42) if not is_dark else (255, 255, 255)
    
    if emblem_type == "cube":
        # 3D Isometric Cube (Hack The Box signature)
        s = 55
        h = int(s * 0.866)
        
        # Center point
        # Top face
        top_pts = [(CX, CY - s), (CX + h, CY - s//2), (CX, CY), (CX - h, CY - s//2)]
        draw.polygon(top_pts, outline=primary, fill=(accent[0]//2, accent[1]//2, accent[2]//2) if is_dark else (220, 252, 231))
        
        # Left face
        left_pts = [(CX - h, CY - s//2), (CX, CY), (CX, CY + s), (CX - h, CY + s//2)]
        draw.polygon(left_pts, outline=primary, fill=(accent[0]//3, accent[1]//3, accent[2]//3) if is_dark else (187, 247, 208))
        
        # Right face
        right_pts = [(CX, CY), (CX + h, CY - s//2), (CX + h, CY + s//2), (CX, CY + s)]
        draw.polygon(right_pts, outline=primary, fill=(accent[0]//4, accent[1]//4, accent[2]//4) if is_dark else (134, 239, 172))
        
        # Internal glowing core
        draw.ellipse([CX - 12, CY - 12, CX + 12, CY + 12], fill=primary)

    elif emblem_type == "android":
        # Android Bugdroid Head + Shield
        # Outer shield
        shield = [(CX - 65, CY - 60), (CX + 65, CY - 60), (CX + 65, CY + 10), (CX, CY + 75), (CX - 65, CY + 10)]
        draw.polygon(shield, outline=primary, width=3)
        
        # Android Head Arc
        draw.chord([CX - 40, CY - 40, CX + 40, CY + 40], start=180, end=360, fill=primary, outline=primary)
        
        # Antennas
        draw.line([(CX - 22, CY - 35), (CX - 35, CY - 55)], fill=primary, width=4)
        draw.line([(CX + 22, CY - 35), (CX + 35, CY - 55)], fill=primary, width=4)
        
        # Eyes
        eye_col = (9, 13, 20) if is_dark else (255, 255, 255)
        draw.ellipse([CX - 20, CY - 24, CX - 12, CY - 16], fill=eye_col)
        draw.ellipse([CX + 12, CY - 24, CX + 20, CY - 16], fill=eye_col)

    elif emblem_type == "crosshair":
        # Tactical Pentest Crosshair & Target Diamond
        draw.ellipse([CX - 60, CY - 60, CX + 60, CY + 60], outline=primary, width=3)
        draw.ellipse([CX - 35, CY - 35, CX + 35, CY + 35], outline=primary, width=2)
        
        # Central target diamond
        d = 16
        diamond = [(CX, CY - d), (CX + d, CY), (CX, CY + d), (CX - d, CY)]
        draw.polygon(diamond, fill=primary)
        
        # Crosshair lines
        draw.line([(CX - 75, CY), (CX - 15, CY)], fill=primary, width=3)
        draw.line([(CX + 15, CY), (CX + 75, CY)], fill=primary, width=3)
        draw.line([(CX, CY - 75), (CX, CY - 15)], fill=primary, width=3)
        draw.line([(CX, CY + 15), (CX, CY + 75)], fill=primary, width=3)

    elif emblem_type == "eye_iris":
        # Social Engineering: Biometric Iris & Neural Synapses
        # Eye outer curvature
        draw.arc([CX - 70, CY - 60, CX + 70, CY + 60], start=20, end=160, fill=primary, width=3)
        draw.arc([CX - 70, CY - 60, CX + 70, CY + 60], start=200, end=340, fill=primary, width=3)
        
        # Iris
        draw.ellipse([CX - 38, CY - 38, CX + 38, CY + 38], outline=primary, width=2)
        draw.ellipse([CX - 18, CY - 18, CX + 18, CY + 18], fill=primary)
        
        # Synaptic radiating beams
        for deg in range(0, 360, 30):
            rad = math.radians(deg)
            x1 = CX + int(24 * math.cos(rad))
            y1 = CY + int(24 * math.sin(rad))
            x2 = CX + int(34 * math.cos(rad))
            y2 = CY + int(34 * math.sin(rad))
            draw.line([(x1, y1), (x2, y2)], fill=primary, width=2)

    elif emblem_type == "chip_gear":
        # Reverse Engineering: CPU Chip & Assembly Register
        size = 46
        # Chip body
        draw.rectangle([CX - size, CY - size, CX + size, CY + size], outline=primary, width=3,
                       fill=(20, 20, 30) if is_dark else (254, 243, 199))
        
        # Inner core
        draw.rectangle([CX - 24, CY - 24, CX + 24, CY + 24], outline=primary, width=2)
        
        # Chip pins
        pin_len = 14
        for offset in [-30, -10, 10, 30]:
            # Top & bottom pins
            draw.line([(CX + offset, CY - size), (CX + offset, CY - size - pin_len)], fill=primary, width=3)
            draw.line([(CX + offset, CY + size), (CX + offset, CY + size + pin_len)], fill=primary, width=3)
            # Left & right pins
            draw.line([(CX - size, CY + offset), (CX - size - pin_len, CY + offset)], fill=primary, width=3)
            draw.line([(CX + size, CY + offset), (CX + size + pin_len, CY + offset)], fill=primary, width=3)
            
        # Core icon
        draw.ellipse([CX - 8, CY - 8, CX + 8, CY + 8], fill=primary)

    elif emblem_type == "network_mesh":
        # Network Security: Mesh Nodes & Topology
        nodes = [
            (CX, CY - 48), (CX + 45, CY - 15), (CX + 35, CY + 45),
            (CX - 35, CY + 45), (CX - 45, CY - 15), (CX, CY)
        ]
        # Interconnects
        for i in range(len(nodes)):
            for j in range(i + 1, len(nodes)):
                draw.line([nodes[i], nodes[j]], fill=(accent[0]//2, accent[1]//2, accent[2]//2) if is_dark else (147, 197, 253), width=1)
        # Outer ring of mesh
        for i in range(5):
            draw.line([nodes[i], nodes[(i+1)%5]], fill=primary, width=3)
            draw.line([nodes[5], nodes[i]], fill=primary, width=2)
        # Node dots
        for pt in nodes:
            draw.ellipse([pt[0] - 8, pt[1] - 8, pt[0] + 8, pt[1] + 8], fill=primary, outline=stroke_dark, width=2)

    elif emblem_type == "shield_code":
        # AppSec: Shield with Code Brackets < / >
        shield = [(CX - 55, CY - 55), (CX + 55, CY - 55), (CX + 55, CY + 10), (CX, CY + 70), (CX - 55, CY + 10)]
        draw.polygon(shield, outline=primary, width=3,
                     fill=(10, 25, 35) if is_dark else (207, 250, 254))
        
        # Left bracket <
        draw.line([(CX - 22, CY - 18), (CX - 36, CY), (CX - 22, CY + 18)], fill=primary, width=4)
        # Slash /
        draw.line([(CX + 8, CY - 22), (CX - 8, CY + 22)], fill=primary, width=4)
        # Right bracket >
        draw.line([(CX + 22, CY - 18), (CX + 36, CY), (CX + 22, CY + 18)], fill=primary, width=4)

    elif emblem_type == "radar":
        # OSINT: Satellite Radar with Sweep Angle & Crosshairs
        draw.ellipse([CX - 65, CY - 65, CX + 65, CY + 65], outline=primary, width=3)
        draw.ellipse([CX - 42, CY - 42, CX + 42, CY + 42], outline=primary, width=1)
        draw.ellipse([CX - 20, CY - 20, CX + 20, CY + 20], outline=primary, width=2)
        
        # Radar sweep sector (45 degrees)
        sweep_pts = [
            (CX, CY),
            (CX + int(65 * math.cos(math.radians(-35))), CY + int(65 * math.sin(math.radians(-35)))),
            (CX + int(65 * math.cos(math.radians(10))), CY + int(65 * math.sin(math.radians(10))))
        ]
        draw.polygon(sweep_pts, fill=(accent[0]//2, accent[1]//2, accent[2]//2) if is_dark else (199, 210, 254))
        
        # Blips on radar
        draw.ellipse([CX + 28, CY - 32, CX + 34, CY - 26], fill=primary)
        draw.ellipse([CX - 25, CY + 30, CX - 20, CY + 35], fill=primary)
        draw.ellipse([CX + 40, CY + 15, CX + 45, CY + 20], fill=primary)

    elif emblem_type == "terminal_gear":
        # Offensive Tooling: CLI Terminal Box & Prompt >_
        box = [(CX - 55, CY - 45), (CX + 55, CY - 45), (CX + 55, CY + 45), (CX - 55, CY + 45)]
        draw.polygon(box, outline=primary, width=3,
                     fill=(10, 30, 20) if is_dark else (209, 250, 229))
        
        # Top titlebar of console
        draw.line([(CX - 55, CY - 25), (CX + 55, CY - 25)], fill=primary, width=2)
        draw.ellipse([CX - 45, CY - 37, CX - 39, CY - 31], fill=primary)
        draw.ellipse([CX - 33, CY - 37, CX - 27, CY - 31], fill=primary)
        draw.ellipse([CX - 21, CY - 37, CX - 15, CY - 31], fill=primary)
        
        # Prompt >_
        draw.line([(CX - 38, CY - 6), (CX - 26, CY + 4), (CX - 38, CY + 14)], fill=primary, width=4)
        draw.line([(CX - 18, CY + 14), (CX - 2, CY + 14)], fill=primary, width=4)

def generate_banner(topic, is_dark):
    suffix = "" if is_dark else "-light"
    filename = f"{topic['id']}{suffix}.png"
    filepath = os.path.join(OUTPUT_DIR, filename)
    
    img = Image.new("RGB", (WIDTH, HEIGHT), (9, 13, 20) if is_dark else (248, 250, 252))
    draw = ImageDraw.Draw(img)
    
    # 1. Background & Ambient Aura
    draw_background(draw, is_dark, topic["accent"])
    
    # 2. Concentric Target Rings & Crosshair Grids
    draw_concentric_rings(draw, is_dark, topic["accent"])
    
    # 3. High-Fidelity Custom Emblem
    draw_emblem(draw, topic["type"], is_dark, topic["accent"])
    
    # Save image
    img.save(filepath, "PNG", optimize=True)
    mode_str = "Dark" if is_dark else "Light"
    print(f"[+] Generated {mode_str} banner: {filepath}")

def main():
    print(f"Generating 18 topic banners ({len(TOPICS)} Dark + {len(TOPICS)} Light)...")
    for t in TOPICS:
        generate_banner(t, is_dark=True)
        generate_banner(t, is_dark=False)
    print("All 18 banners generated successfully!")

if __name__ == "__main__":
    main()
