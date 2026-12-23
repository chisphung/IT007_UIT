"""IELTS Writing: the hour, choosing how to write, the shape of an essay, main features on a chart."""
from __future__ import annotations

from sketch import BLUE, GRAY, GREEN, ORANGE, PAPER, PINK, RED, SOFT, YELLOW, Sheet, text_width

from .ielts_data import opposite_way, same_way
from .ielts_shapes import FIGURES as SHAPES
from .parts import number
from .study import axes, pie_icon

# minutes, name, colour
SIXTY = ((20, "Task 1", BLUE), (40, "Task 2", ORANGE))
# minutes, what to do, colour, whether the number comes from the note
FORTY = (
    (2, ("gạch", "chân", "đề"), GRAY, False), (5, ("dàn ý hai", "thân bài"), YELLOW, True), (20, ("viết hai đoạn thân bài",), ORANGE, False),
    (8, ("mở bài,", "kết bài"), BLUE, False), (5, ("soát", "lỗi"), GREEN, False),
)
# spending on roads, % of the budget, read off the bar chart in the exercise
YEARS = (1990, 1995, 2000, 2005)
ROADS = {"Italy": (22, 20, 23.5, 19), "Portugal": (27, 24, 22.5, 20), "UK": (10, 9, 12, 8), "USA": (11, 10, 13.5, 15)}


def sixty_minutes() -> Sheet:
    s = Sheet("ielts-60-phut-viet", 760, 380, "60 phút chia thành khoảng 20 phút cho Task 1 và khoảng 40 phút cho Task 2; điểm chia một phần ba và hai phần ba")
    s.text(24, 40, "60 phút, hai bài viết", 28, anchor="start")
    total, left, wide = sum(minutes for minutes, *_ in SIXTY), 118, 618
    for y, label, unit in ((78, "thời gian", "phút"), (182, "điểm", "")):
        s.text(104, y + 38, label, 22, SOFT, anchor="end")
        x = float(left)
        for minutes, name, color in SIXTY:
            w = wide * minutes / total
            s.box(x, y, w, 62, color, plain=PAPER)
            s.text(x + w / 2, y + 39, f"khoảng {minutes} phút" if unit else ("1/3" if minutes < 30 else "2/3"), 23, bold=True)
            if unit:
                s.text(x + w / 2, y + 88, name, 24, bold=True)
            x += w
    x = float(left)
    for (minutes, _, _), words, what in zip(SIXTY, (150, 250), ("tả một hình", "bàn một vấn đề xã hội")):
        w = wide * minutes / total
        s.text(x + w / 2, 280, f"ít nhất {words} từ", 23)
        s.text(x + w / 2, 308, what, 20, SOFT)
        x += w
    s.text(24, 360, "Task 2 tính điểm gấp đôi, nên đừng để Task 1 ăn quá 20 phút.", 20, SOFT, anchor="start")
    return s


def forty_minutes() -> Sheet:
    s = Sheet("ielts-40-phut-task-2", 760, 300, "40 phút của Task 2: gạch chân đề 2 phút, dàn ý 5 phút, viết hai thân bài 20 phút, mở bài và kết bài 8 phút, soát lỗi 5 phút")
    s.text(24, 40, "40 phút cho Task 2", 28, anchor="start")
    unit, x, top, at = 712 / sum(minutes for minutes, *_ in FORTY), 24.0, 128, 0
    for minutes, what, color, noted in FORTY:
        w = minutes * unit
        s.box(x, top, w, 74, color, plain=PAPER)
        s.text(x + w / 2, top + 46, f"{minutes}{' phút' if w > 80 else chr(39)}", 23, bold=True)
        s.lines(x + w / 2 + (4 if minutes == 2 else 0), top - 12 - 22.8 * (len(what) - 1), what, 19)
        if at:
            s.text(x, top + 98, str(at), 17, SOFT)
        at += minutes
        x += w
    s.text(28, top + 98, "0", 17, SOFT)
    s.text(728, top + 98, str(at), 17, SOFT)
    s.text(24, 262, "Mốc 5 phút lập dàn ý là từ ghi chú. Các mốc khác là gợi ý, chỉnh theo tốc độ viết của mình.", 18, SOFT, anchor="start")
    s.text(24, 286, "Viết thân bài trước, mở bài và kết bài sau.", 18, SOFT, anchor="start")
    return s


def _chart(s: Sheet, x: float, y: float, kind: str) -> None:
    """The four kinds of picture, 130 wide."""
    s.box(x - 65, y - 44, 130, 88, plain=PAPER, width=2)
    if kind == "dates":
        s.line((x - 52, y + 28), (x + 52, y + 28), color=GRAY, width=1.6)
        s.line((x - 46, y + 12), (x - 16, y - 14), (x + 14, y - 2), (x + 48, y - 30), color=BLUE, width=3.4, wobble=0.6)
        for k, year in enumerate(("1990", "2000", "2010")):
            s.text(x - 44 + k * 44, y + 41, year, 13, SOFT)
    elif kind == "moment":
        pie_icon(s, x - 28, y - 4, 25)
        for k, h in enumerate((22, 46, 34)):
            s.box(x + 12 + k * 15, y + 22 - h, 11, h, ORANGE, plain=PAPER, width=1.4, gap=4)
        s.text(x, y + 40, "2012", 13, SOFT)
    elif kind == "map":
        for side, more in ((-1, False), (1, True)):
            left = x + (-60 if side < 0 else 6)
            s.box(left, y - 36, 54, 72, GREEN, plain=PAPER, width=1.6, gap=7)
            s.path(f"M{left + 2} {y + 14}q14 -12 26 0t24 -4", BLUE, 3.4)
            s.box(left + 8, y - 26, 14, 12, PINK, plain=PAPER, width=1.4, gap=4)
            if more:
                s.box(left + 30, y - 24, 16, 20, ORANGE, plain=PAPER, width=1.6, gap=4)
    else:
        for k, color in enumerate((YELLOW, ORANGE, GREEN)):
            s.circle(x - 42 + k * 42, y, 14, color, width=1.8)
            s.text(x - 42 + k * 42, y + 7, str(k + 1), 18)
            if k < 2:
                s.arrow((x - 25 + k * 42, y), (x - 15 + k * 42, y), width=2, head=7)


def choose_the_way() -> Sheet:
    s = Sheet("ielts-chon-cach-viet", 760, 470, "Bốn lối đi: có nhiều mốc thời gian thì tả thay đổi, một thời điểm thì so sánh, bản đồ thì nói thêm mất đổi, quy trình thì kể từng bước bằng câu bị động")
    s.text(24, 40, "Nhìn hình trước, chọn cách viết sau", 28, anchor="start")
    ways = (
        ("dates", BLUE, ("nhiều mốc", "thời gian"), ("tăng, giảm,", "giữ nguyên"), ("rose to …", "remained stable")),
        ("moment", ORANGE, ("một", "thời điểm"), ("lớn, nhỏ,", "gấp mấy lần"), ("twice as high as", "the largest share")),
        ("map", GREEN, ("bản đồ", "trước và sau"), ("thêm gì, mất gì,", "đổi thành gì"), ("was replaced by", "was built")),
        ("steps", YELLOW, ("quy trình", "từng bước"), ("kể theo thứ tự,", "câu bị động"), ("is heated", "After that, …")),
    )
    for i, (kind, color, seen, say, english) in enumerate(ways):
        mid = 108 + i * 181
        _chart(s, mid, 116, kind)
        s.lines(mid, 190, seen, 22, bold=True)
        s.arrow((mid, 226), (mid, 258), color=SOFT)
        s.box(mid - 84, 264, 168, 78, color, plain=PAPER)
        s.lines(mid, 298, say, 22)
        s.lines(mid, 380, english, 21, color=SOFT)
    s.text(24, 450, "Hình không ghi năm thì cũng là một thời điểm: so sánh, đừng viết tăng hay giảm.", 19, SOFT, anchor="start")
    return s


def four_paragraphs() -> Sheet:
    s = Sheet("ielts-bon-doan-task-1", 760, 480, "Một trang giấy chia bốn đoạn: viết lại đề, overview, nhóm thông tin thứ nhất, nhóm thông tin thứ hai")
    s.text(24, 40, "Một bài Task 1 trông ra sao?", 28, anchor="start")
    s.box(24, 62, 330, 396, plain=PAPER, width=2.6)
    blocks = (
        (76, 44, 2, GRAY, "Intro", ("viết lại đề bằng lời của mình, một câu",), "không số"),
        (134, 74, 3, ORANGE, "Overview", ("hai điểm lớn nhất của cả hình,", "hai câu"), "không số"),
        (222, 106, 5, BLUE, "Thân bài 1", ("nhóm thông tin thứ nhất,", "ví dụ những nước cùng tăng"), "có số, có so sánh"),
        (342, 106, 5, GREEN, "Thân bài 2", ("nhóm thông tin thứ hai,", "ví dụ những nước cùng giảm"), "có số, có so sánh"),
    )
    for top, h, rows, color, name, what, digits in blocks:
        s.box(38, top, 302, h, color, width=1.6)
        for row in range(rows):
            y = top + (row + 1) * h / (rows + 1)
            s.line((52, y), (326 - (110 if row == rows - 1 else 0), y), color=SOFT, width=1.8)
        mid = top + h / 2
        s.arrow((392, mid), (350, mid), color=SOFT, head=9)
        first = mid - 16 if h < 60 else mid - 22
        s.text(402, first + 6, name, 24, anchor="start", bold=True)
        s.text(402 + text_width(name, 24) + 14, first + 6, digits, 19, RED if digits.startswith("không") else GREEN, anchor="start")
        s.lines(402, first + 32, what, 20, anchor="start")
    return s


def main_features() -> Sheet:
    s = Sheet("ielts-main-features", 760, 470, "Chi cho đường sá của bốn nước từ 1990 đến 2005: Bồ Đào Nha cao nhất, Anh thấp nhất, Ý và Anh lên xuống giống nhau, Bồ Đào Nha giảm còn Mỹ tăng")
    s.text(24, 40, "Main features của biểu đồ chi cho đường sá", 28, anchor="start")
    across, up = axes(s, 66, 92, 330, 308, 30, 5, YEARS, "% ngân sách")
    colors = {"Italy": GREEN, "Portugal": ORANGE, "UK": BLUE, "USA": PINK}
    places = {"Portugal": -8, "Italy": 14, "USA": 0, "UK": 6}
    for country, values in ROADS.items():
        points = [(across(year), up(value)) for year, value in zip(YEARS, values)]
        s.line(*points, color=colors[country], width=4, wobble=0.6)
        for point in points:
            s.dot(*point, 5, colors[country])
        s.text(points[-1][0] + 14, points[-1][1] + 7 + places[country], country, 21, anchor="start", bold=True)
    assert same_way(ROADS["Italy"], ROADS["UK"]) and opposite_way(ROADS["Portugal"], ROADS["USA"])
    spread = max(max(values) - min(values) for values in ROADS.values())
    facts = (
        (ORANGE, "Cao nhất: Portugal", "trừ năm 2000, Italy nhỉnh hơn"), (BLUE, "Thấp nhất: UK", "suốt cả bốn mốc"),
        (GREEN, "Giống nhau: Italy và UK", "giảm, tăng, rồi giảm"), (PINK, "Ngược nhau: Portugal và USA", "một bên giảm, một bên tăng"),
        (GRAY, "Không thay đổi mạnh", f"không nước nào lệch quá {number(spread)} điểm"),
    )
    for i, (color, head, detail) in enumerate(facts):
        y = 76 + i * 68
        s.box(490, y, 10, 50, color, width=1.4, gap=4)
        s.text(510, y + 20, head, 21, anchor="start", bold=True)
        s.text(510, y + 45, detail, 18.5, SOFT, anchor="start")
    s.text(24, 456, "Vẽ lại từ biểu đồ cột của đề, số đọc bằng mắt.", 18, SOFT, anchor="start")
    return s


FIGURES = (sixty_minutes, forty_minutes, choose_the_way, four_paragraphs, main_features, *SHAPES)
