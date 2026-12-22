"""Draws the animated contact buttons, assets/connect-*.svg. Run: python3 scripts/connect.py

Brand icons are from Simple Icons (CC0). The LinkedIn mark is drawn by hand.
"""
from pathlib import Path

from theme import save

OUT = Path(__file__).parents[1] / "assets"
W, H = 184, 48
BUTTONS = (
    ("Portfolio", "#4a62ae", "m12 1.608 12 20.784H0Z"),
    ("LinkedIn", "#0a66c2", "M1.5 8.5H6V23H1.5ZM3.75 1.2A2.6 2.6 0 1 1 3.75 6.4A2.6 2.6 0 1 1 3.75 1.2ZM9 8.5H13.3V10.5C14 9.2 15.6 8.1 17.8 8.1C22.2 8.1 23 11 23 14.8V23H18.5V15.7C18.5 14 18.4 11.9 16.2 11.9C14 11.9 13.5 13.7 13.5 15.6V23H9Z"),
    ("Facebook", "#0866ff", "M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z"),
    ("Gmail", "#d14836", "M24 5.457v13.909c0 .904-.732 1.636-1.636 1.636h-3.819V11.73L12 16.64l-6.545-4.91v9.273H1.636A1.636 1.636 0 0 1 0 19.366V5.457c0-2.023 2.309-3.178 3.927-1.964L5.455 4.64 12 9.548l6.545-4.91 1.528-1.145C21.69 2.28 24 3.434 24 5.457z"),
)

for i, (name, color, icon) in enumerate(BUTTONS):
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{name}">
<style>
.in{{animation:in .6s {i * .12:.2f}s cubic-bezier(.2,.8,.2,1) backwards}}.shine{{animation:shine 7s {1 + i * .35:.2f}s ease-in-out infinite backwards}}.arrow{{animation:arrow 7s {1 + i * .35:.2f}s ease-in-out infinite}}
@keyframes in{{from{{opacity:0;transform:translateY(8px)}}}}
@keyframes shine{{0%{{transform:translateX(-70px)}}22%,100%{{transform:translateX({W + 40}px)}}}}
@keyframes arrow{{0%,10%,30%,100%{{transform:none}}20%{{transform:translate(2px,-2px)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<defs><linearGradient id="s"><stop stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".16"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><clipPath id="c"><rect width="{W}" height="{H}" rx="12"/></clipPath></defs>
<g class="in"><g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="#141c3a"/>
<rect x="8" y="8" width="32" height="32" rx="8" fill="{color}"/><path transform="translate(16 16) scale(.6667)" fill="#fff" d="{icon}"/>
<text x="52" y="29.5" font-family="'Segoe UI','Helvetica Neue',Arial,sans-serif" font-size="16" font-weight="600" fill="#fff">{name}</text>
<path class="arrow" d="M157 28l8-8M158.500 20H165v6.500" fill="none" stroke="#f3c677" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
<g class="shine"><path d="M14 0H54L40 {H}H0Z" fill="url(#s)"/></g></g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="11.5" fill="none" stroke="#2c3761"/></g>
</svg>
'''
    save(OUT, f"connect-{name.lower()}", svg, {"#141c3a": "#f3f6fe", "#2c3761": "#cbd6ef", "#f3c677": "#a8650a"},
         (('font-weight="600" fill="#fff"', 'font-weight="600" fill="#1b2550"'), ('stop-color="#fff"', 'stop-color="#4a62ae"')))
