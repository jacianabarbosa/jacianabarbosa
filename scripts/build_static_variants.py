#!/usr/bin/env python3
"""Derive reduced-motion variants of the animated SVGs.

Why this exists
---------------
Each animated asset already carries a still state: elements marked
`class="motion"` animate, elements marked `class="still"` stand in for them,
and an inline media query swaps the two. That query is never evaluated on
GitHub: Chromium does not pass prefers-reduced-motion into an SVG rendered as
an <img>, and <img> is the only way GitHub serves these files. Verified by
emulating the preference in Chromium: the page's own matchMedia flips, the
animation inside the image does not.

The page has to make the choice instead, so the README pairs each animation
with <source media="(prefers-reduced-motion: reduce)"> pointing at the files
written here. GitHub keeps `media` on <source> — it already honours the
prefers-color-scheme sources in this README.

Rather than duplicate each drawing, this reads the generated SVG and removes
the animation: `class="motion"` subtrees are dropped, `class="still"` ones are
made visible, and any leftover SMIL is stripped.

Usage: python3 scripts/build_static_variants.py
"""

from __future__ import annotations

import pathlib
import re
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)
ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")

# source -> reduced-motion output
PAIRS = [
    ("banner.svg", "banner-static.svg"),
    ("banner-mobile.svg", "banner-mobile-static.svg"),
    ("project-lia.svg", "project-lia-static.svg"),
    ("project-lia-mobile.svg", "project-lia-mobile-static.svg"),
    ("contributions.svg", "contributions-static.svg"),
    ("contributions-light.svg", "contributions-light-static.svg"),
    ("divider.svg", "divider-static.svg"),
]

SMIL = {f"{{{SVG_NS}}}{t}" for t in
        ("animate", "animateTransform", "animateMotion", "set", "animateColor")}


def classes(el: ET.Element) -> set[str]:
    return set((el.get("class") or "").split())


def strip(parent: ET.Element) -> None:
    """Drop animated subtrees, reveal still ones, remove leftover SMIL."""
    for child in list(parent):
        cls = classes(child)
        if "motion" in cls:
            parent.remove(child)
            continue
        if child.tag in SMIL:
            parent.remove(child)
            continue
        if "still" in cls:
            # The still state is hidden by the stylesheet that is about to go.
            child.set("class", " ".join(sorted(cls - {"still"})) or None
                      if cls - {"still"} else "still-shown")
            style = child.get("style") or ""
            if "display" not in style:
                child.set("style", (style + ";display:inline").lstrip(";"))
        strip(child)


def convert(src: pathlib.Path, dst: pathlib.Path) -> tuple[int, int]:
    tree = ET.parse(src)
    root = tree.getroot()
    strip(root)

    # The inline <style> only existed to swap motion/still; it is now dead and
    # its `.still { display:none }` rule would hide what we just kept.
    for style in root.findall(f".//{{{SVG_NS}}}style"):
        parent = next(p for p in root.iter() if style in list(p))
        parent.remove(style)

    out = ET.tostring(root, encoding="unicode", xml_declaration=False)
    # The still elements were revealed with an inline style; tidy the marker.
    out = out.replace(' class="still-shown"', "")
    dst.write_text(out, encoding="utf-8")

    leftover = len(re.findall(r"<(?:animate|animateTransform|animateMotion|set)\b", out))
    return dst.stat().st_size, leftover


def main() -> int:
    failures = 0
    for src_name, dst_name in PAIRS:
        src = ASSETS / src_name
        if not src.exists():
            print(f"skip {src_name}: not generated yet")
            continue
        size, leftover = convert(src, ASSETS / dst_name)
        flag = "" if leftover == 0 else f"  !! {leftover} SMIL elements remain"
        if leftover:
            failures += 1
        print(f"wrote assets/{dst_name} ({size/1024:.1f} KB){flag}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
