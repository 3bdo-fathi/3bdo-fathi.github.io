#!/usr/bin/env python3
"""Rebuild every post cover (1200x630, opaque PNG) from the posts' front matter.

    python3 tools/visuals/build_covers.py              # all posts, in place
    python3 tools/visuals/build_covers.py --out DIR    # write previews to DIR instead
    python3 tools/visuals/build_covers.py --only osint # posts whose file name contains "osint"

Covers are written to the path in each post's `image.path`, so no front matter changes.
"""
import argparse
import glob
import os
import re
import sys

import yaml

sys.path.insert(0, os.path.dirname(__file__))
from render import Renderer  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TEMPLATE = os.path.join(os.path.dirname(__file__), "cover.html")

# One accent per series/topic. Kept muted so covers read as a family.
ACCENTS = {
    "Android Security Internals": "#34d399",
    "Mobile Penetration Testing Guide": "#2dd4bf",
    "Advanced Mobile Pentesting Playbook": "#2dd4bf",
    "Open Source Intelligence Techniques": "#60a5fa",
    "HTB Labs": "#a3e635",
    "eCPPTv3 Certified Professional Penetration Tester": "#fbbf24",
    "Practical Reverse Engineering": "#f472b6",
    "Social Engineering: The Art of Human Hacking": "#c084fc",
    "OWASP Web Security Testing Guide": "#fb923c",
    "Application Security & DevSecOps": "#818cf8",
    "Application Security & SecOps": "#bef264",
}
CATEGORY_ACCENTS = {"Threat Intelligence": "#f87171", "Application Security": "#38bdf8", "Scripts": "#a3e635"}

PART_RE = re.compile(r"^(?P<series>.*?):\s*(?P<unit>Chapter|Part|Module)\s+(?P<num>\d+)\s*[-–—:]\s*(?P<rest>.*)$")
SE_RE = re.compile(r"\(Chapter\s+(?P<num>\d+)(?::\s*(?P<rest>[^)]*))?\)")

HEADLINE_OVERRIDES = {
    # Titles that don't carry their own subject
    "Book Summary: Social Engineering - The Art of Human Hacking (Chapter 1)": "What Social Engineering Really Is",
}


def front_matter(path):
    text = open(path, encoding="utf-8").read()
    return yaml.safe_load(text.split("---", 2)[1])


def load_posts():
    posts = []
    for f in sorted(glob.glob(os.path.join(ROOT, "_posts", "*.md"))):
        fm = front_matter(f)
        img = fm.get("image")
        path = img.get("path") if isinstance(img, dict) else img
        if not path:
            continue
        posts.append({"file": f, "fm": fm, "image": path.lstrip("/")})
    return posts


def series_meta():
    with open(os.path.join(ROOT, "_data", "series.yml"), encoding="utf-8") as fh:
        return yaml.safe_load(fh) or {}


def clean(text):
    text = re.sub(r"\s*[-–—]\s*Full Solutions?\s*$", "", text, flags=re.I)
    text = re.sub(r"\s*\((Full )?Solutions?\)\s*$", "", text, flags=re.I)
    return text.strip()


def cover_data(post, totals, meta):
    fm = post["fm"]
    title = fm["title"]
    series = fm.get("series")
    cats = fm.get("categories") or []
    data = {"series": "", "kicker": "", "headline": clean(title), "number": "", "part": None, "total": None}

    if series:
        data["series"] = (meta.get(series) or {}).get("title") or series
        data["accent"] = ACCENTS.get(series, "#34d399")
        m = PART_RE.match(title)
        se = SE_RE.search(title)
        num = None
        if m:
            num, unit, rest = int(m.group("num")), m.group("unit"), m.group("rest")
            data["headline"] = clean(rest)
            data["kicker"] = f"{unit} {num}"
        elif se:
            num = int(se.group("num"))
            data["kicker"] = f"Chapter {num}"
            data["headline"] = clean(se.group("rest") or HEADLINE_OVERRIDES.get(title, title))
        if title in HEADLINE_OVERRIDES:
            data["headline"] = HEADLINE_OVERRIDES[title]
        total = totals.get(series, 0)
        if num and total > 1:
            data.update(number=f"{num:02d}", part=num, total=total)
        elif total <= 1:
            if not m and not se and ":" in title:
                data["headline"] = clean(title.split(":", 1)[1])
            data["kicker"] = data["kicker"] or "Field guide"
    else:
        topic = cats[-1] if cats else "Research"
        data["series"] = topic
        data["accent"] = CATEGORY_ACCENTS.get(topic, "#34d399")
        if ":" in title and len(title) > 70:
            head, tail = title.split(":", 1)
            data["kicker"], data["headline"] = head.strip(), tail.strip()
    return data


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", help="write covers into this directory instead of in place")
    ap.add_argument("--only", help="substring filter on post file names")
    args = ap.parse_args()

    posts = load_posts()
    totals = {}
    for p in posts:
        s = p["fm"].get("series")
        if s:
            totals[s] = totals.get(s, 0) + 1
    meta = series_meta()

    jobs = [p for p in posts if not args.only or args.only in os.path.basename(p["file"])]
    r = Renderer(TEMPLATE)
    try:
        for i, p in enumerate(jobs, 1):
            data = cover_data(p, totals, meta)
            out = os.path.join(args.out, os.path.basename(p["image"])) if args.out else os.path.join(ROOT, p["image"])
            r.render(data, out, scale=1)
            print(f"[{i}/{len(jobs)}] {os.path.relpath(out, ROOT) if not args.out else out}")
    finally:
        r.close()


if __name__ == "__main__":
    main()
