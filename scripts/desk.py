"""Draws assets/desk.svg: an animated anime-style scene of Chakriya coding at night. Run: python3 scripts/desk.py"""
import math
import random
from pathlib import Path

from theme import CLOUD_CSS, DAY, cloud, save

rnd = random.Random(12)
W, H = 420, 580
skyline, lights = "", ""
x = 40
for i, (w, h) in enumerate(((46, 92), (34, 150), (52, 74), (30, 196), (56, 116), (40, 168), (48, 88), (40, 132))):
    top = 330 - h
    skyline += f'<rect x="{x}" y="{top}" width="{w}" height="{h}"/>'
    for wy in range(top + 12, 322, 17):
        for wx in range(x + 7, x + w - 8, 12):
            if rnd.random() < .42:
                cls = f' class="tw" style="animation-delay:-{rnd.uniform(0, 9):.1f}s"' if rnd.random() < .4 else ""
                lights += f'<rect{cls} x="{wx}" y="{wy}" width="5" height="7"/>'
    x += w
rain = "".join(f'<path class="rain" style="animation-delay:-{rnd.uniform(0, 1.6):.2f}s;animation-duration:{rnd.uniform(1.1, 1.7):.2f}s" d="M{rnd.randint(44, 395)},30l-3,20"/>' for _ in range(26))
code = ""
for i, (ind, a, b, c) in enumerate(((0, 18, 24, "#e8956f"), (7, 28, 16, "#7fb4f0"), (14, 16, 32, "#8fd0b5"), (14, 34, 14, "#7fb4f0"), (7, 14, 22, "#d9a6e0"), (7, 30, 18, "#8fd0b5"), (0, 10, 0, "#e8956f"))):
    y = 402 + i * 9
    code += (f'<g class="ln" style="transform-origin:{26+ind}px {y}px;animation-delay:{i*.9:.1f}s"><rect x="{26+ind}" y="{y}" width="{a}" height="3.5" rx="1.7" fill="{c}"/>'
             + (f'<rect x="{30+ind+a}" y="{y}" width="{b}" height="3.5" rx="1.7" fill="#c9d3f2" opacity=".7"/>' if b else "") + "</g>")

# braid that follows the hairline over the crown: overlapping strands along an arc
braid = ""
for i in range(13):
    t = math.radians(198 + i * 11.6)
    bx, by = 212 + 59 * math.cos(t), 290 + 66 * math.sin(t)
    turn = math.degrees(t) + 90
    braid += (f'<g transform="translate({bx:.1f} {by:.1f}) rotate({turn:.1f})"><path d="M-10,-1Q-3,-11 9,-7Q6,2 -4,4Z" fill="#2b2233" stroke="#120d19" stroke-width="1"/>'
              f'<path d="M-9,1Q-2,10 9,6Q6,-2 -4,-3Z" fill="#231b2b" stroke="#120d19" stroke-width="1"/><path d="M-4,-5Q1,-8 5,-6" fill="none" stroke="#6a5a7c" stroke-width="1.3" stroke-linecap="round"/></g>')


def eye(x, flip):
    """Large anime eye; flip mirrors the lash wing."""
    return (f'<g transform="translate({x} 306) scale({flip} 1)"><g class="eye"><path d="M-13,1Q-9,-11 2,-11Q12,-10 13,1Q10,11 0,11Q-10,11 -13,1Z" fill="#fff"/>'
            f'<ellipse cx="0" cy="0" rx="8.600" ry="10.500" fill="#3a2119"/><ellipse cx="0" cy="4" rx="6" ry="5.500" fill="#7d4a33"/><ellipse cx="0" cy="0" rx="3.800" ry="5" fill="#170c0a"/>'
            f'<circle cx="{-3*flip}" cy="-4.500" r="2.900" fill="#fff"/><circle cx="{3*flip}" cy="4.500" r="1.500" fill="#fff" opacity=".85"/>'
            f'<path d="M-15,1Q-11,-13 2,-13Q12,-12 14,-1Q9,-9 1,-9.500Q-8,-9 -11,0Z" fill="#1c1320"/></g></g>')


svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="-3.7 0 {W + 7.4} {H}" width="{W + 7.4}" height="{H}" role="img" aria-label="Anime-style illustration of Chakriya smiling behind her laptop, by a window on a rainy night, with a cat on the windowsill">
<style>
.rain{{animation:fall 1.4s linear infinite}}.tw{{animation:tw 9s ease-in-out infinite}}.ln{{animation:type 10s steps(14) infinite backwards}}
.lamp{{animation:lamp 5s ease-in-out infinite alternate}}.screen{{animation:lamp 3.4s ease-in-out infinite alternate}}
.steam{{animation:steam 3.6s ease-out infinite}}.tail{{animation:tail 2.8s ease-in-out infinite alternate;transform-origin:92px 322px}}
.head{{animation:nod 4.5s ease-in-out infinite alternate;transform-origin:212px 372px}}.leaf{{animation:tail 6s ease-in-out infinite alternate;transform-origin:362px 408px}}
.eye{{animation:blink 5s infinite;transform-origin:0 3px}}.body{{animation:breathe 3.4s ease-in-out infinite alternate}}.al{{animation:tap .5s ease-in-out infinite alternate}}.ar{{animation:tap .42s ease-in-out infinite alternate-reverse}}
@keyframes blink{{0%,93%,100%{{transform:scaleY(1)}}96.5%{{transform:scaleY(.08)}}}}
@keyframes breathe{{to{{transform:translateY(1.6px)}}}}
@keyframes fall{{from{{transform:translate(0,-20px)}}to{{transform:translate(-44px,300px)}}}}
@keyframes tw{{0%,55%,100%{{opacity:1}}65%,85%{{opacity:.1}}}}
@keyframes type{{0%{{transform:scaleX(0)}}14%,92%{{transform:scaleX(1)}}100%{{transform:scaleX(1);opacity:0}}}}
@keyframes lamp{{from{{opacity:.75}}to{{opacity:1}}}}
@keyframes steam{{0%{{transform:translateY(5px);opacity:0}}40%{{opacity:.7}}100%{{transform:translateY(-13px);opacity:0}}}}
@keyframes tail{{from{{transform:rotate(-7deg)}}to{{transform:rotate(7deg)}}}}
@keyframes nod{{from{{transform:rotate(-1.4deg)}}to{{transform:rotate(1.6deg) translateY(1px)}}}}
@keyframes tap{{to{{transform:translateY(-2px)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<defs>
<linearGradient id="n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#101a40"/><stop offset=".6" stop-color="#3a4480"/><stop offset="1" stop-color="#a26f8c"/></linearGradient>
<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a2145"/><stop offset="1" stop-color="#232a55"/></linearGradient>
<radialGradient id="warm"><stop offset="0" stop-color="#ffcf87" stop-opacity=".6"/><stop offset="1" stop-color="#ffcf87" stop-opacity="0"/></radialGradient>
<radialGradient id="cool"><stop offset="0" stop-color="#8db8ff" stop-opacity=".45"/><stop offset="1" stop-color="#8db8ff" stop-opacity="0"/></radialGradient>
<clipPath id="r"><rect width="{W}" height="{H}" rx="14"/></clipPath><clipPath id="w"><rect x="40" y="36" width="340" height="294"/></clipPath>
</defs>
<g clip-path="url(#r)"><rect width="{W}" height="{H}" fill="url(#wall)"/>
<g clip-path="url(#w)"><rect x="40" y="36" width="340" height="294" fill="url(#n)"/><circle cx="312" cy="92" r="21" fill="#ffe7b5"/><circle cx="304" cy="87" r="19" fill="#1d2850"/>
<g fill="#1a2148">{skyline}</g><g fill="#f6c983">{lights}</g><g stroke="#c5d3ff" stroke-width="1.2" opacity=".45">{rain}</g></g>
<path d="M40,36H380V330H40ZM210,36V330M40,150H380" fill="none" stroke="#0e1430" stroke-width="8"/><rect x="26" y="328" width="368" height="11" rx="3" fill="#0e1430"/>
<g transform="translate(236 0)" fill="#090d22"><g class="tail"><path d="M92,324q-26,2 -27,-17" fill="none" stroke="#090d22" stroke-width="6" stroke-linecap="round"/></g><path d="M86,328q-2,-34 18,-40q22,6 19,40z"/><circle cx="106" cy="282" r="13"/><path d="M95,276l1,-16 10,9zM117,276l-1,-16 -10,9z"/><g fill="#f6c983"><circle cx="101" cy="281" r="1.800"/><circle cx="111" cy="281" r="1.800"/></g></g>
<circle class="lamp" cx="392" cy="430" r="118" fill="url(#warm)"/><ellipse class="screen" cx="190" cy="420" rx="170" ry="110" fill="url(#cool)"/>
<rect x="12" y="386" width="100" height="84" rx="6" fill="#090d22"/><rect x="18" y="392" width="88" height="72" rx="3" fill="#1b2756"/>{code}<path d="M54,470h16l4,34h-24z" fill="#090d22"/>
<path d="M392,504V430" stroke="#090d22" stroke-width="5"/><path d="M364,434L378,398H406L420,434Z" fill="#ffd08a"/>
<g class="head"><path d="M146,300Q138,214 212,212Q286,214 280,300Q281,352 292,388Q270,408 246,398L176,398Q150,410 132,390Q145,352 146,300Z" fill="#1c1522"/></g>
<g class="body">
<path d="M104,520Q100,428 150,406Q180,392 212,392Q246,392 276,406Q324,428 320,520Z" fill="#a3a9b8"/>
<path d="M194,356H232V398Q213,416 194,398Z" fill="#dda683"/><path d="M194,356H232V368Q213,384 194,368Z" fill="#bf8666"/>
<path d="M180,398Q212,432 246,398L252,520H172Z" fill="#8792ad"/><g stroke="#f4f5fa" stroke-width="5" fill="none"><path d="M178,432Q212,444 249,432M176,446Q212,458 250,446M175,460Q212,472 251,460M174,474Q212,486 252,474"/></g>
<path d="M184,394Q213,428 242,394" fill="none" stroke="#f7f8fc" stroke-width="8"/>
<path d="M190,394Q198,430 213,441Q228,430 236,394" fill="none" stroke="#dfe4f0" stroke-width="1.600"/><circle cx="213" cy="447" r="5.500" fill="#a9c0cc" stroke="#eef2f8" stroke-width="1.500"/>
<path d="M182,392Q150,398 140,416Q160,436 176,520H190Q188,440 182,392ZM244,392Q276,398 286,416Q266,436 250,520H236Q238,440 244,392Z" fill="#b9bfcc"/>
<path d="M182,396Q189,440 190,520M244,396Q237,440 236,520" fill="none" stroke="#8b7fc4" stroke-width="5"/>
<path d="M176,410q-5,26 -1,50M250,410q5,26 1,50" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/>
<path d="M136,520Q130,478 140,452M288,520Q294,478 284,452" fill="none" stroke="#868da0" stroke-width="2.500" stroke-linecap="round"/>
</g>
<g class="head">
<path d="M159,292Q157,236 212,234Q267,236 265,292Q265,334 243,352Q226,366 212,366Q198,366 181,352Q159,334 159,292Z" fill="#efbd9a"/>
<g fill="#ec8878" opacity=".42"><ellipse cx="177" cy="326" rx="12" ry="7"/><ellipse cx="247" cy="326" rx="12" ry="7"/></g>
{eye(186, 1)}{eye(238, -1)}
<path d="M171,286Q183,278 198,284M226,284Q241,278 253,286" fill="none" stroke="#33242c" stroke-width="3.200" stroke-linecap="round"/>
<path d="M208,325Q212,328.500 216,325" fill="none" stroke="#c07f60" stroke-width="2.200" stroke-linecap="round"/>
<path d="M195,338Q203,339 212,341Q221,339 229,338Q223,350 212,350Q201,350 195,338Z" fill="#d9695f"/><path d="M192,336.500Q202,342 212,342Q222,342 232,336.500" fill="none" stroke="#8f3a38" stroke-width="2" stroke-linecap="round"/>
<path d="M212,226Q158,228 151,296Q147,350 134,388Q152,402 172,392Q168,356 163,326Q160,300 168,280Q184,266 204,246Q230,268 256,276Q264,300 261,326Q257,360 254,392Q276,402 290,386Q279,350 275,296Q268,228 212,226Z" fill="#231a2a"/>
<path d="M204,246Q194,266 178,274M206,247Q222,264 240,268" fill="none" stroke="#231a2a" stroke-width="2.200" stroke-linecap="round"/>
<path d="M153,318Q152,352 145,380M271,318Q274,352 280,378M160,340Q162,366 160,386" fill="none" stroke="#54456a" stroke-width="2.200" stroke-linecap="round" opacity=".8"/>
{braid}
</g>
<rect y="498" width="{W}" height="16" fill="#76505f"/><rect y="514" width="{W}" height="{H-514}" fill="#5b3d4e"/><path d="M0,548H{W}" stroke="#4c3242" stroke-width="2"/>
<rect x="374" y="502" width="38" height="7" rx="3.500" fill="#090d22"/>
<g class="al"><path d="M112,506Q126,488 150,497" fill="none" stroke="#a3a9b8" stroke-width="24" stroke-linecap="round"/><ellipse cx="160" cy="499" rx="11" ry="8" fill="#efbd9a"/></g><g class="ar"><path d="M312,506Q298,488 274,497" fill="none" stroke="#a3a9b8" stroke-width="24" stroke-linecap="round"/><ellipse cx="264" cy="499" rx="11" ry="8" fill="#efbd9a"/></g>
<path d="M146,462q0,-7 7,-7h118q7,0 7,7l5,66h-142z" fill="#39437a"/><path d="M134,526h156v5q0,5 -6,5h-144q-6,0 -6,-5z" fill="#222a55"/><path d="M203,484l-10,9 10,9M221,484l10,9 -10,9M215,481l-6,24" fill="none" stroke="#f3c677" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
<g fill="none" stroke="#dfe5fb" stroke-width="2" stroke-linecap="round"><path class="steam" d="M338,494q-5,-6 0,-12t0,-12"/><path class="steam" style="animation-delay:-1.8s" d="M346,494q5,-6 0,-12t0,-12"/></g><path d="M330,500h24v24q0,4 -4,4h-16q-4,0 -4,-4z" fill="#e5735d"/><path d="M354,506q10,0 10,7t-10,7" fill="none" stroke="#e5735d" stroke-width="4"/>
<g transform="translate(-322 104)"><g class="leaf" fill="#3f7a6b"><path d="M362,410q-24,-12 -20,-38q20,9 20,38zM362,410q24,-12 20,-38q-20,9 -20,38zM362,410q-11,-26 0,-48q11,22 0,48z"/></g></g><path d="M24,510h32l-4,24h-24z" fill="#c9785f"/>
</g></svg>
'''
save(Path(__file__).parents[1] / "assets", "desk", svg, {
    **DAY, "#1a2145": "#edf2fc", "#232a55": "#dfe8f8", "#76505f": "#dcb793", "#5b3d4e": "#cb9f7a", "#4c3242": "#b48660", "#dfe5fb": "#8a97bd",
}, (("<style>", "<style>" + CLOUD_CSS), ("on a rainy night", "on a sunny day"), (rain, ""),  # no rain by day
    ('fill="#ffe7b5"/><circle cx="304" cy="87" r="19" fill="#1d2850"/>', 'fill="#ffc94d"/>' + cloud(304, 92, .7, 5) + cloud(74, 70, .9)),
    ('<g fill="#f6c983">' + lights, '<g fill="#f3f7ff">' + lights),
    ('stop-color="#ffcf87" stop-opacity=".6"', 'stop-color="#ffcf87" stop-opacity=".45"')))
