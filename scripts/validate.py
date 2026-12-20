#!/usr/bin/env python3
"""Check the README and its assets against what GitHub actually allows.

Run after rebuilding anything:

    python3 scripts/validate.py

Exits non-zero if a check fails, so it can be wired into CI later.
"""

from __future__ import annotations

import pathlib
import re
import sys
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
README = ROOT / "README.md"

# Camo refuses anything larger; stay well under it.
MAX_ASSET_BYTES = 2 * 1024 * 1024

failures: list[str] = []
warnings: list[str] = []


def fail(msg: str) -> None:
    failures.append(msg)


def warn(msg: str) -> None:
    warnings.append(msg)


def check_svg(path: pathlib.Path) -> None:
    raw = path.read_text(encoding="utf-8")
    rel = path.relative_to(ROOT)

    try:
        ET.parse(path)
    except ET.ParseError as exc:
        fail(f"{rel}: not well-formed XML ({exc})")
        return

    if "<script" in raw:
        fail(f"{rel}: contains <script>, which GitHub strips")
    if "@keyframes" in raw:
        fail(f"{rel}: uses CSS @keyframes, which does not run in a README image")
    if re.search(r'<(image|use)[^>]+(href|xlink:href)="https?://', raw):
        fail(f"{rel}: references an external URL; assets must be self-contained")
    if re.search(r'@import|<link[^>]+stylesheet', raw):
        fail(f"{rel}: pulls an external stylesheet")
    if re.search(r'url\(["\']?https?://', raw):
        fail(f"{rel}: references an external font or resource")

    # Accessibility: every asset that conveys meaning needs a text alternative.
    if not re.search(r'<title(?:\s|>)', raw) and 'aria-label' not in raw:
        warn(f"{rel}: no <title> or aria-label")

    size = path.stat().st_size
    if size > MAX_ASSET_BYTES:
        fail(f"{rel}: {size/1024/1024:.1f} MB exceeds the {MAX_ASSET_BYTES/1024/1024:.0f} MB budget")

    # SMIL sanity: keySplines must stay inside 0..1 or the animation is dropped.
    for spline in re.findall(r'keySplines="([^"]+)"', raw):
        for pair in spline.split(";"):
            nums = [float(n) for n in pair.split()]
            if len(nums) != 4 or any(n < 0 or n > 1 for n in nums):
                fail(f"{rel}: invalid keySplines segment {pair!r}")

    # values / keyTimes / keySplines counts must agree.
    for m in re.finditer(r"<animate\b[^>]*>", raw):
        tag = m.group(0)
        vals = re.search(r'values="([^"]*)"', tag)
        kts = re.search(r'keyTimes="([^"]*)"', tag)
        if vals and kts:
            nv = len(vals.group(1).split(";"))
            nk = len(kts.group(1).split(";"))
            if nv != nk:
                fail(f"{rel}: values has {nv} entries but keyTimes has {nk}")

    # Animation present?
    if path.name.startswith(("banner", "typing", "contributions")) or path.name in {"divider.svg", "project-lia.svg"}:
        if not re.search(r"<(animate|animateTransform|animateMotion|set)\b", raw):
            fail(f"{rel}: expected an animation but found none")


def main() -> int:
    if not README.exists():
        fail("README.md is missing")
        return report()

    readme = README.read_text(encoding="utf-8")

    # Every local image the README points at must exist.
    refs = set(re.findall(r'(?:src|srcset)="([^"]+)"', readme))
    local = [r for r in refs if not r.startswith(("http://", "https://", "data:"))]
    if not local:
        warn("README references no local assets")
    for ref in sorted(local):
        p = (ROOT / ref).resolve()
        if not p.exists():
            fail(f"README references a missing file: {ref}")
        elif ref.startswith("/"):
            fail(f"README uses an absolute path: {ref}")

    # Links that should be present and correct.
    for must in (
        "https://www.linkedin.com/in/jacianabarbosa/",
        "https://www.instagram.com/jacibarbosas/",
    ):
        if must not in readme:
            fail(f"README is missing the link {must}")

    # Every <img> needs alt text (empty alt is fine for the decorative divider).
    for tag in re.findall(r"<img\b[^>]*>", readme):
        if "alt=" not in tag:
            fail(f"README has an <img> with no alt attribute: {tag[:70]}…")

    # The footer line, in italics, with nothing added.
    if not re.search(r"\*Made on a pale blue dot\.\*", readme):
        fail("README footer line is missing or not italic")

    # No raw HTML that GitHub will drop anyway.
    if "<script" in readme or "<style" in readme:
        fail("README contains <script> or <style>, which GitHub strips")

    # Validate each asset.
    svgs = sorted((ROOT / "assets").rglob("*.svg"))
    if not svgs:
        fail("no SVG assets found")
    for svg in svgs:
        check_svg(svg)

    # A preview must show the same content as the README being reviewed.
    from build_preview import render
    preview = ROOT / "preview" / "index.html"
    if not preview.exists() or preview.read_text(encoding="utf-8") != render():
        fail("preview/index.html is stale; run python3 scripts/build_preview.py")

    bg = ROOT / "assets" / "background.jpg"
    if not bg.exists():
        fail("assets/background.jpg is missing")
    else:
        # The banner must embed it, not link to it.
        banner = (ROOT / "assets" / "banner.svg").read_text(encoding="utf-8")
        if "data:image/jpeg;base64," not in banner:
            fail("banner.svg does not embed the photograph as a data URI")

    # Credit must be recorded somewhere.
    assets_doc = ROOT / "ASSETS.md"
    if not assets_doc.exists():
        fail("ASSETS.md is missing (photograph credit and licence)")
    else:
        text = assets_doc.read_text(encoding="utf-8")
        for token in ("NASA", "Licence", "Carina"):
            if token not in text:
                warn(f"ASSETS.md does not mention {token}")

    return report()


def report() -> int:
    for w in warnings:
        print(f"warning: {w}")
    for f in failures:
        print(f"FAIL: {f}")
    if failures:
        print(f"\n{len(failures)} check(s) failed.")
        return 1
    print(f"All checks passed ({len(warnings)} warning(s)).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
