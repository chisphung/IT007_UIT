"""The simulations must give the numbers printed on the lecture slides and in the textbook."""
import unittest

from simulate import (
    Job, Task, banker, buddy_split, edf, faults, fcfs, fit, hrrn, metrics, periodic, priority,
    rate_monotonic, rr, sjf, srtf, unblock_order,
)

SLIDE = (Job("P1", 0, 12, 2), Job("P2", 2, 7, 1), Job("P3", 5, 8, 5), Job("P4", 9, 3, 4), Job("P5", 12, 6, 3))
EXAM = (Job("P1", 0, 12), Job("P2", 3, 14), Job("P3", 7, 9), Job("P4", 5, 6), Job("P5", 14, 15))
REFS = (7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1)
BELADY = (1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5)


def names(chart):
    return " ".join(s.name for s in chart)


class Scheduling(unittest.TestCase):
    def test_fcfs_slide(self):
        chart = fcfs(SLIDE)
        self.assertEqual([s.end for s in chart], [12, 19, 27, 30, 36])
        self.assertAlmostEqual(metrics(SLIDE, chart).response, 12)

    def test_sjf_slide(self):
        chart = sjf(SLIDE)
        self.assertEqual(names(chart), "P1 P4 P5 P2 P3")
        self.assertAlmostEqual(metrics(SLIDE, chart).waiting, 9.6)

    def test_srtf_slide(self):
        chart = srtf(SLIDE)
        self.assertEqual([(s.name, s.end) for s in chart], [("P1", 2), ("P2", 9), ("P4", 12), ("P5", 18), ("P3", 26), ("P1", 36)])
        self.assertAlmostEqual(metrics(SLIDE, chart).response, 2.6)

    def test_priority_slide(self):
        self.assertEqual([(s.name, s.end) for s in priority(SLIDE)], [("P1", 2), ("P2", 9), ("P1", 19), ("P5", 25), ("P4", 28), ("P3", 36)])

    def test_round_robin_slide(self):
        chart = rr(SLIDE, 4)
        self.assertEqual(names(chart), "P1 P2 P1 P3 P2 P4 P5 P1 P3 P5")
        self.assertEqual([s.end for s in chart], [4, 8, 12, 16, 19, 22, 26, 30, 34, 36])

    def test_hrrn_takes_the_highest_ratio(self):
        # t=12: P2 (10+7)/7=2.43, P3 (7+8)/8=1.88, P4 (3+3)/3=2.0, P5 (0+6)/6=1
        self.assertEqual(names(hrrn(SLIDE))[:5], "P1 P2")

    def test_every_job_gets_exactly_its_burst(self):
        for jobs in (SLIDE, EXAM):
            for chart in (fcfs(jobs), sjf(jobs), srtf(jobs), hrrn(jobs), priority(jobs), rr(jobs, 6), rr(jobs, 1)):
                for job in jobs:
                    self.assertEqual(sum(s.end - s.start for s in chart if s.name == job.name), job.burst)
                self.assertTrue(all(a.end <= b.start for a, b in zip(chart, chart[1:])))
                self.assertTrue(all(s.start >= next(j.arrival for j in jobs if j.name == s.name) for s in chart))

    def test_idle_time_is_left_out(self):
        self.assertEqual([(s.start, s.end) for s in fcfs((Job("A", 2, 1), Job("B", 7, 2)))], [(2, 3), (7, 9)])


class RealTime(unittest.TestCase):
    """Silberschatz, 5.6: P1 = (50, 25), P2 = (80, 35)."""

    TASKS = (Task("P1", 50, 25), Task("P2", 80, 35))

    def test_rate_monotonic_misses_the_deadline_at_80(self):
        chart, missed = periodic(self.TASKS, rate_monotonic, 160)
        self.assertEqual([(s.name, s.start, s.end) for s in chart[:4]], [("P1", 0, 25), ("P2", 25, 50), ("P1", 50, 75), ("P2", 75, 85)])
        self.assertIn(("P2", 80), missed)

    def test_edf_meets_every_deadline(self):
        chart, missed = periodic(self.TASKS, edf, 400)
        self.assertEqual(missed, ())
        self.assertEqual([(s.name, s.start, s.end) for s in chart[:4]], [("P1", 0, 25), ("P2", 25, 60), ("P1", 60, 85), ("P2", 85, 100)])

    def test_rate_monotonic_works_when_load_is_low(self):
        self.assertEqual(periodic((Task("P1", 50, 20), Task("P2", 100, 35)), rate_monotonic, 200)[1], ())


class Pages(unittest.TestCase):
    def test_slide_counts(self):
        self.assertEqual([sum(step.fault for step in faults(REFS, 3, k)) for k in ("FIFO", "OPT", "LRU")], [15, 9, 12])

    def test_belady(self):
        self.assertEqual([sum(step.fault for step in faults(BELADY, n, "FIFO")) for n in (3, 4)], [9, 10])
        counts = [sum(step.fault for step in faults(BELADY, n, "LRU")) for n in range(1, 8)]
        self.assertEqual(counts, sorted(counts, reverse=True))

    def test_the_page_is_in_memory_after_each_step(self):
        for kind in ("FIFO", "OPT", "LRU"):
            for step in faults(REFS, 3, kind):
                self.assertIn(step.page, step.frames)


class Memory(unittest.TestCase):
    HOLES = (100, 500, 200, 300, 600)

    def test_textbook_fits(self):
        self.assertEqual([fit(self.HOLES, 212, k) for k in ("first", "best", "worst")], [1, 3, 4])

    def test_next_fit_starts_after_the_pointer(self):
        self.assertEqual(fit(self.HOLES, 212, "next", start=2), 3)
        self.assertEqual(fit((250, 0, 200, 400), 240, "next", start=1), 3)  # quiz on the chapter 7 page

    def test_no_hole_is_big_enough(self):
        self.assertIsNone(fit(self.HOLES, 700, "first"))

    def test_buddy(self):
        self.assertEqual(buddy_split(256, 21), (128, 64, 32))
        self.assertEqual(buddy_split(256, 200), ())


class Deadlock(unittest.TestCase):
    ALLOC = ((0, 1, 0), (2, 0, 0), (3, 0, 2), (2, 1, 1), (0, 0, 2))
    NEED = ((7, 4, 3), (1, 2, 2), (6, 0, 0), (0, 1, 1), (4, 3, 1))

    def test_banker_slide(self):
        self.assertEqual(banker((3, 3, 2), self.ALLOC, self.NEED), ((1, 3, 4, 0, 2), (10, 5, 7)))

    def test_banker_unsafe(self):
        self.assertIsNone(banker((0, 0, 0), self.ALLOC, self.NEED)[0])

    def test_exercise_one_has_no_deadlock(self):
        order = unblock_order(
            free={"R1": 1, "R2": 0, "R3": 0},
            held={"P1": {"R1": 1}, "P2": {"R2": 2}, "P3": {"R1": 1}, "P4": {"R3": 2}},
            wants={"P1": {"R2": 1}, "P2": {"R1": 1, "R3": 1}, "P3": {"R2": 1}, "P4": {"R1": 1}},
        )
        self.assertEqual(order, ("P4", "P2", "P1", "P3"))

    def test_a_cycle_of_single_resources_is_a_deadlock(self):
        self.assertIsNone(unblock_order({"R": 0, "S": 0}, {"A": {"R": 1}, "B": {"S": 1}}, {"A": {"S": 1}, "B": {"R": 1}}))


if __name__ == "__main__":
    unittest.main()
