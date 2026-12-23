"""IELTS Speaking: three parts, a two-minute plan, one story for many prompts, who fits which prompt."""
from __future__ import annotations

from sketch import BLUE, GRAY, GREEN, INK, ORANGE, PAPER, PINK, SOFT, YELLOW, Sheet, text_width

from .doodles import person
from .ielts_data import PEOPLE, read_fits
from .ielts_places import FIGURES as PLACES
from .study import bubble

# seconds, name in the note, what it does, whether it changes with the prompt
TWO_MINUTES = (
    (15, "Hook", ("nói ngay", "là cái gì"), False), (30, "Origin", ("nó từ đâu ra,", "ai cho"), False),
    (45, "Pivot", ("trả lời đúng điều", "thẻ đề hỏi"), True), (30, "Feeling", ("mình cảm thấy", "ra sao"), False),
)


def _cue_card(s: Sheet, x: float, y: float) -> None:
    s.box(x, y, 78, 60, YELLOW, plain=PAPER)
    s.line((x + 10, y + 15), (x + 66, y + 15), width=2.4)
    for row in range(3):
        s.dot(x + 14, y + 28 + row * 11, 2.6)
        s.line((x + 22, y + 28 + row * 11), (x + 62 - row * 6, y + 28 + row * 11), color=SOFT, width=1.6)


def three_parts() -> Sheet:
    s = Sheet("ielts-ba-phan-noi", 760, 420, "Ba phần của bài nói: Part 1 hỏi đáp về bản thân, Part 2 nói một mình theo thẻ đề, Part 3 bàn sâu hơn về chủ đề của Part 2")
    s.text(24, 40, "11 đến 14 phút, chia ba phần", 28, anchor="start")
    parts = (("Part 1", "4 đến 5 phút", BLUE, ("hỏi đáp ngắn", "về bản thân")), ("Part 2", "3 đến 4 phút", ORANGE, ("nói một mình 2 phút,", "có 1 phút chuẩn bị")),
             ("Part 3", "4 đến 5 phút", GREEN, ("bàn sâu hơn về", "chủ đề của Part 2")))
    floor = 280
    for i, (name, minutes, color, what) in enumerate(parts):
        left, mid = 24 + i * 244, 24 + i * 244 + 112
        s.box(left, 66, 224, 330, plain=PAPER)
        s.box(left, 66, 224, 40, color, width=1.8)
        s.text(left + 14, 95, name, 25, anchor="start", bold=True)
        s.text(left + 212, 94, minutes, 20, anchor="end")
        s.line((left + 14, floor), (left + 210, floor), color=SOFT, width=1.6)
        s.lines(mid, 330, what, 22)
    left = 24
    person(s, left + 48, floor, 72, GRAY)
    person(s, left + 178, floor, 72, BLUE)
    bubble(s, left + 84, 144, 142, 36, (left + 58, 200), "")
    s.text(left + 84, 151, "Where are you from?", 17)
    bubble(s, left + 150, 188, 104, 34, (left + 172, 212), BLUE)
    s.text(left + 150, 194, "I'm from …", 18)
    left = 268
    person(s, left + 56, floor, 84, ORANGE)
    _cue_card(s, left + 122, 214)
    bubble(s, left + 122, 150, 172, 60, (left + 72, 206), ORANGE)
    s.lines(left + 122, 145, ("I'd like to talk about", "a journal which …"), 19)
    left = 512
    person(s, left + 48, floor, 72, GRAY)
    person(s, left + 178, floor, 72, GREEN)
    bubble(s, left + 88, 142, 142, 36, (left + 58, 200), "")
    s.text(left + 88, 149, "Why do people …?", 17.5)
    bubble(s, left + 142, 188, 132, 34, (left + 172, 212), GREEN)
    s.text(left + 142, 194, "I think it's because …", 15.5)
    return s


def two_minutes() -> Sheet:
    s = Sheet("ielts-hai-phut-part-2", 760, 330, "Thanh 120 giây chia bốn bước: Hook 15 giây, Origin 30 giây, Pivot 45 giây, Feeling 30 giây, chỉ Pivot thay đổi theo đề")
    s.text(24, 40, "Hai phút, bốn bước", 28, anchor="start")
    unit, x, top = 712 / sum(seconds for seconds, *_ in TWO_MINUTES), 24.0, 128
    at = 0
    for seconds, name, what, changes in TWO_MINUTES:
        w = seconds * unit
        s.box(x, top, w, 72, ORANGE if changes else BLUE, plain=PAPER)
        s.text(x + w / 2, top + 33, name, 25, bold=True)
        s.text(x + w / 2, top + 59, f"{seconds} giây", 19)
        s.lines(x + w / 2, top + 134, what, 19)
        s.text(x if at else x + 4, top + 96, str(at), 17, SOFT, anchor="middle")
        if changes:
            s.text(x + w / 2, 92, "đổi theo từng đề", 22, bold=True)
            s.arrow((x + w / 2, 100), (x + w / 2, top - 5), color=ORANGE, width=3)
        at += seconds
        x += w
    s.text(x - 14, top + 96, str(at), 17, SOFT)
    s.text(24, 92, "giữ nguyên cho mọi đề", 20, SOFT, anchor="start")
    s.text(736, 92, "giữ nguyên", 20, SOFT, anchor="end")
    s.text(24, 316, "Số giây là mốc để tập, không cần canh đúng từng giây.", 18, SOFT, anchor="start")
    return s


def one_story() -> Sheet:
    s = Sheet("ielts-mot-chuyen-nhieu-de", 760, 460, "Một cuốn nhật ký dùng được cho bốn đề: đồ cũ của gia đình, thứ không thể sống thiếu, cuốn sách có ích, chuyện cổ")
    s.text(24, 40, "Một cuốn nhật ký, bốn đề", 28, anchor="start")
    s.box(318, 178, 124, 146, ORANGE, plain=PAPER, width=2.8)
    s.line((338, 178), (338, 324), width=2.4)
    s.box(350, 214, 80, 48, plain=PAPER, width=1.8)
    s.lines(390, 234, ("nhật ký", "của ông"), 17.5)
    s.box(414, 170, 12, 30, PINK, plain=PAPER, width=1.6, gap=5)
    for x, y, color, title, rows, start, end in (
        (24, 76, BLUE, "đồ cũ của gia đình", ("nói về tuổi của nó,", "cách nhà mình giữ gìn"), (314, 206), (268, 164)),
        (496, 76, GREEN, "thứ không thể sống thiếu", ("nói về việc mình mở ra", "đọc mỗi ngày"), (446, 206), (492, 164)),
        (24, 310, YELLOW, "cuốn sách có ích", ("nói về một lần công thức", "của ông chữa hết ho"), (314, 298), (268, 340)),
        (496, 310, PINK, "một chuyện cổ thú vị", ("nói về truyền thuyết", "ông chép lại trong sổ"), (446, 298), (492, 340)),
    ):
        s.box(x, y, 240, 114, color, plain=PAPER)
        s.text(x + 120, y + 33, title, 22, bold=True)
        s.lines(x + 120, y + 66, rows, 20)
        s.arrow(start, end, color=SOFT, width=2.6)
    s.text(380, 446, "cùng một vật, mỗi đề nhìn vào một mặt khác", 20, SOFT)
    return s


PROMPTS = {
    2: "bạn giỏi âm nhạc", 4: "người bạn quan trọng với mình", 7: "người kinh doanh gia đình", 14: "bạn có một thói quen tốt", 16: "người sáng tạo mình ngưỡng mộ",
    40: "bạn tự học được điều mới", 49: "người giỏi lên kế hoạch", 57: "người nổi tiếng muốn gặp",
}
CAST = {"Astrid": PINK, "Người bạn mê nhạc": BLUE, "Kiến trúc sư": ORANGE, "Minh": GREEN}


def who_fits() -> Sheet:
    s = Sheet("ielts-nhan-vat-nao-de-nao", 760, 470, "Bốn nhân vật nối với các đề mỗi người dùng được, Minh hợp nhiều đề nhất")
    s.text(24, 40, "Soạn bốn người, dùng cho tám đề", 28, anchor="start")
    fits = {number: [name for name in names if name in CAST] for number, names in read_fits(PEOPLE.read_text(encoding="utf-8")).items()}
    rows = {number: 84 + i * 48 for i, number in enumerate(PROMPTS)}
    for i, (name, color) in enumerate(CAST.items()):
        y = 142 + i * 98
        mine = [number for number in rows if name in fits[number]]
        for number in mine:
            s.line((236, y - 28), (410, rows[number]), color=color, width=3)
        person(s, 52, y + 8, 72, color)
        s.box(84, y - 50, 152, 46, color, plain=PAPER)
        s.text(160, y - 20, name, 19 if len(name) > 14 else 22, bold=True)
        s.text(160, y + 16, f"{len(mine)} đề", 19, SOFT)
    for number, y in rows.items():
        s.box(410, y - 19, 326, 38, plain=PAPER, width=1.8)
        s.text(440, y + 7, str(number), 20, SOFT)
        s.text(466, y + 7, PROMPTS[number], 21, anchor="start")
    return s


FIGURES = (three_parts, two_minutes, one_story, who_fits, *PLACES)
