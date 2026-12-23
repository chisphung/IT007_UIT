"""IELTS Writing: words for a line that goes up and down, places on a map, three ways to build a paragraph."""
from __future__ import annotations

from sketch import BLUE, GRAY, GREEN, ORANGE, PAPER, PINK, SOFT, YELLOW, Sheet, text_width

from .study import axes

ABROAD = ((1970, 0.4), (1985, 1.4), (2000, 0.8))  # an example, in millions of students


def trend_words() -> Sheet:
    s = Sheet("ielts-tu-ta-xu-huong", 760, 430, "Số sinh viên đi du học, số liệu ví dụ: 0,4 triệu năm 1970, đỉnh 1,4 triệu năm 1985, còn 0,8 triệu năm 2000, kèm từ tiếng Anh để tả từng đoạn")
    s.text(24, 40, "Một đường, bốn chỗ cần tả", 28, anchor="start")
    s.text(736, 40, "số liệu ví dụ", 18, SOFT, anchor="end")
    across, up = axes(s, 84, 116, 560, 250, 1.6, 0.4, tuple(year for year, _ in ABROAD), "triệu sinh viên")
    points = [(across(year), up(value)) for year, value in ABROAD]
    s.line(*points, color=BLUE, width=5, wobble=1)
    for point in points:
        s.dot(*point, 7, BLUE)
    s.lines(points[0][0] + 14, points[0][1] + 34, ("started at", "0.4 million"), 20, anchor="start", halo=True)
    s.lines(166, 164, ("rose sharply", "a dramatic rise"), 22, bold=True, halo=True)
    s.lines(points[1][0], points[1][1] - 40, ("peaked at 1.4 million",), 22, bold=True, halo=True)
    s.text(points[1][0], points[1][1] - 16, "reached a peak of", 19, SOFT, halo=True)
    s.lines(590, 150, ("dropped", "a final decline"), 22, bold=True, halo=True)
    s.lines(points[2][0] - 8, points[2][1] + 36, ("ended at", "0.8 million"), 20, halo=True)
    s.text(24, 418, "Ghi số bằng tiếng Anh thì dùng dấu chấm: 1.4 million, không phải 1,4 million.", 19, SOFT, anchor="start")
    return s


def _campus(s: Sheet, x: float, y: float, label: float = 62) -> None:
    s.box(x, y, 104, 104, GREEN, plain=PAPER, width=2.4)
    s.text(x + 52, y + label, "campus", 18, SOFT)


def _dorm(s: Sheet, x: float, y: float, w: float = 44, h: float = 22) -> None:
    s.box(x, y, w, h, ORANGE, plain=PAPER, width=2)
    if w >= 40:
        s.text(x + w / 2, y + h / 2 + 6, "dorm", 17)


def map_words() -> Sheet:
    s = Sheet("ielts-gioi-tu-ban-do", 760, 330, "Năm bản đồ nhỏ cho năm giới từ: in là bên trong, from to là trải từ nơi này sang nơi kia, to là bên ngoài về một phía, at là ngay một điểm, on là trên đường ranh")
    s.text(24, 40, "Đổi giới từ là đổi chỗ", 28, anchor="start")
    s.arrow((716, 58), (716, 24), color=SOFT, head=9)
    s.text(698, 40, "N", 20, SOFT, bold=True)
    names = (("in", "bên trong"), ("from … to …", "trải từ … sang …"), ("to", "bên ngoài"), ("at", "ngay một điểm"), ("on", "trên đường ranh"))
    where = (("the north",), ("north, east",), ("the south",), ("the western gate",), ("the northern edge",))
    top = 96
    for i, ((word, viet), place) in enumerate(zip(names, where)):
        mid = 96 + i * 144
        x = mid - 52
        _campus(s, x, top, 92 if word == "at" else 62)
        if word == "in":
            _dorm(s, x + 30, top + 10)
        elif word.startswith("from"):
            s.shape([(x + 30, top + 6), (x + 98, top + 6), (x + 98, top + 82), (x + 78, top + 82), (x + 78, top + 28), (x + 30, top + 28)], ORANGE, plain=PAPER, width=2)
            s.text(x + 60, top + 23, "dorm", 17)
        elif word == "to":
            _dorm(s, x + 30, top + 122)
        elif word == "at":
            s.box(x - 5, top + 34, 10, 34, plain=PAPER, color=PAPER)
            for post in (34, 68):
                s.line((x - 9, top + post), (x + 9, top + post), width=4)
            _dorm(s, x + 12, top + 40)
        else:
            _dorm(s, x + 30, top - 12)
        s.text(mid, 268, word, 25, bold=True)
        s.text(mid, 290, place[0], 17.5, SOFT)
        s.text(mid, 313, viet, 19)
    return s


def _chain(s: Sheet, y: float, title: str, blocks: tuple[tuple[str, str, str], ...]) -> None:
    s.text(24, y, title, 22, anchor="start", bold=True)
    gap = 18
    wide = (712 - gap * 4) / 5
    x = 24.0
    for i, (english, viet, color) in enumerate(blocks):
        s.box(x, y + 14, wide, 66, color, plain=PAPER)
        size = 21 if text_width(english, 21) < wide - 10 else 18
        s.text(x + wide / 2, y + 42, english, size, bold=True)
        s.text(x + wide / 2, y + 66, viet, 18)
        if i:
            s.arrow((x - gap + 2, y + 47), (x - 3, y + 47), width=2.2, head=8)
        x += wide + gap


def body_paragraph() -> Sheet:
    s = Sheet("ielts-cau-truc-than-bai", 760, 456, "Ba cách dựng một đoạn thân bài: bảo vệ ý của mình, phản bác ý người khác, và gộp cả hai")
    s.text(24, 40, "Ba cách dựng một đoạn thân bài", 28, anchor="start")
    topic, why = ("Topic sentence", "nêu ý chính", BLUE), ("Explanation", "vì sao đúng", YELLOW)
    counter = ("Counter", "phản bác", PINK)
    _chain(s, 82, "1. Bảo vệ ý của mình", (topic, why, ("Example", "ví dụ cụ thể", GREEN), ("Discuss", "bàn thêm", ORANGE), ("Link", "nối về câu hỏi", GRAY)))
    _chain(s, 200, "2. Phản bác ý của phía bên kia", (("Point", "họ nói gì", BLUE), ("Explain", "vì sao họ nghĩ vậy", YELLOW), counter))
    _chain(s, 318, "3. Gộp cả hai", (topic, why, ("Acknowledge", "nhắc lời phản đối", ORANGE), counter))
    s.text(24, 438, "Mỗi đoạn chỉ làm một ý, nhưng làm cho hết.", 19, SOFT, anchor="start")
    return s


FIGURES = (trend_words, map_words, body_paragraph)
