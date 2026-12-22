"""Draws the analytics cards (activity, languages, weekdays) from public GitHub data.

Only the standard library is used. On any error it exits before writing, so the old cards stay.
"""
import datetime as dt
import json
import os
import re
import urllib.request
from html import escape
from pathlib import Path

from theme import save

USER = "uychakriya"
OUT = Path(__file__).parents[1] / "assets"
FONT = "'Segoe UI','Helvetica Neue',Arial,sans-serif"
SURFACE, TITLE, TEXT, MUTED, GRID = "#141c3a", "#f3c677", "#c9d1ea", "#93a0c8", "#2c3761"
BLUE = "#3987e5"
# One fixed colour per language, checked for colour-blind separation on SURFACE.
COLORS = {"TypeScript": BLUE, "Java": "#d95926", "Swift": "#199e70", "Python": "#c98500", "Dart": "#d55181"}
OTHER = "#7c86a8"
LIGHT = {SURFACE: "#f6f8fe", TITLE: "#965a08", TEXT: "#36426b", MUTED: "#5a6791", GRID: "#cbd6ef"}


def fetch(url):
    headers = {"User-Agent": "profile-stats"}
    token = os.environ.get("GITHUB_TOKEN")
    if token and url.startswith("https://api.github.com/"):
        headers["Authorization"] = f"Bearer {token}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as r:
        return r.read().decode()


def text(x, y, s, size=15, fill=TEXT, anchor="start", weight=400):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{escape(str(s))}</text>'


def card(w, h, label, css, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
            f'aria-label="{escape(label)}" font-family="{FONT}"><style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>'
            f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="12" fill="{SURFACE}" stroke="{GRID}"/>{body}</svg>\n')


def nice_top(value):
    return next(s for e in range(9) for s in (5 * 10**e, 10 * 10**e, 20 * 10**e) if s >= value)


def activity(days, repos, joined):
    today = max(days)
    months = [((today.year * 12 + today.month - 1 - k) // 12, (today.year * 12 + today.month - 1 - k) % 12 + 1) for k in range(11, -1, -1)]
    values = [sum(n for d, n in days.items() if (d.year, d.month) == m) for m in months]
    total = sum(days.values())
    x0, x1, y0, y1 = 372, 800, 190, 72
    top = nice_top(max(values))
    pts = [(x0 + (x1 - x0) * i / 11, y0 - (y0 - y1) * v / top) for i, v in enumerate(values)]
    line = "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    body = text(28, 44, "Uy Chakriya", 20, TITLE, weight=600)
    for i, (n, label) in enumerate(((total, "contributions in the last year"), (sum(v > 0 for v in days.values()), "active days"),
                                    (repos, "public repositories"))):
        body += text(28, 86 + i * 34, n, 18, "#fff", weight=700) + text(66, 86 + i * 34, label)
    body += text(28, 190, f"Joined GitHub in {joined:%B %Y}", 15, MUTED)
    body += text(x1, 44, "Contributions per month", 13, MUTED, "end")
    for v in (0, top // 2, top) if top % 2 == 0 else (0, top):
        y = y0 - (y0 - y1) * v / top
        body += f'<path d="M{x0},{y:.1f}H{x1}" stroke="{GRID}"/>' + text(x1 + 10, y + 4, v, 12, MUTED)
    body += (f'<g class="reveal"><path d="{line}L{x1},{y0}L{x0},{y0}Z" fill="{BLUE}" opacity=".22"/>'
             f'<path d="{line}" fill="none" stroke="{BLUE}" stroke-width="2.5" stroke-linejoin="round"/>')
    peak = max(range(12), key=values.__getitem__)
    body += f'<circle cx="{pts[peak][0]:.1f}" cy="{pts[peak][1]:.1f}" r="4.5" fill="{BLUE}" stroke="{SURFACE}" stroke-width="2"/></g>'
    body += text(pts[peak][0], pts[peak][1] - 11, values[peak], 13, "#fff", "middle", 600)
    for i, (year, month) in enumerate(months):
        if i % 2 == 1:
            body += text(pts[i][0], y0 + 20, f"{dt.date(year, month, 1):%b}", 12, MUTED, "middle")
    css = ".reveal{animation:r 2.4s ease-out}@keyframes r{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}"
    label = f"{total} contributions in the last year. By month: " + ", ".join(f"{dt.date(y, m, 1):%b %Y} {v}" for (y, m), v in zip(months, values))
    return card(860, 230, label, css, body)


def languages(totals):
    total = sum(totals.values())
    shares = sorted(((n, totals[n] / total) for n in COLORS if n in totals), key=lambda s: -s[1])
    shares.append(("Other", 1 - sum(s for _, s in shares)))
    body, start, css = text(26, 42, "Top Languages by Code", 18, TITLE, weight=600), 0, ""
    ring = 0.0
    for i, (name, share) in enumerate(shares):
        color = COLORS.get(name, OTHER)
        size = max(share * 100 - .8, .3)
        body += (f'<circle class="a a{i}" cx="324" cy="132" r="54" fill="none" stroke="{color}" stroke-width="22" pathLength="100" '
                 f'stroke-dasharray="{size:.2f} 100" transform="rotate({ring*360-90:.2f} 324 132)"/>')
        css += f".a{i}{{animation-delay:{i*.18:.2f}s}}"
        ring += share
        y = 78 + i * 24
        body += f'<rect x="26" y="{y-11}" width="12" height="12" rx="3" fill="{color}"/>' + text(48, y, name) + text(218, y, f"{share*100:.1f}%", 14, "#fff", "end")
    css = ".a{animation:s 1.1s ease-out backwards}@keyframes s{from{stroke-dasharray:0 100;opacity:0}}" + css
    return card(424, 224, "Top languages by code: " + ", ".join(f"{n} {s*100:.1f}%" for n, s in shares), css, body)


def weekdays(days):
    names = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
    values = [sum(n for d, n in days.items() if d.weekday() == i) for i in range(7)]
    top, base, height = max(values), 182, 100
    body, css = text(26, 42, "Contributions by Weekday", 18, TITLE, weight=600), ""
    for i, (name, v) in enumerate(zip(names, values)):
        x, h = 34 + i * 53, height * v / top
        if v:
            r = min(4, h)
            body += (f'<path class="b b{i}" d="M{x},{base}V{base-h+r:.1f}q0,-{r:.1f} {r:.1f},-{r:.1f}h{30-2*r:.1f}q{r:.1f},0 {r:.1f},{r:.1f}V{base}Z" fill="{BLUE}"/>')
        css += f".b{i}{{animation-delay:{i*.1:.1f}s}}"
        body += text(x + 15, base - h - 8, v, 13, "#fff", "middle", 600) + text(x + 15, base + 20, name, 13, MUTED, "middle")
    body += f'<path d="M26,{base}H398" stroke="{GRID}"/>'
    css = f".b{{animation:g .9s ease-out backwards;transform-origin:0 {base}px}}@keyframes g{{from{{transform:scaleY(0)}}}}" + css
    return card(424, 224, "Contributions by weekday in the last year: " + ", ".join(f"{n} {v}" for n, v in zip(names, values)), css, body)


def main():
    user = json.loads(fetch(f"https://api.github.com/users/{USER}"))
    repos = [r for r in json.loads(fetch(f"https://api.github.com/users/{USER}/repos?per_page=100")) if not r["fork"]]
    totals = {}
    for r in repos:
        for lang, size in json.loads(fetch(r["languages_url"])).items():
            totals[lang] = totals.get(lang, 0) + size
    page = fetch(f"https://github.com/users/{USER}/contributions")
    dates = {}
    for tag in re.findall(r"<td[^>]*data-date[^>]*>", page):
        dates[re.search(r'id="([^"]+)"', tag).group(1)] = dt.date.fromisoformat(re.search(r'data-date="([^"]+)"', tag).group(1))
    days = dict.fromkeys(dates.values(), 0)
    for cell, count in re.findall(r'<tool-tip[^>]*for="([^"]+)"[^>]*>\s*([\d,]+) contributions? on', page):
        days[dates[cell]] = int(count.replace(",", ""))
    stated = re.search(r"([\d,]+)\s+contributions?\s+in the last year", page)
    if not totals or not stated or int(stated.group(1).replace(",", "")) != sum(days.values()) or not sum(days.values()):
        raise SystemExit("GitHub's page or data changed; keeping the existing cards")
    cards = {"activity": activity(days, len(repos), dt.date.fromisoformat(user["created_at"][:10])),
             "languages": languages(totals), "weekdays": weekdays(days)}
    for name, svg in cards.items():
        save(OUT, name, svg, LIGHT, (('fill="#fff"', 'fill="#1b2550"'),))


main()
