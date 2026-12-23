"""IELTS vocabulary and grammar: the four parts of a sentence, words for getting around town."""
from __future__ import annotations

from sketch import BLUE, GRAY, GREEN, INK, ORANGE, PAPER, PINK, SOFT, YELLOW, Sheet

from .doodles import bus, motorbike, person, sun


def _car(s: Sheet, x: float, y: float, w: float = 96, crayon: str = PINK, people: int = 0) -> None:
    """A car with its wheels on the ground at (x, y), facing right."""
    u = w / 96
    s.shape([(x - 48 * u, y - 10 * u), (x - 46 * u, y - 28 * u), (x - 30 * u, y - 32 * u), (x - 18 * u, y - 52 * u), (x + 18 * u, y - 52 * u), (x + 32 * u, y - 32 * u),
             (x + 47 * u, y - 27 * u), (x + 48 * u, y - 10 * u)], crayon, plain=PAPER, gap=6)
    s.shape([(x - 24 * u, y - 32 * u), (x - 15 * u, y - 47 * u), (x + 15 * u, y - 47 * u), (x + 26 * u, y - 32 * u)], plain=PAPER, width=1.6)
    for k in range(people):
        s.circle(x + (-14 + k * 10) * u, y - 37 * u, 4.6 * u, width=1.5)
    for wheel in (-28, 28):
        s.circle(x + wheel * u, y - 9 * u, 9 * u, width=2.2)


def sentence_train() -> Sheet:
    s = Sheet("ielts-khung-cau", 760, 330, "Bốn toa tàu là bốn thành phần của câu: subject, verb, complement, modifier, với ví dụ I got an 8.5 in the IELTS test last year")
    s.text(24, 40, "Câu tiếng Anh như một đoàn tàu", 28, anchor="start")
    rail, x = 212, 24.0
    cars = (("Subject", "chủ ngữ", "I", 132, BLUE), ("Verb", "động từ", "got", 132, ORANGE), ("Complement", "bổ ngữ", "an 8.5 in the IELTS test", 246, GREEN), ("Modifier", "bổ nghĩa", "last year", 148, YELLOW))
    for i, (english, viet, words, w, color) in enumerate(cars):
        needed = i < 2
        s.box(x, 92, w, 96, color if needed else "", plain=PAPER, dash="" if needed else "8 7", width=2.6)
        if not needed:
            s.box(x + 5, 97, w - 10, 86, color, width=0.01)
        s.text(x + w / 2, 124, english, 24, bold=True)
        s.text(x + w / 2, 148, viet, 19)
        s.text(x + w / 2, 176, words, 22)
        for wheel in (28, w - 28):
            s.circle(x + wheel, rail - 10, 12, width=2.4)
            s.circle(x + wheel, rail - 10, 3, width=1.6)
        if i:
            s.line((x - 18, 170), (x, 170), width=4)
        x += w + 18
    s.line((14, rail + 4), (746, rail + 4), color=SOFT, width=3)
    for k in range(25):
        s.line((26 + k * 30, rail + 4), (26 + k * 30, rail + 14), color=SOFT, width=2)
    s.line((24, 246), (24, 256), (306, 256), (306, 246), width=2)
    s.text(165, 284, "luôn phải có", 23, bold=True)
    s.line((324, 246), (324, 256), (736, 256), (736, 246), width=2, dash="8 7")
    s.text(530, 284, "có thể vắng: John talks very fast", 22)
    return s


def on_the_move() -> Sheet:
    s = Sheet("ielts-on-the-move", 760, 500, "Đường phố giờ cao điểm: xe máy đông nhất, một đoạn đường chật kín, người đi sớm né kẹt xe, bốn người chung một xe hơi, xe buýt mới")
    s.text(24, 40, "Đường phố giờ cao điểm", 28, anchor="start")
    # early morning, an empty road
    s.box(24, 66, 220, 118, plain=PAPER, width=1.8)
    sun(s, 60, 104, 11)
    s.line((32, 170), (236, 170), color=SOFT)
    motorbike(s, 150, 168, 62, BLUE)
    s.text(150, 92, "5h45", 19, SOFT)
    s.text(134, 212, "beat the traffic", 23, bold=True)
    s.text(134, 236, "đi sớm cho khỏi kẹt xe", 19, SOFT)
    # sharing a car
    s.box(270, 66, 220, 118, plain=PAPER, width=1.8)
    s.line((278, 170), (482, 170), color=SOFT)
    _car(s, 380, 168, 128, PINK, people=4)
    s.text(380, 212, "carpooling", 23, bold=True)
    s.text(380, 236, "bốn người chung một xe", 19, SOFT)
    # a new bus
    s.box(516, 66, 220, 118, plain=PAPER, width=1.8)
    s.line((524, 170), (728, 170), color=SOFT)
    bus(s, 626, 168, 158, GREEN)
    s.lines(626, 212, ("upgrade the public", "transport system"), 21, bold=True)
    s.text(626, 262, "nâng cấp xe buýt, tàu điện", 18.5, SOFT)
    # the crowded street
    s.line((24, 396), (736, 396), width=2.6)
    s.line((24, 330), (736, 330), color=GRAY, width=1.4, dash="16 12")
    colors = (ORANGE, BLUE, YELLOW, PINK, GREEN)
    for k in range(9):
        motorbike(s, 62 + k * 80, 326, 66, colors[k % 5])
    for k, kind in enumerate("mmcmmmcmm"):
        if kind == "c":
            _car(s, 62 + k * 80, 392, 84, GRAY)
        else:
            motorbike(s, 62 + k * 80, 392, 66, colors[(k + 2) % 5])
    s.text(200, 428, "motorbikes take the lead", 23, bold=True)
    s.text(200, 452, "xe máy chiếm đa số", 19, SOFT)
    s.text(560, 428, "the street is jam-packed", 23, bold=True)
    s.text(560, 452, "đường chật cứng, get held up là bị kẹt lại", 19, SOFT)
    s.text(24, 486, "commute: đi đi về về mỗi ngày giữa nhà và chỗ làm, chỗ học", 19, SOFT, anchor="start")
    return s


FIGURES = (sentence_train, on_the_move)
