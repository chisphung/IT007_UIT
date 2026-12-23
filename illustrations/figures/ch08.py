"""Chapter 8: three replacement algorithms on one reference string, and Belady's anomaly."""
from __future__ import annotations

from simulate import faults
from sketch import BLUE, GRAY, INK, ORANGE, SOFT, Sheet

REFS = (7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1)
BELADY = (1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5)


def replacement() -> Sheet:
    s = Sheet("ch08-thay-trang", 760, 640, "Cùng một chuỗi truy cập với 3 khung trang: FIFO có 15 lỗi trang, OPT có 9, LRU có 12")
    s.text(24, 38, "Cùng chuỗi truy cập, 3 khung trang: thay trang nào?", 26, anchor="start")
    s.box(24, 54, 24, 20, ORANGE)
    s.text(58, 71, "trang vừa được nạp vào: một lỗi trang (page fault)", 19, SOFT, anchor="start")
    x, cell = 24, 35.6
    rules = (("FIFO", "bỏ trang được nạp vào sớm nhất"), ("OPT", "bỏ trang mà lâu nữa mới cần tới"), ("LRU", "bỏ trang lâu nhất chưa được dùng"))
    for k, (kind, rule) in enumerate(rules):
        top = 104 + k * 180
        steps = faults(REFS, 3, kind)
        s.text(x, top + 4, kind, 24, anchor="start", bold=True)
        s.text(x + 62, top + 4, rule, 20, SOFT, anchor="start")
        s.text(736, top + 4, f"{sum(step.fault for step in steps)} lỗi trang", 23, anchor="end", bold=True)
        for i, step in enumerate(steps):
            left = x + i * cell
            s.text(left + cell / 2, top + 34, str(step.page), 21, SOFT)
            for row, page in enumerate(step.frames):
                y = top + 44 + row * 30
                new = step.fault and page == step.page
                s.box(left + 2, y, cell - 4, 28, ORANGE if new else "", color=INK if step.fault else GRAY, width=1.8 if step.fault else 1.2, gap=7, plain="" if new else "#fffefa")
                if page is not None:
                    s.text(left + cell / 2, y + 21, str(page), 20, INK if step.fault else SOFT)
    return s


def belady() -> Sheet:
    s = Sheet("ch08-belady", 760, 420, "Số lỗi trang theo số khung trang với chuỗi 1 2 3 4 1 2 5 1 2 3 4 5: FIFO tăng từ 9 lên 10 khi thêm khung thứ tư, LRU thì không bao giờ tăng")
    s.text(24, 38, "Nghịch lý Belady: thêm bộ nhớ mà lại lỗi nhiều hơn", 26, anchor="start")
    s.text(24, 66, "chuỗi truy cập " + " ".join(map(str, BELADY)), 20, SOFT, anchor="start")
    x0, y0, dx, dy = 96, 372, 92, 21
    frames = range(1, 7)
    for value in range(0, 13, 4):
        s.line((x0 - 6, y0 - value * dy), (x0 + 5.4 * dx, y0 - value * dy), color=GRAY if value else INK, width=1.2 if value else 2.2, dash="3 7" if value else "")
        s.text(x0 - 16, y0 - value * dy + 6, str(value), 18, SOFT, anchor="end")
    s.text(24, 94, "số lỗi trang", 19, SOFT, anchor="start")
    s.text(x0 + 5.4 * dx + 14, y0 + 26, "số khung trang", 19, SOFT, anchor="start")
    counts = {kind: [sum(step.fault for step in faults(BELADY, n, kind)) for n in frames] for kind in ("LRU", "FIFO")}
    for n in frames:
        s.text(x0 + (n - 1) * dx, y0 + 26, str(n), 19, SOFT)
    for kind, color in (("LRU", BLUE), ("FIFO", ORANGE)):
        points = [(x0 + (n - 1) * dx, y0 - count * dy) for n, count in zip(frames, counts[kind])]
        s.line(*points, color=color, width=3, wobble=1)
        for point in points:
            s.dot(*point, 6, color)
    s.text(x0 + 2 * dx - 4, y0 - 9 * dy + 34, "9", 23, bold=True, halo=True)
    s.text(x0 + 3 * dx + 4, y0 - 10 * dy - 14, "10", 23, bold=True)
    s.text(x0 + 3.0 * dx + 36, y0 - 10 * dy - 14, "FIFO: 4 khung lại tệ hơn 3 khung", 21, anchor="start")
    s.line((x0 + 3 * dx - 2, y0 - 8 * dy + 10), (x0 + 3 * dx - 24, y0 - 5.4 * dy), color=GRAY, width=1.6)
    s.lines(x0 + 1.9 * dx - 30, y0 - 4.5 * dy, ("LRU: thêm khung thì", "không bao giờ tệ hơn"), 21, 1.2, halo=True)
    return s


FIGURES = (replacement, belady)
