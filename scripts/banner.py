"""Draws the animated cover: assets/cover.svg and assets/cover-typing.svg. Run: python3 scripts/banner.py

lettering.json holds outlines of Fira Sans and Inconsolata (both SIL Open Font License),
because GitHub does not load web fonts inside images.
"""
import json
import random
from pathlib import Path

from theme import CLOUD_CSS, DAY, cloud, save

ROOT = Path(__file__).parents[1]
L = json.loads((ROOT / "scripts/lettering.json").read_text())
W, H = 1200, 376
rnd = random.Random(5)


def centred(item, y, attrs="", shift=0):
    return f'<path transform="translate({(W - item["w"]) / 2 + shift:.1f} {y})" d="{item["d"]}" {attrs}/>'


# Rainy night skyline, matching assets/desk.svg. Buildings stay low behind the lettering.
SILL = 354
skyline = [(0, 62, 214), (62, 44, 138), (106, 58, 236), (164, 42, 266), (206, 60, 284), (266, 54, 304),
           (320, 70, 334), (390, 48, 340), (438, 76, 332), (514, 56, 342), (570, 72, 336), (642, 50, 343),
           (692, 74, 333), (766, 56, 340), (822, 62, 334), (884, 52, 302), (936, 60, 282), (996, 44, 266),
           (1040, 64, 226), (1104, 46, 148), (1150, 50, 204)]
buildings = windows = ""
for x, w, top in skyline:
    buildings += f'<rect x="{x}" y="{top}" width="{w}" height="{SILL - top}"/>'
    cols = (w - 14) // 13
    left = x + (w - (cols * 13 - 7)) / 2
    for row in range((SILL - top - 16) // 17):
        for col in range(cols):
            wx, wy = left + col * 13, top + 12 + row * 17
            if rnd.random() > .42 or (300 < wx < 890 and wy < 334):  # no lights behind the pill
                continue
            blink = f' class="tw" style="animation-delay:-{rnd.uniform(0, 9):.1f}s"' if rnd.random() < .35 else ""
            windows += f'<rect{blink} x="{wx:g}" y="{wy}" width="6" height="8"/>'


def rain(cls, count, length):
    """One sheet of rain plus a copy above it, so sliding down by H loops without a jump."""
    d = "".join(f"M{rnd.randint(0, W + 60)},{rnd.randint(0, H)}l{-length * 52 / H:.1f},{length}" for _ in range(count))
    return f'<g class="{cls}"><path d="{d}"/><path transform="translate(52 -{H})" d="{d}"/></g>'


drops = rain("near", 26, 20) + rain("far", 30, 13)

pill = L["open"]["w"] + 64
px = (W - pill) / 2
banner = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Hello, I'm Uy Chakriya. {L["roles"]["text"]}. {L["open"]["text"]}.">
<style>
.near{{animation:fall 1.7s linear infinite}}.far{{animation:fall 2.6s linear infinite;opacity:.55}}.tw{{animation:tw 9s ease-in-out infinite}}
.lamp{{animation:lamp 5s ease-in-out infinite alternate}}.tail{{animation:tail 2.8s ease-in-out infinite alternate;transform-origin:92px 322px}}
.blink{{animation:blink 5s infinite;transform-origin:106px 281px}}
.dot{{animation:p 2.4s ease-out infinite;transform-origin:{px+27:.1f}px 306px}}
@keyframes fall{{to{{transform:translate(-52px,{H}px)}}}}
@keyframes tw{{0%,55%,100%{{opacity:1}}65%,85%{{opacity:.1}}}}
@keyframes lamp{{from{{opacity:.7}}to{{opacity:1}}}}
@keyframes tail{{from{{transform:rotate(-7deg)}}to{{transform:rotate(7deg)}}}}
@keyframes blink{{0%,93%,100%{{transform:scaleY(1)}}96.5%{{transform:scaleY(.08)}}}}
@keyframes p{{from{{transform:scale(1);opacity:.6}}to{{transform:scale(2.5);opacity:0}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#101a40"/><stop offset=".6" stop-color="#3a4480"/><stop offset="1" stop-color="#a26f8c"/></linearGradient>
<radialGradient id="warm"><stop offset="0" stop-color="#ffcf87" stop-opacity=".5"/><stop offset="1" stop-color="#ffcf87" stop-opacity="0"/></radialGradient>
<linearGradient id="name" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{L["name"]["w"]}" y2="0" spreadMethod="reflect"><stop offset="0" stop-color="#a9c8ff"/><stop offset=".5" stop-color="#ffc0ae"/><stop offset="1" stop-color="#ffdc9a"/>
<animateTransform attributeName="gradientTransform" type="translate" values="0 0;{2*L["name"]["w"]:.0f} 0" dur="16s" repeatCount="indefinite"/></linearGradient>
<linearGradient id="edge" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3a4480"/><stop offset=".5" stop-color="#a26f8c"/><stop offset="1" stop-color="#f6c983"/></linearGradient>
<clipPath id="card"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="28"/></clipPath>
</defs>
<g clip-path="url(#card)"><rect width="{W}" height="{H}" fill="url(#sky)"/>
<path d="M1050,40A32,32 0 1 1 1019,88A29,29 0 0 0 1050,40Z" fill="#ffe7b5"/>
<g fill="#1a2148">{buildings}</g><g fill="#f6c983">{windows}</g>
<g fill="none" stroke="#c9d3f2" stroke-width="1.4" stroke-linecap="round" opacity=".5">{drops}</g>
<rect y="{SILL}" width="{W}" height="{H - SILL}" fill="#0e1430"/>
<ellipse class="lamp" cx="1150" cy="330" rx="210" ry="150" fill="url(#warm)"/>
<g transform="translate(950 {SILL - 328})" fill="#090d22"><g class="tail"><path d="M92,324q-26,2 -27,-17" fill="none" stroke="#090d22" stroke-width="6" stroke-linecap="round"/></g><path d="M86,328q-2,-34 18,-40q22,6 19,40z"/><circle cx="106" cy="282" r="13"/><path d="M95,276l1,-16 10,9zM117,276l-1,-16 -10,9z"/><g class="blink" fill="#f6c983"><circle cx="101" cy="281" r="1.8"/><circle cx="111" cy="281" r="1.8"/></g></g></g>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="28" fill="none" stroke="url(#edge)" stroke-width="1.6" opacity=".8"/>
{centred(L["hello"], 72, 'fill="#c3cce6"', -16)}<text x="{(W + L["hello"]["w"]) / 2 - 6:.0f}" y="73" font-size="22">👋</text>
{centred(L["name"], 186, 'fill="url(#name)"')}
{centred(L["roles"], 250, 'fill="#eef1fb"')}
<rect x="{px:.1f}" y="286" width="{pill:.1f}" height="40" rx="20" fill="#0a0d1a" fill-opacity=".6" stroke="#fff" stroke-opacity=".2"/>
<circle class="dot" cx="{px+27:.1f}" cy="306" r="5.500" fill="#5fd39a"/><circle cx="{px+27:.1f}" cy="306" r="5.500" fill="#5fd39a"/>
{centred(L["open"], 312, 'fill="#eef1fb"', 12)}
</svg>
'''
save(ROOT / "assets", "cover", banner, {
    **DAY, "#f6c983": "#f3f7ff", "#ffe7b5": "#ffc94d", "#c3cce6": "#3f4f80", "#eef1fb": "#1b2550", "#090d22": "#2a3152",
    "#a9c8ff": "#2456b8", "#ffc0ae": "#b23a5c", "#ffdc9a": "#a85510", "#0a0d1a": "#ffffff", "#5fd39a": "#1f9d61",
}, (("<style>", "<style>" + CLOUD_CSS),
    ('<path d="M1050,40A32,32 0 1 1 1019,88A29,29 0 0 0 1050,40Z" fill="#ffe7b5"/>', '<circle cx="1046" cy="72" r="32" fill="#ffc94d"/>' + cloud(1052, 76, .9, 5) + cloud(118, 44, 1.2) + cloud(226, 176, .7, 9)),
    (drops, ""),  # no rain by day
    ('<g class="blink" fill="#f6c983">', '<g class="blink" fill="#ffc94d">'),
    ('stroke="#fff" stroke-opacity=".2"', 'stroke="#1b2550" stroke-opacity=".2"')))

# Typing line: each phrase is revealed one character at a time through a clip rectangle.
SLOT, TH = 5.0, 64
total = SLOT * len(L["lines"])
defs = body = ""
for i, line in enumerate(L["lines"]):
    n, w, x = len(line["text"]), line["w"], (W - line["w"]) / 2
    frames = [(0.0, 0)] if i else []
    frames += [(i * SLOT + 1.9 * k / n, k) for k in range(n + 1)]
    frames += [(i * SLOT + 4.0 + .8 * k / n, n - k) for k in range(1, n + 1)]
    times = ";".join(f"{t/total:.5f}" for t, _ in frames)
    timing = f'keyTimes="{times}" calcMode="discrete" dur="{total:g}s" repeatCount="indefinite"'
    defs += (f'<clipPath id="c{i}"><rect x="{x:.1f}" y="0" width="0" height="{TH}">'
             f'<animate attributeName="width" values="{";".join(f"{w*k/n:.1f}" for _, k in frames)}" {timing}/></rect></clipPath>')
    count = len(L["lines"])
    show, at = ("0;1;0", f"0;{i/count:.4f};{(i+1)/count:.4f}") if i else ("1;0", f"0;{1/count:.4f}")
    if i == count - 1:
        show, at = "0;1", f"0;{i/count:.4f}"
    body += (f'<g opacity="{0 if i else 1}"><animate attributeName="opacity" values="{show}" keyTimes="{at}" calcMode="discrete" dur="{total:g}s" repeatCount="indefinite"/>'
             f'<g clip-path="url(#c{i})"><path transform="translate({x:.1f} 43)" d="{line["d"]}"/></g>'
             f'<rect class="caret" x="{x:.1f}" y="13" width="3" height="38"><animate attributeName="x" values="{";".join(f"{x+w*k/n+4:.1f}" for _, k in frames)}" {timing}/></rect></g>')
first = L["lines"][0]
typing = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {TH}" width="{W}" height="{TH}" role="img" aria-label="{". ".join(l["text"].rstrip(".") for l in L["lines"])}">
<style>.caret{{animation:k 1s steps(1) infinite}}@keyframes k{{50%{{opacity:0}}}}.still{{display:none}}@media (prefers-reduced-motion:reduce){{.live{{display:none}}.still{{display:inline}}}}</style>
<defs>{defs}</defs><g class="live" fill="#7f9ff0">{body}</g><g class="still" fill="#7f9ff0">{centred(first, 43)}</g></svg>
'''
save(ROOT / "assets", "cover-typing", typing, {"#7f9ff0": "#3558c0"})
