"""Worked scheduling problems of the past exams: one sheet per exam, two Gantt charts each."""
from __future__ import annotations

from functools import partial
from typing import Callable, NamedTuple, Sequence

from simulate import Job, Slice, fcfs, metrics, priority, rr, sjf, srtf
from sketch import SOFT, Sheet

from .parts import gantt, number

Solver = Callable[[Sequence[Job]], tuple[Slice, ...]]


class Exam(NamedTuple):
    slug: str
    title: str
    jobs: tuple[Job, ...]
    solutions: tuple[tuple[str, Solver], ...]


def _jobs(*rows: tuple[int, ...]) -> tuple[Job, ...]:
    return tuple(Job(f"P{i}", *row) for i, row in enumerate(rows, 1))


def _rr(quantum: int) -> tuple[str, Solver]:
    return f"RR, q = {quantum}", partial(rr, quantum=quantum)


SRTF, FCFS, SJF, PRIORITY = ("SRTF", srtf), ("FCFS", fcfs), ("SJF", sjf), ("Priority trưng dụng", priority)

EXAMS = (
    Exam("2019-2020-gk1", "Giữa kỳ 1, 2019–2020", _jobs((0, 12), (3, 14), (7, 9), (5, 6), (14, 15)), (_rr(6), SRTF)),
    Exam("2020-2021-gk1", "Giữa kỳ 1, 2020–2021", _jobs((0, 11), (6, 4), (2, 8), (5, 16), (11, 6)), (_rr(7), SRTF)),
    Exam("2020-2021-gk1-tieng-anh", "Giữa kỳ 1, 2020–2021 (tiếng Anh)", _jobs((0, 40), (15, 20), (20, 5), (35, 35), (10, 20)), (FCFS, SJF)),
    Exam("2021-2022-gk2", "Giữa kỳ 2, 2021–2022", _jobs((0, 11, 5), (2, 4, 1), (7, 7, 2), (8, 10, 4), (11, 12, 3)), (_rr(5), PRIORITY)),
    Exam("2022-2023-gk1", "Giữa kỳ 1, 2022–2023", _jobs((0, 12), (3, 8), (9, 5), (13, 16), (7, 7)), (_rr(6), SRTF)),
    Exam("2023-2024-gk1", "Giữa kỳ 1, 2023–2024", _jobs((0, 8), (7, 12), (12, 7), (4, 9), (9, 4)), (_rr(5), SJF)),
    Exam("2023-2024-gk2", "Giữa kỳ 2, 2023–2024", _jobs((2, 11, 1), (0, 8, 4), (7, 5, 5), (9, 10, 3), (13, 6, 2)), (_rr(6), PRIORITY)),
    Exam("2024-2025-gk1", "Giữa kỳ 1, 2024–2025", _jobs((8, 4), (3, 5), (0, 10), (6, 12), (11, 11)), (SRTF, _rr(7))),
)


def solution(exam: Exam) -> Sheet:
    names = " và ".join(name for name, _ in exam.solutions)
    with_priority = any(job.priority for job in exam.jobs)
    s = Sheet(f"de-{exam.slug}", 760, 300, f"Giản đồ Gantt của {names}, kèm thời gian chờ, đáp ứng và hoàn thành trung bình")
    s.text(24, 38, exam.title, 26, anchor="start")
    values = "   ".join(f"{j.name} ({', '.join(map(str, j[1:4 if with_priority else 3]))})" for j in exam.jobs)
    s.text(24, 68, ("(đến, cần, ưu tiên):  " if with_priority else "(đến, cần):  ") + values, 20, SOFT, anchor="start")
    for i, (name, solve) in enumerate(exam.solutions):
        chart = solve(exam.jobs)
        y, result = 108 + i * 102, metrics(exam.jobs, chart)
        s.text(24, y, name, 23, anchor="start", bold=True)
        s.text(736, y, f"chờ {number(result.waiting)}   đáp ứng {number(result.response)}   hoàn thành {number(result.turnaround)}", 21, anchor="end")
        gantt(s, 24, y + 14, 712, chart, chart[-1].end)
    return s


FIGURES = tuple(partial(solution, exam) for exam in EXAMS)
