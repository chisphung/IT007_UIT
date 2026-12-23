"""Small simulations behind the figures: scheduling, page replacement, memory, deadlock.

Every function is pure: it takes tuples and returns new tuples.
"""
from __future__ import annotations

from collections import deque
from typing import Callable, Mapping, NamedTuple, Sequence


class Job(NamedTuple):
    name: str
    arrival: int
    burst: int
    priority: int = 0


class Slice(NamedTuple):
    name: str
    start: int
    end: int


class Metrics(NamedTuple):
    waiting: float
    response: float
    turnaround: float


class Task(NamedTuple):
    """A periodic real-time task; its deadline is the start of the next period."""
    name: str
    period: int
    burst: int


class PageStep(NamedTuple):
    page: int
    frames: tuple[int | None, ...]
    fault: bool


def _join(slices: Sequence[Slice]) -> tuple[Slice, ...]:
    joined: list[Slice] = []
    for part in slices:
        if joined and joined[-1].name == part.name and joined[-1].end == part.start:
            joined[-1] = joined[-1]._replace(end=part.end)
        else:
            joined.append(part)
    return tuple(joined)


# ---- CPU scheduling ---------------------------------------------------------------------------

def _run_to_the_end(jobs: Sequence[Job], choose: Callable[[int, Job], tuple]) -> tuple[Slice, ...]:
    """Non-preemptive: at every free moment take the waiting job with the smallest key."""
    left, now, chart = tuple(jobs), 0, []
    while left:
        now = max(now, min(j.arrival for j in left))
        job = min((j for j in left if j.arrival <= now), key=lambda j: choose(now, j))
        chart.append(Slice(job.name, now, now + job.burst))
        now += job.burst
        left = tuple(j for j in left if j is not job)
    return tuple(chart)


def fcfs(jobs: Sequence[Job]) -> tuple[Slice, ...]:
    return _run_to_the_end(jobs, lambda now, j: (j.arrival,))


def sjf(jobs: Sequence[Job]) -> tuple[Slice, ...]:
    return _run_to_the_end(jobs, lambda now, j: (j.burst, j.arrival))


def hrrn(jobs: Sequence[Job]) -> tuple[Slice, ...]:
    return _run_to_the_end(jobs, lambda now, j: (-(now - j.arrival + j.burst) / j.burst, j.arrival))


def _one_tick_at_a_time(jobs: Sequence[Job], rank: Callable[[Job, int], int]) -> tuple[Slice, ...]:
    """Preemptive: on a tie the running job keeps the CPU, so no context switch is wasted."""
    left, now, running, chart = {j: j.burst for j in jobs}, 0, None, []
    while left:
        ready = [j for j in left if j.arrival <= now]
        if not ready:
            now = min(j.arrival for j in left)
            continue
        running = min(ready, key=lambda j: (rank(j, left[j]), j is not running, j.arrival))
        chart.append(Slice(running.name, now, now + 1))
        now += 1
        left = {j: t - (j is running) for j, t in left.items() if t > (j is running)}
    return _join(chart)


def srtf(jobs: Sequence[Job]) -> tuple[Slice, ...]:
    return _one_tick_at_a_time(jobs, lambda job, remaining: remaining)


def priority(jobs: Sequence[Job]) -> tuple[Slice, ...]:
    return _one_tick_at_a_time(jobs, lambda job, remaining: job.priority)


def rr(jobs: Sequence[Job], quantum: int) -> tuple[Slice, ...]:
    """A job that arrives exactly when a quantum ends enters the queue before the preempted job."""
    coming, ready = deque(sorted(jobs, key=lambda j: j.arrival)), deque()
    left, now, chart = {j.name: j.burst for j in jobs}, 0, []
    while coming or ready:
        if not ready:
            now = max(now, coming[0].arrival)
        while coming and coming[0].arrival <= now:
            ready.append(coming.popleft())
        job = ready.popleft()
        run = min(quantum, left[job.name])
        chart.append(Slice(job.name, now, now + run))
        now += run
        left = {**left, job.name: left[job.name] - run}
        while coming and coming[0].arrival <= now:
            ready.append(coming.popleft())
        if left[job.name]:
            ready.append(job)
    return tuple(chart)


def metrics(jobs: Sequence[Job], chart: Sequence[Slice]) -> Metrics:
    def of(job: Job) -> tuple[int, int, int]:
        own = [s for s in chart if s.name == job.name]
        turnaround = own[-1].end - job.arrival
        return turnaround - job.burst, own[0].start - job.arrival, turnaround
    return Metrics(*(sum(column) / len(jobs) for column in zip(*map(of, jobs))))


# ---- Real-time scheduling ---------------------------------------------------------------------

def rate_monotonic(task: Task, deadline: int) -> tuple:
    return (task.period,)


def edf(task: Task, deadline: int) -> tuple:
    return (deadline, task.period)


def periodic(tasks: Sequence[Task], rank: Callable[[Task, int], tuple], until: int):
    """Returns the chart and the deadlines that passed while the work was unfinished."""
    work: dict[tuple[Task, int], int] = {}
    chart, missed = [], []
    for now in range(until):
        missed += [(task.name, deadline) for (task, deadline), t in work.items() if deadline == now]
        work = {**work, **{(t, now + t.period): t.burst for t in tasks if now % t.period == 0}}
        if work:
            key = min(work, key=lambda k: rank(*k) + (k[1],))
            chart.append((key, now))
            work = {k: t - (k == key) for k, t in work.items() if t > (k == key)}
    # joined per piece of work, so two rounds of one task stay two slices
    whole = _join([Slice(key, now, now + 1) for key, now in chart])
    return tuple(Slice(s.name[0].name, s.start, s.end) for s in whole), tuple(missed)


# ---- Page replacement -------------------------------------------------------------------------

def faults(refs: Sequence[int], size: int, kind: str) -> tuple[PageStep, ...]:
    frames: tuple[int | None, ...] = (None,) * size
    loaded: dict[int, int] = {}
    used: dict[int, int] = {}
    steps = []
    for i, page in enumerate(refs):
        fault = page not in frames
        if fault:
            def next_use(p: int) -> int:
                return next((k for k in range(i + 1, len(refs)) if refs[k] == p), len(refs) + 1)
            keys = {"FIFO": lambda p: loaded[p], "LRU": lambda p: used[p], "OPT": lambda p: (-next_use(p), loaded[p])}
            slot = frames.index(None) if None in frames else frames.index(min(frames, key=keys[kind]))
            frames = frames[:slot] + (page,) + frames[slot + 1:]
            loaded = {**loaded, page: i}
        used = {**used, page: i}
        steps.append(PageStep(page, frames, fault))
    return tuple(steps)


# ---- Memory allocation ------------------------------------------------------------------------

def fit(holes: Sequence[int], size: int, kind: str, start: int = 0) -> int | None:
    order = [(start + k) % len(holes) for k in range(len(holes))] if kind == "next" else range(len(holes))
    enough = [i for i in order if holes[i] >= size]
    if not enough:
        return None
    return {"best": min, "worst": max}[kind](enough, key=lambda i: holes[i]) if kind in ("best", "worst") else enough[0]


def buddy_split(block: int, request: int) -> tuple[int, ...]:
    """The halves made on the way down to the smallest power-of-two block that still holds the request."""
    halves = []
    while block // 2 >= request:
        block //= 2
        halves.append(block)
    return tuple(halves)


# ---- Deadlock ---------------------------------------------------------------------------------

def banker(available: Sequence[int], allocation: Sequence[Sequence[int]], need: Sequence[Sequence[int]]):
    """Safety algorithm as worked in class: keep going down the table, then start again from the top."""
    work, order, n, i, idle = tuple(available), (), len(allocation), 0, 0
    while len(order) < n:
        if i not in order and all(a <= b for a, b in zip(need[i], work)):
            work, order, idle = tuple(a + b for a, b in zip(work, allocation[i])), order + (i,), 0
        else:
            idle += 1
            if idle > n:
                return None, work
        i = (i + 1) % n
    return order, work


def unblock_order(free: Mapping[str, int], held: Mapping[str, Mapping[str, int]], wants: Mapping[str, Mapping[str, int]]):
    """The order in which processes can finish, or None when some stay blocked: a deadlock."""
    free, left, order = dict(free), tuple(held), ()
    while left:
        ready = next((p for p in left if all(free.get(r, 0) >= k for r, k in wants[p].items())), None)
        if ready is None:
            return None
        free = {r: k + held[ready].get(r, 0) for r, k in free.items()}
        left, order = tuple(p for p in left if p != ready), order + (ready,)
    return order
