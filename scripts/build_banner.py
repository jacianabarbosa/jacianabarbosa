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
    for i in range(75):
        x, y = rnd.uniform(12, width-12), rnd.uniform(12, height-12)
        radius, duration = rnd.uniform(.6, 1.8), rnd.uniform(2, 5)
        result.append(f'''<circle cx="{x:.1f}" cy="{y:.1f}" r="{radius:.1f}" fill="#c3d7ff" opacity=".55">
          <animate attributeName="opacity" values=".15;.85;.15" dur="{duration:.1f}s" begin="-{i%7}s" repeatCount="indefinite"/>
        </circle>''')
    return '\n'.join(result)


def build(mobile=False):
    w, h = (600, 580) if mobile else (1200, 440)
    px, py, scale = (467, 132, .67) if mobile else (944, 212, 1)
    nx, ny = (38, 300) if mobile else (66, 193)
    size, label_y, sub_y = (70, 238, 432) if mobile else (86, 118, 321)
    uri = 'data:image/jpeg;base64,' + base64.b64encode((ASSETS/'background.jpg').read_bytes()).decode()
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="title desc">
      <title id="title">Jaciana Barbosa — Computer Scientist, Software Developer, Citizen Astronomer</title>
      <desc id="desc">A pale blue planet, an orbiting spacecraft and shooting stars. Background: Carina Nebula, NASA, ESA and STScI.</desc>
      <style>.still {{ display:none }} @media (prefers-reduced-motion:reduce) {{ .motion {{ display:none }} .still {{ display:inline }} }}</style>
      <defs>
        <clipPath id="frame"><rect width="{w}" height="{h}" rx="20"/></clipPath>
        <linearGradient id="space" x2="1" y2="1"><stop stop-color="#080d20"/><stop offset=".55" stop-color="#191535"/><stop offset="1" stop-color="#092a40"/></linearGradient>
        <linearGradient id="shade"><stop stop-color="#080d20" stop-opacity=".93"/><stop offset=".62" stop-color="#080d20" stop-opacity=".4"/><stop offset="1" stop-color="#080d20" stop-opacity=".1"/></linearGradient>
        <radialGradient id="halo"><stop stop-color="#67bfff" stop-opacity=".3"/><stop offset=".55" stop-color="#6677ff" stop-opacity=".13"/><stop offset="1" stop-color="#8f6eff" stop-opacity="0"/></radialGradient>
        <radialGradient id="planet" cx=".3" cy=".22" r=".85"><stop stop-color="#c0f2ff"/><stop offset=".25" stop-color="#52b9df"/><stop offset=".55" stop-color="#2d669c"/><stop offset=".8" stop-color="#172a53"/><stop offset="1" stop-color="#080f25"/></radialGradient>
        <linearGradient id="night"><stop stop-color="#070e24" stop-opacity="0"/><stop offset=".6" stop-color="#070e24" stop-opacity=".2"/><stop offset="1" stop-color="#070e24" stop-opacity=".95"/></linearGradient>
        <linearGradient id="accent"><stop stop-color="#94eaff"/><stop offset=".5" stop-color="#b298ff"/><stop offset="1" stop-color="#f2b5e5"/></linearGradient>
        <linearGradient id="tail" x1="1" y1="0" x2="0" y2="1"><stop stop-color="#a6eaff" stop-opacity="0"/><stop offset="1" stop-color="#d4f6ff"/></linearGradient>
        <clipPath id="globe"><circle r="94"/></clipPath>
        <path id="orbit" d="M -157,0 A 157,55 0 1 1 157,0 A 157,55 0 1 1 -157,0"/>
        <g id="probe" stroke="#d7f5ff" stroke-width="1.5" stroke-linejoin="round">
          <path d="M-8 -6H5V6H-8Z" fill="#728ae1"/><path d="M-5 -8V-19H2V-8M-5 8V19H2V8" fill="#426291"/>
          <path d="M7 -10Q23 0 7 10Z" fill="#e3f6ff"/><path d="M13 0H24M-8 0H-23"/><circle cx="-2" r="2.5" fill="#91f4ff" stroke="none"/>
        </g>
      </defs>
      <g clip-path="url(#frame)">
        <rect width="{w}" height="{h}" fill="url(#space)"/>
        <image href="{uri}" width="{w}" height="{h}" opacity=".55" preserveAspectRatio="xMidYMid slice"/>
        <rect width="{w}" height="{h}" fill="url(#shade)"/>
        <g class="motion">{stars(w,h)}</g>
        <g class="still" fill="#b8d9ff"><circle cx="40" cy="45" r="1.5"/><circle cx="320" cy="65" r="2"/><circle cx="540" cy="32" r="1.4"/></g>
        <g class="motion" opacity="0">
          <animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;.12;.14;.23;.25;1" dur="9s" repeatCount="indefinite"/>
          <animateTransform attributeName="transform" type="translate" values="{w-260} -80;{w-260} -80;{w-550} 210;{w-550} 210" keyTimes="0;.12;.25;1" dur="9s" repeatCount="indefinite"/>
          <path d="M100 -100L0 0" stroke="url(#tail)" stroke-width="2"/><circle r="2.4" fill="#e2faff"/>
        </g>
        <g transform="translate({px} {py}) scale({scale})">
          <circle r="203" fill="url(#halo)"/>
          <g fill="none" stroke="#aeb5ff"><circle r="139" stroke-opacity=".13"/><circle r="174" stroke-opacity=".12" stroke-dasharray="2 13"/><path d="M-190 0H-181M181 0H190M0 -190V-181M0 181V190" stroke-opacity=".6"/></g>
          <g transform="rotate(-26)"><use href="#orbit" fill="none" stroke="#bdadff" stroke-opacity=".5" stroke-width="1.2"/></g>
          <circle r="97" fill="none" stroke="#9ceaff" stroke-opacity=".35" stroke-width="3"/><circle r="94" fill="url(#planet)"/>
          <g clip-path="url(#globe)" fill="#c3f1e7" opacity=".35">
            <path d="M-86 -43L-65 -66 -37 -70 -22 -57 -37 -39 -22 -21 -38 -6 -53 -17 -60 -37ZM-28 -3L-8 -16 15 -5 23 14 7 34 -1 64 -17 47 -19 22ZM34 -65L64 -60 88 -42 67 -17 40 -20 25 -37ZM51 28L75 15 91 38 69 49Z"/>
            <g class="motion" fill="none" stroke="#e8faff" stroke-width="5" opacity=".55"><path d="M-120 -36Q-55 -62 20 -34T140 -30M-140 22Q-65 -8 9 22T150 22"><animateTransform attributeName="transform" type="translate" values="-25 0;25 0;-25 0" dur="18s" repeatCount="indefinite"/></path></g>
          </g>
          <circle r="94" fill="url(#night)"/>
          <g transform="rotate(-26)"><g class="motion"><g><animateMotion dur="14s" repeatCount="indefinite" rotate="auto"><mpath href="#orbit"/></animateMotion><use href="#probe"/></g></g><use class="still" href="#probe" transform="translate(157 0)"/></g>
        </g>
        <text x="{nx}" y="{label_y}" font-family="{FONT}" fill="#b8b1e5" font-size="18" letter-spacing="3">SOFTWARE · SCIENCE · CURIOSITY</text>
        <g font-family="Georgia, 'Times New Roman', serif" font-size="{size}" fill="#f4f1ff"><text x="{nx-3}" y="{ny}">Jaciana</text><text x="{nx-3}" y="{ny+size*.96:.1f}" fill="url(#accent)">Barbosa.</text></g>
        <g font-family="{FONT}" font-size="20" fill="#d7ddf2"><text x="{nx}" y="{sub_y}">Computer Scientist · Software Developer</text><text x="{nx}" y="{sub_y+33}" fill="#a7c6e5">Citizen Astronomer</text></g>
        <g class="motion" fill="none" stroke="url(#accent)">
          <path d="M-80 {h-36}Q180 {h-94} {w/2} {h-36}T{w+150} {h-40}" stroke-opacity=".4" stroke-width="1.5"><animateTransform attributeName="transform" type="translate" values="-35 0;35 8;-35 0" dur="8s" repeatCount="indefinite"/></path>
          <path d="M-80 {h-22}Q220 {h-68} {w/2} {h-26}T{w+150} {h-24}" stroke-opacity=".2"><animateTransform attributeName="transform" type="translate" values="30 0;-30 -10;30 0" dur="10s" repeatCount="indefinite"/></path>
        </g>
        <rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="20" fill="none" stroke="#aa9ce8" stroke-opacity=".25"/>
      </g>
    </svg>'''


if __name__ == '__main__':
    for mobile, filename in ((False, 'banner.svg'), (True, 'banner-mobile.svg')):
        path = ASSETS / filename
        path.write_text(build(mobile), encoding='utf-8')
        print(f'wrote {path.relative_to(ROOT)} ({path.stat().st_size / 1024:.1f} KB)')
