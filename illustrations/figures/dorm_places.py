"""Around dormitory zone B: the dishes of the food note, by score, and the streets of the university town."""
from __future__ import annotations

import math
import re
from pathlib import Path
from typing import NamedTuple

from sketch import BLUE, GRAY, GREEN, INK, ORANGE, PAPER, PINK, RED, SOFT, YELLOW, Sheet, text_width

from .doodles import light_bulb
from .parts import number

NOTE = Path(__file__).parents[2] / "content" / "ZoneB_Dorm" / "Ăn uống quanh làng đại học.md"
CLOSED = "Đã nghỉ"  # the heading over dishes nobody sells there any more
FARTHER = "Xa hơn"  # the heading over places too far apart to share one name
MAP_LINK = re.compile(r"\[[^\]]*\]\([^)]*\)")


class Dish(NamedTuple):
    name: str
    place: str
    score: float
    open: bool


def read_dishes(note: str) -> list[Dish]:
    """The rated rows of the food tables; the heading above a table says where it is."""
    dishes, area = [], ""
    for line in note.splitlines():
        if line.startswith("#"):
            area = line.lstrip("# ").strip()
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")] if line.startswith("|") else []
        if len(cells) != 4 or not cells[2].replace(".", "").isdigit():
            continue
        name, where, score, _ = cells
        where = MAP_LINK.sub("", where).split(",")[-1].strip()
        own_place = area.startswith((CLOSED, FARTHER))
        dishes.append(Dish(name, where if own_place else area, float(score), not area.startswith(CLOSED)))
    return dishes


def food_chart() -> Sheet:
    dishes = read_dishes(NOTE.read_text(encoding="utf-8"))
    selling = sorted((d for d in dishes if d.open), key=lambda d: -d.score)
    gone = sorted((d for d in dishes if not d.open), key=lambda d: -d.score)
    row, top = 33, 112
    bottom = top + row * len(selling) + 52 + row * len(gone)
    s = Sheet("ktx-an-uong", 760, bottom + 22, "Các món quanh làng đại học đã chấm điểm, xếp từ cao xuống thấp, kèm khu vực; các món đã nghỉ bán để riêng ở cuối")
    s.text(24, 40, "Món nào được chấm cao nhất?", 28, anchor="start")
    low, unit = 7, 130
    at = lambda score: 326 + (score - low) * unit  # noqa: E731
    for mark in (7, 7.5, 8, 8.5):
        s.line((at(mark), 88), (at(mark), bottom - 6), color=GRAY, width=1.2, dash="3 7")
        s.text(at(mark), 78, number(mark), 19, SOFT)

    def rows(group: list[Dish], y: float) -> None:
        for i, dish in enumerate(group):
            line = y + i * row
            ink = INK if dish.open else SOFT
            s.text(300, line + 7, dish.name, 20, ink, anchor="end")
            s.line((at(low), line), (at(dish.score) - 9, line), color=ORANGE if dish.open else GRAY, width=2.4)
            s.circle(at(dish.score), line, 9, ORANGE if dish.open else "", color=ink)
            s.text(552, line + 7, dish.place, 19, SOFT, anchor="start")

    rows(selling, top)
    middle = top + row * len(selling)
    s.line((24, middle - 2), (736, middle - 2), color=GRAY, width=1.4, dash="3 8")
    s.text(24, middle + 24, "Đã nghỉ hoặc dời đi", 21, SOFT, anchor="start", halo=True)
    rows(gone, middle + 52)
    return s


def _brush_and_book(s: Sheet, x: float, y: float) -> None:
    s.shape([(x, y - 12), (x - 34, y - 20), (x - 34, y + 20), (x, y + 28)], YELLOW, plain=PAPER)
    s.shape([(x, y - 12), (x + 34, y - 20), (x + 34, y + 20), (x, y + 28)], YELLOW, plain=PAPER)
    s.line((x + 4, y + 14), (x + 30, y - 38), width=4, color=SOFT)
    s.shape([(x + 1, y + 20), (x - 1, y + 9), (x + 8, y + 12)], plain=INK, width=1.6)


def _fan(s: Sheet, x: float, y: float) -> None:
    foot, points = (x, y + 28), []
    for i in range(9):
        angle = math.radians(200 + i * 17.5)
        points.append((foot[0] + 58 * math.cos(angle), foot[1] + 58 * math.sin(angle)))
    s.shape([foot, *points], PINK, plain=PAPER)
    for point in points[1:-1]:
        s.line(foot, point, width=1.5, color=SOFT)


def _rice(s: Sheet, x: float, y: float) -> None:
    s.path(f"M{x - 18} {y + 36}C{x - 12} {y + 4} {x - 4} {y - 22} {x + 30} {y - 30}", GREEN, 3.2)
    for i, (gx, gy) in enumerate(((-11, 6), (-5, -8), (3, -18), (13, -25), (24, -29), (34, -28))):
        for side in (-1, 1):
            angle = math.radians(-60 + i * 11)
            px, py = x + gx - side * 7 * math.sin(angle), y + gy + side * 7 * math.cos(angle)
            s.shape([(px - 7 * math.cos(angle), py - 7 * math.sin(angle)), (px - 3 * math.sin(angle), py + 3 * math.cos(angle)),
                     (px + 7 * math.cos(angle), py + 7 * math.sin(angle)), (px + 3 * math.sin(angle), py - 3 * math.cos(angle))], YELLOW, plain=PAPER, smooth=True, width=1.6, gap=5)
    s.path(f"M{x - 16} {y + 22}C{x - 38} {y + 10} {x - 40} {y - 8} {x - 38} {y - 18}", GREEN, 2.6)


def _cannon(s: Sheet, x: float, y: float) -> None:
    s.line((x - 48, y + 36), (x + 46, y + 14), color=SOFT, width=2.6)
    s.shape([(x - 22, y + 6), (x + 44, y - 34), (x + 48, y - 27), (x - 14, y + 16)], GRAY, plain=PAPER)
    s.line((x - 14, y + 12), (x - 44, y + 30), width=4)
    s.circle(x - 6, y + 12, 15, ORANGE)
    s.circle(x - 6, y + 12, 4, width=1.6)


def _apple(s: Sheet, x: float, y: float) -> None:
    s.shape([(x - 44, y - 18), (x - 34, y - 36), (x - 8, y - 42), (x + 16, y - 36), (x + 24, y - 20), (x - 8, y - 10)], GREEN, plain=PAPER, smooth=True)
    s.line((x - 10, y + 36), (x - 10, y - 12), width=5, color=SOFT)
    for ax, ay in ((-26, -24), (-8, -30), (6, -22)):
        s.dot(x + ax, y + ay, 5, RED)
    s.line((x + 26, y - 12), (x + 26, y + 2), color=GRAY, width=1.8, dash="3 5")
    s.shape([(x + 26, y + 10), (x + 36, y + 6), (x + 39, y + 18), (x + 31, y + 30), (x + 26, y + 28), (x + 20, y + 30), (x + 13, y + 18), (x + 16, y + 6)], RED, plain=PAPER, smooth=True, width=1.8, gap=6)
    s.line((x + 26, y + 9), (x + 29, y + 1), width=1.8)
    s.line((x - 44, y + 36), (x + 44, y + 36), color=SOFT)


def _telescope(s: Sheet, x: float, y: float) -> None:
    s.shape([(x - 34, y + 6), (x + 10, y - 20), (x + 17, y - 9), (x - 29, y + 16)], BLUE, plain=PAPER)
    s.shape([(x - 44, y + 14), (x - 34, y + 7), (x - 30, y + 14), (x - 40, y + 21)], plain=PAPER, width=1.8)
    for foot in (-22, -4, 12):
        s.line((x - 8, y + 2), (x + foot, y + 38))
    s.circle(x + 34, y - 28, 9, ORANGE, width=1.8)
    for moon in (-17, 15, 22, 30):
        s.dot(x + 34 + moon * 0.94, y - 28 - moon * 0.32, 2.6)


STREETS = (
    ("hai nhà thơ", (("NGUYỄN DU", ("viết Truyện Kiều",), _brush_and_book), ("HỒ XUÂN HƯƠNG", ("“Bà chúa thơ Nôm”",), _fan))),
    ("hai người Việt Nam thế kỷ 20", (("LƯƠNG ĐỊNH CỦA", ("lai tạo giống lúa mới", "cho nông dân Việt Nam"), _rice), ("TÔ VĨNH DIỆN", ("lấy thân chèn pháo,", "Điện Biên Phủ 1954"), _cannon))),
    ("hai nhà khoa học thế giới", (("ISAAC NEWTON", ("định luật vạn vật", "hấp dẫn"), _apple), ("GALILEO GALILEI", ("dùng kính thiên văn, thấy", "bốn vệ tinh của Sao Mộc"), _telescope))),
)


def _sign(s: Sheet, x: float, y: float, w: float, name: str) -> None:
    """A Vietnamese street sign: white letters on blue."""
    s.box(x, y, w, 36, plain="#1d5fb0", color="#123f78")
    s.text(x + w / 2, y + 26, name, 22, color="#ffffff", bold=True)


def street_names() -> Sheet:
    s = Sheet("ktx-ten-duong", 760, 640, "Bảy tên đường và quảng trường trong làng đại học xếp thành từng cặp: hai nhà thơ, hai người Việt Nam thế kỷ 20, hai nhà khoa học thế giới, và Quảng trường Sáng tạo")
    s.text(24, 40, "Nhớ tên đường theo cặp", 28, anchor="start")
    for r, (pair, streets) in enumerate(STREETS):
        top = 60 + r * 152
        half = text_width(pair, 21) / 2 + 16
        s.text(380, top + 22, pair, 21, SOFT)
        for a, b in ((24, 380 - half), (380 + half, 736)):
            s.line((a, top + 15), (b, top + 15), color=GRAY, width=1.4, dash="3 8")
        for i, (name, words, draw) in enumerate(streets):
            x = 24 + i * 366
            s.line((x + 16, top + 76), (x + 16, top + 140), color=SOFT, width=5)
            _sign(s, x, top + 40, 236, name)
            s.lines(x + 32, top + 101, words, 20, anchor="start")
            draw(s, x + 294, top + 88)
    top = 60 + 3 * 152
    s.line((24, top + 15), (736, top + 15), color=GRAY, width=1.4, dash="3 8")
    s.line((222, top + 76), (222, top + 112), color=SOFT, width=5)
    _sign(s, 206, top + 40, 270, "QUẢNG TRƯỜNG SÁNG TẠO")
    s.text(240, top + 102, "không mang tên người nào", 20, anchor="start")
    light_bulb(s, 550, top + 66, 20)
    return s


FIGURES = (food_chart, street_names)
