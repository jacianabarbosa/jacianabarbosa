#!/usr/bin/env python3
"""Illustrated four-frame moving-object workflow, not measured observation data."""
import pathlib
import random

ROOT = pathlib.Path(__file__).resolve().parent.parent

def build(mobile=False):
    width, height = (520, 470) if mobile else (960, 270)
    rnd = random.Random(12)
    points = [(rnd.randint(12, 158), rnd.randint(12, 125), rnd.choice([.8, 1.1, 1.5])) for _ in range(38)]
    frames = []
    for i in range(4):
        x = 42 + (i % 2 if mobile else i)*227
        y = 65 + (i // 2 * 200 if mobile else 0)
        cx, cy = 55+i*19, 98-i*14
        field = ''.join(f'<circle cx="{sx}" cy="{sy}" r="{r}" fill="#b9c7e6" opacity=".7"/>' for sx,sy,r in points)
        frames.append(f'''<g transform="translate({x} {y})">
          <rect width="184" height="150" rx="10" fill="#090f20" stroke="#3d4567"/>
          {field}
          <path d="M55 98L112 56" stroke="#91e3eb" stroke-opacity=".35" stroke-dasharray="3 4"/>
          <circle cx="{cx}" cy="{cy}" r="3" fill="#bafaff"/>
          <circle cx="{cx}" cy="{cy}" r="12" fill="none" stroke="#86e2f5" opacity=".8"/>
          <g class="motion"><circle cx="{cx}" cy="{cy}" r="12" fill="none" stroke="#86e2f5" opacity="0">
            <animate attributeName="r" values="12;23" dur="2.8s" begin="{i*.7}s" repeatCount="indefinite"/>
            <animate attributeName="opacity" values=".8;0" dur="2.8s" begin="{i*.7}s" repeatCount="indefinite"/>
          </circle></g>
          <text x="0" y="177" fill="#c4cbe0" font-size="15">FRAME 0{i+1}</text>
          <circle cx="172" cy="172" r="3" fill="#86e2f5"/>
        </g>''')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="Conceptual illustration of an object moving across four frames; not real observation data.">
      <title>From a sequence of sky images to a candidate for human review</title>
      <style>@media (prefers-reduced-motion:reduce) {{ .motion {{ display:none }} }}</style>
      <rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="16" fill="#101529" stroke="#343952"/>
      <g font-family="ui-monospace, Menlo, Consolas, monospace">
        <text x="42" y="35" fill="#bda9ed" font-size="{14 if mobile else 16}" letter-spacing="{1 if mobile else 2}">LIA / MOVING-OBJECT PRE-SCREENING</text>
        {''.join(frames)}
      </g>
    </svg>'''

if __name__ == '__main__':
    for mobile, name in ((False, 'project-lia.svg'), (True, 'project-lia-mobile.svg')):
        path = ROOT / 'assets' / name
        path.write_text(build(mobile), encoding='utf-8')
        print(f'wrote {path.relative_to(ROOT)}')
