"""Living in dormitory zone B: moving in, cards and gates, the bus queue, rooms."""
from __future__ import annotations

import math

from sketch import BLUE, GRAY, GREEN, INK, ORANGE, PAPER, PINK, RED, SOFT, YELLOW, Sheet

from .doodles import bus, card, light_bulb, motorbike, paper, person, sun, tick, tree
from .dorm_places import FIGURES as PLACES

PEAK, SPREAD = 7.25, 0.52  # 7:15, the middle of the busiest half hour in the note


def _laptop(s: Sheet, x: float, y: float) -> None:
    s.box(x - 42, y - 34, 84, 54, BLUE, plain=PAPER)
    s.shape([(x - 54, y + 32), (x + 54, y + 32), (x + 44, y + 21), (x - 44, y + 21)], plain=PAPER)
    s.line((x - 26, y - 16), (x + 26, y - 16), color=SOFT)
    s.box(x - 26, y - 6, 52, 14, plain=PAPER, width=1.6)


def _envelope(s: Sheet, x: float, y: float) -> None:
    s.box(x - 44, y - 28, 88, 58, YELLOW, plain=PAPER)
    s.line((x - 44, y - 28), (x, y + 8), (x + 44, y - 28))


def _money(s: Sheet, x: float, y: float) -> None:
    s.box(x - 40, y - 30, 88, 46, GREEN, plain=PAPER)
    s.box(x - 48, y - 18, 88, 46, GREEN, plain=PAPER)
    s.circle(x - 4, y + 5, 14)
    s.text(x - 4, y + 12, "đ", 20)


def _gate(s: Sheet, x: float, y: float) -> None:
    s.box(x - 52, y - 24, 30, 54, GRAY, plain=PAPER)
    s.line((x - 58, y - 26), (x - 37, y - 40), (x - 16, y - 26))
    person(s, x + 42, y + 31, 58, BLUE)
    s.line((x - 22, y + 12), (x + 24, y + 12), color=RED, width=5, dash="9 9")


def _documents(s: Sheet, x: float, y: float) -> None:
    paper(s, x - 16, y - 2, 54, 68)
    s.box(x - 2, y + 2, 56, 34, BLUE, plain=PAPER)
    s.circle(x + 12, y + 16, 7, width=1.6)
    s.line((x + 26, y + 13), (x + 46, y + 13), color=SOFT, width=1.6)
    s.line((x + 26, y + 23), (x + 42, y + 23), color=SOFT, width=1.6)


def _door(s: Sheet, x: float, y: float) -> None:
    s.box(x - 22, y - 38, 46, 72, ORANGE, plain=PAPER)
    s.dot(x + 14, y + 2, 4)
    s.box(x + 34, y + 6, 30, 27, YELLOW, plain=PAPER)
    s.line((x + 42, y + 6), (x + 42, y - 2), (x + 56, y - 2), (x + 56, y + 6))
    s.line((x - 60, y + 34), (x + 68, y + 34))


def _face_scan(s: Sheet, x: float, y: float) -> None:
    for sx in (-1, 1):
        for sy in (-1, 1):
            s.line((x + sx * 20, y + sy * 36 - 2), (x + sx * 36, y + sy * 36 - 2), (x + sx * 36, y + sy * 20 - 2), color=BLUE, width=3.4)
    s.circle(x, y - 2, 22, YELLOW)
    s.dot(x - 8, y - 7, 3.4)
    s.dot(x + 8, y - 7, 3.4)
    s.path(f"M{x - 9} {y + 5}Q{x} {y + 13} {x + 9} {y + 5}")


def first_days() -> Sheet:
    s = Sheet("ktx-nhung-ngay-dau", 760, 610, "Ba chặng khi vào ký túc xá: trước khi đến thì đăng ký, đợi email và đóng phí; ngày nhận phòng thì qua cổng, nộp giấy tờ và dọn vào; những ngày sau thì đăng ký khuôn mặt, nhận thẻ và gửi xe")
    s.text(24, 40, "Từ lúc đăng ký đến lúc ở ổn định", 28, anchor="start")
    rows = (
        (("Trước", "khi đến"), BLUE, (
            (_laptop, "đăng ký online ở", "sv.ktxhcm.edu.vn"),
            (_envelope, "đợi email báo duyệt", "(khoảng 24 giờ)"),
            (_money, "đóng phí trong 3 ngày,", "quá hạn là mất chỗ"))),
        (("Ngày", "nhận phòng"), ORANGE, (
            (_gate, "nhờ bảo vệ cho vào,", "phụ huynh đi cùng được"),
            (_documents, "nộp giấy tờ ở", "ban quản lý cụm nhà"),
            (_door, "nhận phòng,", "dọn đồ vào"))),
        (("Những", "ngày sau"), GREEN, (
            (_face_scan, "đăng ký khuôn mặt để", "qua cổng, đi thang máy"),
            (lambda sheet, x, y: card(sheet, x, y, "KTX", BLUE), "nhận thẻ KTX, thêm", "biển số xe trên web"),
            (lambda sheet, x, y: motorbike(sheet, x, y + 32, 96), "xin thẻ tháng dưới", "hầm xe, hết rất nhanh"))),
    )
    for r, (label, crayon, stops) in enumerate(rows):
        top = 66 + r * 180
        s.box(22, top + 22, 116, 74, crayon)
        s.lines(80, top + 53, label, 23, bold=True)
        for i, (draw, *words) in enumerate(stops):
            x = 236 + i * 200
            draw(s, x, top + 58)
            s.text(x, top + 120, words[0], 19)
            if words[1].endswith(".vn"):
                s.text(x, top + 142, words[1], 17, font="mono")
            else:
                s.text(x, top + 143, words[1], 19)
            s.arrow((x - (92 if i == 0 else 122), top + 58), (x - 68, top + 58), color=SOFT, head=9)
        if r:
            s.line((24, top), (736, top), color=GRAY, width=1.4, dash="3 8")
    return s


def cards_and_gates() -> Sheet:
    s = Sheet("ktx-the-va-cong", 760, 500, "Đi xe máy ra ngoài: quẹt thẻ xe ở hầm, rồi ra cổng trước thì cần thẻ KTX và biển số đã duyệt trên web, ra cổng sau thì chỉ cần thẻ KTX")
    s.text(24, 40, "Đi xe máy ra ngoài: quẹt thẻ nào, ở đâu?", 28, anchor="start")
    ground = 300
    s.box(44, 84, 132, ground - 84, BLUE, plain=PAPER)
    for row in range(5):
        for column in range(3):
            s.box(60 + column * 36, 100 + row * 38, 22, 22, plain=PAPER, width=1.6)
    s.box(24, ground, 190, 98, GRAY, plain=PAPER)
    s.text(119, ground + 26, "hầm xe", 21)
    motorbike(s, 110, ground + 88, 92)
    s.arrow((222, 372), (262, 372), color=SOFT)
    card(s, 318, 372, "XE", ORANGE)
    s.lines(318, 424, ("1. quẹt thẻ xe", "để ra khỏi hầm"), 20)
    s.arrow((374, 356), (428, 206), color=SOFT)
    s.arrow((374, 378), (428, 402), color=SOFT)
    for y, name, crayon in ((168, "Cổng trước", ORANGE), (400, "Cổng sau", GREEN)):
        for post in (442, 520):
            s.box(post, y - 46, 14, 78, crayon, plain=PAPER)
        s.line((456, y - 4), (520, y - 4), color=RED, width=5, dash="9 9")
        s.box(436, y - 72, 104, 28, crayon, plain=PAPER)
        s.text(488, y - 51, name, 20, bold=True)
    card(s, 608, 128, "KTX", BLUE)
    s.text(608, 182, "+", 26, bold=True)
    s.box(560, 192, 96, 42, plain=PAPER)
    s.text(608, 220, "biển số", 21)
    tick(s, 676, 212, 14)
    s.lines(560, 260, ("biển số xe phải được", "duyệt trên web trước"), 20, anchor="start")
    card(s, 608, 372, "KTX", BLUE)
    s.lines(560, 424, ("chỉ cần thẻ KTX: những", "ngày đầu nên đi cổng này"), 19, anchor="start")
    s.text(488, 226, "2. quẹt thẻ KTX", 19)
    s.text(488, 458, "2. quẹt thẻ KTX", 19)
    s.text(24, 486, "Đi bộ thì quét mặt: ở cổng và ở thang máy trong tòa.", 20, SOFT, anchor="start")
    return s


def bus_queue() -> Sheet:
    s = Sheet("ktx-xe-buyt", 760, 400, "Số người đợi xe buýt buổi sáng vẽ thành hình quả chuông, cao nhất từ 7 giờ đến 7 giờ 30, thấp dần về hai phía")
    s.text(24, 40, "Mấy giờ thì đỡ phải chen xe buýt?", 28, anchor="start")
    base, pitch, first = 340, 50, 5.75
    slots = [first + i * 0.25 for i in range(13)]
    height = [7.4 * math.exp(-((at - PEAK) ** 2) / (2 * SPREAD ** 2)) for at in slots]
    for i, (at, tall) in enumerate(zip(slots, height)):
        x, busy = 80 + i * pitch, 7 <= at <= 7.5
        for k in range(max(1, round(tall))):
            y = base - 5 - k * 31
            s.shape([(x - 7, y - 14), (x + 7, y - 14), (x + 10, y), (x - 10, y)], ORANGE if busy else BLUE, width=1.6, plain=PAPER, gap=5)
            s.circle(x, y - 20, 6, width=1.6)
        if i % 2 == 1:
            hour, minute = int(at), round(at % 1 * 60)
            s.text(x, base + 26, f"{hour}h{minute:02d}" if minute else f"{hour}h", 19, SOFT)
    s.arrow((44, base), (736, base), color=GRAY, width=1.8, head=9)
    s.line((330, 84), (330, 74), (430, 74), (430, 84), color=ORANGE, width=3)
    s.text(446, 82, "đông nhất: 7h đến 7h30", 23, anchor="start", bold=True)
    s.lines(60, 226, ("dậy sớm hơn", "thì vắng"), 22, color=SOFT, anchor="start")
    s.arrow((112, 262), (124, 290), color=SOFT, head=9)
    s.lines(566, 200, ("đi muộn hơn cũng vắng,", "miễn là kịp giờ học"), 22, color=SOFT, anchor="start")
    s.arrow((650, 238), (640, 290), color=SOFT, head=9)
    s.text(24, 390, "hình minh họa theo cảm nhận, không phải số liệu đo", 18, SOFT, anchor="start")
    return s


def _bed(s: Sheet, x: float, y: float, w: float, h: float, crayon: str, pillow: str) -> None:
    """A bed seen from above."""
    s.box(x, y, w, h, crayon, plain=PAPER, gap=6, width=1.8)
    if pillow == "left":
        s.box(x + 4, y + 4, 11, h - 8, plain=PAPER, width=1.4)
    else:
        s.box(x + w - 15, y + 4, 11, h - 8, plain=PAPER, width=1.4)


def _wc(s: Sheet, x: float, y: float, w: float, h: float) -> None:
    s.box(x, y, w, h, GREEN, plain=PAPER)
    s.text(x + w / 2, y + h / 2 + 8, "WC", 22, bold=True)


def _large_rooms(s: Sheet, top: float, h: float) -> None:
    """Two rooms with the toilet between them: bunk beds outside, study tables facing the toilet wall."""
    s.box(114, top - 44, 256, 44, GRAY, plain=PAPER)
    s.text(242, top - 15, "ban công lớn", 20, halo=True)
    for x, bed, pillow, table, chair in ((24, 32, "left", 166, 154), (280, 390, "right", 288, 330)):
        s.box(x, top, 180, h, plain=PAPER, width=2.8)
        for y in (top + 16, top + h - 56):
            _bed(s, bed, y, 62, 40, ORANGE, pillow)
            s.box(table, y, 30, 40, YELLOW, plain=PAPER, gap=6, width=1.8)
            s.circle(chair, y + 20, 7, width=1.6)
    _wc(s, 204, top, 76, h)


def _small_room(s: Sheet, top: float, h: float) -> None:
    """One room with its own toilet in the corner, two beds on each side and the study table between them."""
    s.box(590, top - 30, 70, 30, GRAY, plain=PAPER)
    s.text(670, top - 10, "ban công", 19, anchor="start")
    s.box(540, top, 170, h, plain=PAPER, width=2.8)
    for y in (top + 10, top + 52):
        _bed(s, 548, y, 52, 32, BLUE, "left")
        _bed(s, 650, y, 52, 32, BLUE, "right")
    s.box(611, top + 10, 28, 74, YELLOW, plain=PAPER, gap=6, width=1.8)
    _wc(s, 540, top + h - 64, 66, 64)


def _two_beds(s: Sheet, floor: float) -> None:
    """A single bed and a bunk bed seen from the side."""
    s.line((40, floor), (330, floor), color=SOFT)
    for leg in (88, 282):
        s.line((leg, floor), (leg, floor - 62), width=4)
    s.box(88, floor - 56, 194, 24, BLUE, plain=PAPER)
    s.box(96, floor - 74, 40, 17, plain=PAPER)
    s.line((430, floor), (720, floor), color=SOFT)
    for post in (478, 672):
        s.line((post, floor), (post, floor - 158), width=4)
    for level in (30, 112):
        s.box(478, floor - level - 24, 194, 24, ORANGE, plain=PAPER)
        s.box(486, floor - level - 42, 40, 17, plain=PAPER)
    # the ladder is part of the bed: one rail that bends into the post, rungs between the two
    s.path(f"M644 {floor - 136}V{floor - 88}Q646 {floor - 66} 672 {floor - 60}", width=3)
    for rung in (122, 107, 92, 77):
        s.line((644 if rung > 80 else 648, floor - rung), (672, floor - rung), width=2.6, wobble=0.6)


def room_types() -> Sheet:
    s = Sheet("ktx-hai-kieu-phong", 760, 664, "Hai phòng lớn chung một nhà vệ sinh ở giữa, có giường tầng, bàn học và ban công lớn; phòng nhỏ có nhà vệ sinh riêng, bốn giường đơn, bàn học ở giữa và ban công nhỏ")
    s.text(24, 40, "Chọn kiểu phòng, rồi chọn kiểu giường", 28, anchor="start")
    top, h = 112, 160
    _large_rooms(s, top, h)
    _small_room(s, top, h)
    s.text(242, 302, "Nhà vệ sinh chung cho hai phòng", 23, bold=True)
    s.text(242, 328, "rộng hơn, nhiều chỗ để đồ", 21)
    s.text(620, 302, "Nhà vệ sinh trong phòng", 23, bold=True)
    s.text(620, 328, "hẹp hơn, nhưng của riêng phòng", 21)
    for x, crayon, name in ((110, ORANGE, "giường tầng (2 người)"), (350, BLUE, "giường đơn"), (510, YELLOW, "bàn học")):
        s.box(x, 350, 26, 18, crayon, plain=PAPER, gap=6, width=1.8)
        s.text(x + 36, 366, name, 20, anchor="start")
    s.line((24, 388), (736, 388), color=GRAY, width=1.4, dash="3 8")
    _two_beds(s, 562)
    s.text(185, 596, "Giường đơn", 23, bold=True)
    s.text(185, 622, "đa phần ở phòng 4 người", 21)
    s.text(575, 596, "Giường tầng", 23, bold=True)
    s.text(575, 622, "ở phòng 4 đến 8 người", 21)
    s.text(736, 648, "vẽ phác, không theo tỉ lệ", 17, SOFT, anchor="end")
    return s


def _beetle(s: Sheet, x: float, y: float, u: float = 1) -> None:
    """Paederus, head to the left: black head, red-orange thorax, dark wing cases, red-orange belly, black tip."""
    dark = INK
    for leg in (-26, -8, 10):
        for side in (-1, 1):
            s.line((x + leg * u, y + side * 6 * u), (x + (leg - 6) * u, y + side * 20 * u), (x + (leg - 14) * u, y + side * 25 * u), width=1.7 * u, wobble=0.5)
    for side in (-1, 1):
        s.line((x - 52 * u, y + side * 4 * u), (x - 68 * u, y + side * 15 * u), width=1.7 * u)
    s.circle(x - 46 * u, y, 10 * u, plain=dark, width=1.6)
    s.circle(x - 27 * u, y, 11 * u, RED, plain=PAPER, width=1.8)
    s.box(x - 16 * u, y - 11 * u, 24 * u, 22 * u, plain="#2f5f86", width=1.8)
    s.shape([(x + 8 * u, y - 9 * u), (x + 44 * u, y - 7 * u), (x + 44 * u, y + 7 * u), (x + 8 * u, y + 9 * u)], RED, plain=PAPER, width=1.8, gap=5)
    for ring in (17, 26, 35):
        s.line((x + ring * u, y - 8 * u), (x + ring * u, y + 8 * u), width=1.4, wobble=0.3)
    s.shape([(x + 44 * u, y - 7 * u), (x + 62 * u, y), (x + 44 * u, y + 7 * u)], plain=dark, width=1.6)


def choosing_a_room() -> Sheet:
    s = Sheet("ktx-chon-phong", 760, 560, "Ba thứ nên cân nhắc khi chọn phòng: phòng nắng sáng hay nắng chiều, phía đón gió mát hơn nhưng nhiều kiến ba khoang, và ở tầng mấy")
    s.text(24, 40, "Nắng, gió và tầng: ba thứ nên hỏi trước", 28, anchor="start")
    ground, left, w, floor = 400, 290, 180, 19
    s.box(left + w - 34, ground - 17 * floor, 70, 17 * floor, GRAY, plain=PAPER)
    s.text(left + w + 44, ground - 17 * floor + 20, "E2, E3 cao hơn", 18, SOFT, anchor="start")
    s.box(left, ground - 15 * floor, w, 15 * floor, BLUE, plain=PAPER)
    for row in range(15):
        y = ground - (row + 1) * floor + 4
        for column in range(6):
            s.box(left + 10 + column * 28, y, 18, 11, plain=PAPER, width=1.3)
    s.text(left - 10, ground - 15 * floor + 16, "tầng 12 đến 16", 18, SOFT, anchor="end")
    s.text(left - 10, ground - 4, "tầng 1", 18, SOFT, anchor="end")
    s.line((24, ground), (736, ground), width=2.6)
    sun(s, 92, 148, 32, YELLOW)
    s.lines(24, 218, ("nắng buổi sáng:", "hợp với người hay làm", "việc ở phòng buổi chiều"), 20, anchor="start")
    s.arrow((150, 156), (222, 176), color=YELLOW, width=3)
    sun(s, 668, 176, 32, ORANGE)
    s.lines(566, 246, ("nắng buổi chiều:", "hợp với người hay", "làm việc buổi sáng"), 20, anchor="start")
    s.arrow((612, 184), (556, 196), color=ORANGE, width=3)
    for i, y in enumerate((324, 344, 364)):
        start = 44 + i * 14
        s.path(f"M{start} {y}c26 -14 44 -14 66 0s44 14 66 0 38 -12 56 -4", BLUE, 2.8)
        s.line((start + 188 - 11, y - 12), (start + 188, y - 4), (start + 176, y + 2), color=BLUE, width=2.8)
    s.lines(24, 436, ("phía đón gió: mát hơn, nhưng mở cửa sổ", "nhiều thì kiến ba khoang bay vào phòng"), 20, anchor="start")
    s.circle(560, 476, 66, plain=PAPER, width=3)
    s.line((608, 523), (648, 550), width=7, color=SOFT)
    _beetle(s, 562, 476, 0.86)
    s.arrow((404, 456), (484, 470), color=SOFT, head=9)
    s.lines(638, 440, ("dài cỡ 1 cm,", "khoang đen", "xen đỏ cam"), 19, color=SOFT, anchor="start")
    return s


FIGURES = (first_days, cards_and_gates, bus_queue, room_types, choosing_a_room, *PLACES)
