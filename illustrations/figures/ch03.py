"""Chapter 3: how three fork() calls make eight processes."""
from __future__ import annotations

from sketch import BLUE, GRAY, GREEN, ORANGE, SOFT, Sheet


NAMES = "PDBEAFCG"  # by column; the letters go up in the order the processes are born


def fork_tree() -> Sheet:
    s = Sheet("ch03-cay-fork", 760, 430, "Ba lệnh fork() liên tiếp: sau mỗi lệnh số tiến trình tăng gấp đôi, từ 1 lên 2, 4 rồi 8 tiến trình")
    s.text(24, 38, "fork(); fork(); fork(); tạo ra bao nhiêu tiến trình?", 26, anchor="start")
    crayons, ys = (GRAY, BLUE, ORANGE, GREEN), (92, 176, 260, 344)
    x0, step = 214, 72
    for y, label, count in zip(ys, ("lúc đầu", "sau fork() thứ 1", "sau fork() thứ 2", "sau fork() thứ 3"), (1, 2, 4, 8)):
        s.text(24, y + 1, label, 21, anchor="start")
        s.text(24, y + 25, f"{count} tiến trình", 19, SOFT, anchor="start")
    # process k lives at column k; at fork number r it copies itself to column k + 8 / 2^r
    born = {0: 0}
    for level, jump in ((1, 4), (2, 2), (3, 1)):
        for column in tuple(born):
            a, b = x0 + column * step, x0 + (column + jump) * step
            s.line((a, ys[level - 1] + 21), (a, ys[level] - 21), color=GRAY, width=2, dash="3 6")
            s.arrow((a + 17, ys[level - 1] + 13), (b - 11, ys[level] - 22), width=2.2, head=9)
        born = {**born, **{column + jump: level for column in born}}
        for column, birth in born.items():
            s.circle(x0 + column * step, ys[level], 20, crayons[birth])
            s.text(x0 + column * step, ys[level] + 7, NAMES[column], 21)
    s.circle(x0, ys[0], 20, crayons[0])
    s.text(x0, ys[0] + 7, "P", 21)
    s.text(24, 408, "nét đứt: tiến trình cũ chạy tiếp · mũi tên: tiến trình con mới, chạy tiếp ngay sau lệnh fork() đã tạo ra nó", 18, SOFT, anchor="start")
    return s


FIGURES = (fork_tree,)
