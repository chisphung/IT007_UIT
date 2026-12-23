"""Chapter 4: the five example jobs under every algorithm, HRRN, and real-time tasks."""
from __future__ import annotations

from simulate import Job, Task, edf, fcfs, hrrn, metrics, periodic, priority, rate_monotonic, rr, sjf, srtf
from sketch import GRAY, ORANGE, RED, SOFT, Sheet

from .parts import PROCESS, gantt, number, time_axis

JOBS = (Job("P1", 0, 12, 2), Job("P2", 2, 7, 1), Job("P3", 5, 8, 5), Job("P4", 9, 3, 4), Job("P5", 12, 6, 3))
REAL_TIME = (Task("P1", 50, 25), Task("P2", 80, 35))


def compare_algorithms() -> Sheet:
    rows = (
        ("FCFS", "đến trước chạy trước", fcfs(JOBS)),
        ("SJF", "việc ngắn nhất trước, không trưng dụng", sjf(JOBS)),
        ("SRTF", "thời gian còn lại ngắn nhất trước, có trưng dụng", srtf(JOBS)),
        ("Priority", "độ ưu tiên cao nhất trước, có trưng dụng", priority(JOBS)),
        ("HRRN", "tỉ số phản hồi cao nhất trước, không trưng dụng", hrrn(JOBS)),
        ("RR", "xoay vòng, quantum = 4", rr(JOBS, 4)),
    )
    s = Sheet("ch04-so-sanh-giai-thuat", 760, 860, "Giản đồ Gantt của cùng năm tiến trình dưới sáu giải thuật định thời, kèm thời gian chờ, đáp ứng và hoàn thành trung bình")
    x, w, top = 24, 520, 128
    s.text(24, 38, "Cùng 5 tiến trình, 6 cách chia CPU", 28, anchor="start")
    s.text(24, 68, "(đến, cần):  " + "   ".join(f"{j.name} ({j.arrival}, {j.burst})" for j in JOBS), 20, SOFT, anchor="start")
    heads = ("chờ", "đáp ứng", "hoàn thành")
    places = (590, 648, 712)
    s.text(651, 78, "trung bình", 18, SOFT)
    for place, head in zip(places, heads):
        s.text(place, 104, head, 18, SOFT)
    results = [metrics(JOBS, chart) for _, _, chart in rows]
    best = [min(column) for column in zip(*results)]
    for i, ((name, note, chart), result) in enumerate(zip(rows, results)):
        y = top + i * 120
        s.text(x, y, name, 23, anchor="start", bold=True)
        s.text(x + 88, y, note, 19, SOFT, anchor="start")
        gantt(s, x, y + 14, w, chart, 36)
        for place, value, low in zip(places, result, best):
            is_best = abs(value - low) < 1e-9
            s.text(place, y + 42, number(value), 23, bold=is_best)
            if is_best:
                s.line((place - 19, y + 50), (place + 19, y + 49), color=ORANGE, width=3)
    s.line((666, 846), (692, 845), color=ORANGE, width=3)
    s.text(660, 851, "gạch cam: tốt nhất trong cột", 17, SOFT, anchor="end")
    return s


def response_ratio() -> Sheet:
    s = Sheet("ch04-hrrn", 760, 330, "Tại thời điểm 12, HRRN tính tỉ số phản hồi của bốn tiến trình đang chờ và chọn P2 vì tỉ số lớn nhất")
    now, waiting = 12, JOBS[1:]
    ratios = {j.name: (now - j.arrival + j.burst) / j.burst for j in waiting}
    chosen = max(ratios, key=ratios.get)
    s.text(24, 38, "t = 12: P1 vừa xong, HRRN chọn ai?", 26, anchor="start")
    s.text(24, 68, "tỉ số phản hồi = (thời gian đã chờ + thời gian cần chạy) / thời gian cần chạy", 20, SOFT, anchor="start")
    x, unit = 226, 146
    for mark in (1, 2):
        s.line((x + mark * unit, 86), (x + mark * unit, 292), color=GRAY, width=1.4, dash="3 7")
        s.text(x + mark * unit, 312, str(mark), 17, SOFT)
    for i, job in enumerate(waiting):
        y = 92 + i * 50
        s.text(24, y + 25, job.name, 23, anchor="start", bold=job.name == chosen)
        s.text(62, y + 25, f"({now - job.arrival} + {job.burst}) / {job.burst}", 21, SOFT, anchor="start")
        s.box(x, y, ratios[job.name] * unit, 34, PROCESS[job.name])
        s.text(x + ratios[job.name] * unit + 12, y + 25, f"{ratios[job.name]:.2f}".replace(".", ","), 22, anchor="start", bold=job.name == chosen)
    s.text(x + ratios[chosen] * unit + 66, 117, "→ được chạy", 21, anchor="start")
    s.line((x, 84), (x, 294), width=2.4)
    return s


def rate_monotonic_and_edf() -> Sheet:
    s = Sheet("ch04-thoi-gian-thuc", 760, 520, "Hai tiến trình định kỳ dưới Rate Monotonic và EDF: Rate Monotonic để P2 trễ hạn ở thời điểm 80, EDF thì không")
    until, x, w = 160, 50, 660
    s.text(24, 38, "P1: 50 ms một lần, mỗi lần chạy 25 ms.  P2: 80 ms một lần, mỗi lần 35 ms", 21, anchor="start")
    s.text(24, 64, "hạn chót của mỗi lần chạy là lúc chu kỳ tiếp theo bắt đầu", 20, SOFT, anchor="start")
    for top, name, note, rank in ((112, "Rate Monotonic", "chu kỳ ngắn hơn thì ưu tiên hơn, cố định", rate_monotonic), (322, "EDF", "hạn chót gần hơn thì ưu tiên hơn, tính lại liên tục", edf)):
        chart, missed = periodic(REAL_TIME, rank, until)
        s.text(24, top, name, 24, anchor="start", bold=True)
        s.text(24 + (156 if len(name) > 5 else 52), top, note, 20, SOFT, anchor="start")
        line = top + 128
        for i, task in enumerate(REAL_TIME):
            for due in range(task.period, until + 1, task.period):
                place = x + w * due / until
                late = (task.name, due) in missed
                s.arrow((place + i * 4, top + 32), (place + i * 4, top + 60), color=RED if late else SOFT, width=3 if late else 2, head=8)
                s.text(place + i * 4, top + 27, f"hạn {task.name}", 17, RED if late else SOFT)
        unit = w / until
        for part in chart:
            s.box(x + part.start * unit, top + 66, (part.end - part.start) * unit, 40, PROCESS[part.name])
            if part.end - part.start > 7:
                s.text(x + (part.start + part.end) / 2 * unit, top + 93, part.name, 21)
        for name_late, due in missed:
            s.text(x + w * due / until + 10, top + 48, "trễ hạn!", 21, RED, anchor="start", bold=True)
        time_axis(s, x, line, w, until, 20, "ms")
    return s


FIGURES = (compare_algorithms, response_ratio, rate_monotonic_and_edf)
