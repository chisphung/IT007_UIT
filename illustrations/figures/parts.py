"""Pieces that several figures share."""
from __future__ import annotations

from typing import Sequence

from simulate import Slice
from sketch import CRAYONS, GRAY, INK, SOFT, Sheet

PROCESS = {f"P{i + 1}": color for i, color in enumerate(CRAYONS)}


def number(value: float) -> str:
    """Vietnamese decimals: 9,6 and not 9.6."""
    return f"{value:.1f}".replace(".", ",").removesuffix(",0")


def gantt(s: Sheet, x: float, y: float, w: float, chart: Sequence[Slice], until: int, h: float = 40, size: float = 21, ticks: bool = True) -> None:
    """The chart in one row; the times under it are the moments the CPU changes hands."""
    unit = w / until
    for part in chart:
        left, wide = x + part.start * unit, (part.end - part.start) * unit
        s.box(left, y, wide, h, PROCESS[part.name])
        if wide > 22:
            s.text(left + wide / 2, y + h / 2 + size * 0.33, part.name, size)
    if not ticks:
        return
    last = -100.0
    for at in sorted({part.start for part in chart} | {part.end for part in chart}):
        place = x + at * unit
        if place - last > 20:
            s.text(place, y + h + size * 0.9, str(at), size * 0.8, SOFT)
            last = place


def time_axis(s: Sheet, x: float, y: float, w: float, until: int, step: int, label: str = "thời gian") -> None:
    s.arrow((x, y), (x + w + 18, y), color=GRAY, width=1.8, head=9)
    for at in range(0, until + 1, step):
        place = x + w * at / until
        s.line((place, y - 4), (place, y + 4), color=GRAY, width=1.8)
        s.text(place, y + 22, str(at), 17, SOFT)
    if label:
        s.text(x - 14, y + 22, label, 17, SOFT, anchor="end")


def tag(s: Sheet, x: float, y: float, w: float, rows: Sequence[str], crayon: str = "", size: float = 21, h: float = 0, font: str = "hand") -> tuple[float, float, float, float]:
    """A box with centred text. Returns its middle and half sizes, for arrows."""
    h = h or len(rows) * size * 1.2 + 18
    s.box(x, y, w, h, crayon)
    first = y + h / 2 - (len(rows) - 1) * size * 0.6 + size * 0.33
    s.lines(x + w / 2, first, tuple(rows), size, color=INK, font=font)
    return x + w / 2, y + h / 2, w / 2, h / 2
