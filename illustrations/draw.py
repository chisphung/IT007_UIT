"""Draws the figures of the notes: python3 illustrations/draw.py [part of a name ...]"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from figures import FIGURES  # noqa: E402

TARGET = Path(__file__).parent.parent / "content" / "Hệ điều hành" / "attachments" / "minh-hoa"


def main(wanted: list[str], target: Path = TARGET) -> int:
    target.mkdir(parents=True, exist_ok=True)
    drawn = 0
    for figure in FIGURES:
        sheet = figure()
        if wanted and not any(part in sheet.name for part in wanted):
            continue
        (target / f"{sheet.name}.svg").write_text(sheet.svg(), encoding="utf-8")
        drawn += 1
    print(f"{drawn} hình -> {target}")
    return 0 if drawn else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
