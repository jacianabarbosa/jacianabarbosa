#!/usr/bin/env python3
"""Build the small static SVGs: social buttons, tech-stack chips and the divider.

The badges stay static, while the divider carries a travelling light. Every
icon is drawn as a path here rather than pulled from a badge service, so the
README has no third-party runtime dependency and the colours stay inside the
profile palette instead of each brand's commercial colour.

Usage: python3 scripts/build_icons.py
"""

import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
SOCIAL = ASSETS / "social"
STACK = ASSETS / "stack"

BG = "#0D1117"
DEEP = "#16283E"
LAV = "#8B9DDB"
BLUE = "#79C0FF"
TEXT = "#E6EDF3"
# Label ink that keeps contrast on GitHub's light *and* dark page colours.
INK = "#5B7FC7"

FONT = ("ui-monospace, SFMono-Regular, 'SF Mono', 'DejaVu Sans Mono', "
        "'Liberation Mono', Menlo, Consolas, monospace")


def button(label: str, glyph: str, height: int = 34) -> str:
    """A pill with a 16x16 glyph and a label, drawn in the profile palette.

    Width is derived from the label so nothing clips: 12px left pad + 16px
    glyph + 10px gap + text + 16px right pad, at ~7.2px per monospace char.
    """
    width = int(13 + 16 + 9 + len(label) * 7.25 + 16)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}"
     width="{width}" height="{height}" role="img" aria-label="{label}">
  <title>{label}</title>
  <rect x="0.6" y="0.6" width="{width - 1.2}" height="{height - 1.2}" rx="{height / 2:.1f}"
        fill="{LAV}" fill-opacity="0.10" stroke="{LAV}" stroke-opacity="0.45"/>
  <g transform="translate(13 {height / 2 - 8:.1f})" fill="{BLUE}" color="{BLUE}">
    {glyph}
  </g>
  <text x="38" y="{height / 2 + 4.5:.1f}" font-family="{FONT}" font-size="12"
        fill="{INK}" letter-spacing="0.6">{label}</text>
</svg>
'''


def chip(label: str, glyph: str, height: int = 36) -> str:
    """Tech-stack chip: same language as the social pill, slightly squarer."""
    width = int(11 + 16 + 7 + len(label) * 6.95 + 14)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}"
     width="{width}" height="{height}" role="img" aria-label="{label}">
  <title>{label}</title>
  <rect x="0.6" y="0.6" width="{width - 1.2}" height="{height - 1.2}" rx="8"
        fill="{LAV}" fill-opacity="0.08" stroke="{LAV}" stroke-opacity="0.38"/>
  <g transform="translate(11 {height / 2 - 8:.1f})">
    {glyph}
  </g>
  <text x="34" y="{height / 2 + 4.3:.1f}" font-family="{FONT}" font-size="11.5"
        fill="{INK}" letter-spacing="0.4">{label}</text>
</svg>
'''


# ---------------------------------------------------------------- glyphs (16x16)

LINKEDIN = (
    '<path d="M2.5 5.8h2.6V14H2.5V5.8Zm1.3-4a1.5 1.5 0 1 1 0 3 1.5 1.5 0 0 1 0-3Z"/>'
    '<path d="M6.9 5.8h2.5v1.1h.04c.35-.63 1.2-1.3 2.46-1.3 2.63 0 3.1 1.6 3.1 3.7V14h-2.6V9.8'
    'c0-1 -.02-2.3-1.45-2.3-1.45 0-1.67 1.1-1.67 2.23V14H6.9V5.8Z"/>'
)

INSTAGRAM = (
    # Explicit palette colour: currentColor has no `color` to inherit inside an
    # SVG served as an image, so it would fall back to black.
    f'<rect x="2.4" y="2.4" width="11.2" height="11.2" rx="3.6" fill="none" '
    f'stroke="{BLUE}" stroke-width="1.35"/>'
    f'<circle cx="8" cy="8" r="2.75" fill="none" stroke="{BLUE}" stroke-width="1.35"/>'
    f'<circle cx="11.35" cy="4.65" r="0.85" fill="{BLUE}"/>'
)

# Tech glyphs are simplified monochrome marks in the palette's light blue, so the
# row reads as one set instead of eight competing brand colours.
PYTHON = (
    f'<path fill="{BLUE}" d="M7.9 1.5c-1.9 0-3.3.5-3.3 2.2v1.6h3.4v.5H3.3C1.8 5.8 1 6.9 1 8.6'
    'c0 1.7.7 2.8 2.3 2.8h1V9.6c0-1.6 1.3-2.6 2.9-2.6h2.6c1.3 0 2.2-.9 2.2-2.2V3.7'
    'c0-1.3-1.1-2.2-2.5-2.2H7.9Zm-1.4 1.2a.8.8 0 1 1 0 1.6.8.8 0 0 1 0-1.6Z"/>'
    f'<path fill="{LAV}" d="M8.1 14.5c1.9 0 3.3-.5 3.3-2.2v-1.6H8v-.5h4.7c1.5 0 2.3-1.1 2.3-2.8'
    'c0-1.7-.7-2.8-2.3-2.8h-1v1.8c0 1.6-1.3 2.6-2.9 2.6H6.2c-1.3 0-2.2.9-2.2 2.2v1.1'
    'c0 1.3 1.1 2.2 2.5 2.2h1.6Zm1.4-1.2a.8.8 0 1 1 0-1.6.8.8 0 0 1 0 1.6Z"/>'
)

JAVASCRIPT = (
    f'<rect x="1.5" y="1.5" width="13" height="13" rx="2.2" fill="none" stroke="{BLUE}" stroke-width="1.3"/>'
    f'<path fill="{BLUE}" d="M6.4 5.2h1.3v4.6c0 1.2-.6 1.9-1.8 1.9-.9 0-1.5-.4-1.8-1l1-.6'
    'c.16.33.38.52.7.52.37 0 .6-.22.6-.84V5.2Z"/>'
    f'<path fill="{BLUE}" d="M9.1 10.1l1-.58c.27.45.63.74 1.23.74.52 0 .84-.26.84-.62'
    'c0-.43-.34-.58-1-.87l-.35-.15c-1.03-.44-1.72-.99-1.72-2.16 0-1.07.82-1.78 2.1-1.78'
    '.9 0 1.56.31 2.02 1.14l-1.1.57c-.24-.43-.5-.6-.9-.6-.42 0-.68.26-.68.6'
    'c0 .42.26.6.87.86l.35.15c1.2.52 1.9 1.05 1.9 2.25 0 1.28-1 1.98-2.36 1.98'
    '-1.33 0-2.18-.63-2.6-1.46Z"/>'
)

TYPESCRIPT = (
    f'<rect x="1.5" y="1.5" width="13" height="13" rx="2.2" fill="none" stroke="{BLUE}" stroke-width="1.3"/>'
    f'<path fill="{BLUE}" d="M4.2 6.5h4.3v1.2H7v4.4H5.7V7.7H4.2V6.5Z"/>'
    f'<path fill="{BLUE}" d="M9.2 10.6l1-.56c.26.44.6.72 1.18.72.5 0 .8-.25.8-.6'
    'c0-.4-.32-.55-.95-.83l-.34-.15c-.98-.42-1.63-.94-1.63-2.05 0-1.02.78-1.7 2-1.7'
    '.86 0 1.48.3 1.92 1.08l-1.05.55c-.23-.41-.47-.57-.86-.57-.4 0-.65.25-.65.57'
    'c0 .4.25.57.83.82l.34.15c1.14.5 1.8 1 1.8 2.14 0 1.22-.96 1.88-2.25 1.88'
    '-1.26 0-2.07-.6-2.47-1.39Z"/>'
)

REACT = (
    f'<g fill="none" stroke="{BLUE}" stroke-width="1.1">'
    '<ellipse cx="8" cy="8" rx="6.6" ry="2.6"/>'
    '<ellipse cx="8" cy="8" rx="6.6" ry="2.6" transform="rotate(60 8 8)"/>'
    '<ellipse cx="8" cy="8" rx="6.6" ry="2.6" transform="rotate(120 8 8)"/>'
    f'</g><circle cx="8" cy="8" r="1.5" fill="{BLUE}"/>'
)

HTML5 = (
    f'<path fill="none" stroke="{BLUE}" stroke-width="1.3" stroke-linejoin="round" '
    'd="M2.4 1.9h11.2l-1 10.3L8 13.9l-4.6-1.7L2.4 1.9Z"/>'
    f'<path fill="{BLUE}" d="M8 4.6h3.6l-.12 1.3H8V4.6Zm0 0v1.3H4.5l-.1-1.3H8Z"/>'
    f'<path fill="{BLUE}" d="M8 7.3h3.3l-.35 3.6-2.95.82v-1.35l1.75-.5.18-1.27H8V7.3Z"/>'
    f'<path fill="{LAV}" d="M8 7.3v1.3H5.1l-.12-1.3H8Zm0 3.07v1.35l-2.95-.82-.2-2.1h1.33l.1 1.08 1.72.49Z"/>'
)

CSS3 = (
    f'<path fill="none" stroke="{BLUE}" stroke-width="1.3" stroke-linejoin="round" '
    'd="M2.4 1.9h11.2l-1 10.3L8 13.9l-4.6-1.7L2.4 1.9Z"/>'
    f'<path fill="{BLUE}" d="M8 4.6h3.5l-.13 1.3H8V4.6Zm3.2 2.7-.35 3.6-2.85.8v-1.35'
    'l1.72-.48.12-1.27H8V7.3h3.2Z"/>'
    f'<path fill="{LAV}" d="M8 4.6v1.3H4.6l-.1-1.3H8Zm0 3.98v1.3H6.6l.1 1.07 1.3.37v1.35'
    'l-2.85-.8-.2-2.0H8Z"/>'
)

GIT = (
    f'<g fill="none" stroke="{BLUE}" stroke-width="1.3">'
    '<path d="M8 2.2v4.1M8 9.7v4.1M8 6.3 11.6 4"/>'
    '<circle cx="8" cy="8" r="1.7"/><circle cx="12.4" cy="3.6" r="1.6"/>'
    '<circle cx="8" cy="13.4" r="1.6"/>'
    '</g>'
)

FIGMA = (
    f'<g fill="{BLUE}">'
    '<path d="M6.1 1.6h2.1v3.2H6.1a1.6 1.6 0 1 1 0-3.2Z" fill-opacity="0.95"/>'
    '<path d="M9.9 1.6a1.6 1.6 0 1 1 0 3.2H7.8V1.6h2.1Z" fill-opacity="0.65"/>'
    '<path d="M6.1 5.9h2.1v3.2H6.1a1.6 1.6 0 1 1 0-3.2Z" fill-opacity="0.8"/>'
    '<path d="M6.1 10.2h2.1v1.6a1.6 1.6 0 1 1-2.1-1.6Z" fill-opacity="0.5"/>'
    '<circle cx="9.9" cy="7.5" r="1.6" fill-opacity="0.9"/>'
    '</g>'
)

SOCIALS = {
    "linkedin": ("LinkedIn", LINKEDIN),
    "instagram": ("Instagram", INSTAGRAM),
}

STACKS = {
    "python": ("Python", PYTHON),
    "javascript": ("JavaScript", JAVASCRIPT),
    "typescript": ("TypeScript", TYPESCRIPT),
    "react": ("React", REACT),
    "html5": ("HTML5", HTML5),
    "css3": ("CSS3", CSS3),
    "git": ("Git", GIT),
    "figma": ("Figma", FIGMA),
}


def divider() -> str:
    """An orbital divider with a travelling light and reduced-motion fallback."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 40"
     width="900" height="40" role="img" aria-label="">
  <style>@media (prefers-reduced-motion: reduce) {{ .motion {{ display:none }} }}</style>
  <defs>
    <linearGradient id="d" gradientUnits="userSpaceOnUse" x1="0" y1="20" x2="900" y2="20">
      <stop offset="0"    stop-color="{LAV}" stop-opacity="0"/>
      <stop offset="0.28" stop-color="{LAV}" stop-opacity="0.45"/>
      <stop offset="0.5"  stop-color="{BLUE}" stop-opacity="0.7"/>
      <stop offset="0.72" stop-color="{LAV}" stop-opacity="0.45"/>
      <stop offset="1"    stop-color="{LAV}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <path d="M0 20H408M492 20H900" stroke="url(#d)" stroke-width="1"/>
  <ellipse cx="450" cy="20" rx="25" ry="8" transform="rotate(-20 450 20)"
      fill="none" stroke="{LAV}" stroke-opacity=".65"/>
  <circle cx="450" cy="20" r="5" fill="{BLUE}"/>
  <g class="motion">
    <circle cy="20" r="3" fill="{BLUE}">
      <animate attributeName="cx" values="10;890" dur="5s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.15;.85;1" dur="5s" repeatCount="indefinite"/>
    </circle>
    <circle cy="20" r="8" fill="{BLUE}" fill-opacity=".12">
      <animate attributeName="cx" values="10;890" dur="5s" repeatCount="indefinite"/>
    </circle>
  </g>
</svg>
'''


def main() -> None:
    SOCIAL.mkdir(parents=True, exist_ok=True)
    STACK.mkdir(parents=True, exist_ok=True)

    written = []
    for key, (label, glyph) in SOCIALS.items():
        p = SOCIAL / f"{key}.svg"
        p.write_text(button(label, glyph), encoding="utf-8")
        written.append(p)

    for key, (label, glyph) in STACKS.items():
        p = STACK / f"{key}.svg"
        p.write_text(chip(label, glyph), encoding="utf-8")
        written.append(p)

    p = ASSETS / "divider.svg"
    p.write_text(divider(), encoding="utf-8")
    written.append(p)

    total = sum(f.stat().st_size for f in written)
    for f in written:
        print(f"  {f.relative_to(ROOT)}  ({f.stat().st_size} B)")
    print(f"wrote {len(written)} files, {total/1024:.1f} KB total")


if __name__ == "__main__":
    main()
