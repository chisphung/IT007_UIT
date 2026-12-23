"""Small drawings for the IELTS pages: the four skills, speech bubbles, tiny charts. Each is centred on (x, y)."""
from __future__ import annotations

import math
from typing import Callable

from sketch import BLUE, GRAY, GREEN, INK, ORANGE, PAPER, PINK, SOFT, YELLOW, Sheet

from .parts import number

Point = tuple[float, float]


def turned(points: list[Point], x: float, y: float, angle: float) -> list[Point]:
    """The points, given around (0, 0), turned by `angle` degrees and moved to (x, y)."""
    c, d = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    return [(x + a * c - b * d, y + a * d + b * c) for a, b in points]


def headphones(s: Sheet, x: float, y: float, r: float = 34, crayon: str = BLUE) -> None:
    s.path(f"M{x - r:.1f} {y + r * .3:.1f}C{x - r:.1f} {y - r * 1.1:.1f} {x + r:.1f} {y - r * 1.1:.1f} {x + r:.1f} {y + r * .3:.1f}", width=4)
    for side in (-1, 1):
        left = x + side * r - r * 0.22
        s.box(left, y + r * 0.1, r * 0.44, r * 0.8, crayon, plain=PAPER, gap=6)


def open_book(s: Sheet, x: float, y: float, w: float = 88, crayon: str = GREEN) -> None:
    h = w * 0.62
    for side in (-1, 1):
        s.shape([(x, y - h * 0.38), (x + side * w * 0.26, y - h * 0.5), (x + side * w / 2, y - h * 0.4), (x + side * w / 2, y + h * 0.4), (x + side * w * 0.26, y + h * 0.32), (x, y + h * 0.5)],
                crayon, plain=PAPER, gap=6)
        for row in range(3):
            at = y - h * 0.18 + row * h * 0.2
            s.line((x + side * w * 0.09, at), (x + side * w * 0.4, at - h * 0.04), color=SOFT, width=1.6)


def pencil(s: Sheet, x: float, y: float, length: float = 84, angle: float = -50, crayon: str = ORANGE) -> None:
    """The point is on the left before turning."""
    half, w = length / 2, length * 0.1
    s.shape(turned([(-half + 16, -w), (half, -w), (half, w), (-half + 16, w)], x, y, angle), crayon, plain=PAPER, gap=6)
    s.shape(turned([(-half, 0), (-half + 16, -w), (-half + 16, w)], x, y, angle), plain=PAPER)
    s.shape(turned([(-half, 0), (-half + 6, -w * 0.38), (-half + 6, w * 0.38)], x, y, angle), plain=INK, width=1.4)
    s.line(*turned([(half - 12, -w), (half - 12, w)], x, y, angle))


def bubble(s: Sheet, x: float, y: float, w: float, h: float, tail: Point, crayon: str = "") -> None:
    """A speech bubble whose tail points at `tail`, below or above the box."""
    left, right, top, bottom = x - w / 2, x + w / 2, y - h / 2, y + h / 2
    root = max(left + 16, min(right - 34, tail[0] - 9))
    if tail[1] > y:
        points = [(left, top), (right, top), (right, bottom), (root + 18, bottom), tail, (root, bottom), (left, bottom)]
    else:
        points = [(left, top), (root, top), tail, (root + 18, top), (right, top), (right, bottom), (left, bottom)]
    s.shape(points, crayon, plain=PAPER)


def magnifier(s: Sheet, x: float, y: float, r: float = 18) -> None:
    s.line((x + r * 0.7, y + r * 0.7), (x + r * 1.7, y + r * 1.7), width=5)
    s.circle(x, y, r, width=2.6)


def axes(s: Sheet, x: float, y: float, w: float, h: float, top: float, step: float, years: tuple[int, ...], unit: str) -> tuple[Callable[[float], float], Callable[[float], float]]:
    """Axes with a few pale lines. Returns the two scales: year to x, value to y."""

    def across(year: float) -> float:
        return x + w * (year - years[0]) / (years[-1] - years[0])

    def up(value: float) -> float:
        return y + h - h * value / top

    value = 0.0
    while value <= top + 1e-9:
        s.line((x, up(value)), (x + w, up(value)), color=GRAY, width=1.6 if value == 0 else 0.8, wobble=0.6)
        s.text(x - 10, up(value) + 6, number(value), 18, SOFT, anchor="end")
        value += step
    s.text(x - 34, y - 14, unit, 18, SOFT, anchor="start")
    for year in years:
        s.text(across(year), y + h + 24, str(year), 18, SOFT)
    return across, up


# ---- one tiny chart for each kind of Task 1 exercise ----------------------------------------------

def _frame(s: Sheet, x: float, y: float) -> None:
    s.box(x - 20, y - 18, 40, 36, plain=PAPER, width=1.8)


def bar_icon(s: Sheet, x: float, y: float) -> None:
    _frame(s, x, y)
    for i, (h, color) in enumerate(((14, ORANGE), (24, ORANGE), (18, ORANGE))):
        s.box(x - 14 + i * 10, y + 13 - h, 7, h, color, plain=PAPER, width=1.4, gap=4)


def line_icon(s: Sheet, x: float, y: float) -> None:
    _frame(s, x, y)
    s.line((x - 14, y + 9), (x - 5, y - 2), (x + 4, y + 3), (x + 14, y - 11), color=BLUE, width=3, wobble=0.4)


def table_icon(s: Sheet, x: float, y: float) -> None:
    s.box(x - 20, y - 18, 40, 11, GREEN, plain=PAPER, width=1.4, gap=5)
    _outline(s, x, y)
    s.line((x - 20, y + 5), (x + 20, y + 5), width=1.5, wobble=0.4)
    for at in (-6, 7):
        s.line((x + at, y - 18), (x + at, y + 18), width=1.5, wobble=0.4)


def _outline(s: Sheet, x: float, y: float) -> None:
    s.box(x - 20, y - 18, 40, 36, width=1.8)


def map_icon(s: Sheet, x: float, y: float) -> None:
    _frame(s, x, y)
    s.path(f"M{x - 19} {y + 8}C{x - 8} {y - 2} {x - 2} {y + 14} {x + 19} {y + 1}", BLUE, 3.4)
    s.box(x - 13, y - 13, 11, 10, ORANGE, plain=PAPER, width=1.4, gap=4)
    s.box(x + 5, y - 12, 9, 8, GREEN, plain=PAPER, width=1.4, gap=4)


def pie_icon(s: Sheet, x: float, y: float, r: float = 18) -> None:
    s.circle(x, y, r, PINK, width=1.8)
    s.line((x, y - r), (x, y), (x + r * 0.85, y + r * 0.5), width=1.8, wobble=0.4)


def mixed_icon(s: Sheet, x: float, y: float) -> None:
    _frame(s, x, y)
    s.circle(x - 8, y - 5, 8, PINK, width=1.4)
    s.line((x - 8, y - 13), (x - 8, y - 5), (x - 1, y - 2), width=1.3, wobble=0.2)
    for i, h in enumerate((8, 15)):
        s.box(x + 5 + i * 7, y + 13 - h, 5, h, ORANGE, plain=PAPER, width=1.2, gap=4)
    s.line((x - 15, y + 9), (x - 1, y + 9), color=SOFT, width=1.6, wobble=0.3)
    s.line((x - 15, y + 13), (x - 1, y + 13), color=SOFT, width=1.6, wobble=0.3)


def process_icon(s: Sheet, x: float, y: float, r: float = 13) -> None:
    for start in (-80, 40, 160):
        a, b = math.radians(start), math.radians(start + 82)
        s.curve((x + r * math.cos(a), y + r * math.sin(a)), (x + r * math.cos(b), y + r * math.sin(b)), 4, color=GREEN, width=2.6, head=7)


def diagram_icon(s: Sheet, x: float, y: float) -> None:
    _frame(s, x, y)
    s.shape([(x - 15, y + 13), (x - 3, y - 11), (x + 9, y + 13)], YELLOW, plain=PAPER, width=1.6, gap=5)
    s.line((x + 1, y - 5), (x + 14, y - 9), color=GRAY, width=1.6, wobble=0.3)
