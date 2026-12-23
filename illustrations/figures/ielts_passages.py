"""Two reading passages, drawn: the two buildings of a museum, and light on skin."""
from __future__ import annotations

import math

from sketch import BLUE, GRAY, GREEN, INK, ORANGE, PAPER, PINK, RED, SOFT, YELLOW, Sheet

from .doodles import person, sun


def _wave(s: Sheet, x: float, y: float, w: float) -> None:
    d = f"M{x} {y}" + "".join("q9 -7 18 0t18 0" for _ in range(int(w // 36)))
    s.path(d, BLUE, 2.4)


def _picture(s: Sheet, x: float, y: float, w: float = 34, h: float = 42) -> None:
    s.box(x, y, w, h, YELLOW, plain=PAPER, width=2.4, gap=6)
    s.line((x + 7, y + h - 10), (x + w * 0.45, y + h * 0.4), (x + w - 7, y + h - 10), color=SOFT, width=1.8)


def _old_gallery(s: Sheet, x: float) -> None:
    ground = 300
    s.box(x, 128, 330, ground - 128, GRAY, plain=PAPER, width=2.8)
    for row in range(1, 6):
        s.line((x + 6, 128 + row * 28), (x + 324, 128 + row * 28), color=GRAY, width=1)
    s.path(f"M{x + 132} {ground}V{ground - 58}Q{x + 165} {ground - 104} {x + 198} {ground - 58}V{ground}Z", width=2.6, fill=PAPER)
    s.box(x - 4, ground, 338, 34, BLUE, plain=PAPER, width=2)
    for row in (310, 324):
        _wave(s, x + 8, row, 320)
    s.box(x + 136, ground - 2, 58, 40, plain=PAPER, width=2)
    person(s, x + 165, ground + 32, 44, ORANGE)


def _counter(s: Sheet, x: float, y: float, w: float, rows: tuple[str, ...], color: str) -> None:
    s.box(x, y, w, 56, color, plain=PAPER)
    s.lines(x + w / 2, y + (35 if len(rows) == 1 else 24), rows, 19)


def two_galleries() -> Sheet:
    s = Sheet("ielts-ngv-hai-toa-nha", 760, 460, "Bảo tàng NGV năm 1968 của Roy Grounds có tường ngoài không cửa sổ, hào nước và đại sảnh rộng; bản mở lại năm 2003 của Mario Bellini có quầy gửi đồ, quầy vé, quán cà phê và cửa hàng đứng trước tranh")
    s.text(24, 40, "NGV: một bảo tàng, hai lần thiết kế", 28, anchor="start")
    s.text(189, 84, "1968, Roy Grounds", 24, bold=True)
    s.text(189, 112, "nhìn từ ngoài", 19, SOFT)
    _old_gallery(s, 24)
    s.lines(189, 368, ("tường ngoài không cửa sổ, có hào nước:", "nhìn không mấy thân thiện"), 20)
    s.text(189, 424, "bên trong có đại sảnh rất rộng", 20)
    s.line((380, 70), (380, 436), color=GRAY, width=1.4, dash="3 8")
    s.text(568, 84, "2003, Mario Bellini", 24, bold=True)
    s.text(568, 112, "bước vào trong", 19, SOFT)
    s.box(404, 128, 332, 206, plain=PAPER, width=2.8)
    _counter(s, 416, 138, 214, ("quán cà phê (tầng trên)",), ORANGE)
    _counter(s, 470, 204, 72, ("quầy", "gửi đồ"), BLUE)
    _counter(s, 552, 204, 78, ("quầy", "vé"), BLUE)
    _counter(s, 470, 270, 160, ("cửa hàng", "ngay lối ra"), PINK)
    s.box(642, 128, 94, 206, YELLOW, width=2.4)
    for row in range(3):
        _picture(s, 672, 146 + row * 62)
    person(s, 438, 326, 62, GREEN)
    s.lines(568, 368, ("phải đi qua hết các quầy", "rồi mới thấy tranh"), 20)
    s.text(568, 424, "đón khách tốt hơn, nhưng tranh ở đâu?", 20)
    s.text(736, 452, "vẽ phác theo bài đọc, không theo bản vẽ thật", 17, SOFT, anchor="end")
    return s


def _rays(s: Sheet, x: float, y: float, angles: tuple[float, ...], length: float, color: str = ORANGE, width: float = 2.6) -> None:
    for angle in angles:
        c, d = math.cos(math.radians(angle)), -math.sin(math.radians(angle))
        s.arrow((x + 8 * c, y + 8 * d), (x + length * c, y + length * d), color=color, width=width, head=9)


def light_on_skin() -> Sheet:
    s = Sheet("ielts-anh-sang-tren-da", 760, 420, "Ba cách ánh sáng gặp bề mặt: tán xạ dưới bề mặt, phản xạ gương và phản xạ khuếch tán")
    s.text(24, 40, "Ánh sáng gặp bề mặt theo ba cách", 28, anchor="start")
    names = (("subsurface scattering", "tán xạ dưới bề mặt"), ("specular reflection", "phản xạ gương"), ("diffuse reflection", "phản xạ khuếch tán"))
    notes = (("vào trong da, tản ra bên dưới", "rồi thoát ra chỗ khác"), ("bật ra theo một hướng,", "tạo thành đốm sáng"), ("bề mặt nhám làm ánh sáng", "tản đều ra nhiều hướng"))
    ground = 250
    for i, ((english, viet), note) in enumerate(zip(names, notes)):
        left, mid = 24 + i * 242, 24 + i * 242 + 114
        s.text(mid, 80, english, 22, bold=True)
        s.text(mid, 104, viet, 20, SOFT)
        sun(s, left + 28, 150, 12, YELLOW)
        if i == 2:
            points = [(left + k * 19, ground + (-7 if k % 2 else 6)) for k in range(13)]
            s.shape([*points, (left + 228, 316), (left, 316)], PINK, plain=PAPER, width=1.4)
            s.line(*points, width=3, wobble=0.6)
        else:
            s.box(left, ground, 228, 66, PINK, plain=PAPER, width=1.4)
            s.line((left, ground), (left + 228, ground), width=3)
        s.lines(mid, 350, note, 20)
    left = 24
    s.arrow((left + 46, 172), (left + 84, ground - 3), color=ORANGE, width=3)
    s.line((left + 84, ground + 4), (left + 98, 276), (left + 84, 296), (left + 118, 302), (left + 128, 280), (left + 150, 294), (left + 164, ground + 6), color=ORANGE, width=2.4, wobble=0.8)
    _rays(s, left + 164, ground, (110, 78, 48), 62)
    left = 266
    s.arrow((left + 48, 170), (left + 110, ground - 4), color=ORANGE, width=3)
    s.arrow((left + 116, ground - 6), (left + 178, 170), color=ORANGE, width=3)
    for angle in range(0, 360, 45):
        c, d = math.cos(math.radians(angle)), math.sin(math.radians(angle))
        s.line((left + 113 + 8 * c, ground + 8 * d), (left + 113 + 17 * c, ground + 17 * d), color=YELLOW, width=2.6, wobble=0.3)
    left = 508
    s.arrow((left + 48, 170), (left + 108, ground - 12), color=ORANGE, width=3)
    _rays(s, left + 114, ground - 4, (160, 104, 76, 48, 20), 76)
    s.text(24, 408, "Da thật có cả ba: vẽ thiếu cách thứ nhất thì da trông như nhựa.", 19, SOFT, anchor="start")
    return s


FIGURES = (two_galleries, light_on_skin)
