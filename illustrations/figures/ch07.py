"""Chapter 7: the two kinds of fragmentation, the four fits, and one address going through a page table."""
from __future__ import annotations

from simulate import fit
from sketch import BLUE, GRAY, GREEN, INK, ORANGE, PAPER, PINK, SOFT, YELLOW, Sheet

HOLES, REQUEST = (100, 500, 200, 300, 600), 212


def fragmentation() -> Sheet:
    s = Sheet("ch07-phan-manh", 760, 420, "Phân mảnh ngoại: tổng vùng trống đủ nhưng bị chia nhỏ. Phân mảnh nội: phần thừa bên trong vùng đã cấp")
    s.text(24, 38, "Hai kiểu phí bộ nhớ", 27, anchor="start")

    def column(x: float, title: str, cells: tuple[tuple[int, str, str], ...]) -> list[float]:
        s.text(x + 65, 76, title, 20, SOFT)
        y, tops = 88.0, []
        for size, name, crayon in cells:
            h = size * 0.29
            s.box(x, y, 130, h, crayon, plain="" if crayon else PAPER)
            s.text(x + 65, y + h / 2 + 7, name, 19, INK if crayon else SOFT)
            tops.append(y)
            y += h
        return tops

    column(24, "phân mảnh ngoại", ((200, "P1", BLUE), (150, "trống 150K", ""), (250, "P2", ORANGE), (150, "trống 150K", ""), (150, "P3", GREEN), (100, "trống 100K", "")))
    s.lines(170, 130, ("Trống tất cả 400K,", "nhưng P4 cần 300K", "liền nhau: không", "xếp vào được."), 21, 1.25, anchor="start")
    s.box(172, 246, 100, 87, PINK)
    s.text(222, 297, "P4 300K", 20)
    s.lines(170, 362, ("Cách chữa: dồn lại", "hoặc dùng phân trang."), 20, 1.25, anchor="start", color=SOFT)
    s.line((372, 64), (372, 396), color=GRAY, width=1.6, dash="3 7")
    tops = column(396, "phân mảnh nội", ((256, "", ""), (256, "", ""), (256, "", ""), (232, "", "")))
    for top, used, name, crayon in zip(tops, (212, 256, 130), ("P1 212K", "P2 256K", "P3 130K"), (BLUE, ORANGE, GREEN)):
        s.box(396, top, 130, used * 0.29, crayon)
        s.text(461, top + used * 0.145 + 7, name, 19)
    s.text(461, tops[3] + 38, "phân vùng 256K", 18, SOFT)
    s.lines(546, 118, ("Mỗi phân vùng cố định", "256K. P3 chỉ cần 130K", "nhưng vẫn chiếm cả ô:", "126K bị bỏ phí bên", "trong, không ai khác", "dùng được."), 21, 1.25, anchor="start")
    s.arrow((544, 258), (530, 284), color=SOFT, head=8)
    s.lines(546, 304, ("Phân trang vẫn bị,", "nhưng ít: trung bình", "nửa trang mỗi tiến trình."), 20, 1.25, anchor="start", color=SOFT)
    return s


def placement() -> Sheet:
    s = Sheet("ch07-chien-luoc-cap-phat", 760, 360, "Yêu cầu 212K được đặt vào vùng trống nào theo first-fit, best-fit, next-fit và worst-fit")
    s.text(24, 38, "Tiến trình cần 212K: đặt vào vùng trống nào?", 27, anchor="start")
    x, unit, gap = 24, 0.355, 20
    lefts = []
    for hole in HOLES:
        lefts.append(x)
        x += hole * unit + gap
    last = 1  # the previous request was served from the second hole
    picks = (
        ("first-fit", "vùng đủ lớn đầu tiên tính từ đầu", fit(HOLES, REQUEST, "first"), BLUE),
        ("next-fit", "như first-fit, nhưng tìm tiếp từ sau vùng 500K vừa cấp lần trước", fit(HOLES, REQUEST, "next", start=last + 1), YELLOW),
        ("best-fit", "vùng nhỏ nhất mà vẫn đủ", fit(HOLES, REQUEST, "best"), GREEN),
        ("worst-fit", "vùng lớn nhất", fit(HOLES, REQUEST, "worst"), ORANGE),
    )
    y = 60
    for name, how, index, crayon in picks:
        s.text(24, y + 14, name, 21, anchor="start", bold=True)
        s.text(118, y + 14, f"{how}: thừa {HOLES[index] - REQUEST}K", 19, SOFT, anchor="start")
        for i, (left, hole) in enumerate(zip(lefts, HOLES)):
            s.box(left, y + 22, hole * unit, 32, plain=PAPER, color=INK if i == index else GRAY, width=2.2 if i == index else 1.6)
            if i == index:
                s.box(left, y + 22, REQUEST * unit, 32, crayon)
                s.text(left + REQUEST * unit / 2, y + 45, "212K", 19)
            else:
                s.text(left + hole * unit / 2, y + 45, f"{hole}K", 18, SOFT)
        y += 73
    return s


def paging() -> Sheet:
    page_size, address = 1024, 2 * 1024 + 300
    table = (5, 1, 6, 3)
    page, offset = divmod(address, page_size)
    physical = table[page] * page_size + offset
    s = Sheet("ch07-doi-dia-chi-phan-trang", 760, 430, f"Địa chỉ luận lý {address} thuộc trang {page}, độ dời {offset}; bảng trang cho khung {table[page]}, địa chỉ vật lý là {physical}")
    s.text(24, 38, f"Trang 1024 byte: địa chỉ luận lý {address} nằm ở đâu?", 26, anchor="start")
    s.text(24, 66, f"{address} = {page} × 1024 + {offset}, tức là trang {page}, độ dời {offset}", 21, SOFT, anchor="start")
    s.text(92, 104, "tiến trình", 20, bold=True)
    s.text(310, 104, "bảng trang", 20, bold=True)
    s.text(558, 104, "bộ nhớ vật lý", 20, bold=True)
    crayons = (BLUE, ORANGE, GREEN, YELLOW)
    for i, crayon in enumerate(crayons):
        s.box(36, 116 + i * 56, 112, 56, crayon, width=3.2 if i == page else 2.2)
        s.text(92, 151 + i * 56, f"trang {i}", 21, bold=i == page)
        s.text(262, 151 + i * 56, str(i), 20, SOFT)
        s.box(278, 124 + i * 56, 64, 40, crayon if i == page else "", plain="" if i == page else PAPER)
        s.text(310, 151 + i * 56, str(table[i]), 23, bold=i == page)
    for frame in range(8):
        y = 116 + frame * 35
        owner = table.index(frame) if frame in table else None
        s.box(500, y, 116, 35, crayons[owner] if owner is not None else "", plain="" if owner is not None else PAPER, width=3.2 if owner == page else 2.2)
        s.text(486, y + 24, str(frame), 19, SOFT, anchor="end")
        if owner is not None:
            s.text(558, y + 25, f"trang {owner}", 20, bold=owner == page)
    y_page = 144 + page * 56
    s.arrow((152, y_page), (248, y_page), width=2.6)
    s.arrow((346, y_page), (466, 116 + table[page] * 35 + 17), width=2.6)
    s.text(424, y_page - 4, f"khung {table[page]}", 20, SOFT, halo=True)
    s.lines(628, 116 + table[page] * 35 + 4, (f"{table[page]} × 1024 + {offset}", f"= {physical}"), 21, 1.2, anchor="start", bold=False)
    s.text(24, 386, "Số trang đổi thành số khung, độ dời giữ nguyên.", 21, anchor="start", bold=True)
    s.text(24, 412, "Trang và khung cùng kích thước nên không cần đổi độ dời.", 19, SOFT, anchor="start")
    return s


FIGURES = (fragmentation, placement, paging)
