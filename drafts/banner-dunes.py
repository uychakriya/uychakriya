"""Draws the animated assets/banner.svg: dunes and a winding river. Run: python3 scripts/banner.py

lettering.json holds outlines of Inconsolata (SIL Open Font License), because GitHub
does not load web fonts inside images.
"""
import json
from pathlib import Path

ROOT = Path(__file__).parents[1]
W, H = 1200, 464
QUOTE = "Never stop learning, never stop building."
L = json.loads((ROOT / "scripts/lettering.json").read_text())

# Dunes overlap from far to near, and the water shows through the gaps between their tips.
DUNES = (
    "M592,361C660,347 820,352 1200,332V410H900C830,386 690,380 592,361Z",
    "M0,346C200,350 400,350 500,357C600,370 722,380 748,396C722,412 580,410 480,428L0,448Z",
    "M592,446C600,424 800,426 884,392C980,372 1100,372 1200,360V464H624C608,458 590,454 592,446Z",
    "M0,404C220,402 410,412 498,440C522,449 500,459 446,466H0Z",
)
dunes = "".join(f'<path fill="url(#d{i % 2})" d="{d}"/>' for i, d in enumerate(DUNES))
glints = "".join(f'<rect class="g" style="animation-delay:-{i*1.3:.1f}s" x="{x}" y="{y}" width="{w}" height="1.6" rx=".8"/>'
                 for i, (x, y, w) in enumerate(((520, 357, 70), (700, 384, 110), (740, 402, 90), (590, 419, 120), (500, 436, 80), (510, 454, 90))))


def centred(item, y):
    return f'<path transform="translate({(W - item["w"]) / 2:.1f} {y})" d="{item["d"]}"/>'


svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{QUOTE}">
<style>
.mist{{animation:m 22s ease-in-out infinite alternate}}.g{{animation:s 6s ease-in-out infinite}}.sun{{animation:l 9s ease-in-out infinite alternate}}.code{{animation:c 3.6s ease-in-out infinite}}
@keyframes m{{from{{transform:translateX(-90px)}}to{{transform:translateX(90px)}}}}
@keyframes s{{0%,100%{{opacity:0;transform:translateX(-12px)}}50%{{opacity:.9;transform:translateX(12px)}}}}
@keyframes l{{from{{opacity:.55}}to{{opacity:1}}}}
@keyframes c{{50%{{opacity:.35}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8b8b8b"/><stop offset=".5" stop-color="#c4c4c4"/><stop offset="1" stop-color="#f3f3f3"/></linearGradient>
<radialGradient id="sun"><stop offset="0" stop-color="#fff" stop-opacity=".85"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<linearGradient id="far" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a4a4a"/><stop offset="1" stop-color="#8a8a8a"/></linearGradient>
<linearGradient id="dune" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d1d1d"/><stop offset="1" stop-color="#0c0c0c"/></linearGradient>
<linearGradient id="lee" x1="0" y1="0" x2="1" y2=".5"><stop offset="0" stop-color="#3b3b3b"/><stop offset=".7" stop-color="#1a1a1a" stop-opacity="0"/></linearGradient>
<linearGradient id="d0" x1="0" y1="0" x2=".25" y2="1"><stop offset="0" stop-color="#3a3a3a"/><stop offset=".5" stop-color="#1c1c1c"/><stop offset="1" stop-color="#0d0d0d"/></linearGradient>
<linearGradient id="d1" x1="1" y1="0" x2=".7" y2="1"><stop offset="0" stop-color="#333"/><stop offset=".5" stop-color="#191919"/><stop offset="1" stop-color="#0c0c0c"/></linearGradient>
<linearGradient id="water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9a9a9a"/><stop offset="1" stop-color="#e9e9e9"/></linearGradient>
<filter id="soft" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur stdDeviation="9"/></filter>
<clipPath id="land"><path d="M0,316C90,322 170,338 262,340C360,342 420,312 486,312C540,312 570,322 630,318C720,312 780,326 850,312C930,296 970,262 1022,258C1070,256 1110,296 1200,312V{H}H0Z"/></clipPath>
</defs>
<rect width="{W}" height="{H}" fill="url(#sky)"/><ellipse class="sun" cx="640" cy="318" rx="520" ry="150" fill="url(#sun)"/>
<path fill="url(#far)" opacity=".45" d="M0,300C120,270 200,292 300,304C420,318 520,286 640,298C760,310 860,280 960,286V360H0Z"/>
<g class="mist"><ellipse cx="420" cy="314" rx="420" ry="16" fill="#fff" opacity=".6" filter="url(#soft)"/></g>
<g clip-path="url(#land)"><rect width="{W}" height="{H}" y="240" fill="url(#dune)"/>
<path fill="url(#lee)" d="M1022,258C1000,300 930,330 800,348H1200V312C1110,296 1070,256 1022,258Z"/><path fill="url(#lee)" d="M486,312C500,328 560,342 640,348H850V312C780,326 720,312 630,318C570,322 540,312 486,312Z"/>
<path d="M400,352C500,349 640,347 800,350L940,380V464H400Z" fill="url(#water)"/><g fill="#fff">{glints}</g>{dunes}</g>
<g fill="#262626">{centred(L["quote"], 142)}<g class="code">{centred(L["code"], 200)}</g></g>
</svg>
'''
(ROOT / "assets/banner.svg").write_text(svg)
