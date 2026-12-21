#!/usr/bin/env python3
"""Build assets/typing.svg — a typewriter effect driven entirely by SMIL.

Why it is built this way
------------------------
GitHub serves an SVG in a README as an image, which keeps declarative SMIL
animation but drops CSS @keyframes and any script. So the effect uses only
<set> and <animate>.

Each reveal state (one per character typed or erased) is its own <text> node,
hidden by default and switched on for its slice of the timeline with
<set attributeName="opacity">. Exactly one state is visible at a time.

Layout stability: the SVG has a fixed viewBox and every phrase is drawn from a
left edge computed so the *finished* phrase is optically centred. Because the
face is monospaced, the caret can be placed at an exact character offset, and
nothing in the README reflows while the animation plays.

The timeline loops: every <set> is given begin times for each repetition, which
is how SMIL repeats a sequence of discrete states without a container animation.

Usage: python3 scripts/build_typing.py
"""

import pathlib
import xml.sax.saxutils as su

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

W, H = 520, 44
BASE_Y = 28

BLUE = "#79C0FF"
LAV = "#8B9DDB"

PHRASES = [
    "React & TypeScript interfaces.",
    "Requirements, components & APIs.",
    "Software development informed by UX.",
]

TYPE_SPEED = 0.075    # seconds per character typed
ERASE_SPEED = 0.03    # seconds per character erased
HOLD = 3.5            # finished phrase stays on screen
GAP = 0.4             # pause before the next phrase starts

FONT = ("ui-monospace, SFMono-Regular, 'SF Mono', 'DejaVu Sans Mono', "
        "'Liberation Mono', Menlo, Consolas, monospace")
FONT_SIZE = 18
# Advance width of a monospace glyph is ~0.6em across the stack above.
CH = FONT_SIZE * 0.6


def timeline():
    """[(start, text)] for one full cycle, plus the cycle length."""
    events, t = [], 0.0
    for phrase in PHRASES:
        for i in range(1, len(phrase) + 1):
            events.append((t, phrase[:i]))
            t += TYPE_SPEED
        t += HOLD
        for i in range(len(phrase) - 1, -1, -1):
            events.append((t, phrase[:i]))
            t += ERASE_SPEED
        t += GAP
    return events, t


def build_static(light: bool = False) -> str:
    """The still line on its own, for the reduced-motion <source>.

    A media query inside the SVG is not enough: Chromium does not pass
    prefers-reduced-motion into an SVG rendered as an <img>, which is the only
    way GitHub serves these. The page has to choose the file, so the README
    pairs this with <source media="(prefers-reduced-motion: reduce)">.
    """
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"
     width="{W}" height="{H}" role="img"
     aria-label="Software development, scientific curiosity and user interfaces.">
  <title>React &amp; TypeScript interfaces. Requirements, components &amp; APIs.</title>
  <text x="260" y="{BASE_Y}" text-anchor="middle"
        font-family="{FONT}" font-size="{FONT_SIZE}"
        fill="{'#375b9c' if light else BLUE}">Software development informed by UX.</text>
</svg>
'''


def build(light: bool = False) -> str:
    events, total = timeline()
    longest = max(len(p) for p in PHRASES)
    # Left edge chosen so the longest phrase is centred; shorter phrases then
    # grow rightwards from the same margin, which keeps the caret motion steady.
    x0 = (W - longest * CH) / 2

    nodes = []
    for idx, (t, text) in enumerate(events):
        end = events[idx + 1][0] if idx + 1 < len(events) else total
        dur = max(end - t, 0.001)
        if not text:
            continue
        # Font and fill live on the wrapping <g>, so each state stays small.
        nodes.append(
            f'    <text x="{x0:.1f}" y="{BASE_Y}" opacity="0" xml:space="preserve">'
            f'{su.escape(text)}'
            f'<set attributeName="opacity" to="1"'
            f' begin="{t:.3f}s;cycA.begin+{t:.3f}s" dur="{dur:.3f}s"/>'
            f'</text>'
        )

    # Caret: steps along with the text. One <set> per distinct column.
    caret_states = []
    for idx, (t, text) in enumerate(events):
        end = events[idx + 1][0] if idx + 1 < len(events) else total
        dur = max(end - t, 0.001)
        cx = x0 + len(text) * CH + 1.5
        caret_states.append(
            f'<set attributeName="x" to="{cx:.1f}" begin="{t:.3f}s;cycA.begin+{t:.3f}s" dur="{dur:.3f}s"/>'
        )

    body = "\n".join(nodes)
    caret = "\n      ".join(caret_states)
    start_x = x0 + 1.5

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"
     width="{W}" height="{H}" role="img"
     aria-label="Software development, scientific curiosity and user interfaces.">
  <title>React &amp; TypeScript interfaces. Requirements, components &amp; APIs.</title>
  <style>
    .still {{ display: none; }}
    @media (prefers-reduced-motion: reduce) {{
      .motion {{ display: none; }} .still {{ display: inline; }}
    }}
  </style>
  <text class="still" x="260" y="{BASE_Y}" text-anchor="middle"
        font-family="{FONT}" font-size="{FONT_SIZE}" fill="{'#375b9c' if light else BLUE}">Software development informed by UX.</text>
  <g class="motion">

  <!-- Master clock: every state below is also scheduled relative to this, so
       the whole sequence repeats indefinitely. -->
  <g font-family="{FONT}" font-size="{FONT_SIZE}" fill="{'#375b9c' if light else BLUE}">
{body}
  </g>

  <rect id="cyc" width="0" height="0" fill="none" opacity="0">
    <animate id="cycA" attributeName="width" from="0" to="0"
             begin="0s;cycA.end" dur="{total:.3f}s" repeatCount="1"/>
  </rect>

  <!-- Caret -->
  <rect y="{BASE_Y + 3}" width="{CH:.1f}" height="2" rx="1" fill="{LAV}" x="{start_x:.1f}">
      {caret}
      <animate attributeName="opacity" values="1;1;0.05;0.05" keyTimes="0;0.5;0.5;1"
               dur="1.06s" repeatCount="indefinite"/>
  </rect>
  </g>
</svg>
'''


if __name__ == "__main__":
    for light, filename in ((False, "typing.svg"), (True, "typing-light.svg")):
        out = ASSETS / filename
        out.write_text(build(light), encoding="utf-8")
        _, total = timeline()
        print(f"wrote {out.relative_to(ROOT)} "
              f"({out.stat().st_size/1024:.1f} KB, cycle {total:.1f}s)")

    for light, filename in ((False, "typing-static.svg"),
                            (True, "typing-static-light.svg")):
        out = ASSETS / filename
        out.write_text(build_static(light), encoding="utf-8")
        print(f"wrote {out.relative_to(ROOT)} "
              f"({out.stat().st_size/1024:.1f} KB, no animation)")
