"""Draws the animated assets/banner.svg. Run: python3 scripts/banner.py"""
import math
from pathlib import Path

ROOT = Path(__file__).parents[1]
W, H, WATER = 1200, 430, 318
FONT = "'Segoe UI','Helvetica Neue',Arial,sans-serif"
INK = "#0b1430"


def tower(cx, base, w, h):
    """Lotus-bud temple tower: tiers that narrow towards a thin finial."""
    left, right = [], []
    tiers = 7
    for i in range(tiers):
        t = i / tiers
        half = w / 2 * math.cos(t * math.pi / 2) ** 0.75
        y0, y1 = base - h * 0.88 * t, base - h * 0.88 * (i + 1) / tiers
        left += [(cx - half, y0), (cx - half * 0.93, y1)]
        right += [(cx + half, y0), (cx + half * 0.93, y1)]
    pts = left + [(cx - 1, base - h * 0.9), (cx, base - h), (cx + 1, base - h * 0.9)] + right[::-1]
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z"


def temple(cx, base):
    parts = [tower(cx, base - 26, 46, 104), tower(cx - 66, base - 20, 34, 70), tower(cx + 66, base - 20, 34, 70),
             tower(cx - 124, base - 10, 28, 52), tower(cx + 124, base - 10, 28, 52)]
    for half, top in ((190, 12), (146, 22), (88, 32)):
        parts.append(f"M{cx-half},{base} V{base-top} H{cx+half} V{base}Z")
    return "".join(parts)


def palm(x, base, h, r, lean, seconds):
    """Sugar palm that sways from its base, with a crown that rustles a little more."""
    tx, ty = x + lean, base - h
    trunk = (f'<path d="M{x-5},{base+8} Q{x-2+lean*.3:.1f},{base-h*.5:.1f} {tx-3},{ty} L{tx+3},{ty} '
             f'Q{x+3+lean*.3:.1f},{base-h*.5:.1f} {x+6},{base+8}Z"/>')
    leaves, stems = "", ""
    for k in range(13):
        a = math.radians(-215 + k * 250 / 12)
        length = r * (1 if k % 2 else 0.84)
        px, py = tx + math.cos(a) * length * .42, ty + math.sin(a) * length * .42
        stems += f"M{tx},{ty}L{px:.1f},{py:.1f}"
        for j in range(-4, 5):
            b = a + j * 0.2
            ln = length * (.62 - abs(j) * .045)
            leaves += "M" + "L".join(f"{px+math.cos(q)*m:.1f},{py+math.sin(q)*m:.1f}" for q, m in (
                (b, 0), (b - .07, ln * .7), (b, ln), (b + .07, ln * .7))) + "Z"
    return (f'<g class="sway" style="transform-origin:{x}px {base}px;animation-duration:{seconds}s">{trunk}'
            f'<g class="crown" style="transform-origin:{tx}px {ty}px;animation-duration:{seconds*.62:.1f}s">'
            f'<path d="{leaves}"/><path d="{stems}" stroke="{INK}" stroke-width="2.5"/></g></g>')


ripples = "".join(
    f'<rect class="rip" style="animation-delay:-{i*.7:.1f}s;transform-origin:600px {y}px" x="{600-w/2+dx}" y="{y}" width="{w}" height="2.5" rx="1.2" opacity="{o}"/>'
    for i, (y, w, dx, o) in enumerate(((326, 150, 0, .75), (336, 104, 10, .6), (347, 128, -12, .5), (359, 78, 8, .42), (372, 96, -4, .32), (386, 54, 6, .24))))
stars = "".join(f'<circle class="star" style="animation-delay:-{i*.9:.1f}s" cx="{x}" cy="{y}" r="{r}"/>' for i, (x, y, r) in enumerate((
    (232, 34, 1.5), (290, 72, 1.3), (352, 112, 1.1), (376, 38, 1.4), (470, 26, 1.1), (610, 22, 1.2), (742, 30, 1.3), (838, 66, 1.5), (884, 30, 1.1), (912, 108, 1.3), (968, 58, 1.4))))
birds = "".join(f'<path transform="translate({x} {y}) scale({s})" d="M0,0Q6,-7 12,0Q18,-7 24,0"/>' for x, y, s in ((0, 0, 1), (34, 13, .8), (-26, 17, .75), (62, 27, .65)))

banner = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Hi, I'm Chakriya. Software developer in Phnom Penh.">
<style>
.boat{{animation:drift 14s ease-in-out infinite alternate}}.bob{{animation:bob 3.6s ease-in-out infinite alternate;transform-origin:792px 366px}}
.sway{{animation:sway 7s ease-in-out infinite alternate}}.crown{{animation:rustle 4s ease-in-out infinite alternate}}
.star{{animation:twinkle 4.5s ease-in-out infinite}}.rip{{animation:ripple 4.2s ease-in-out infinite}}
.halo{{animation:glow 7s ease-in-out infinite alternate;transform-origin:600px 250px}}.birds{{animation:fly 38s linear infinite}}
@keyframes drift{{from{{transform:translateX(-50px)}}to{{transform:translateX(60px)}}}}
@keyframes bob{{from{{transform:translateY(-1.5px) rotate(-1.3deg)}}to{{transform:translateY(2.5px) rotate(1.3deg)}}}}
@keyframes sway{{from{{transform:rotate(-.9deg)}}to{{transform:rotate(1.1deg)}}}}
@keyframes rustle{{from{{transform:rotate(-2deg)}}to{{transform:rotate(2deg)}}}}
@keyframes twinkle{{50%{{opacity:.15}}}}
@keyframes ripple{{50%{{transform:scaleX(.68)}}}}
@keyframes glow{{from{{transform:scale(.93)}}to{{transform:scale(1.1)}}}}
@keyframes fly{{from{{transform:translate(-120px,20px)}}to{{transform:translate(1320px,-24px)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14204a"/><stop offset=".42" stop-color="#3b4a86"/><stop offset=".74" stop-color="#c77f86"/><stop offset="1" stop-color="#f9c48a"/></linearGradient>
<linearGradient id="river" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d58f88"/><stop offset=".4" stop-color="#5a568c"/><stop offset="1" stop-color="#17224c"/></linearGradient>
<radialGradient id="halo"><stop offset="0" stop-color="#ffe9bd" stop-opacity=".75"/><stop offset="1" stop-color="#ffe9bd" stop-opacity="0"/></radialGradient>
<clipPath id="frame"><rect width="{W}" height="{H}" rx="16"/></clipPath>
</defs>
<g clip-path="url(#frame)">
<rect width="{W}" height="{WATER}" fill="url(#sky)"/><g fill="#fff" opacity=".75">{stars}</g>
<circle class="halo" cx="600" cy="250" r="170" fill="url(#halo)"/><circle cx="600" cy="250" r="52" fill="#ffe7b5"/>
<g class="birds" fill="none" stroke="#2a2857" stroke-width="2" stroke-linecap="round"><g transform="translate(0 190)">{birds}</g></g>
<path fill="#8a6590" opacity=".75" d="M0,{WATER} V268 C130,232 230,262 340,274 C450,288 500,270 600,282 C720,294 800,250 930,256 C1050,262 1120,238 1200,250 V{WATER}Z"/>
<path fill="#4a3f74" d="{temple(600, WATER)}"/>
<path fill="#33305f" d="M0,{WATER} V292 Q60,276 120,290 T250,296 T370,305 L420,{WATER} H780 L835,304 Q900,290 960,298 T1090,288 T1200,284 V{WATER}Z"/>
<rect y="{WATER}" width="{W}" height="{H-WATER}" fill="url(#river)"/><g fill="#ffe3b0">{ripples}</g>
<g class="boat"><g class="bob" fill="{INK}"><path d="M728,357 Q790,374 856,355 Q838,376 792,376 Q748,376 728,357Z"/><path d="M820,361 l3,-20 q5,-6 9,0 l3,18z"/><circle cx="828" cy="335" r="4.5"/><path d="M816,340 L828,328 L840,340Z"/><path d="M834,346 L862,382" stroke="{INK}" stroke-width="2"/></g></g>
<g fill="{INK}">{palm(108, 412, 246, 82, 14, 7)}{palm(212, 420, 156, 58, -8, 5.6)}{palm(1094, 412, 262, 84, -14, 7.8)}{palm(990, 420, 142, 54, 8, 5.2)}
<path d="M0,{H} V384 Q90,372 190,396 T420,{H}Z M{W},{H} V380 Q1110,370 1010,396 T780,{H}Z"/></g>
<text x="600" y="92" text-anchor="middle" font-family="{FONT}" font-size="50" font-weight="700" fill="#fff">Hi, I'm Chakriya</text>
<text x="600" y="132" text-anchor="middle" font-family="{FONT}" font-size="24" fill="#f3e4ea">Software developer in Phnom Penh</text>
</g></svg>
'''
(ROOT / "assets/banner.svg").write_text(banner)
