"""Chapter 1 and the course home: the map of the course, one job at a time against several."""
from __future__ import annotations

from sketch import BLUE, GRAY, GREEN, ORANGE, PAPER, PINK, SOFT, YELLOW, Sheet

from .parts import time_axis


def course_map() -> Sheet:
    s = Sheet("ban-do-mon-hoc", 760, 560, "Bản đồ môn học: chương trình của người dùng ở trên, hệ điều hành ở giữa với các chương 2 đến 9, phần cứng ở dưới")
    s.text(24, 38, "Hệ điều hành đứng giữa chương trình và phần cứng", 27, anchor="start")
    s.box(24, 62, 712, 84, YELLOW, gap=11)
    s.text(40, 90, "Chương trình của người dùng", 21, anchor="start", bold=True)
    for i, name in enumerate(("trình duyệt", "trò chơi", "gcc", "shell")):
        s.box(300 + i * 106, 82, 96, 42, plain=PAPER)
        s.text(348 + i * 106, 110, name, 20)
    s.arrow((380, 150), (380, 180), both=True, head=8)
    s.text(394, 172, "lời gọi hệ thống", 19, SOFT, anchor="start", halo=True)

    s.box(24, 186, 712, 252, plain="#fffefa", width=2.8)
    s.text(40, 214, "Hệ điều hành", 21, anchor="start", bold=True)
    s.text(720, 214, "chương 1: tổng quan · chương 2: cấu trúc", 19, SOFT, anchor="end")
    columns = (
        (40, 326, BLUE, "CPU: ai chạy, khi nào?", ("3  Tiến trình và tiểu trình", "4  Định thời CPU", "5  Đồng bộ tiến trình", "6  Deadlock")),
        (394, 326, GREEN, "Bộ nhớ: đặt ở đâu?", ("7  Quản lý bộ nhớ", "8  Bộ nhớ ảo")),
    )
    for x, w, crayon, head, rows in columns:
        s.box(x, 228, w, 194 if len(rows) > 2 else 116, crayon, gap=11)
        s.text(x + 14, 256, head, 21, anchor="start", bold=True)
        for i, row in enumerate(rows):
            s.text(x + 14, 288 + i * 31, row, 22, anchor="start")
    s.box(394, 356, 326, 66, PINK, gap=11)
    s.text(408, 396, "9  Linux và Windows làm thế nào?", 22, anchor="start")

    s.arrow((203, 442), (203, 470), both=True, head=8)
    s.arrow((557, 442), (557, 470), both=True, head=8)
    s.box(24, 476, 712, 62, GRAY, gap=11)
    s.text(40, 514, "Phần cứng", 21, anchor="start", bold=True)
    for x, name in ((160, "CPU"), (400, "RAM"), (510, "đĩa"), (620, "bàn phím, màn hình")):
        w = 96 if x < 600 else 104
        s.box(x, 486, w, 42, plain=PAPER)
        if len(name) < 8:
            s.text(x + w / 2, 514, name, 20)
        else:
            s.lines(x + w / 2, 503, ("bàn phím,", "màn hình"), 17, 1.1)
    return s


def multiprogramming() -> Sheet:
    s = Sheet("ch01-don-chuong-da-chuong", 760, 396, "Hai công việc giống nhau: tính 2 giây, chờ nhập xuất 4 giây, tính 2 giây. Đơn chương mất 16 giây, đa chương mất 10 giây")
    x, w, until = 150, 560, 16
    unit = w / until
    s.text(24, 38, "Khi A chờ nhập/xuất, CPU nên làm gì?", 27, anchor="start")
    s.box(24, 52, 26, 18, BLUE)
    s.box(54, 52, 26, 18, ORANGE)
    s.text(90, 68, "tính toán trên CPU", 19, SOFT, anchor="start")
    s.line((244, 61), (278, 61), color=GRAY, width=2.4, dash="3 6")
    s.text(288, 68, "chờ nhập/xuất, không cần CPU", 19, SOFT, anchor="start")

    def job(name: str, y: float, crayon: str, runs: tuple[tuple[int, int], ...]) -> None:
        s.text(x - 14, y + 23, f"công việc {name}", 21, anchor="end")
        (_, stop), (again, _) = runs
        s.line((x + stop * unit + 5, y + 16), (x + again * unit - 5, y + 16), color=GRAY, width=2.4, dash="3 6")
        for a, b in runs:
            s.box(x + a * unit, y, (b - a) * unit, 32, crayon)

    for top, title, result, second in (
        (106, "Đơn chương: xong A mới tới B", "CPU bận 8 trên 16 giây = 50%", ((8, 10), (14, 16))),
        (254, "Đa chương: A chờ thì B chạy", "CPU bận 8 trên 10 giây = 80%", ((2, 4), (8, 10))),
    ):
        s.text(24, top, title, 22, anchor="start", bold=True)
        s.text(736, top, result, 21, anchor="end")
        job("A", top + 12, BLUE, ((0, 2), (6, 8)))
        job("B", top + 50, ORANGE, second)
        time_axis(s, x, top + 96, w, until, 2, "giây")
    return s


FIGURES = (course_map, multiprogramming)
