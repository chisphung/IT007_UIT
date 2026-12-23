"""Chapter 6: the four conditions, exercise 1, and one safe state next to one unsafe state."""
from __future__ import annotations

import math

from simulate import unblock_order
from sketch import BLUE, GREEN, ORANGE, PAPER, PINK, SOFT, YELLOW, Sheet

from .parts import PROCESS

EXERCISE = {
    "free": {"R1": 1, "R2": 0, "R3": 0},
    "held": {"P1": {"R1": 1}, "P2": {"R2": 2}, "P3": {"R1": 1}, "P4": {"R3": 2}},
    "wants": {"P1": {"R2": 1}, "P2": {"R1": 1, "R3": 1}, "P3": {"R2": 1}, "P4": {"R1": 1}},
}


def towards(a: tuple[float, float], b: tuple[float, float], gap: float) -> tuple[float, float]:
    """The point `gap` away from a on the way to b."""
    d = math.dist(a, b)
    return a[0] + (b[0] - a[0]) * gap / d, a[1] + (b[1] - a[1]) * gap / d


def resource(s: Sheet, x: float, y: float, name: str, count: int, label: tuple[float, float]) -> tuple[tuple[float, float], ...]:
    """A resource type: a box with one dot for each instance. Returns the dots."""
    w = 30 + count * 30
    s.box(x - w / 2, y - 24, w, 48, plain=PAPER)
    s.text(x + label[0], y + label[1], name, 22, bold=True)
    return tuple((x + (k - (count - 1) / 2) * 30, y) for k in range(count))


def four_conditions() -> Sheet:
    s = Sheet("ch06-bon-dieu-kien", 760, 400, "Hai tiến trình giữ hai tài nguyên và chờ nhau thành vòng tròn, kèm bốn điều kiện của deadlock")
    s.text(24, 38, "Deadlock: thiếu một trong bốn là không xảy ra", 27, anchor="start")
    p1, p2, printer, scanner = (70, 210), (310, 210), (190, 108), (190, 312)
    for at, name in ((printer, "máy in"), (scanner, "máy quét")):
        s.box(at[0] - 52, at[1] - 24, 104, 48, YELLOW)
        s.text(at[0], at[1] + 8, name, 22)
    for at, name in ((p1, "P1"), (p2, "P2")):
        s.circle(*at, 30, PROCESS[name])
        s.text(at[0], at[1] + 8, name, 24)
    s.arrow((150, 134), (92, 186), width=2.6)
    s.arrow((288, 188), (232, 134), dash="6 6", width=2.6)
    s.arrow((232, 286), (290, 234), width=2.6)
    s.arrow((92, 234), (150, 286), dash="6 6", width=2.6)
    s.text(84, 152, "P1 giữ", 19, SOFT)
    s.text(302, 152, "P2 xin", 19, SOFT)
    s.text(302, 280, "P2 giữ", 19, SOFT)
    s.text(80, 280, "P1 xin", 19, SOFT)
    s.text(24, 376, "nét liền: đang giữ · nét đứt: đang xin và chờ", 19, SOFT, anchor="start")
    rows = (
        ("1  Loại trừ hỗ tương", "máy in chỉ phục vụ một tiến trình mỗi lúc"),
        ("2  Giữ và chờ", "P1 giữ máy in trong lúc chờ máy quét"),
        ("3  Không trưng dụng", "không ai giật máy in khỏi tay P1 được"),
        ("4  Chu trình đợi", "P1 chờ P2, P2 lại chờ P1"),
    )
    for i, (name, why) in enumerate(rows):
        y = 82 + i * 72
        s.box(384, y, 352, 60, (BLUE, ORANGE, GREEN, PINK)[i], gap=12)
        s.text(398, y + 26, name, 23, anchor="start", bold=True)
        s.text(398, y + 50, why, 19, anchor="start")
    return s


def exercise_one() -> Sheet:
    order = unblock_order(**EXERCISE)
    s = Sheet("ch06-bai-tap-1", 760, 470, f"Đồ thị cấp phát tài nguyên của bài tập 1 và chuỗi an toàn {', '.join(order)}")
    s.text(24, 38, "Bài tập 1: có chu trình nhưng không deadlock", 27, anchor="start")
    at = {"P1": (74, 170), "P2": (258, 296), "P3": (58, 326), "P4": (420, 170)}
    r1 = resource(s, 240, 108, "R1", 3, (-76, 8))
    r2 = resource(s, 180, 408, "R2", 2, (64, 8))
    r3 = resource(s, 420, 300, "R3", 2, (62, 8))
    for name, place in at.items():
        s.circle(*place, 26, PROCESS[name])
        s.text(place[0], place[1] + 8, name, 23)

    def holds(dot: tuple[float, float], name: str) -> None:
        s.dot(*dot, 6)
        s.arrow(dot, towards(at[name], dot, 28), width=2.4)

    def asks(name: str, edge: tuple[float, float]) -> None:
        s.arrow(towards(at[name], edge, 28), edge, dash="6 6", width=2.4)

    holds(r1[0], "P1")
    holds(r1[1], "P3")
    s.dot(*r1[2], 6)
    for dot in r2:
        holds(dot, "P2")
    for dot in r3:
        holds(dot, "P4")
    asks("P1", (152, 383))
    asks("P3", (134, 398))
    asks("P2", (262, 133))
    asks("P2", (374, 304))
    asks("P4", (301, 112))
    s.text(24, 456, "nét liền: đang giữ · nét đứt: đang xin", 18, SOFT, anchor="start")

    s.text(520, 84, "Ai chạy xong được?", 22, anchor="start", bold=True)
    free = dict(EXERCISE["free"])
    s.text(520, 112, "còn rảnh: " + ", ".join(f"{k} {r}" for r, k in free.items() if k), 20, SOFT, anchor="start")
    for i, name in enumerate(order):
        y = 126 + i * 78
        need = " và ".join(EXERCISE["wants"][name])
        for r, k in EXERCISE["held"][name].items():
            free[r] += k
        s.box(520, y, 216, 68, PROCESS[name], gap=12)
        s.text(532, y + 28, f"{name} lấy {need}, xong", 21, anchor="start")
        s.text(532, y + 54, "rảnh: " + ", ".join(f"{k} {r}" for r, k in free.items() if k), 19, anchor="start")
    s.text(520, 456, "chuỗi an toàn: " + ", ".join(order), 20, anchor="start", bold=True)
    return s


FIGURES = (four_conditions, exercise_one)
