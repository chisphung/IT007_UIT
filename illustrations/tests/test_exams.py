"""The exam solutions against a second, deliberately naive scheduler and against answers printed in the exams."""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figures.exams import EXAMS  # noqa: E402
from simulate import metrics, rr, sjf  # noqa: E402


def naive_round_robin(jobs, quantum):
    """Tick by tick; returns who runs at each moment."""
    left, queue, timeline, now, used, running = {j.name: j.burst for j in jobs}, [], [], 0, 0, None
    while any(left.values()):
        queue += [j.name for j in jobs if j.arrival == now]
        if running and (left[running] == 0 or used == quantum):
            queue += [running] if left[running] else []
            running = None
        if running is None and queue:
            running, used = queue.pop(0), 0
        timeline.append(running)
        if running:
            left[running], used = left[running] - 1, used + 1
        now += 1
    return timeline


def naive_preemptive(jobs, key):
    left, timeline, now, running = {j.name: j.burst for j in jobs}, [], 0, None
    by_name = {j.name: j for j in jobs}
    while any(left.values()):
        ready = [j for j in jobs if j.arrival <= now and left[j.name]]
        best = min((key(j, left) for j in ready), default=None)
        tied = [j.name for j in ready if key(j, left) == best]
        if running not in tied:
            running = min(tied, key=lambda n: (by_name[n].arrival, n)) if tied else None
        timeline.append(running)
        if running:
            left[running] -= 1
        now += 1
    return timeline


def ticks(chart):
    return [part.name for part in chart for _ in range(part.end - part.start)]


class ExamSolutions(unittest.TestCase):
    def test_every_job_gets_exactly_its_burst(self):
        for exam in EXAMS:
            for name, solve in exam.solutions:
                with self.subTest(exam=exam.slug, algorithm=name):
                    line = ticks(solve(exam.jobs))
                    self.assertEqual({j.name: j.burst for j in exam.jobs}, {n: line.count(n) for n in set(line)})

    def test_preemptive_answers_match_a_naive_scheduler(self):
        keys = {"SRTF": lambda j, left: left[j.name], "Priority trưng dụng": lambda j, left: j.priority}
        for exam in EXAMS:
            for name, solve in exam.solutions:
                with self.subTest(exam=exam.slug, algorithm=name):
                    if name.startswith("RR"):
                        self.assertEqual(naive_round_robin(exam.jobs, int(name.split("= ")[1])), ticks(solve(exam.jobs)))
                    elif name in keys:
                        self.assertEqual(naive_preemptive(exam.jobs, keys[name]), ticks(solve(exam.jobs)))

    def test_multiple_choice_answers_of_2023_2024(self):
        jobs = next(e for e in EXAMS if e.slug == "2023-2024-gk1").jobs
        chart = rr(jobs, 5)
        self.assertEqual([5, 10, 13, 18, 22, 26, 31, 36, 38, 40], [part.end for part in chart])
        self.assertEqual("P3", max(jobs, key=lambda j: next(p.start for p in chart if p.name == j.name) - j.arrival).name)
        self.assertAlmostEqual(16.4, metrics(jobs, sjf(jobs)).turnaround)


if __name__ == "__main__":
    unittest.main()
