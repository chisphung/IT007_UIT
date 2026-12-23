"""What the IELTS charts count, read from the notes themselves."""
from __future__ import annotations

import re
from pathlib import Path
from typing import Iterable, NamedTuple, Sequence

IELTS = Path(__file__).parents[2] / "content" / "IELTS"
TOLD = IELTS / "Chủ đề hay gặp trong đề thật.md"
PART_TWO = IELTS / "Speaking" / "Part 2 - Đề theo chủ đề.md"
PEOPLE = IELTS / "Speaking" / "Part 2 - Con người.md"
EXERCISES = IELTS / "Writing" / "Task 1" / "Bài tập"
TASK_TWO = IELTS / "Writing" / "Task 2" / "Đề theo chủ đề.md"


class Told(NamedTuple):
    name: str
    times: int
    said: str  # as the note writes it: 9, 25+ or ~24


def read_told(text: str) -> dict[str, list[Told]]:
    """How often each topic was told, by part of the exam."""
    most = text.split("# Hay gặp nhất\n", 1)[1].split("\n# ", 1)[0]
    parts = re.findall(r"^## (.+?)\n(.*?)(?=^## |\Z)", most, re.M | re.S)
    row = re.compile(r"^- \*\*(.+?) \((~?(\d+)\+?) times\):\*\*", re.M)
    return {name: [Told(topic, int(times), said) for topic, said, times in row.findall(body)] for name, body in parts}


def _state(under: str) -> str:
    if "**Bài nói:**" in under or "**Dàn ý:**" in under:
        return "talk"
    return "idea" if under.strip() else "empty"


def read_prompts(text: str) -> list[tuple[str, list[str]]]:
    """Speaking Part 2: for each group, whether a prompt has a talk, only an idea, or nothing yet."""
    groups = re.findall(r"^# \d+\. (.+?)\n(.*?)(?=^# |^---$|\Z)", text, re.M | re.S)
    prompt = re.compile(r"^- [=*]*Describe.*\n?((?:\t+- .*\n?)*)", re.M)
    return [(name, [_state(under) for under in prompt.findall(body)]) for name, body in groups]


def read_fits(text: str) -> dict[int, list[str]]:
    """Which of the prepared people fits which prompt, from the table of the note."""
    rows = re.findall(r"^\| (\d+) \| (.+?) \| (.+) \|$", text, re.M)
    return {int(number): re.findall(r"\\\|([^\]]+)\]\]", names) for number, _, names in rows}


def count_exercises(names: Iterable[str]) -> dict[str, int]:
    kinds = [name.split(" - ")[0] for name in names if " - " in name]
    return {kind: kinds.count(kind) for kind in dict.fromkeys(kinds)}


def read_essay_prompts(text: str) -> list[tuple[str, list[bool]]]:
    """Writing Task 2: for each theme, whether a prompt already has an essay."""
    themes = re.findall(r"^## \d+\. [^\n]+ \(([^\n]+)\)\n(.*?)(?=^#+ |^---$|\Z)", text, re.M | re.S)
    row = re.compile(r"^\| (?!Đề \||--- \|).+? \| \[\[.+?\]\] \|(.*)\|$", re.M)
    return [(theme, [bool(essay.strip()) for essay in row.findall(body)]) for theme, body in themes]


def _steps(values: Sequence[float]) -> list[bool]:
    return [b > a for a, b in zip(values, values[1:])]


def same_way(one: Sequence[float], two: Sequence[float]) -> bool:
    """Up when the other goes up, down when it goes down, at every step."""
    return _steps(one) == _steps(two)


def opposite_way(one: Sequence[float], two: Sequence[float]) -> bool:
    """From the first year to the last, one ends higher and the other lower."""
    return (one[-1] - one[0]) * (two[-1] - two[0]) < 0
