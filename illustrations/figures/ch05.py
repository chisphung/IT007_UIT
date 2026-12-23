"""Chapter 5: a lost update, the family of solutions, and a semaphore as a count of free tables."""
from __future__ import annotations

from sketch import BLUE, GRAY, GREEN, INK, ORANGE, PAPER, RED, SOFT, YELLOW, Sheet

STEPS = {  # what each machine instruction does to (r1, r2, count)
    "r1 = count": lambda r1, r2, c: (c, r2, c), "r1 = r1 + 1": lambda r1, r2, c: (r1 + 1, r2, c), "count = r1": lambda r1, r2, c: (r1, r2, r1),
    "r2 = count": lambda r1, r2, c: (r1, c, c), "r2 = r2 - 1": lambda r1, r2, c: (r1, r2 - 1, c), "count = r2": lambda r1, r2, c: (r1, r2, r2),
}
PRODUCER, CONSUMER = tuple(STEPS)[:3], tuple(STEPS)[3:]


def run(order: tuple[str, ...], count: int = 5) -> tuple[int, ...]:
    """The value of count after every instruction."""
    state, seen = (0, 0, count), []
    for step in order:
        state = STEPS[step](*state)
        seen.append(state[2])
    return tuple(seen)


def lost_update() -> Sheet:
    s = Sheet("ch05-race-condition", 760, 470, "Hai cách xen kẽ count++ và count--: chạy lần lượt cho kết quả 5, bị ngắt giữa chừng cho kết quả sai là 4")
    s.text(24, 38, "count = 5, một count++ và một count-- cùng chạy", 26, anchor="start")
    s.box(24, 54, 24, 18, BLUE)
    s.text(56, 70, "producer: count++", 19, SOFT, anchor="start")
    s.box(214, 54, 24, 18, ORANGE)
    s.text(246, 70, "consumer: count--", 19, SOFT, anchor="start")
    orders = (
        ("Chạy lần lượt", PRODUCER + CONSUMER),
        ("Bị ngắt sau mỗi hai lệnh", PRODUCER[:2] + CONSUMER[:2] + PRODUCER[2:] + CONSUMER[2:]),
    )
    for x, (title, order) in zip((24, 396), orders):
        s.text(x, 110, title, 23, anchor="start", bold=True)
        s.text(x + 336, 110, "count", 19, SOFT, anchor="end")
        values, before = run(order), 5
        for i, (step, value) in enumerate(zip(order, values)):
            y, mine = 124 + i * 44, step in PRODUCER
            s.box(x + (0 if mine else 88), y, 172, 36, BLUE if mine else ORANGE)
            s.text(x + (86 if mine else 174), y + 25, step, 19, font="mono")
            s.text(x + 318, y + 26, str(value), 24, RED if value != before and x > 24 and i == 5 else INK, bold=value != before)
            before = value
        good = values[-1] == 5
        s.text(x, 420, "kết quả 5: đúng (thêm một, bớt một)" if good else "kết quả 4: sai, lần tăng của producer bị mất", 21, INK if good else RED, anchor="start", bold=True)
    s.text(24, 452, "Consumer đọc count = 5 trước khi producer kịp ghi 6, rồi ghi đè số 4 lên.", 20, SOFT, anchor="start")
    return s


def family_of_solutions() -> Sheet:
    s = Sheet("ch05-cac-giai-phap", 760, 500, "Ba nhóm giải pháp cho vùng tranh chấp: phần mềm, phần cứng, và công cụ của hệ điều hành cùng ngôn ngữ lập trình")
    s.text(24, 38, "Bảo vệ vùng tranh chấp: ai giúp mình?", 27, anchor="start")
    groups = (
        ("Phần mềm", "chỉ cần đọc và ghi biến chung", YELLOW, (("biến turn", "2 tiến trình, thiếu Progress"), ("Peterson", "2 tiến trình, đủ 3 yêu cầu"), ("Bakery", "n tiến trình, lấy số thứ tự"))),
        ("Phần cứng", "nhờ lệnh đặc biệt của CPU", BLUE, (("cấm ngắt", "chỉ ổn khi có 1 CPU"), ("TSL, Swap", "đọc và ghi liền một nhịp"), ("memory barrier", "giữ đúng thứ tự lệnh"))),
        ("Hệ điều hành,", "ngôn ngữ lập trình", GREEN, (("mutex", "một ổ khóa: đóng hoặc mở"), ("semaphore", "bộ đếm và hàng đợi"), ("monitor", "ngôn ngữ tự khóa giúp"))),
    )
    for i, (head, note, crayon, items) in enumerate(groups):
        x = 24 + i * 242
        s.box(x, 62, 228, 330, crayon, gap=12)
        s.text(x + 114, 92, head, 23, bold=True)
        s.text(x + 114, 118, note, 19 if i < 2 else 23, bold=i == 2)
        for k, (name, what) in enumerate(items):
            y = 134 + k * 84
            s.box(x + 10, y, 208, 74, plain=PAPER)
            s.text(x + 114, y + 31, name, 23)
            s.text(x + 114, y + 57, what, 18, SOFT)
    s.arrow((24, 420), (736, 420), color=SOFT, head=11)
    s.text(24, 446, "tự viết, chờ bằng vòng lặp", 19, SOFT, anchor="start")
    s.text(736, 446, "dùng sẵn, tiến trình chờ được cho ngủ", 19, SOFT, anchor="end")
    s.text(24, 480, "Chờ bằng vòng lặp gọi là busy waiting: CPU vẫn chạy nhưng không làm được việc gì.", 20, anchor="start")
    return s


def semaphore_tables() -> Sheet:
    s = Sheet("ch05-semaphore-ban-trong", 760, 372, "Semaphore S khởi tạo bằng 2 giống quán có hai bàn: khách thứ ba phải ngủ chờ, tới khi có người trả bàn")
    s.text(24, 38, "Semaphore S = 2: quán có hai bàn trống", 27, anchor="start")
    scenes = (
        ("lúc đầu", 2, (), (), "hai bàn trống"),
        ("P1, P2: wait(S)", 0, ("P1", "P2"), (), "hết bàn"),
        ("P3: wait(S)", -1, ("P1", "P2"), ("P3",), "P3 ngủ chờ"),
        ("P1: signal(S)", 0, ("P3", "P2"), (), "đánh thức P3"),
    )
    crayons = {"P1": BLUE, "P2": ORANGE, "P3": GREEN}
    for i, (call, value, seated, asleep, note) in enumerate(scenes):
        x = 24 + i * 183
        s.text(x + 82, 78, call, 21, bold=True)
        s.box(x, 92, 164, 176, plain="#fffefa")
        for k in range(2):
            cx = x + 46 + k * 72
            s.box(cx - 26, 146, 52, 12, GRAY)
            s.line((cx - 18, 159), (cx - 18, 178))
            s.line((cx + 18, 159), (cx + 18, 178))
            if k < len(seated):
                s.circle(cx, 122, 18, crayons[seated[k]])
                s.text(cx, 129, seated[k], 19)
        s.line((x + 8, 194), (x + 156, 194), color=GRAY, width=1.6, dash="3 6")
        s.text(x + 12, 216, "hàng đợi", 17, SOFT, anchor="start")
        for name in asleep:
            s.circle(x + 100, 236, 18, crayons[name])
            s.text(x + 100, 243, name, 19)
            s.text(x + 126, 226, "z", 18, SOFT)
            s.text(x + 138, 216, "z", 22, SOFT)
        s.text(x + 82, 306, f"S = {value}".replace("-", "−"), 28, bold=True)
        s.text(x + 82, 332, note, 19, SOFT)
        if i:
            s.arrow((x - 18, 180), (x - 2, 180), head=8)
    s.text(24, 360, "S > 0: số bàn còn trống.  S < 0: bỏ dấu trừ là số tiến trình đang ngủ trong hàng đợi.", 20, anchor="start")
    return s


FIGURES = (lost_update, family_of_solutions, semaphore_tables)
