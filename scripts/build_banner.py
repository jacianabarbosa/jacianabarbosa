#!/usr/bin/env python3
"""Generate self-contained desktop and mobile cosmic profile banners."""
import base64
import pathlib
import random

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / 'assets'
FONT = 'ui-monospace, SFMono-Regular, Menlo, Consolas, monospace'


def stars(width, height):
    rnd = random.Random(21)
    result = []
    for i in range(16):
        x, y = rnd.uniform(12, width-12), rnd.uniform(12, height-12)
        radius, duration = rnd.uniform(.6, 1.8), rnd.uniform(5, 9)
        result.append(f'''<circle cx="{x:.1f}" cy="{y:.1f}" r="{radius:.1f}" fill="#c3d7ff" opacity=".55">
          <animate attributeName="opacity" values=".15;.85;.15" dur="{duration:.1f}s" begin="-{i%7}s" repeatCount="indefinite"/>
        </circle>''')
    return '\n'.join(result)


def build(mobile=False):
    w, h = (600, 490) if mobile else (1200, 440)
    px, py, scale = (476, 98, .58) if mobile else (944, 212, 1.12)
    nx, ny = (38, 220) if mobile else (66, 193)
    size, sub_y = (66, 350) if mobile else (86, 321)
    uri = 'data:image/jpeg;base64,' + base64.b64encode((ASSETS/'background.jpg').read_bytes()).decode()
    earth_uri = 'data:image/jpeg;base64,' + base64.b64encode((ASSETS/'earth-apollo17.jpg').read_bytes()).decode()
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="title desc">
      <title id="title">Jaciana Barbosa — Computer Scientist, Software Developer, Citizen Astronomer</title>
      <desc id="desc">Apollo 17 photograph of Earth (NASA), with a stylised orbiting probe. Decorative astronomical composition, not a mission scene. Background: Veil Nebula, NASA, ESA, Hubble Heritage Team.</desc>
      <style>.still {{ display:none }} @media (prefers-reduced-motion:reduce) {{ .motion {{ display:none }} .still {{ display:inline }} }}</style>
      <defs>
        <filter id="photoTone" color-interpolation-filters="sRGB"><feColorMatrix type="saturate" values="0.45"/></filter>
        <clipPath id="frame"><rect width="{w}" height="{h}" rx="20"/></clipPath>
        <linearGradient id="space" x2="1" y2="1"><stop stop-color="#080d20"/><stop offset=".55" stop-color="#191535"/><stop offset="1" stop-color="#092a40"/></linearGradient>
        <linearGradient id="shade"><stop stop-color="#080d20" stop-opacity=".93"/><stop offset=".62" stop-color="#080d20" stop-opacity=".4"/><stop offset="1" stop-color="#080d20" stop-opacity=".1"/></linearGradient>
        <radialGradient id="halo"><stop stop-color="#67bfff" stop-opacity=".3"/><stop offset=".55" stop-color="#6677ff" stop-opacity=".13"/><stop offset="1" stop-color="#8f6eff" stop-opacity="0"/></radialGradient>

        <linearGradient id="night"><stop stop-color="#070e24" stop-opacity="0"/><stop offset=".6" stop-color="#070e24" stop-opacity=".2"/><stop offset="1" stop-color="#070e24" stop-opacity=".95"/></linearGradient>
        <linearGradient id="accent"><stop stop-color="#94eaff"/><stop offset=".5" stop-color="#b298ff"/><stop offset="1" stop-color="#a9b9e6"/></linearGradient>
        <linearGradient id="tail" x1="1" y1="0" x2="0" y2="1"><stop stop-color="#a6eaff" stop-opacity="0"/><stop offset="1" stop-color="#d4f6ff"/></linearGradient>
        <clipPath id="globe"><circle r="94"/></clipPath>
        <clipPath id="back"><rect x="-250" y="-250" width="500" height="250"/></clipPath>
        <clipPath id="front"><rect x="-250" y="0" width="500" height="250"/></clipPath>

        <path id="orbit" d="M -157,0 A 157,55 0 1 1 157,0 A 157,55 0 1 1 -157,0"/>
        <g id="probe" transform="scale(.65)" stroke="#d7f5ff" stroke-width="1.5" stroke-linejoin="round">
          <path d="M-8 -6H5V6H-8Z" fill="#728ae1"/><path d="M-5 -8V-19H2V-8M-5 8V19H2V8" fill="#426291"/>
          <path d="M7 -10Q23 0 7 10Z" fill="#e3f6ff"/><path d="M13 0H24M-8 0H-23"/><circle cx="-2" r="2.5" fill="#91f4ff" stroke="none"/>
        </g>
      </defs>
      <g clip-path="url(#frame)">
        <rect width="{w}" height="{h}" fill="url(#space)"/>
        <image filter="url(#photoTone)" href="{uri}" width="{w}" height="{h}" opacity=".38" preserveAspectRatio="xMidYMid slice"/>
        <rect width="{w}" height="{h}" fill="url(#shade)"/>
        <g class="motion">{stars(w,h)}</g>
        <g class="still" fill="#b8d9ff"><circle cx="40" cy="45" r="1.5"/><circle cx="320" cy="65" r="2"/><circle cx="540" cy="32" r="1.4"/></g>
        <g transform="translate({px} {py}) scale({scale})">
          <circle r="203" fill="url(#halo)"/>

          <g transform="rotate(-26)"><use href="#orbit" fill="none" stroke="#bdadff" stroke-opacity=".28" stroke-width=".8"/></g>
          <g class="motion" transform="rotate(-26)"><g clip-path="url(#back)"><g><animateMotion dur="24s" repeatCount="indefinite" rotate="auto"><mpath href="#orbit"/></animateMotion><use href="#probe"/></g></g></g>
          <circle r="95" fill="none" stroke="#9bcfff" stroke-opacity=".16" stroke-width="1.5"/>
          <g clip-path="url(#globe)">
            <image href="{earth_uri}" x="-121.5" y="-121.5" width="243" height="243"/>
          </g>
          <g transform="rotate(-26)"><g class="motion" clip-path="url(#front)"><g><animateMotion dur="24s" repeatCount="indefinite" rotate="auto"><mpath href="#orbit"/></animateMotion><use href="#probe"/></g></g><use class="still" href="#probe" transform="translate(157 0)"/></g>
        </g>
        <g font-family="Georgia, 'Times New Roman', serif" font-size="{size}" fill="#f4f1ff"><text x="{nx-3}" y="{ny}">Jaciana</text><text x="{nx-3}" y="{ny+size*.96:.1f}" fill="url(#accent)">Barbosa</text></g>
        <g font-family="{FONT}" font-size="20" fill="#d7ddf2"><text x="{nx}" y="{sub_y}">Computer Scientist · Software Developer</text><text x="{nx}" y="{sub_y+33}" fill="#a7c6e5">Citizen Astronomer</text></g>
        <rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="20" fill="none" stroke="#aa9ce8" stroke-opacity=".25"/>
      </g>
    </svg>'''


if __name__ == '__main__':
    for mobile, filename in ((False, 'banner.svg'), (True, 'banner-mobile.svg')):
        path = ASSETS / filename
        path.write_text(build(mobile), encoding='utf-8')
        print(f'wrote {path.relative_to(ROOT)} ({path.stat().st_size / 1024:.1f} KB)')
