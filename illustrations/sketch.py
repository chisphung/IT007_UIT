"""A sheet of notebook paper to draw on: pencil lines that wobble a little, crayon fills, handwritten text.

Letters are drawn as outlines, so a figure looks the same in Obsidian, on the site and on a phone,
and needs no font. The wobble is seeded by the figure's name: the same script gives the same file.
"""
from __future__ import annotations

import math
import random
from functools import lru_cache
from pathlib import Path
from xml.sax.saxutils import escape

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

HERE = Path(__file__).parent
FONTS = {"hand": "PatrickHand-Regular.ttf", "mono": "IBMPlexMono-Medium.ttf"}
PAPER, RULE, EDGE = "#fffdf6", "#e3ecf5", "#e4d9c2"
INK, SOFT = "#22303f", "#5b6876"
BLUE, ORANGE, GREEN, YELLOW, PINK = "#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac"
RED, GRAY = "#d03b3b", "#8b96a3"
CRAYONS = (BLUE, ORANGE, GREEN, YELLOW, PINK)
Point = tuple[float, float]


@lru_cache(maxsize=None)
def _font(name: str):
    font = TTFont(HERE / "fonts" / FONTS[name])
    return font, font.getGlyphSet(), font.getBestCmap()


def _face(char: str, name: str) -> str:
    """Letters the handwriting lacks (arrows, ticks) come from the other font."""
    return name if ord(char) in _font(name)[2] else "mono"


def text_width(text: str, size: float, font: str = "hand") -> float:
    total = 0.0
    for char in text:
        _, glyphs, cmap = _font(_face(char, font))
        total += glyphs[cmap[ord(char)]].width
    return total * size / 1000


def _closed_curve(points: list[Point]) -> str:
    """A soft outline through every point (Catmull-Rom, written as Bezier curves)."""
    n, d = len(points), f"M{points[0][0]:.1f} {points[0][1]:.1f}"
    for i in range(n):
        before, a, b, after = (points[(i + k) % n] for k in (-1, 0, 1, 2))
        d += (f"C{a[0] + (b[0] - before[0]) / 6:.1f} {a[1] + (b[1] - before[1]) / 6:.1f} "
              f"{b[0] - (after[0] - a[0]) / 6:.1f} {b[1] - (after[1] - a[1]) / 6:.1f} {b[0]:.1f} {b[1]:.1f}")
    return d + "Z"


class Sheet:
    def __init__(self, name: str, width: int, height: int, title: str, ruled: bool = True):
        self.name, self.width, self.height, self.title = name, width, height, title
        self._rng = random.Random(name)
        self._glyphs: dict[str, tuple[str, str]] = {}
        self._parts: list[str] = []
        self._ruled = ruled
        self.written: list[tuple[float, float, float, float, str]] = []

    # ---- lines --------------------------------------------------------------------------------

    def _shake(self, amount: float) -> float:
        return self._rng.uniform(-amount, amount)

    def _stroke(self, a: Point, b: Point, wobble: float) -> str:
        """One pencil stroke from a to b: a very flat curve, a little off at both ends."""
        length = math.dist(a, b) or 1
        off = min(wobble, length / 40)
        nx, ny = (a[1] - b[1]) / length, (b[0] - a[0]) / length
        points = [(a[0] + self._shake(off / 2), a[1] + self._shake(off / 2))]
        for at in (0.33, 0.67):
            d = self._shake(off)
            points.append((a[0] + (b[0] - a[0]) * at + nx * d, a[1] + (b[1] - a[1]) * at + ny * d))
        points.append((b[0] + self._shake(off / 2), b[1] + self._shake(off / 2)))
        p = [f"{x:.1f} {y:.1f}" for x, y in points]
        return f"M{p[0]}C{p[1]} {p[2]} {p[3]}"

    def path(self, d: str, color: str = INK, width: float = 2.2, dash: str = "", fill: str = "none", opacity: float = 1) -> None:
        extra = (f' stroke-dasharray="{dash}"' if dash else "") + (f' opacity="{opacity}"' if opacity < 1 else "")
        self._parts.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')

    def line(self, *points: Point, color: str = INK, width: float = 2.2, dash: str = "", wobble: float = 1.6) -> None:
        self.path("".join(self._stroke(a, b, wobble) for a, b in zip(points, points[1:])), color, width, dash)

    def arrow(self, *points: Point, color: str = INK, width: float = 2.2, dash: str = "", head: float = 11, both: bool = False) -> None:
        self.line(*points, color=color, width=width, dash=dash)
        self._head(points[-2], points[-1], color, width, head)
        if both:
            self._head(points[1], points[0], color, width, head)

    def curve(self, a: Point, b: Point, bend: float, color: str = INK, width: float = 2.2, dash: str = "", head: float = 11) -> None:
        """An arrow that bows sideways by `bend`; a positive bend goes to the left of the way."""
        length = math.dist(a, b)
        nx, ny = (b[1] - a[1]) / length, (a[0] - b[0]) / length
        mid = ((a[0] + b[0]) / 2 + nx * bend * 2, (a[1] + b[1]) / 2 + ny * bend * 2)
        self.path(f"M{a[0]:.1f} {a[1]:.1f}Q{mid[0]:.1f} {mid[1]:.1f} {b[0]:.1f} {b[1]:.1f}", color, width, dash)
        if head:
            self._head(mid, b, color, width, head)

    def _head(self, a: Point, b: Point, color: str, width: float, size: float) -> None:
        angle = math.atan2(b[1] - a[1], b[0] - a[0])
        ends = [(b[0] - size * math.cos(angle + s), b[1] - size * math.sin(angle + s)) for s in (0.45, -0.45)]
        self.path(f"M{ends[0][0]:.1f} {ends[0][1]:.1f}L{b[0]:.1f} {b[1]:.1f}L{ends[1][0]:.1f} {ends[1][1]:.1f}", color, width)

    # ---- shapes -------------------------------------------------------------------------------

    def _crayon(self, x: float, y: float, w: float, h: float, color: str, gap: float, clip: str = "") -> None:
        """Slanted crayon strokes over a pale wash, inside the box."""
        self._parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{color}" stroke="none" opacity=".16"{clip}/>')
        strokes, c = [], gap / 2
        while c < w + h:
            a = (x + min(c, w), y + max(0.0, c - w))
            b = (x + max(0.0, c - h), y + min(c, h))
            if math.dist(a, b) > 5:
                strokes.append(self._stroke(a, b, 1.4))
            c += gap * self._rng.uniform(0.85, 1.15)
        self._parts.append(f'<path d="{"".join(strokes)}" fill="none" stroke="{color}" stroke-width="{gap * .42:.1f}" opacity=".3"{clip}/>')

    def box(self, x: float, y: float, w: float, h: float, crayon: str = "", color: str = INK, width: float = 2.2, dash: str = "", gap: float = 8, plain: str = "") -> None:
        if plain:
            self._parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{plain}" stroke="none"/>')
        if crayon:
            self._crayon(x, y, w, h, crayon, gap)
        corners = ((x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y))
        self.line(*corners, color=color, width=width, dash=dash, wobble=1.3)

    def circle(self, cx: float, cy: float, r: float, crayon: str = "", color: str = INK, width: float = 2.2, plain: str = PAPER) -> None:
        self._parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{plain}" stroke="none"/>')
        if crayon:
            key = f"c{len(self._parts)}"
            self._parts.append(f'<clipPath id="{key}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r - 1}"/></clipPath>')
            self._crayon(cx - r, cy - r, 2 * r, 2 * r, crayon, 7, f' clip-path="url(#{key})"')
        turn, points = self._rng.uniform(0, 6), []
        for i in range(9):
            angle, radius = turn + i * math.tau / 8, r + self._shake(r * 0.025)
            points.append((cx + radius * math.cos(angle), cy + radius * math.sin(angle)))
        k, d = 0.265, f"M{points[0][0]:.1f} {points[0][1]:.1f}"
        for i, (a, b) in enumerate(zip(points, points[1:])):
            t0, t1 = turn + i * math.tau / 8, turn + (i + 1) * math.tau / 8
            d += (f"C{a[0] - k * r * math.sin(t0):.1f} {a[1] + k * r * math.cos(t0):.1f} "
                  f"{b[0] + k * r * math.sin(t1):.1f} {b[1] - k * r * math.cos(t1):.1f} {b[0]:.1f} {b[1]:.1f}")
        self.path(d, color, width)

    def shape(self, points: list[Point], crayon: str = "", color: str = INK, width: float = 2.2, plain: str = "", smooth: bool = False, gap: float = 8) -> None:
        """Any closed outline, coloured in like a box; `smooth` rounds it into a curve through the points."""
        d = _closed_curve(points) if smooth else "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points) + "Z"
        if plain:
            self._parts.append(f'<path d="{d}" fill="{plain}" stroke="none"/>')
        if crayon:
            left, top = min(x for x, _ in points), min(y for _, y in points)
            wide, high = max(x for x, _ in points) - left, max(y for _, y in points) - top
            key = f"c{len(self._parts)}"
            self._parts.append(f'<clipPath id="{key}"><path d="{d}"/></clipPath>')
            self._crayon(left, top, wide, high, crayon, gap, f' clip-path="url(#{key})"')
        if smooth:
            self.path(d, color, width)
        else:
            self.line(*points, points[0], color=color, width=width, wobble=1.3)

    def dot(self, x: float, y: float, r: float = 5, color: str = INK) -> None:
        self._parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}" stroke="{PAPER}" stroke-width="2"/>')

    # ---- letters ------------------------------------------------------------------------------

    def _glyph(self, char: str, font: str) -> tuple[str, float]:
        _, glyphs, cmap = _font(font)
        name = cmap[ord(char)]
        key = f"{font[0]}{ord(char):x}"
        if key not in self._glyphs:
            pen = SVGPathPen(glyphs, ntos=lambda v: str(round(v)))
            glyphs[name].draw(TransformPen(pen, (1, 0, 0, -1, 0, 0)))
            self._glyphs[key] = (key, pen.getCommands())
        return key, glyphs[name].width

    def text(self, x: float, y: float, text: str, size: float = 23, color: str = INK, anchor: str = "middle", font: str = "hand", bold: bool = False, halo: bool = False) -> None:
        x -= text_width(text, size, font) * {"start": 0, "middle": 0.5, "end": 1}[anchor]
        self.written.append((x, y - size * 0.8, x + text_width(text, size, font), y + size * 0.25, text))
        uses, at = [], 0.0
        for char in text:
            key, advance = self._glyph(char, _face(char, font))
            if self._glyphs[key][1]:
                uses.append(f'<use href="#{key}" x="{round(at)}"/>')
            at += advance
        weight = f' stroke="{color}" stroke-width="{1000 * .045:.0f}"' if bold else ' stroke="none"'
        place = f'transform="translate({x:.1f} {y:.1f}) scale({size / 1000:.4g})"'
        if halo:
            self._parts.append(f'<g {place} fill="{PAPER}" stroke="{PAPER}" stroke-width="{7000 / size:.0f}" stroke-linejoin="round">{"".join(uses)}</g>')
        self._parts.append(f'<g {place} fill="{color}"{weight}>{"".join(uses)}</g>')

    def lines(self, x: float, y: float, rows: list[str] | tuple[str, ...], size: float = 23, gap: float = 1.2, **style) -> None:
        for i, row in enumerate(rows):
            self.text(x, y + i * size * gap, row, size, **style)

    # ---- the file -----------------------------------------------------------------------------

    def svg(self) -> str:
        w, h = self.width, self.height
        rules = "".join(f"M{x} 2V{h - 2}" for x in range(24, w, 24)) + "".join(f"M2 {y}H{w - 2}" for y in range(24, h, 24))
        defs = "".join(f'<path id="{key}" d="{d}"/>' for key, d in self._glyphs.values() if d)
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
            f'stroke-linecap="round" stroke-linejoin="round"><title>{escape(self.title)}</title><defs>{defs}</defs>'
            f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="10" fill="{PAPER}" stroke="{EDGE}" stroke-width="2"/>'
            + (f'<path d="{rules}" fill="none" stroke="{RULE}" stroke-width="1"/>' if self._ruled else "")
            + "".join(self._parts) + "</svg>\n"
        )
