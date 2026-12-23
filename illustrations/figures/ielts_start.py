"""IELTS: the four skills, and how to go through Listening and Reading."""
from __future__ import annotations

import math

from sketch import BLUE, GRAY, GREEN, INK, ORANGE, PAPER, PINK, RED, SOFT, YELLOW, Sheet, text_width

from .doodles import paper, person, tick
from .study import bubble, headphones, magnifier, open_book, pencil


def _writing(s: Sheet, x: float, y: float) -> None:
    paper(s, x - 10, y, 62, 76)
    pencil(s, x + 26, y + 2, 74, -58, ORANGE)


def _talking(s: Sheet, x: float, y: float) -> None:
    bubble(s, x - 18, y - 16, 68, 40, (x - 40, y + 22), PINK)
    bubble(s, x + 20, y + 14, 68, 40, (x + 44, y + 50), "")
    for i in range(3):
        s.dot(x - 34 + i * 16, y - 16, 4)
        s.dot(x + 4 + i * 16, y + 14, 4)


def four_skills() -> Sheet:
    s = Sheet("ielts-bon-ky-nang", 760, 330, "Bốn phần thi của IELTS Academic: Listening khoảng 30 phút, Reading 60 phút, Writing 60 phút, Speaking 11 đến 14 phút")
    s.text(24, 40, "Bốn phần thi, bốn kỹ năng", 28, anchor="start")
    cards = (
        ("Listening", BLUE, lambda x, y: headphones(s, x, y + 4, 36, BLUE), "khoảng 30 phút", "4 phần, 40 câu hỏi"),
        ("Reading", GREEN, lambda x, y: open_book(s, x, y, 104, GREEN), "60 phút", "3 bài đọc, 40 câu hỏi"),
        ("Writing", ORANGE, lambda x, y: _writing(s, x, y), "60 phút", "2 bài viết"),
        ("Speaking", PINK, lambda x, y: _talking(s, x, y), "11 đến 14 phút", "3 phần, nói với giám khảo"),
    )
    for i, (name, color, draw, minutes, what) in enumerate(cards):
        left = 24 + i * 180
        s.box(left, 66, 172, 236, plain=PAPER)
        s.box(left, 66, 172, 10, color, width=1.6, gap=5)
        draw(left + 86, 134)
        s.text(left + 86, 214, name, 28, bold=True)
        s.text(left + 86, 246, minutes, 22)
        s.text(left + 86, 276, what, 17.5, SOFT)
    return s


def _ear(s: Sheet, x: float, y: float) -> None:
    headphones(s, x, y, 17, BLUE)


def _eye(s: Sheet, x: float, y: float) -> None:
    s.path(f"M{x - 20} {y}Q{x} {y - 21} {x + 20} {y}Q{x} {y + 21} {x - 20} {y}Z", width=2.2, fill=PAPER)
    s.circle(x, y, 7, GREEN, width=1.8)
    s.dot(x, y, 3.4)


def read_ahead() -> Sheet:
    s = Sheet("ielts-nghe-doc-truoc", 760, 330, "Trong lúc tai nghe Part 1 thì mắt đọc trước Part 2 rồi Part 3, đến giờ đọc đề của Part 2 thì đọc lại Part 2")
    s.text(24, 40, "Tai nghe phần này, mắt đọc phần sau", 28, anchor="start")
    _ear(s, 52, 104)
    s.text(52, 146, "tai nghe", 19)
    _eye(s, 52, 222)
    s.text(52, 260, "mắt đọc", 19)
    top, low = 78, 192
    for x, w, rows, color in (
        (104, 292, ("Part 1", "phần dễ nhất"), BLUE), (396, 96, ("giờ đọc đề", "Part 2"), ""), (492, 144, ("Part 2",), BLUE), (644, 92, ("Part 3,", "Part 4"), BLUE),
    ):
        s.box(x, top, w, 56, color, dash="" if color else "6 6", plain=PAPER)
        s.lines(x + w / 2, top + (35 if len(rows) == 1 else 24), rows, 20)
    for x, w, rows, color in (
        (104, 200, ("đọc trước Part 2",), YELLOW), (304, 92, ("đọc trước", "Part 3"), ORANGE), (396, 96, ("đọc lại", "Part 2"), YELLOW), (492, 144, ("làm Part 2",), GREEN),
    ):
        s.box(x, low, w, 56, color, plain=PAPER)
        s.lines(x + w / 2, low + (35 if len(rows) == 1 else 24), rows, 20)
    s.line((304, top + 60), (304, low - 4), color=RED, width=2, dash="5 6")
    s.text(296, 166, "đã có đủ đáp án Part 1", 19, RED, anchor="end")
    s.text(644, low + 26, "cứ thế", 20, SOFT, anchor="start")
    s.text(644, low + 50, "cho đến hết", 20, SOFT, anchor="start")
    s.text(24, 312, "Vẽ để dễ hình dung thứ tự, không theo đúng số phút.", 18, SOFT, anchor="start")
    return s


def agreed_answer() -> Sheet:
    s = Sheet("ielts-nghe-motif", 760, 440, "Người thứ nhất đề nghị phỏng vấn, người thứ hai không đồng ý và đề nghị khảo sát, người thứ nhất đồng ý, nên đáp án là khảo sát")
    s.text(24, 40, "Đáp án là ý cả hai cùng đồng ý", 28, anchor="start")
    person(s, 66, 330, 104, BLUE)
    person(s, 694, 330, 104, PINK)
    s.text(66, 356, "A", 24, bold=True)
    s.text(694, 356, "B", 24, bold=True)
    bubble(s, 262, 98, 280, 50, (106, 226), BLUE)
    s.text(262, 105, "“Let's interview the lecturers.”", 21)
    s.text(262, 144, "1. A nêu ý", 19, SOFT)
    bubble(s, 500, 196, 280, 72, (654, 248), PINK)
    s.lines(500, 191, ("“They're too busy. Why don't", "we send out a survey?”"), 21)
    s.text(500, 254, "2. B không đồng ý, nói ý khác", 19, SOFT)
    bubble(s, 262, 300, 280, 50, (108, 254), BLUE)
    s.text(262, 307, "“True. Let's do a survey.”", 21)
    s.text(262, 346, "3. A thấy đúng", 19, SOFT)
    s.box(150, 372, 460, 44, GREEN, plain=PAPER)
    s.text(366, 401, "Đáp án: a survey, không phải interviews", 23, bold=True)
    tick(s, 586, 394, 13)
    s.text(736, 40, "ví dụ tự đặt", 18, SOFT, anchor="end")
    return s


def _question_card(s: Sheet, x: float, y: float, name: str, numbers: tuple[int, ...], color: str) -> None:
    s.box(x, y, 236, 154, plain=PAPER)
    s.text(x + 14, y + 28, name, 21, anchor="start", bold=True)
    for i, number in enumerate(numbers):
        at = y + 60 + i * 34
        if i == 0:
            s.box(x + 8, at - 18, 220, 30, color, width=1.6, gap=6)
        s.circle(x + 28, at - 3, 12, "" if i else color, width=1.8)
        s.text(x + 28, at + 4, str(number), 19)
        s.line((x + 50, at - 3), (x + (150 if i else 126), at - 3), color=SOFT, width=1.8)
        if i == 0:
            s.text(x + 136, at + 3, "đọc trước", 18, anchor="start")


def one_pass() -> Sheet:
    s = Sheet("ielts-doc-mot-luot", 760, 560, "Đọc trước câu đầu của mỗi dạng, rồi đi một lượt từ đoạn A đến đoạn D, gặp keyword thì trả lời, hết đoạn thì chọn heading")
    s.text(24, 40, "Đi qua bài một lượt, làm ba dạng câu", 28, anchor="start")
    _question_card(s, 24, 66, "True / False / Not Given", (1, 2, 3), BLUE)
    _question_card(s, 24, 236, "Điền từ (Filling)", (4, 5, 6), YELLOW)
    s.box(24, 406, 236, 92, plain=PAPER)
    s.text(38, 434, "Matching headings", 21, anchor="start", bold=True)
    s.lines(38, 460, ("làm sau cùng của mỗi đoạn:", "đọc xong mới biết ý chính"), 18, anchor="start", color=SOFT)
    s.arrow((268, 142), (318, 142), color=SOFT)
    s.arrow((268, 312), (318, 312), color=SOFT)
    found = {"A": ((1, BLUE, 0.30, 0),), "B": ((4, YELLOW, 0.55, 0), (2, BLUE, 0.2, 1)), "C": ((5, YELLOW, 0.4, 1),), "D": ((3, BLUE, 0.25, 0), (6, YELLOW, 0.6, 1))}
    for i, (name, marks) in enumerate(found.items()):
        top = 66 + i * 110
        s.box(346, top, 262, 88, plain=PAPER)
        s.text(362, top + 30, name, 25, anchor="start", bold=True)
        for row in range(3):
            y = top + 22 + row * 23
            s.line((392, y), (594 - (50 if row == 2 else 0), y), color=GRAY, width=1.8)
        for number, color, at, row in marks:
            x, y = 392 + at * 190, top + 22 + row * 23
            s.box(x - 26, y - 11, 74, 22, color, plain=PAPER, width=1.4, gap=5)
            s.text(x + 11, y + 6, f"câu {number}", 18)
        s.arrow((614, top + 44), (642, top + 44), color=GREEN, head=9)
        s.box(648, top + 24, 88, 40, GREEN, plain=PAPER)
        s.text(692, top + 51, "heading", 20)
    s.arrow((330, 74), (330, 484), color=RED, width=3, head=14)
    s.text(346, 526, "gặp keyword của câu nào thì trả lời câu đó, rồi đọc câu kế tiếp", 17.5, SOFT, anchor="start")
    s.text(24, 526, "chỉ nhớ keyword của hai câu", 19, SOFT, anchor="start")
    return s


def true_false() -> Sheet:
    s = Sheet("ielts-true-false-not-given", 760, 400, "Tìm chỗ bài nói về đúng chuyện trong câu hỏi, không có câu trả lời thì Not Given, có và khớp thì True, có mà ngược lại thì False")
    s.text(24, 40, "True, False hay Not Given?", 28, anchor="start")
    s.box(24, 84, 200, 92, BLUE, plain=PAPER)
    s.lines(124, 118, ("Tìm chỗ bài nói về", "đúng chuyện đó"), 22)
    magnifier(s, 196, 196, 17)
    s.arrow((230, 130), (284, 130))
    s.box(290, 84, 196, 92, YELLOW, plain=PAPER)
    s.lines(388, 118, ("Ở đó có câu trả lời", "cho câu hỏi không?"), 22)
    s.arrow((492, 130), (572, 130))
    s.text(530, 120, "không", 21, RED)
    s.box(580, 92, 156, 76, GRAY, plain=PAPER)
    s.text(658, 139, "Not Given", 27, bold=True)
    s.arrow((388, 182), (388, 230))
    s.text(402, 214, "có", 21, GREEN, anchor="start")
    s.box(290, 236, 196, 92, YELLOW, plain=PAPER)
    s.lines(388, 270, ("Câu trả lời đó so với", "câu hỏi thì sao?"), 22)
    s.arrow((284, 282), (190, 282))
    s.text(238, 272, "khớp", 21, GREEN)
    s.box(48, 244, 136, 76, GREEN, plain=PAPER)
    s.text(116, 291, "True", 27, bold=True)
    s.arrow((492, 282), (590, 282))
    s.text(540, 272, "ngược lại", 21, RED)
    s.box(598, 244, 138, 76, RED, plain=PAPER)
    s.text(667, 291, "False", 27, bold=True)
    s.text(24, 372, "Bài có nhắc đến keyword chưa đủ để chọn True: phải có câu trả lời.", 20, SOFT, anchor="start")
    return s


def find_paragraph() -> Sheet:
    s = Sheet("ielts-tim-doan", 760, 470, "Đổi thông tin cần tìm thành một câu hỏi rồi đi dọc các đoạn, đoạn A có câu trả lời nên đáp án là A")
    s.text(24, 40, "Mỗi thông tin là một câu hỏi", 28, anchor="start")
    s.box(24, 70, 330, 84, YELLOW, plain=PAPER)
    s.lines(40, 104, ("a reference to how people today", "commonly view pirates"), 22, anchor="start")
    s.arrow((188, 160), (188, 212))
    s.text(204, 192, "đổi thành câu hỏi", 20, SOFT, anchor="start")
    s.box(24, 220, 330, 84, BLUE, plain=PAPER)
    s.lines(40, 254, ("Ngày nay người ta thường nghĩ gì", "về cướp biển?"), 22, anchor="start")
    s.text(24, 340, "Hỏi thêm cho rõ:", 20, SOFT, anchor="start")
    for x, word in ((24, "ai?"), (102, "khi nào?"), (222, "bằng cách nào?")):
        w = text_width(word, 21) + 26
        s.box(x, 354, w, 36, plain=PAPER, width=1.8)
        s.text(x + w / 2, 379, word, 21)
    s.arrow((360, 262), (424, 262), color=SOFT)
    for i, name in enumerate("ABCDE"):
        top = 66 + i * 74
        right = name == "A"
        s.box(450, top, 200, 60, GREEN if right else "", plain=PAPER)
        s.text(466, top + 38, name, 25, anchor="start", bold=True)
        for row in range(3):
            s.line((496, top + 16 + row * 14), (636 - (34 if row == 2 else 0), top + 16 + row * 14), color=INK if right else GRAY, width=2 if right else 1.6)
        if right:
            tick(s, 676, top + 30, 15)
            s.lines(692, top + 26, ("trả lời", "được"), 18, anchor="start")
        else:
            s.text(664, top + 37, "không", 19, SOFT, anchor="start")
    s.arrow((436, 72), (436, 420), color=RED, width=2.6)
    s.text(24, 450, "Chỉ cần đoạn có câu trả lời, không cần cả đoạn nói về chuyện đó.", 20, SOFT, anchor="start")
    return s


FIGURES = (four_skills, read_ahead, agreed_answer, one_pass, true_false, find_paragraph)
