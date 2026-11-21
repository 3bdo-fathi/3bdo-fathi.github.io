#!/usr/bin/env python3
"""Render the explanatory diagrams described in tools/visuals/diagrams/*.yml.

Each YAML file maps an output path (relative to the repo root) to a spec:

    assets/images/posts/foo/bar.png:
      eyebrow: Series · Chapter N
      title: Diagram title
      subtitle: one line of context
      sections:
        - {type: flow|vflow|columns|layers|note|table, label: optional, ...}

    python3 tools/visuals/build_diagrams.py                 # everything
    python3 tools/visuals/build_diagrams.py --only ch8      # outputs containing "ch8"
    python3 tools/visuals/build_diagrams.py --out /tmp/x    # preview elsewhere
"""
import argparse
import glob
import os
import sys

import yaml

sys.path.insert(0, os.path.dirname(__file__))
from render import Renderer  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
HERE = os.path.dirname(__file__)


def validate(specs):
    """Catch YAML slips early, e.g. an unquoted comma splitting a table cell."""
    out = []
    for path, spec in specs.items():
        for i, sec in enumerate(spec.get("sections", [])):
            if sec.get("type") == "table" and sec.get("head"):
                for row in sec["rows"]:
                    if len(row) != len(sec["head"]):
                        out.append(f"{path} section {i}: row has {len(row)} cells, header has {len(sec['head'])}: {row}")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only")
    ap.add_argument("--out")
    ap.add_argument("--scale", type=float, default=2.0, help="pixel density (2 = sharp on retina screens)")
    args = ap.parse_args()

    specs = {}
    for f in sorted(glob.glob(os.path.join(HERE, "diagrams", "*.yml"))):
        with open(f, encoding="utf-8") as fh:
            specs.update(yaml.safe_load(fh) or {})

    problems = validate(specs)
    if problems:
        raise SystemExit("spec errors:\n  " + "\n  ".join(problems))

    jobs = [(k, v) for k, v in specs.items() if not args.only or args.only in k]
    r = Renderer(os.path.join(HERE, "diagram.html"), port=9442)
    try:
        for i, (path, spec) in enumerate(jobs, 1):
            out = os.path.join(args.out, os.path.basename(path)) if args.out else os.path.join(ROOT, path)
            box = r.render(spec, out, scale=args.scale)
            print(f"[{i}/{len(jobs)}] {path}  ({int(box['w'])}x{int(box['h'])})")
    finally:
        r.close()


if __name__ == "__main__":
    main()
