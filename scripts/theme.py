"""Turns each dark image into its light-mode twin. The README shows the one that fits the visitor's GitHub theme."""
import re

# Daytime sky and clouds, shared by the cover and the desk picture.
DAY = {"#101a40": "#9ccbfa", "#3a4480": "#cfe5fd", "#a26f8c": "#fde0cb", "#1a2148": "#a9bde4", "#0e1430": "#8fa5d3"}
CLOUD_CSS = ".cloud{animation:drift 14s ease-in-out infinite alternate}@keyframes drift{from{transform:translateX(-14px)}to{transform:translateX(20px)}}"


def cloud(x, y, scale=1, delay=0):
    return (f'<g transform="translate({x} {y}) scale({scale})"><path class="cloud" style="animation-delay:-{delay}s" fill="#fff" opacity=".85" '
            'd="M14,34a12,12 0 0 1 1,-24a19,19 0 0 1 36,-3a14,14 0 0 1 23,8a10,10 0 0 1 0,19z"/></g>')


def light(svg, colours, swaps=()):
    """Apply exact text swaps first, then replace every colour in one pass."""
    for old, new in swaps:
        if old not in svg:
            raise ValueError(f"light theme: {old[:60]!r} is no longer in the image")
        svg = svg.replace(old, new)
    return re.sub(r"#[0-9a-fA-F]{6}\b", lambda m: colours.get(m[0], m[0]), svg)


def save(folder, name, svg, colours, swaps=()):
    twin = light(svg, colours, swaps)  # built first, so an error leaves both files alone
    (folder / f"{name}.svg").write_text(svg)
    (folder / f"{name}-light.svg").write_text(twin)
