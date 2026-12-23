"""Four IELTS charts that count what the notes hold."""
from __future__ import annotations

from typing import Callable

from sketch import BLUE, GRAY, GREEN, INK, ORANGE, PAPER, PINK, SOFT, YELLOW, Sheet, text_width

from .ielts_data import EXERCISES, PART_TWO, TASK_TWO, TOLD, count_exercises, read_essay_prompts, read_prompts, read_told
from .study import bar_icon, diagram_icon, line_icon, map_icon, mixed_icon, pie_icon, process_icon, table_icon

NAMES = {
    "Job Applications/Employment Details": "xin việc, đi làm", "Maori Culture & Hei-Tiki": "văn hóa Maori", "The History of Gloves": "lịch sử găng tay",
    "Dolphin Intelligence": "trí khôn cá heo", "Maple Syrup": "si-rô cây phong",
    "The Voynich Manuscript": "bản thảo Voynich", "Sleep Patterns / Children's Sleep": "giấc ngủ", "The Tasmanian Tiger": "hổ Tasmania",
    "Chocolate and Health Benefits": "sô-cô-la, sức khỏe", "Flower Power": "Flower Power", "Meteorites": "thiên thạch", "The History of Pencils": "lịch sử bút chì",
    "Bar Charts": "biểu đồ cột", "Tables": "bảng", "Line Graphs": "biểu đồ đường", "Pie Charts": "biểu đồ tròn", "Maps": "bản đồ",
    "Education and School Subjects": "giáo dục, môn học", "Technology and Media": "công nghệ, truyền thông",
    "Government Control vs. Personal Choice regarding Food/Taxes": "nhà nước quản ăn uống", "Globalization and Cultural Sameness": "toàn cầu hóa",
    "Environmental Issues & Fuel Costs": "môi trường, giá xăng", "Road Safety and Driving Tests": "an toàn giao thông",
}
SKILL = {"Listening": BLUE, "Reading": GREEN, "Writing Task 1": ORANGE, "Writing Task 2": YELLOW}


def told_topics() -> Sheet:
    s = Sheet("ielts-chu-de-hay-gap", 760, 520, "Số lần mỗi chủ đề được người đi thi kể lại, chia theo bốn phần Listening, Reading, Writing Task 1 và Writing Task 2, cùng một thang đo")
    s.text(24, 40, "Chủ đề được kể lại bao nhiêu lần?", 28, anchor="start")
    told = read_told(TOLD.read_text(encoding="utf-8"))
    unit, step = 6.0, 28
    for column, names in enumerate((("Listening", "Reading"), ("Writing Task 1", "Writing Task 2"))):
        left, y = 24 + column * 368, 82
        for name in names:
            s.text(left, y, name, 24, anchor="start", bold=True)
            y += 12
            for topic in told[name]:
                s.text(left + 158, y + 19, NAMES[topic.name], 19, anchor="end")
                s.box(left + 166, y + 4, topic.times * unit, 18, SKILL[name], width=1.8, gap=6)
                s.text(left + 166 + topic.times * unit + 8, y + 20, topic.said, 19, SOFT, anchor="start")
                y += step
            y += 40
    s.text(24, 508, "Đếm trong các bài review của người đi thi, không phải thống kê chính thức.", 18, SOFT, anchor="start")
    return s


GROUPS = ("con người, tính cách", "việc làm, học tập", "đi lại, nơi chốn", "công nghệ, mạng", "mua sắm, đồ vật", "nghệ thuật, giải trí", "thiên nhiên", "đời sống, sự kiện")


def _unit(s: Sheet, x: float, y: float, state: str, color: str, size: float = 30) -> None:
    """One prompt: coloured when prepared, a few strokes when there is only an idea, empty when there is nothing."""
    if state == "talk":
        s.box(x, y, size, size, color, plain=PAPER, gap=5, width=2)
        s.box(x, y, size, size, color, gap=5, width=2)
    elif state == "idea":
        s.box(x, y, size, size, plain=PAPER, width=2)
        for at in (0.35, 0.7, 1.05, 1.4, 1.7):
            a, b = min(at, 1) * size, max(0.0, at - 1) * size
            s.line((x + a - 2, y + b + 2), (x + b + 2, y + a - 2), color=color, width=2.2, wobble=0.5)
    else:
        s.box(x, y, size, size, plain=PAPER, color=GRAY, width=1.6, dash="4 5")


def prompts_by_group() -> Sheet:
    s = Sheet("ielts-de-part-2", 760, 470, "49 đề Speaking Part 2 xếp thành tám nhóm, mỗi ô là một đề: ô kín đã có bài nói hoặc dàn ý, ô gạch mới có ý, ô trống chưa soạn")
    groups = read_prompts(PART_TWO.read_text(encoding="utf-8"))
    states = [state for _, prompts in groups for state in prompts]
    s.text(24, 40, f"{len(states)} đề Part 2, đã soạn tới đâu?", 28, anchor="start")
    for i, ((_, prompts), label) in enumerate(zip(groups, GROUPS, strict=True)):
        y = 66 + i * 42
        s.text(196, y + 22, label, 21, anchor="end")
        for k, state in enumerate(sorted(prompts, key=("talk", "idea", "empty").index)):
            _unit(s, 212 + k * 38, y, state, PINK)
    y = 418
    x = 24.0
    for state, label in (("talk", "đã có bài nói hoặc dàn ý"), ("idea", "mới có ý"), ("empty", "chưa soạn")):
        _unit(s, x, y, state, PINK, 24)
        words = f"{label}: {states.count(state)} đề"
        s.text(x + 34, y + 19, words, 20, anchor="start")
        x += 34 + text_width(words, 20) + 34
    return s


KINDS: dict[str, tuple[str, Callable[[Sheet, float, float], None]]] = {
    "Bar": ("bar chart (cột)", bar_icon), "Line": ("line graph (đường)", line_icon), "Table": ("table (bảng)", table_icon), "Map": ("map (bản đồ)", map_icon),
    "Mixed": ("mixed (hai hình)", mixed_icon), "Pie": ("pie chart (tròn)", pie_icon), "Process": ("process (quy trình)", process_icon), "Diagram": ("diagram (sơ đồ)", diagram_icon),
}


def exercises_by_kind() -> Sheet:
    s = Sheet("ielts-30-bai-task-1", 760, 500, "Số bài tập Task 1 theo loại hình: mỗi hình nhỏ là một bài")
    counts = count_exercises(p.stem for p in EXERCISES.glob("*.md"))
    s.text(24, 40, f"{sum(counts.values())} bài tập, mỗi hình nhỏ là một bài", 28, anchor="start")
    for i, (kind, (label, icon)) in enumerate(KINDS.items()):
        y = 88 + i * 53
        s.text(190, y + 7, label, 21, anchor="end")
        for k in range(counts[kind]):
            icon(s, 228 + k * 53, y)
        s.text(228 + counts[kind] * 53 - 16, y + 8, str(counts[kind]), 25, anchor="start", bold=True)
    return s


THEMES = ("giáo dục", "môi trường", "việc làm", "nhà nước, đô thị", "sức khỏe, ăn uống", "toàn cầu hóa", "truyền thông", "tội phạm", "gia đình, trẻ em", "thể thao, giải trí")


def essay_prompts() -> Sheet:
    s = Sheet("ielts-67-de-theo-chu-de", 760, 520, "67 đề Task 2 theo mười chủ đề, mỗi ô là một đề, ô đậm là đề đã có bài viết")
    themes = read_essay_prompts(TASK_TWO.read_text(encoding="utf-8"))
    total, written = sum(len(prompts) for _, prompts in themes), sum(sum(prompts) for _, prompts in themes)
    s.text(24, 40, "Mười chủ đề của Task 2", 28, anchor="start")
    rows = sorted(zip(THEMES, themes, strict=True), key=lambda row: -len(row[1][1]))
    for i, (label, (_, prompts)) in enumerate(rows):
        y = 64 + i * 40
        s.text(190, y + 22, label, 21, anchor="end")
        for k, done in enumerate(sorted(prompts, reverse=True)):
            _unit(s, 206 + k * 38, y, "talk" if done else "blank", ORANGE)
        s.text(206 + len(prompts) * 38 + 6, y + 23, str(len(prompts)), 22, SOFT, anchor="start")
    _unit(s, 24, 480, "talk", ORANGE, 24)
    s.text(58, 499, f"{total} đề, {written} đề đã có bài viết", 20, anchor="start")
    return s


FIGURES = (told_topics, prompts_by_group, exercises_by_kind, essay_prompts)
