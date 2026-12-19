#!/usr/bin/env python3
"""Build assets/banner.svg.

The banner is a single self-contained SVG: the Hubble photograph is embedded as
a base64 data URI so the file carries no external reference. All motion is SMIL
(<animate>, <animateTransform>, <animateMotion>), which is the only animation
GitHub keeps when an SVG is served as an image.

Usage: python3 scripts/build_banner.py
"""

import base64
import math
import pathlib
import random

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

W, H = 1200, 300

# Palette
BG = "#0D1117"
DEEP = "#16283E"
LAV = "#8B9DDB"
BLUE = "#79C0FF"
TEXT = "#E6EDF3"

# Earth sits in the right third; the probe orbits around it.
EX, EY, ER = 980.0, 152.0, 58.0
ORBIT_RX, ORBIT_RY = 104.0, 40.0
ORBIT_TILT = -18.0  # degrees
ORBIT_DUR = 24.0    # seconds per revolution


def data_uri(path: pathlib.Path) -> str:
    return "data:image/jpeg;base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def ellipse_path(rx: float, ry: float) -> str:
    """Closed ellipse centred on (0,0) as a path, for animateMotion/mpath."""
    return (
        f"M 0,{-ry:.2f} "
        f"A {rx:.2f},{ry:.2f} 0 0 1 0,{ry:.2f} "
        f"A {rx:.2f},{ry:.2f} 0 0 1 0,{-ry:.2f} Z"
    )


def starfield(seed: int = 7) -> str:
    """Discrete twinkling stars, biased to the darker left side of the banner."""
    rnd = random.Random(seed)
    out = []
    for _ in range(46):
        x = rnd.uniform(8, W - 8)
        # keep stars away from the Earth disc so it stays clean
        if math.hypot(x - EX, rnd.uniform(0, H) - EY) < ER + 30:
            continue
        y = rnd.uniform(10, H - 10)
        if math.hypot(x - EX, y - EY) < ER + 34:
            continue
        r = rnd.choice([0.6, 0.7, 0.9, 1.0, 1.2])
        base = rnd.uniform(0.18, 0.5)
        peak = min(base + rnd.uniform(0.3, 0.5), 0.95)
        dur = rnd.uniform(3.4, 7.2)
        begin = rnd.uniform(0, dur)
        col = BLUE if rnd.random() < 0.25 else TEXT
        out.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}" opacity="{base:.2f}">'
            f'<animate attributeName="opacity" values="{base:.2f};{peak:.2f};{base:.2f}"'
            f' dur="{dur:.2f}s" begin="-{begin:.2f}s" repeatCount="indefinite"'
            f' calcMode="spline" keyTimes="0;0.5;1"'
            f' keySplines="0.4 0 0.6 1;0.4 0 0.6 1"/>'
            f"</circle>"
        )
    return "\n    ".join(out)


def landmasses() -> str:
    """Abstract continent silhouettes (not a real map), drawn with angular
    coastlines so they read as land rather than soft blobs. Used twice so the
    rotation drift loops seamlessly."""
    shapes = [
        # north-west mass
        "M -54 -36 L -40 -42 L -26 -38 L -18 -28 L -22 -20 L -14 -16 L -18 -7 "
        "L -29 -4 L -33 -12 L -44 -14 L -49 -24 L -58 -27 Z",
        # equatorial mass with a southward taper
        "M -12 -2 L 2 -8 L 16 -4 L 22 6 L 17 17 L 7 29 L -1 24 L -3 12 L -11 8 Z",
        # eastern mass
        "M 28 -34 L 44 -36 L 54 -27 L 52 -16 L 41 -11 L 31 -17 L 25 -26 Z",
        # island arc
        "M 33 10 L 42 7 L 48 13 L 43 19 L 34 17 Z",
        "M -34 26 L -26 23 L -21 29 L -28 34 Z",
        "M 12 -30 L 20 -33 L 24 -27 L 17 -23 Z",
    ]
    body = "".join(
        f'<path transform="translate({EX} {EY})" d="{d}"/>' for d in shapes
    )
    return f'<g fill="{TEXT}" fill-opacity="0.55">{body}</g>'


def build() -> str:
    bg = data_uri(ASSETS / "background.jpg")
    orbit = ellipse_path(ORBIT_RX, ORBIT_RY)
    land = landmasses()

    # Title/subtitle fade+rise on load (runs once, then holds).
    title_y = 148
    sub_y = 186

    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
     viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"
     aria-label="Jaciana Barbosa — Computer Scientist, Software Developer, Citizen Astronomer">
  <title>Jaciana Barbosa — Computer Scientist | Software Developer | Citizen Astronomer</title>
  <desc>Animated banner over a Hubble photograph of the Carina Nebula (NASA, ESA, STScI, public domain), with a stylised Earth and an orbiting space probe.</desc>

  <defs>
    <clipPath id="frame">
      <rect x="0" y="0" width="{W}" height="{H}" rx="10"/>
    </clipPath>

    <!-- Left-to-right scrim: guarantees contrast behind the type -->
    <linearGradient id="scrim" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0"    stop-color="{BG}" stop-opacity="0.94"/>
      <stop offset="0.40" stop-color="{BG}" stop-opacity="0.80"/>
      <stop offset="0.72" stop-color="{BG}" stop-opacity="0.42"/>
      <stop offset="1"    stop-color="{BG}" stop-opacity="0.30"/>
    </linearGradient>

    <!-- Vertical vignette, keeps the edges from glowing -->
    <linearGradient id="vign" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0"   stop-color="{BG}" stop-opacity="0.55"/>
      <stop offset="0.5" stop-color="{BG}" stop-opacity="0.05"/>
      <stop offset="1"   stop-color="{BG}" stop-opacity="0.60"/>
    </linearGradient>

    <!-- Earth: lit from the upper left, terminator falling to the right -->
    <radialGradient id="earth" cx="0.36" cy="0.32" r="0.82">
      <stop offset="0"    stop-color="#5E8FC4"/>
      <stop offset="0.26" stop-color="#32608F"/>
      <stop offset="0.52" stop-color="#1E3E60"/>
      <stop offset="0.74" stop-color="#16283E"/>
      <stop offset="0.92" stop-color="#0C1A2B"/>
      <stop offset="1"    stop-color="#070F1A"/>
    </radialGradient>

    <radialGradient id="atmo" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0.70" stop-color="{BLUE}" stop-opacity="0"/>
      <stop offset="0.86" stop-color="{BLUE}" stop-opacity="0.14"/>
      <stop offset="0.95" stop-color="{BLUE}" stop-opacity="0.07"/>
      <stop offset="1"    stop-color="{BLUE}" stop-opacity="0"/>
    </radialGradient>

    <!-- Night side falling away from the upper-left light source -->
    <linearGradient id="night" x1="0.1" y1="0.05" x2="0.95" y2="0.95">
      <stop offset="0.30" stop-color="#070F1A" stop-opacity="0"/>
      <stop offset="0.68" stop-color="#070F1A" stop-opacity="0.45"/>
      <stop offset="1"    stop-color="#050B13" stop-opacity="0.85"/>
    </linearGradient>

    <!-- Limb darkening: edges of the sphere fall off -->
    <radialGradient id="limb" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0.72" stop-color="#070F1A" stop-opacity="0"/>
      <stop offset="0.93" stop-color="#070F1A" stop-opacity="0.38"/>
      <stop offset="1"    stop-color="#050B13" stop-opacity="0.70"/>
    </radialGradient>

    <clipPath id="globe">
      <circle cx="{EX}" cy="{EY}" r="{ER}"/>
    </clipPath>

    <!-- Orbit geometry, reused by the ring and by the probe's motion path -->
    <path id="orbitPath" d="{orbit}"/>

    <linearGradient id="rule" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0"   stop-color="{BLUE}" stop-opacity="0.9"/>
      <stop offset="0.6" stop-color="{LAV}"  stop-opacity="0.5"/>
      <stop offset="1"   stop-color="{LAV}"  stop-opacity="0"/>
    </linearGradient>
  </defs>

  <g clip-path="url(#frame)">
    <rect width="{W}" height="{H}" fill="{BG}"/>

    <!-- Hubble photograph, embedded (no external reference) -->
    <image href="{bg}" xlink:href="{bg}"
           x="0" y="0" width="{W}" height="{H}"
           preserveAspectRatio="xMidYMid slice"/>

    <rect width="{W}" height="{H}" fill="url(#vign)"/>
    <rect width="{W}" height="{H}" fill="url(#scrim)"/>

    <!-- Twinkling stars -->
    {starfield()}

    <!-- ================= Earth + orbit ================= -->
    <g transform="translate({EX} {EY}) rotate({ORBIT_TILT}) translate({-EX} {-EY})">

      <!-- Orbit ring (behind the globe) -->
      <g transform="translate({EX} {EY})">
        <ellipse cx="0" cy="0" rx="{ORBIT_RX}" ry="{ORBIT_RY}"
                 fill="none" stroke="{LAV}" stroke-opacity="0.26" stroke-width="1"
                 stroke-dasharray="3 6"/>
      </g>

      <!-- Probe behind the planet: dimmed, drawn before the globe -->
      <g opacity="0.0">
        <animate attributeName="opacity"
                 values="0.45;0.45;0;0;0.45"
                 keyTimes="0;0.25;0.30;0.78;1"
                 dur="{ORBIT_DUR}s" repeatCount="indefinite"/>
        <g transform="translate({EX} {EY})">
          <g>
            <animateMotion dur="{ORBIT_DUR}s" repeatCount="indefinite" rotate="auto">
              <mpath xlink:href="#orbitPath" href="#orbitPath"/>
            </animateMotion>
            <g transform="rotate(90) scale(1.15)">
              <circle cx="0" cy="0" r="4.6" fill="none" stroke="{LAV}" stroke-width="1.1"/>
              <line x1="0" y1="0" x2="13" y2="0" stroke="{LAV}" stroke-width="1.1"/>
            </g>
          </g>
        </g>
      </g>

      <!-- Globe -->
      <circle cx="{EX}" cy="{EY}" r="{ER + 13}" fill="url(#atmo)"/>
      <circle cx="{EX}" cy="{EY}" r="{ER}" fill="url(#earth)"/>

      <!-- Landmass suggestion: abstract silhouettes, drifting to imply rotation -->
      <g clip-path="url(#globe)" opacity="0.30">
        <g>
          <animateTransform attributeName="transform" type="translate"
                            values="0 0;{-2 * ER} 0" dur="90s" repeatCount="indefinite"/>
          {land}
          <g transform="translate({2 * ER} 0)">{land}</g>
        </g>
      </g>

      <!-- Night side: soft gradient terminator, not an outline -->
      <circle cx="{EX}" cy="{EY}" r="{ER}" fill="url(#night)"/>
      <circle cx="{EX}" cy="{EY}" r="{ER}" fill="url(#limb)"/>
      <circle cx="{EX}" cy="{EY}" r="{ER}" fill="none"
              stroke="{BLUE}" stroke-opacity="0.22" stroke-width="0.8"/>

      <!-- Probe in front of the planet -->
      <g opacity="1">
        <animate attributeName="opacity"
                 values="1;1;0;0;1"
                 keyTimes="0;0.24;0.26;0.76;1"
                 dur="{ORBIT_DUR}s" repeatCount="indefinite"/>
        <g transform="translate({EX} {EY})">
          <g>
            <animateMotion dur="{ORBIT_DUR}s" repeatCount="indefinite" rotate="auto">
              <mpath xlink:href="#orbitPath" href="#orbitPath"/>
            </animateMotion>
            <!-- Voyager-inspired: high-gain dish, bus, boom. Counter-rotated so
                 the dish keeps facing along the direction of travel. -->
            <g transform="rotate(90) scale(1.25)" stroke-linecap="round">
              <!-- magnetometer boom -->
              <line x1="-2" y1="0" x2="-15" y2="0" stroke="{LAV}" stroke-width="1" stroke-opacity="0.85"/>
              <!-- bus -->
              <polygon points="-2,-3.4 3,-3.4 3,3.4 -2,3.4" fill="{DEEP}" stroke="{LAV}" stroke-width="1"/>
              <!-- high-gain antenna dish -->
              <path d="M 3 -7.6 A 7.6 7.6 0 0 1 3 7.6 Z" fill="{TEXT}" fill-opacity="0.16"
                    stroke="{TEXT}" stroke-width="1.2"/>
              <line x1="3" y1="0" x2="9" y2="0" stroke="{TEXT}" stroke-width="1"/>
              <!-- RTG boom -->
              <line x1="-1" y1="3.4" x2="-5" y2="9" stroke="{LAV}" stroke-width="1" stroke-opacity="0.85"/>
              <!-- beacon -->
              <circle cx="0" cy="0" r="1.5" fill="{BLUE}">
                <animate attributeName="opacity" values="1;0.25;1" dur="2.6s" repeatCount="indefinite"/>
              </circle>
            </g>
          </g>
        </g>
      </g>
    </g>

    <!-- ================= Type ================= -->
    <g>
      <text x="72" y="{title_y}" fill="{TEXT}"
            font-family="Georgia, 'Times New Roman', serif"
            font-size="52" letter-spacing="0.5">
        Jaciana Barbosa
        <animate attributeName="opacity" values="0;0;1" keyTimes="0;0.12;1"
                 dur="1.25s" begin="0s" fill="freeze"/>
        <animateTransform attributeName="transform" type="translate"
                          values="0 10;0 10;0 0" keyTimes="0;0.12;1"
                          dur="1.25s" begin="0s" fill="freeze"
                          calcMode="spline" keySplines="0.16 1 0.3 1;0.16 1 0.3 1"/>
      </text>

      <!-- animated rule under the name -->
      <rect x="74" y="{title_y + 16}" width="300" height="1.5" fill="url(#rule)">
        <animate attributeName="width" values="0;0;300" keyTimes="0;0.3;1"
                 dur="2.1s" begin="0s" fill="freeze"
                 calcMode="spline" keySplines="0.16 1 0.3 1;0.16 1 0.3 1"/>
      </rect>

      <text x="74" y="{sub_y}" fill="{LAV}"
            font-family="ui-monospace, 'SF Mono', 'DejaVu Sans Mono', Consolas, monospace"
            font-size="15.5" letter-spacing="1.1">
        Computer Scientist | Software Developer | Citizen Astronomer
        <animate attributeName="opacity" values="0;0;1" keyTimes="0;0.45;1"
                 dur="1.9s" begin="0s" fill="freeze"/>
        <animateTransform attributeName="transform" type="translate"
                          values="0 8;0 8;0 0" keyTimes="0;0.45;1"
                          dur="1.9s" begin="0s" fill="freeze"
                          calcMode="spline" keySplines="0.16 1 0.3 1;0.16 1 0.3 1"/>
      </text>
    </g>

    <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="10"
          fill="none" stroke="{LAV}" stroke-opacity="0.16"/>
  </g>
</svg>
'''


if __name__ == "__main__":
    out = ASSETS / "banner.svg"
    out.write_text(build(), encoding="utf-8")
    kb = out.stat().st_size / 1024
    print(f"wrote {out.relative_to(ROOT)} ({kb:.1f} KB)")
