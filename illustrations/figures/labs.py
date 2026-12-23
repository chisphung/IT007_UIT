"""The labs: redirection and pipes, the four steps of gcc, zombies and orphans, joining threads."""
from __future__ import annotations

from sketch import BLUE, GRAY, GREEN, ORANGE, PINK, RED, SOFT, YELLOW, Sheet

from .parts import tag


def redirection() -> Sheet:
    s = Sheet("th2-chuyen-huong-pipe", 760, 420, "Mỗi lệnh có ba luồng 0, 1, 2; dấu > < 2> nối chúng với tệp, dấu | nối lệnh này với lệnh kia")
    s.text(24, 38, "Mỗi lệnh có ba đường ống", 27, anchor="start")
    s.box(300, 66, 160, 104, YELLOW)
    s.text(380, 124, "một lệnh", 24, bold=True)
    s.arrow((196, 118), (294, 118), width=2.6)
    s.text(188, 114, "0  stdin", 23, anchor="end")
    s.text(188, 138, "mặc định: bàn phím", 18, SOFT, anchor="end")
    s.arrow((464, 96), (562, 96), width=2.6)
    s.text(574, 92, "1  stdout", 23, anchor="start")
    s.text(574, 114, "mặc định: màn hình", 18, SOFT, anchor="start")
    s.arrow((464, 146), (562, 146), color=RED, width=2.6)
    s.text(574, 146, "2  stderr", 23, anchor="start")
    s.text(574, 168, "báo lỗi, cũng ra màn hình", 18, SOFT, anchor="start")
    rows = (("date > f", "stdout ghi vào tệp f, xóa nội dung cũ"), ("date >> f", "stdout ghi nối thêm vào cuối tệp f"), ("wc -l < f", "stdin đọc từ tệp f thay vì bàn phím"), ("ls x 2> f", "chỉ phần báo lỗi đi vào tệp f"))
    for i, (command, meaning) in enumerate(rows):
        y = 222 + i * 32
        s.text(24, y, command, 19, anchor="start", font="mono")
        s.text(176, y, meaning, 21, anchor="start")
    tag(s, 60, 356, 130, ("who",), BLUE, 20, 44, "mono")
    s.arrow((194, 378), (330, 378), width=2.6)
    s.text(262, 368, "dấu |", 20, SOFT)
    tag(s, 336, 356, 130, ("wc -l",), GREEN, 20, 44, "mono")
    s.text(480, 372, "who | wc -l", 19, anchor="start", font="mono")
    s.text(480, 396, "đếm số người đang đăng nhập", 20, SOFT, anchor="start")
    return s


def gcc_steps() -> Sheet:
    s = Sheet("th3-bon-buoc-gcc", 760, 330, "gcc biến hello.c thành tệp chạy được qua bốn bước: tiền xử lý, biên dịch, hợp dịch và liên kết")
    s.text(24, 38, "gcc hello.c -o hello gồm bốn bước", 27, anchor="start")
    files = (("hello.c", "bạn viết", YELLOW), ("hello.i", "đã chép #include,", BLUE), ("hello.s", "mã assembly", GREEN), ("hello.o", "mã máy, chưa", ORANGE), ("hello", "chạy được", PINK))
    more = ("", "thay #define", "", "ghép thư viện", "")
    steps = (("tiền xử lý", "gcc -E"), ("biên dịch", "gcc -S"), ("hợp dịch", "gcc -c"), ("liên kết", "gcc -o"))
    for i, ((name, what, crayon), rest) in enumerate(zip(files, more)):
        x = 24 + i * 149
        s.box(x, 136, 116, 62, crayon)
        s.text(x + 58, 174, name, 20, font="mono")
        s.text(x + 58, 224, what, 18, SOFT)
        s.text(x + 58, 246, rest, 18, SOFT)
        if i < 4:
            s.arrow((x + 119, 167), (x + 146, 167), width=2.6, head=9)
            s.text(x + 132, 88, steps[i][0], 21, bold=True)
            s.text(x + 132, 112, steps[i][1], 17, SOFT, font="mono")
            s.line((x + 132, 119), (x + 132, 158), color=GRAY, width=1.4, dash="3 5")
    s.arrow((603, 284), (603, 178), color=SOFT, width=2, head=9)
    s.text(603, 306, "thư viện, ví dụ libc chứa hàm printf", 20)
    return s


def zombie_and_orphan() -> Sheet:
    s = Sheet("th3-zombie-orphan", 760, 440, "Zombie: con kết thúc trước khi cha gọi wait(). Orphan: cha kết thúc trước con, con được tiến trình init nhận nuôi")
    s.text(24, 38, "Ai kết thúc trước, cha hay con?", 27, anchor="start")

    def life(y: float, name: str, start: float, end: float, crayon: str) -> None:
        s.text(108, y + 24, name, 21, anchor="end")
        s.box(start, y, end - start, 34, crayon)

    s.text(24, 82, "Zombie: con xong trước, cha chưa gọi wait()", 22, anchor="start", bold=True)
    life(98, "cha", 120, 560, BLUE)
    life(166, "con", 200, 380, ORANGE)
    s.arrow((200, 136), (200, 163), head=8)
    s.text(210, 156, "fork()", 19, SOFT, anchor="start")
    s.box(384, 166, 112, 34, dash="5 5", color=RED)
    s.text(440, 190, "zombie (Z)", 19, RED)
    s.text(380, 222, "exit()", 19, SOFT)
    s.arrow((498, 163), (498, 136), head=8)
    s.text(508, 156, "wait() lấy mã thoát, xóa PCB", 19, SOFT, anchor="start")
    s.line((24, 242), (736, 242), color=GRAY, width=1.4, dash="3 7")
    s.text(24, 280, "Orphan: cha xong trước, con vẫn chạy", 22, anchor="start", bold=True)
    life(296, "cha", 120, 330, BLUE)
    life(364, "con", 200, 620, ORANGE)
    s.arrow((200, 334), (200, 361), head=8)
    s.text(210, 354, "fork()", 19, SOFT, anchor="start")
    s.text(338, 319, "exit()", 19, SOFT, anchor="start")
    s.line((330, 330), (330, 398), color=RED, width=2, dash="4 5")
    s.text(476, 388, "có cha mới: init (PID 1)", 20)
    s.text(24, 426, "Zombie không chạy nữa, chỉ còn giữ một chỗ trong bảng tiến trình. Orphan thì chạy bình thường.", 19, SOFT, anchor="start")
    return s


def join_place() -> Sheet:
    s = Sheet("th3-pthread-join", 760, 400, "Gọi pthread_join trong vòng lặp tạo tiểu trình khiến các tiểu trình chạy nối tiếp; gọi sau vòng lặp thì chúng chạy song song")
    s.text(24, 38, "Đặt pthread_join() ở đâu?", 27, anchor="start")

    def scene(top: float, title: str, mains: tuple[tuple[float, float], ...], one: tuple[float, float], two: tuple[float, float], note: str) -> None:
        s.text(24, top, title, 22, anchor="start", bold=True)
        rows = (("main", BLUE, mains), ("tiểu trình 1", ORANGE, (one,)), ("tiểu trình 2", GREEN, (two,)))
        for i, (name, crayon, spans) in enumerate(rows):
            y = top + 14 + i * 38
            s.text(126, y + 21, name, 19, anchor="end")
            for (a, b) in spans:
                s.box(a, y, b - a, 28, crayon)
        for (_, b), (c, _) in zip(mains, mains[1:]):
            s.line((b + 4, top + 28), (c - 4, top + 28), color=GRAY, width=2, dash="3 6")
            s.text((b + c) / 2, top + 22, "join: chờ", 17, SOFT, halo=True)
        s.text(736, top, note, 20, SOFT, anchor="end")

    scene(84, "Trong vòng lặp tạo tiểu trình", ((138, 176), (376, 414), (614, 640)), (176, 376), (414, 614), "chạy nối tiếp, chậm")
    scene(238, "Sau vòng lặp, trong một vòng lặp thứ hai", ((138, 214), (414, 440)), (176, 376), (214, 414), "chạy cùng lúc, nhanh")
    s.text(24, 386, "Quên join: main kết thúc bằng return thì mọi tiểu trình bị dừng theo.", 20, anchor="start")
    return s


FIGURES = (redirection, gcc_steps, zombie_and_orphan, join_place)
