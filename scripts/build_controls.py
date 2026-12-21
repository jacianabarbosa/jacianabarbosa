#!/usr/bin/env python3
"""Generate theme-aware social links and compact navigation for README images."""
from pathlib import Path
from build_icons import LINKEDIN, INSTAGRAM, BLUE

MAIL = f'<g fill="none" stroke="{BLUE}" stroke-width="1.3" stroke-linejoin="round"><rect x="1" y="3" width="14" height="10" rx="2"/><path d="m2 4 6 5 6-5"/></g>'

ROOT = Path(__file__).resolve().parent.parent
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif"


def control(label, glyph='', light=False):
    social = bool(glyph)
    width, height = (144, 40) if social else (74, 34)
    ink, accent = ('#35445f', '#3563a1') if light else ('#dce5f3', '#9dbde9')
    bg, border = ('#f5f7fb', '#ccd5e3') if light else ('#141d2b', '#34425a')
    icon = glyph.replace(BLUE, accent)
    content = (f'<g transform="translate(15 12)" fill="{accent}">{icon}</g>'
               f'<text x="41" y="25">{label}</text>'
               f'<path d="M120 24l7-7m-6 0h6v6" fill="none" stroke="{accent}" stroke-width="1.2"/>'
               if social else f'<text x="37" y="22" text-anchor="middle">{label}</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{label}">
<title>{label}</title>
<rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="8" fill="{bg}" stroke="{border}"/>
<g font-family="{FONT}" font-size="13" font-weight="500" fill="{ink}">{content}</g>
</svg>'''


if __name__ == '__main__':
    for label, glyph in [('LinkedIn', LINKEDIN), ('Instagram', INSTAGRAM), ('Email', MAIL),
                         ('About', ''), ('Projects', ''), ('Skills', ''), ('Contact', '')]:
        folder = ROOT / 'assets' / ('social' if glyph else 'navigation')
        folder.mkdir(exist_ok=True)
        for light in (False, True):
            path = folder / (label.lower() + ('-light' if light else '') + '.svg')
            path.write_text(control(label, glyph, light), encoding='utf-8')
            print(f'wrote {path.relative_to(ROOT)}')
