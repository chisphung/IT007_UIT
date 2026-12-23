"""Draws the figures of the notes: python3 illustrations/draw.py [part of a name ...]"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from figures import HOMES  # noqa: E402

CONTENT = Path(__file__).parent.parent / "content"
FOLDER = Path("attachments") / "minh-hoa"


def main(wanted: list[str], content: Path = CONTENT) -> int:
    """Every figure goes into the section of the notes that shows it."""
    drawn = 0
    for home, modules in HOMES.items():
        target = content / home / FOLDER
        for figure in (figure for module in modules for figure in module.FIGURES):
            sheet = figure()
            if wanted and not any(part in sheet.name for part in wanted):
                continue
            target.mkdir(parents=True, exist_ok=True)
            (target / f"{sheet.name}.svg").write_text(sheet.svg(), encoding="utf-8")
            drawn += 1
    print(f"{drawn} hình -> {content}")
    return 0 if drawn else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
