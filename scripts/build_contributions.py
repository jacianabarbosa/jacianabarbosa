#!/usr/bin/env python3
"""Build assets/contributions.svg — a spacecraft flying over the real
contribution graph, collecting active days as it passes.

This replaces the usual "snake" animation. The grid keeps GitHub's familiar
shape (7 rows x ~53 week columns); a small probe traverses it column by column
and each contribution cell it reaches flares and fades, as if collected.

Data
----
Real contributions only. The counts come from GitHub's GraphQL API
(contributionsCollection.contributionCalendar), which needs a token with no
special scopes for public data. In Actions, GITHUB_TOKEN is enough.
Nothing is fabricated: with no token or no network the script exits non-zero
and leaves any existing asset untouched, so a failed run never invents data.

Output
------
A self-contained SVG animated purely with SMIL (GitHub keeps declarative
animation but drops CSS keyframes and scripts in README images). Two files are
written, one tuned for each GitHub theme, so the README can pair them with
<picture> and prefers-color-scheme.

Usage:
    GITHUB_TOKEN=... python3 scripts/build_contributions.py [username]
"""

from __future__ import annotations

import datetime as dt
import json
import os
import pathlib
import sys
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

DEFAULT_USER = "jacianabarbosa"
API = "https://api.github.com/graphql"

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
            weekday
          }
        }
      }
    }
  }
}
"""

# ---- geometry -------------------------------------------------------------
CELL = 11          # cell edge
GAP = 3            # space between cells
PAD_L = 30         # room for weekday labels
PAD_T = 22         # room for month labels
PAD_R = 14
PAD_B = 16
STEP = CELL + GAP

# ---- timing ---------------------------------------------------------------
COLUMN_TIME = 0.17   # seconds the probe spends crossing one week column
TAIL = 2.6           # pause at the end before the loop restarts
FLARE = 0.9          # how long a collected cell stays lit


class Theme:
    def __init__(self, name, bg, empty, levels, grid_text, probe, trail, body):
        self.name = name
        self.bg = bg
        self.empty = empty
        self.levels = levels      # four increasing intensities
        self.grid_text = grid_text
        self.probe = probe
        self.trail = trail
        self.body = body          # opaque fill for the probe hull


DARK = Theme(
    "dark",
    bg="#0D1117",
    empty="#161B22",
    levels=["#16283E", "#1F4C7A", "#4A86C7", "#79C0FF"],
    grid_text="#8B9DDB",
    probe="#E6EDF3",
    trail="#79C0FF",
    body="#0D1117",
)

LIGHT = Theme(
    "light",
    bg="#FFFFFF",
    empty="#EBEDF0",
    levels=["#C6D4EC", "#8B9DDB", "#4A6FB5", "#16283E"],
    grid_text="#4A5878",
    probe="#16283E",
    trail="#4A6FB5",
    body="#FFFFFF",
)


def fetch(login: str, token: str) -> dict:
    body = json.dumps({"query": QUERY, "variables": {"login": login}}).encode()
    req = urllib.request.Request(
        API,
        data=body,
        headers={
            "Authorization": f"bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": f"{login}-profile-contributions",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        payload = json.load(r)
    if "errors" in payload:
        raise RuntimeError(f"GitHub API error: {payload['errors']}")
    user = payload.get("data", {}).get("user")
    if not user:
        raise RuntimeError(f"no such user: {login}")
    return user["contributionsCollection"]["contributionCalendar"]


def level_of(count: int, qmax: int) -> int:
    """Bucket a day's count into 0..4 (0 = no contributions)."""
    if count <= 0:
        return 0
    if qmax <= 1:
        return 1
    frac = count / qmax
    if frac <= 0.25:
        return 1
    if frac <= 0.5:
        return 2
    if frac <= 0.75:
        return 3
    return 4


def build_svg(calendar: dict, theme: Theme) -> str:
    weeks = calendar["weeks"]
    total = calendar["totalContributions"]
    ncols = len(weeks)

    counts = [d["contributionCount"] for w in weeks for d in w["contributionDays"]]
    active = [c for c in counts if c > 0]
    # Scale against a high percentile so one outlier day does not flatten the rest.
    qmax = max(active) if active else 1
    if len(active) > 8:
        s = sorted(active)
        qmax = s[int(len(s) * 0.9)] or 1

    width = PAD_L + ncols * STEP + PAD_R
    height = PAD_T + 7 * STEP + PAD_B

    flight = ncols * COLUMN_TIME
    loop = flight + TAIL
    flight_frac = flight / loop
    fade_a = min(flight_frac * 0.5, 1.0)
    fade_b = min(flight_frac, 1.0)
    fade_c = min(flight_frac + 0.03, 1.0)

    cells = []
    for ci, week in enumerate(weeks):
        for day in week["contributionDays"]:
            wd = day["weekday"]
            lvl = level_of(day["contributionCount"], qmax)
            x = PAD_L + ci * STEP
            y = PAD_T + wd * STEP
            base = theme.empty if lvl == 0 else theme.levels[lvl - 1]

            if lvl == 0:
                cells.append(
                    f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="2.5" '
                    f'fill="{base}"/>'
                )
                continue

            # Active day. The cell itself stays static so the data is always
            # readable; the flare is a separate overlay that fades in as the
            # probe passes, which is what reduced motion hides.
            t = ci * COLUMN_TIME
            cells.append(
                f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="2.5" fill="{base}"/>'
                f'<rect class="motion" x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="2.5"'
                f' fill="{theme.trail}" opacity="0">'
                f'<animate attributeName="opacity" values="0;0.85;0" keyTimes="0;0.12;1"'
                f' dur="{FLARE}s" begin="{t:.2f}s;loop.begin+{t:.2f}s"/>'
                f"</rect>"
            )

    # Month labels along the top, placed at the first column of each month.
    # A label needs about 22px; the 53-week window usually opens part-way
    # through a month, so the stub would otherwise collide with the next one.
    MIN_LABEL_GAP = 24
    months = []
    seen = set()
    last_x = None
    for ci, week in enumerate(weeks):
        d = dt.date.fromisoformat(week["contributionDays"][0]["date"])
        key = (d.year, d.month)
        x = PAD_L + ci * STEP
        if key in seen or (last_x is not None and x - last_x < MIN_LABEL_GAP):
            continue
        seen.add(key)
        last_x = x
        months.append(
            f'<text x="{PAD_L + ci * STEP}" y="{PAD_T - 8}" font-size="9" '
            f'fill="{theme.grid_text}" fill-opacity="0.75" '
            f'font-family="ui-monospace, monospace">{d.strftime("%b")}</text>'
        )

    # Weekday labels (Mon/Wed/Fri, as GitHub shows)
    days = []
    for wd, name in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        y = PAD_T + wd * STEP + CELL - 2
        days.append(
            f'<text x="{PAD_L - 7}" y="{y}" font-size="9" text-anchor="end" '
            f'fill="{theme.grid_text}" fill-opacity="0.75" '
            f'font-family="ui-monospace, monospace">{name}</text>'
        )

    # Probe path: a gentle sine glide across the grid, so the motion reads as
    # flight rather than a cursor sliding along a row.
    x_start = PAD_L - 16
    x_end = PAD_L + ncols * STEP + 6
    mid = PAD_T + 3 * STEP + CELL / 2
    amp = 2.4 * STEP
    pts = []
    import math
    for i in range(49):
        f = i / 48
        px = x_start + (x_end - x_start) * f
        py = mid + amp * math.sin(f * math.pi * 2.0)
        pts.append(f"{px:.1f},{py:.1f}")
    path_d = "M " + " L ".join(pts)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
     viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img"
     aria-label="Contribution graph for the past year: {total} contributions, with a small spacecraft flying across and lighting up each active day.">
  <title>{total} contributions in the last year</title>

  <!-- Reduced motion: the probe and the cell flares are hidden, leaving the
       calendar itself readable. A media query is used rather than a CSS
       animation, because GitHub keeps the former in an SVG served as an
       image and drops the latter. -->
  <style>@media (prefers-reduced-motion: reduce) {{ .motion {{ display:none }} }}</style>

  <defs>
    <path id="flight" d="{path_d}"/>
    <radialGradient id="glow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0"   stop-color="{theme.trail}" stop-opacity="0.55"/>
      <stop offset="0.6" stop-color="{theme.trail}" stop-opacity="0.15"/>
      <stop offset="1"   stop-color="{theme.trail}" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <!-- Master clock for the loop -->
  <rect id="loopHost" width="0" height="0" fill="none">
    <animate id="loop" attributeName="width" from="0" to="0"
             begin="0s;loop.end" dur="{loop:.2f}s"/>
  </rect>

  {''.join(months)}
  {''.join(days)}

  <g>
    {''.join(cells)}
  </g>

  <!-- Probe: one indefinite clock of its own, so it never needs a syncbase -->
  <g class="motion">
    <animate attributeName="opacity" values="0;1;1;1;0;0"
             keyTimes="0;0.015;{fade_a:.3f};{fade_b:.3f};{fade_c:.3f};1"
             dur="{loop:.2f}s" repeatCount="indefinite"/>
    <g>
      <animateMotion dur="{loop:.2f}s" repeatCount="indefinite" rotate="auto"
                     keyPoints="0;1;1" keyTimes="0;{flight_frac:.3f};1" calcMode="linear">
        <mpath xlink:href="#flight" href="#flight"/>
      </animateMotion>
      <circle cx="0" cy="0" r="13" fill="url(#glow)"/>
      <g stroke-linecap="round">
        <line x1="-9" y1="0" x2="-2" y2="0" stroke="{theme.trail}" stroke-width="1.1" stroke-opacity="0.7"/>
        <polygon points="-2,-2.6 2.4,-2.6 2.4,2.6 -2,2.6" fill="{theme.body}"
                 stroke="{theme.probe}" stroke-width="1"/>
        <path d="M 2.4 -5.6 A 5.6 5.6 0 0 1 2.4 5.6 Z" fill="{theme.probe}" fill-opacity="0.18"
              stroke="{theme.probe}" stroke-width="1.1"/>
        <circle cx="0.2" cy="0" r="1.2" fill="{theme.trail}">
          <animate attributeName="opacity" values="1;0.3;1" dur="1.4s" repeatCount="indefinite"/>
        </circle>
      </g>
    </g>
  </g>
</svg>
'''
    return svg


def main() -> int:
    login = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_USER
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        print(
            "error: set GITHUB_TOKEN (or GH_TOKEN) to a token that can read public "
            "profile data. No data is invented, so the build stops here.",
            file=sys.stderr,
        )
        return 2
    try:
        calendar = fetch(login, token)
    except (urllib.error.URLError, RuntimeError, TimeoutError) as exc:
        print(f"error: could not fetch contributions: {exc}", file=sys.stderr)
        print(
            "hint: the contribution calendar is user-level data. A repository-"
            "scoped Actions token may be refused; add a classic PAT with the "
            "`read:user` scope as the secret CONTRIBUTIONS_TOKEN.",
            file=sys.stderr,
        )
        return 1

    ASSETS.mkdir(parents=True, exist_ok=True)
    for theme, name in ((DARK, "contributions.svg"), (LIGHT, "contributions-light.svg")):
        out = ASSETS / name
        out.write_text(build_svg(calendar, theme), encoding="utf-8")
        print(f"wrote {out.relative_to(ROOT)} ({out.stat().st_size/1024:.1f} KB)")
    print(f"total contributions in window: {calendar['totalContributions']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
