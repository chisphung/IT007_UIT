"""Small drawings that several figures use. Each one stands on the point (x, y) or is centred on it."""
from __future__ import annotations

import math

from sketch import BLUE, GRAY, GREEN, INK, ORANGE, PAPER, PINK, RED, SOFT, YELLOW, Sheet


def person(s: Sheet, x: float, y: float, h: float = 60, crayon: str = BLUE) -> None:
    """Someone standing with their feet at (x, y)."""
    r = h * 0.17
    shoulder, hip = y - h + 2 * r + 2, y - h * 0.3
    s.shape([(x - r * 0.9, shoulder), (x + r * 0.9, shoulder), (x + r * 1.25, hip), (x - r * 1.25, hip)], crayon, width=1.8, plain=PAPER, gap=6)
    s.line((x - r * 0.6, hip), (x - r * 0.7, y), width=1.8, wobble=0.6)
    s.line((x + r * 0.6, hip), (x + r * 0.7, y), width=1.8, wobble=0.6)
    s.circle(x, y - h + r, r, width=1.8)


def sun(s: Sheet, x: float, y: float, r: float = 30, crayon: str = YELLOW) -> None:
    s.circle(x, y, r, crayon)
    for i in range(10):
        angle = i * math.tau / 10 + 0.2
        s.line((x + (r + 9) * math.cos(angle), y + (r + 9) * math.sin(angle)), (x + (r + 22) * math.cos(angle), y + (r + 22) * math.sin(angle)), color=crayon, width=3)


def motorbike(s: Sheet, x: float, y: float, w: float = 90, crayon: str = ORANGE) -> None:
    """A scooter with its wheels on the ground at (x, y), facing right."""
    u = w / 90
    s.shape([(x - 40 * u, y - 30 * u), (x - 8 * u, y - 32 * u), (x - 2 * u, y - 16 * u), (x + 14 * u, y - 16 * u), (x + 22 * u, y - 48 * u), (x + 30 * u, y - 46 * u),
             (x + 36 * u, y - 18 * u), (x + 28 * u, y - 10 * u), (x - 12 * u, y - 8 * u), (x - 36 * u, y - 14 * u)], crayon, width=2, plain=PAPER, gap=6)
    s.line((x - 42 * u, y - 34 * u), (x - 8 * u, y - 36 * u), width=4)
    s.line((x + 16 * u, y - 54 * u), (x + 31 * u, y - 50 * u), width=2.6)
    for wheel in (-28, 32):
        s.circle(x + wheel * u, y - 11 * u, 11 * u, width=2.4)
        s.circle(x + wheel * u, y - 11 * u, 3.5 * u, width=1.6)


def card(s: Sheet, x: float, y: float, label: str, crayon: str, w: float = 96, h: float = 58) -> None:
    """A plastic card, its middle at (x, y)."""
    left, top = x - w / 2, y - h / 2
    s.box(left, top, w, h, crayon, plain=PAPER)
    s.box(left + 9, top + 12, 24, h - 26, plain=PAPER, width=1.6)
    s.text(left + 41, y + 8, label, 21, anchor="start", bold=True)


def paper(s: Sheet, x: float, y: float, w: float = 56, h: float = 70, crayon: str = "", rows: int = 5) -> None:
    """A written page, its middle at (x, y)."""
    left, top = x - w / 2, y - h / 2
    s.box(left, top, w, h, crayon, plain=PAPER, gap=7)
    for i in range(rows):
        at = top + h * (i + 1) / (rows + 1)
        s.line((left + 9, at), (left + w - (9 if i < rows - 1 else w * 0.45), at), color=SOFT, width=1.6)


def tick(s: Sheet, x: float, y: float, size: float = 12, color: str = GREEN) -> None:
    s.line((x - size * 0.6, y), (x - size * 0.1, y + size * 0.5), (x + size * 0.8, y - size * 0.7), color=color, width=3.4, wobble=0.6)


def bus(s: Sheet, x: float, y: float, w: float = 150, crayon: str = GREEN) -> None:
    """A city bus with its wheels on the ground at (x, y), facing right."""
    h = w * 0.42
    left, top = x - w / 2, y - h - w * 0.06
    s.box(left, top, w, h, crayon, plain=PAPER)
    for i in range(4):
        s.box(left + w * (0.06 + i * 0.17), top + h * 0.16, w * 0.13, h * 0.34, plain=PAPER, width=1.8)
    s.box(left + w * 0.78, top + h * 0.14, w * 0.16, h * 0.74, plain=PAPER, width=1.8)
    for wheel in (0.22, 0.68):
        s.circle(left + w * wheel, y - w * 0.07, w * 0.07, width=2.2)


def tree(s: Sheet, x: float, y: float, h: float = 80, crayon: str = GREEN) -> None:
    r = h * 0.32
    s.line((x, y), (x + 1, y - h * 0.45), width=4, color=SOFT)
    s.shape([(x - r, y - h * 0.55), (x - r * 0.8, y - h * 0.82), (x, y - h), (x + r * 0.8, y - h * 0.84), (x + r, y - h * 0.55), (x, y - h * 0.4)], crayon, plain=PAPER, smooth=True, width=2)


def light_bulb(s: Sheet, x: float, y: float, r: float = 24, crayon: str = YELLOW) -> None:
    """A lit bulb, the glass centred on (x, y)."""
    s.circle(x, y, r, crayon)
    s.box(x - r * 0.42, y + r * 0.92, r * 0.84, r * 0.6, plain=PAPER, width=2)
    s.line((x - r * 0.4, y + r * 1.2), (x + r * 0.4, y + r * 1.2), width=1.6)
    s.line((x - r * 0.3, y + r * 0.85), (x - r * 0.35, y), (x, y + r * 0.3), (x + r * 0.35, y), (x + r * 0.3, y + r * 0.85), width=1.6, wobble=0.6)
    for angle in (-150, -120, -90, -60, -30):
        c, d = math.cos(math.radians(angle)), math.sin(math.radians(angle))
        s.line((x + r * 1.3 * c, y + r * 1.3 * d), (x + r * 1.7 * c, y + r * 1.7 * d), color=crayon, width=3)
