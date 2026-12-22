"""Draws the animated project cards, assets/project-*.svg. Run: python3 scripts/projects.py

Every card is the same size; the README shows two a row and centres a leftover one.
Pictures are drawn in a 410 x 104 box and stay complete when animation is turned off.
"""
from html import escape
from pathlib import Path

from theme import save

OUT = Path(__file__).parents[1] / "assets"
W, H, ART = 410, 252, 104
FONT = "'Segoe UI','Helvetica Neue',Arial,sans-serif"
INK, NAVY, LINE, GOLD, CORAL, BLUE, GREEN, SOFT = "#141c3a", "#222a55", "#2c3761", "#f6c983", "#e5735d", "#7fb4f0", "#5fd39a", "#c9d3f2"
DARK = "#1b2346"  # details that stay dark in both themes
LIGHT = {INK: "#ffffff", NAVY: "#edf2fd", LINE: "#cbd6ef", SOFT: "#525f8c", "#101a40": "#9ccbfa", "#3a4480": "#cfe5fd", "#8a6390": "#fde0cb"}

CSS = """
.float{animation:float 4s ease-in-out infinite alternate}.pop{animation:pop 7s ease-out infinite;transform-box:fill-box;transform-origin:center}
.dot{animation:dot 1.4s ease-in-out infinite}.scan{animation:scan 5s ease-in-out infinite alternate}.ring{animation:ring 5s ease-in-out infinite alternate}
.plane{animation:plane 6s ease-in-out infinite alternate}.bell{animation:bell 5s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 0}
.drop{animation:drop 6s cubic-bezier(.3,.7,.3,1) infinite}.tw{animation:tw 7s ease-in-out infinite}.arrow{animation:arrow 6s ease-in-out infinite}
@keyframes float{from{transform:translateY(-3px)}to{transform:translateY(3px)}}
@keyframes pop{0%{opacity:0;transform:scale(.7)}8%,90%{opacity:1;transform:none}100%{opacity:0;transform:none}}
@keyframes dot{0%,60%,100%{transform:none}30%{transform:translateY(-3px)}}
@keyframes scan{from{transform:translateY(-26px)}to{transform:translateY(26px)}}
@keyframes ring{from{stroke-dashoffset:100}to{stroke-dashoffset:22}}
@keyframes plane{from{transform:translate(-5px,4px)}to{transform:translate(6px,-4px)}}
@keyframes bell{0%,20%,100%{transform:none}4%,12%{transform:rotate(13deg)}8%,16%{transform:rotate(-13deg)}}
@keyframes drop{0%{opacity:0;transform:translateY(-26px)}14%,88%{opacity:1;transform:none}100%{opacity:0;transform:none}}
@keyframes tw{0%,50%,100%{opacity:.7}75%{opacity:.15}}
@keyframes arrow{0%,10%,30%,100%{transform:none}20%{transform:translate(2px,-2px)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def delay(s):
    return f'style="animation-delay:{s:g}s"'


def rean():
    """Two Hangul tiles (hamkke, "together") and the AI tutor typing a reply."""
    out = ""
    for i, (char, x, color) in enumerate((("함", 104, CORAL), ("께", 164, BLUE))):
        out += (f'<g class="float" {delay(-i * 2)}><rect x="{x}" y="27" width="50" height="50" rx="11" fill="{color}"/>'
                f'<text x="{x + 25}" y="62" font-size="28" font-weight="700" text-anchor="middle" fill="#fff">{char}</text></g>')
    dots = "".join(f'<circle class="dot" {delay(i * .18)} cx="{251 + i * 13}" cy="50" r="3.6" fill="{DARK}"/>' for i in range(3))
    return out + f'<path d="M238,30h52q9,0 9,9v22q0,9 -9,9h-40l-13,10v-10q-8,-1 -8,-9v-22q0,-9 9,-9z" fill="{GOLD}"/>{dots}'


def webblock():
    """A phone beside a website that assembles itself block by block."""
    blocks = ((186, 32, 100, 12, BLUE), (186, 49, 46, 32, CORAL), (237, 49, 49, 14, GOLD), (237, 67, 49, 14, SOFT))
    site = "".join(f'<rect class="pop" {delay(i * .45)} x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{c}"/>' for i, (x, y, w, h, c) in enumerate(blocks))
    return (f'<rect x="178" y="14" width="116" height="75" rx="7" fill="{INK}" stroke="{SOFT}" stroke-opacity=".5"/>'
            f'<g fill="{SOFT}"><circle cx="187" cy="23" r="2"/><circle cx="194" cy="23" r="2"/><circle cx="201" cy="23" r="2"/></g>{site}'
            f'<g class="float"><rect x="122" y="16" width="42" height="74" rx="9" fill="{INK}" stroke="{SOFT}" stroke-width="2"/><rect x="136" y="21" width="14" height="4" rx="2" fill="{SOFT}"/>'
            f'<rect x="129" y="33" width="28" height="16" rx="3" fill="{BLUE}"/><rect x="129" y="54" width="28" height="5" rx="2.5" fill="{SOFT}" opacity=".6"/><rect x="129" y="64" width="18" height="5" rx="2.5" fill="{SOFT}" opacity=".6"/><rect x="129" y="75" width="28" height="7" rx="3.5" fill="{CORAL}"/></g>')


def smartcv():
    """A resume being scanned while the match ring fills."""
    rows = "".join(f'<rect x="143" y="{y}" width="{w}" height="4" rx="2" fill="{c}"/>' for y, w, c in ((49, 44, "#8a94bd"), (58, 36, GREEN), (67, 44, "#8a94bd"), (76, 28, CORAL)))
    return (f'<rect x="134" y="14" width="62" height="76" rx="6" fill="#f4f5fa"/><circle cx="150" cy="30" r="7" fill="{BLUE}"/><rect x="162" y="25" width="25" height="4" rx="2" fill="{DARK}"/><rect x="162" y="33" width="17" height="3" rx="1.5" fill="#8a94bd"/>{rows}'
            f'<g class="scan"><rect x="126" y="50" width="78" height="3" rx="1.5" fill="{GOLD}"/></g>'
            f'<g fill="none" stroke-width="8" stroke-linecap="round"><circle cx="252" cy="52" r="26" stroke="{SOFT}" stroke-opacity=".2"/>'
            f'<circle class="ring" cx="252" cy="52" r="26" transform="rotate(-90 252 52)" pathLength="100" stroke-dasharray="100" stroke-dashoffset="22" stroke="{GREEN}"/>'
            f'<path d="M242,53l7,7 13,-15" stroke="#fff" stroke-width="4" stroke-linejoin="round"/></g>')


def devmate():
    """A message plane, a ringing bell and incoming alerts."""
    alerts = "".join(f'<g class="pop" {delay(i * .7)}><rect x="212" y="{y}" width="88" height="22" rx="7" fill="{INK}" stroke="{SOFT}" stroke-opacity=".35"/><circle cx="224" cy="{y + 11}" r="4" fill="{c}"/><rect x="234" y="{y + 9}" width="{w}" height="4" rx="2" fill="{SOFT}"/></g>'
                     for i, (y, w, c) in enumerate(((12, 54, GREEN), (41, 40, GOLD), (70, 48, CORAL))))
    return (f'<g class="plane"><circle cx="134" cy="52" r="29" fill="#3a8fd8"/><path d="M117,52l35,-14 -6,29 -10,-7 -5,5 -1,-9 13,-11 -17,10z" fill="#fff"/></g>'
            f'<g class="bell"><path d="M187,38a10,10 0 0 1 10,10v9l4,6h-28l4,-6v-9a10,10 0 0 1 10,-10z" fill="{GOLD}"/><circle cx="187" cy="67" r="3.5" fill="{GOLD}"/></g>{alerts}')


def pocketmart():
    """Goods dropping into a shopping bag, with shelves either side."""
    goods = (f'<g class="drop"><circle cx="190" cy="36" r="10" fill="{CORAL}"/><path d="M190,27q1,-6 6,-7" fill="none" stroke="{GREEN}" stroke-width="3" stroke-linecap="round"/></g>'
             f'<g class="drop" {delay(.5)}><rect x="200" y="19" width="13" height="30" rx="3" fill="{BLUE}"/><rect x="203" y="14" width="7" height="6" rx="1.5" fill="{SOFT}"/></g>'
             f'<g class="drop" {delay(1)}><rect x="215" y="28" width="17" height="20" rx="3" fill="{GOLD}"/></g>')
    shelf = lambda x, c: "".join(f'<rect x="{x + i * 17}" y="{y - h}" width="12" height="{h}" rx="2.5" fill="{c[(i + k) % 3]}" opacity=".75"/>' for k, y in enumerate((46, 84)) for i, h in enumerate((20, 14, 24))) + "".join(f'<rect x="{x - 5}" y="{y}" width="58" height="4" rx="2" fill="{SOFT}" opacity=".5"/>' for y in (46, 84))
    return (shelf(102, (BLUE, GOLD, CORAL)) + shelf(260, (GOLD, CORAL, BLUE)) + goods +
            f'<path d="M178,44h54l5,46h-64z" fill="#f4f5fa"/><path d="M194,55a11,11 0 0 0 22,0" fill="none" stroke="{DARK}" stroke-width="3" stroke-linecap="round"/>')


# slug, name, description lines, tools, picture
PROJECTS = (
    ("reanhamkke", "ReanHamkke", ("Korean-learning platform with learner and admin", "portals, plus an AI tutor that explains the lessons"), ("Next.js", "Spring Boot", "FastAPI", "PostgreSQL"), rean),
    ("webblock", "WebBlock iOS", ("iPhone app for business owners to manage their", "WebBlock websites. KSHRD team project; I also worked", "on the payment service, Admin Portal and Figma design"), ("SwiftUI", "MVVM"), webblock),
    ("smartcv", "SmartCV Matcher", ("Compares a resume with a job description and shows", "the match score and missing skills"), ("React", "Python", "Sentence Transformers"), smartcv),
    ("devmate", "DevMate AI", ("Telegram assistant that sends GitHub alerts;", "AI chat is planned"), ("FastAPI", "PostgreSQL"), devmate),
    ("pocketmart", "PocketMart", ("Android shopping app with customer and admin roles",), ("Flutter", "SQLite"), pocketmart),
)
STARS = ((22, 20, 1), (58, 62, 1.3), (84, 26, .9), (40, 88, .9), (326, 22, 1.2), (352, 70, 1), (384, 34, 1.4), (372, 90, .9))


def text(x, y, size, fill, value, weight=400):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}">{escape(value)}</text>'


def chips(x, y, tools):
    out, size = "", 12
    for tool in tools:
        w = round(len(tool) * size * .56 + 20)
        out += (f'<rect x="{x}" y="{y}" width="{w}" height="{size + 12}" rx="{size / 2 + 6}" fill="{NAVY}" stroke="{LINE}"/>'
                f'<text x="{x + w / 2}" y="{y + size + 4.5}" font-size="{size}" text-anchor="middle" fill="{SOFT}">{escape(tool)}</text>')
        x += w + 7
    return out


def arrow(x, y):
    return f'<path class="arrow" d="M{x} {y}l9-9M{x + 1.5} {y - 9}h7.500v7.500" fill="none" stroke="{GOLD}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'


def card(w, h, project, art, words):
    _, name, about, tools, _ = project
    # the viewBox is slightly larger than the card, which leaves a gap between neighbours
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="-3 -5 {w + 6} {h + 10}" width="{w + 6}" height="{h + 10}" role="img" aria-label="{escape(f"{name}. {' '.join(about)}. Built with {', '.join(tools)}.")}">
<style>text{{font-family:{FONT}}}{CSS}</style>
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#101a40"/><stop offset=".6" stop-color="#3a4480"/><stop offset="1" stop-color="#8a6390"/></linearGradient><clipPath id="c"><rect width="{w}" height="{h}" rx="16"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="{w}" height="{h}" fill="{INK}"/>
{art}
{words}</g>
<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="15.25" fill="none" stroke="{LINE}" stroke-width="1.5"/>
</svg>
'''


def stars():
    return '<g fill="#fff">' + "".join(f'<circle class="tw" {delay(-i * 1.3)} cx="{a}" cy="{b}" r="{r}" opacity=".7"/>' for i, (a, b, r) in enumerate(STARS)) + "</g>"


for project in PROJECTS:
    slug, name, about, tools, draw = project
    art = f'<rect width="{W}" height="{ART}" fill="url(#sky)"/>{stars()}{draw()}'
    words = text(20, 134, 19, "#fff", name, 700) + arrow(379, 133)
    words += "".join(text(20, 158 + i * 19, 14, SOFT, line) for i, line in enumerate(about)) + chips(20, 214, tools)
    swaps = [('font-weight="700" fill="#fff"', 'font-weight="700" fill="#1b2550"'), (f'stroke="{GOLD}"', 'stroke="#a8650a"')]
    if slug == "smartcv":
        swaps.append(('stroke="#fff"', f'stroke="{DARK}"'))
    save(OUT, f"project-{slug}", card(W, H, project, art, words), LIGHT, swaps)
