"""Draws the About Me code card: assets/code.svg. Edit CODE, then run: python3 scripts/code.py"""
import re
from html import escape
from pathlib import Path

from theme import save

ROOT = Path(__file__).parents[1]
CODE = '''\
const chakriya = {
  role: "Junior Software Developer",
  location: "Phnom Penh, Cambodia 🇰🇭",
  openTo: "Software Developer roles",

  education: [
    "B.Sc. IT, National University of Management",
    "KSHRD basic + advanced courses, 2026"
  ],

  learning: ["AI engineering", "Local LLMs", "RAG"],

  tech: {
    backend: ["Java", "Spring Boot", "MyBatis"],
    frontend: ["Next.js", "React", "Tailwind"],
    mobile: ["SwiftUI", "Flutter"],
    database: ["PostgreSQL", "SQLite"],
    design: ["Figma"]
  }
};
'''
W, H, TOP, SIZE, LEFT = 580, 566, 76, 16, 28  # H matches desk.svg beside it in the README; the viewBox adds a side gap
ADV = SIZE * .602  # width of one monospace character
PINK, CYAN, LAVENDER, MINT, WHITE = "#f27eb2", "#86e1f5", "#c4b5fd", "#b5f5cf", "#eef0f6"
TOKENS = re.compile(r'(?P<s>"[^"]*")|(?P<k>\bconst\b)|(?P<p>\w+(?=:))|(?P<n>\w+)|(?P<o>[^\s\w"]+)')
COLOURS = {"s": MINT, "k": PINK, "p": LAVENDER, "n": CYAN, "o": WHITE}

lines = CODE.rstrip("\n").split("\n")
LINE = (H - TOP - 28) / (len(lines) - 1)  # spread the lines over the full height
body = ""
for i, line in enumerate(lines):
    y = TOP + i * LINE
    for m in TOKENS.finditer(line):
        # textLength keeps columns aligned whichever monospace font the viewer has
        fit = "" if "🇰🇭" in m[0] else f' textLength="{len(m[0]) * ADV:.1f}"'
        body += f'<text x="{LEFT + m.start() * ADV:.1f}" y="{y:.1f}" fill="{COLOURS[m.lastgroup]}"{fit}>{escape(m[0], quote=False)}</text>\n'

save(ROOT / "assets", "code", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="-3.6 0 {W + 7.2} {H}" width="{W + 7.2}" height="{H}" role="img" aria-label="{escape(" ".join(CODE.split()))}">
<style>text{{font:{SIZE}px ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,"Liberation Mono",monospace;white-space:pre}}</style>
<defs>
<radialGradient id="glow" cx="1" cy="0" r=".8"><stop offset="0" stop-color="#1c1733"/><stop offset="1" stop-color="#0b0c13"/></radialGradient>
<linearGradient id="edge" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8b5cf6"/><stop offset="1" stop-color="#8a3a62"/></linearGradient>
</defs>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="16" fill="url(#glow)" stroke="url(#edge)" stroke-width="1.6"/>
<circle cx="28" cy="23" r="6.5" fill="#ed6a5e"/><circle cx="49" cy="23" r="6.5" fill="#f5bf4f"/><circle cx="70" cy="23" r="6.5" fill="#61c554"/>
<path d="M2,45H{W - 2}" stroke="#fff" stroke-opacity=".1"/>
{body}</svg>
''', {
    PINK: "#c2257a", CYAN: "#0b7285", LAVENDER: "#6941c6", MINT: "#137a45", WHITE: "#24292f", "#1c1733": "#ebe4ff", "#0b0c13": "#fbfbfe",
}, (('stroke="#fff" stroke-opacity=".1"', 'stroke="#24292f" stroke-opacity=".12"'),))
