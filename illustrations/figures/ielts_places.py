"""Adjectives for places, each with a small scene."""
from __future__ import annotations

import math

from sketch import BLUE, GRAY, GREEN, INK, ORANGE, PAPER, PINK, SOFT, YELLOW, Sheet

from .doodles import motorbike, person, sun, tree

W, H = 170, 116  # one scene


def _sea(s: Sheet, x: float, y: float, w: float, h: float) -> None:
    s.box(x, y, w, h, BLUE, plain=PAPER, width=1.6)
    for row in range(int(h // 14)):
        s.path(f"M{x + 10 + row * 8} {y + 10 + row * 13}q8 -6 16 0t16 0t16 0", BLUE, 2)


def _house(s: Sheet, x: float, y: float, w: float, h: float, color: str) -> None:
    """A little house standing on (x, y), its left corner."""
    s.box(x, y - h, w, h, color, plain=PAPER, width=1.8, gap=6)
    s.shape([(x - 4, y - h), (x + w / 2, y - h - w * 0.42), (x + w + 4, y - h)], ORANGE, plain=PAPER, width=1.8, gap=5)
    s.box(x + w * 0.36, y - h * 0.5, w * 0.3, h * 0.5, plain=PAPER, width=1.4)


def _busy(s: Sheet, x: float, y: float) -> None:
    base = y + H - 8
    for k, (h, color) in enumerate(((62, BLUE), (84, PINK), (54, YELLOW), (74, GREEN))):
        s.box(x + 4 + k * 41, base - 22 - h, 39, h, color, plain=PAPER, width=1.8, gap=6)
        for row in range(int(h // 22)):
            s.box(x + 11 + k * 41, base - 14 - h + row * 20, 9, 9, plain=PAPER, width=1.2)
            s.box(x + 26 + k * 41, base - 14 - h + row * 20, 9, 9, plain=PAPER, width=1.2)
    s.line((x, base), (x + W, base))
    for k, color in enumerate((ORANGE, BLUE, PINK, GREEN)):
        person(s, x + 14 + k * 22, base, 32, color)
    motorbike(s, x + 126, base, 50, ORANGE)


def _lake(s: Sheet, x: float, y: float) -> None:
    tree(s, x + 26, y + 70, 62)
    tree(s, x + 58, y + 68, 46)
    sun(s, x + 132, y + 26, 11)
    s.shape([(x + 6, y + 88), (x + 40, y + 72), (x + 120, y + 70), (x + 164, y + 86), (x + 130, y + 108), (x + 40, y + 110)], BLUE, plain=PAPER, smooth=True)
    s.line((x + 60, y + 90), (x + 92, y + 90), color=BLUE)
    s.line((x + 86, y + 99), (x + 116, y + 99), color=BLUE)


def _village(s: Sheet, x: float, y: float) -> None:
    for k, (h, color) in enumerate(((34, PINK), (44, YELLOW), (30, GREEN), (40, BLUE))):
        _house(s, x + 8 + k * 40, y + 78, 32, h, color)
    _sea(s, x, y + 80, W, 32)
    s.shape([(x + 100, y + 92), (x + 142, y + 92), (x + 134, y + 102), (x + 108, y + 102)], ORANGE, plain=PAPER, width=1.6, gap=5)


def _summit(s: Sheet, x: float, y: float) -> None:
    sun(s, x + 30, y + 30, 11)
    s.shape([(x + 2, y + 110), (x + 62, y + 52), (x + 84, y + 72), (x + 116, y + 36), (x + 168, y + 110)], GREEN, plain=PAPER)
    s.shape([(x + 100, y + 54), (x + 116, y + 36), (x + 129, y + 55), (x + 116, y + 50)], plain=PAPER, width=1.8)
    person(s, x + 116, y + 36, 28, ORANGE)


def _ruin(s: Sheet, x: float, y: float) -> None:
    base = y + 108
    s.shape([(x + 34, base), (x + 34, y + 46), (x + 52, y + 36), (x + 66, y + 48), (x + 88, y + 26), (x + 104, y + 44), (x + 134, y + 40), (x + 134, base)], GRAY, plain=PAPER)
    s.box(x + 48, y + 62, 24, 20, plain=PAPER, width=1.8)
    s.line((x + 48, y + 62), (x + 72, y + 82), width=1.6)
    s.line((x + 72, y + 62), (x + 48, y + 82), width=1.6)
    s.shape([(x + 90, base), (x + 92, y + 72), (x + 112, y + 74), (x + 112, base)], plain=PAPER, width=1.8)
    s.line((x + 118, y + 48), (x + 112, y + 58), (x + 122, y + 66), (x + 114, y + 80), width=1.8)
    s.line((x + 6, base), (x + 164, base), color=SOFT)
    for k in (14, 148, 158):
        s.path(f"M{x + k} {base}q-4 -10 -7 -13M{x + k} {base}q0 -12 2 -16M{x + k} {base}q5 -8 8 -10", GREEN, 2)


def _beach(s: Sheet, x: float, y: float) -> None:
    sun(s, x + 134, y + 26, 11)
    _sea(s, x, y + 48, W, 28)
    s.shape([(x, y + 78), (x + W, y + 78), (x + W, y + 112), (x, y + 112)], YELLOW, plain=PAPER, width=1.6)
    s.path(f"M{x + 34} {y + 100}Q{x + 28} {y + 66} {x + 44} {y + 34}", SOFT, 4.5)
    for dx, dy in ((-26, 4), (-16, -14), (6, -20), (24, -10), (28, 8)):
        s.path(f"M{x + 44} {y + 34}Q{x + 44 + dx * .5} {y + 34 + dy - 8} {x + 44 + dx} {y + 34 + dy}", GREEN, 4)


def _sprawl(s: Sheet, x: float, y: float) -> None:
    for row in range(4):
        size = 11 + row * 4
        count = W // (size + 5)
        start = x + (W - count * (size + 5) + 5) / 2
        for k in range(count):
            tall = size * (0.7 + 0.5 * ((k * 7 + row * 3) % 4) / 3)
            s.box(start + k * (size + 5), y + 36 + row * 25 - tall + 6, size, tall, (BLUE, ORANGE, YELLOW, PINK, GREEN)[(k + row) % 5], plain=PAPER, width=1.3, gap=5)
    s.line((x, y + 20), (x + W, y + 20), color=GRAY, width=1.4, dash="3 6")


def _empty(s: Sheet, x: float, y: float) -> None:
    s.path(f"M{x} {y + 96}Q{x + 60} {y + 84} {x + W} {y + 98}", SOFT, 2.4)
    s.line((x + 122, y + 93), (x + 120, y + 48), width=3.4)
    for a, b in (((120, 66), (102, 48)), ((120, 58), (140, 40)), ((120, 50), (112, 30)), ((108, 54), (104, 38)), ((132, 47), (146, 48))):
        s.line((x + a[0], y + a[1]), (x + b[0], y + b[1]), width=2)
    for k in range(3):
        s.path(f"M{x + 12 + k * 10} {y + 40 + k * 13}q20 -8 40 0t26 -2", GRAY, 1.8)
    s.circle(x + 48, y + 80, 9, width=1.6)
    s.path(f"M{x + 42} {y + 78}q6 -6 12 2M{x + 42} {y + 84}q6 -4 11 -2", SOFT, 1.4)


SCENES = (
    (_busy, "bustling, vibrant", "đông vui, sôi động"), (_lake, "serene, tranquil", "yên ả, thanh bình"), (_village, "picturesque", "đẹp như tranh"), (_summit, "breathtaking", "đẹp choáng ngợp"),
    (_ruin, "dilapidated", "cũ nát, xuống cấp"), (_beach, "pristine", "nguyên sơ, sạch đẹp"), (_sprawl, "sprawling", "trải rộng mênh mông"), (_empty, "desolate", "hoang vắng"),
)


def place_words() -> Sheet:
    s = Sheet("ielts-tinh-tu-noi-chon", 760, 478, "Tám nơi kèm tính từ tiếng Anh: phố đông, bờ hồ, làng ven biển, đỉnh núi, nhà cũ nát, bãi biển sạch, thành phố trải rộng, vùng hoang vắng")
    s.text(24, 40, "Nơi nào, tính từ nấy", 28, anchor="start")
    for i, (scene, english, viet) in enumerate(SCENES):
        x, y = 24 + i % 4 * 181, 62 + i // 4 * 208
        scene(s, x, y)
        s.text(x + W / 2, y + H + 30, english, 23, bold=True)
        s.text(x + W / 2, y + H + 55, viet, 19, SOFT)
    return s


FIGURES = (place_words,)
