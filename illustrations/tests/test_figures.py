"""Every figure can be drawn, is the same file each time, and keeps its words on the paper and apart."""
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

import draw
from figures import FIGURES, HOMES
from figures.ch05 import CONSUMER, PRODUCER, run
from figures.parts import number
from sketch import Sheet, text_width

SHEETS = tuple(figure() for figure in FIGURES)
NOTES = Path(__file__).parents[2] / "content"


class Figures(unittest.TestCase):
    def test_names_are_unique(self):
        self.assertEqual(len({s.name for s in SHEETS}), len(SHEETS))

    def test_the_same_script_gives_the_same_file(self):
        self.assertEqual([s.svg() for s in SHEETS], [figure().svg() for figure in FIGURES])

    def test_files_are_valid_and_have_a_description(self):
        for sheet in SHEETS:
            root = ET.fromstring(sheet.svg())
            self.assertGreater(len(root[0].text), 30, sheet.name)
            self.assertLess(len(sheet.svg()), 260_000, sheet.name)

    def test_words_stay_on_the_paper(self):
        for sheet in SHEETS:
            for left, top, right, bottom, text in sheet.written:
                self.assertTrue(left >= 8 and top >= 4 and right <= sheet.width - 8 and bottom <= sheet.height - 3, (sheet.name, text, left, top, right, bottom))

    def test_words_do_not_cover_each_other(self):
        for sheet in SHEETS:
            for i, (a0, b0, a1, b1, one) in enumerate(sheet.written):
                for c0, d0, c1, d1, two in sheet.written[i + 1:]:
                    wide, tall = min(a1, c1) - max(a0, c0), min(b1, d1) - max(b0, d0)
                    self.assertFalse(wide > 2 and tall > 5, (sheet.name, one, two))

    def test_every_figure_is_shown_in_a_note(self):
        text = "\n".join(p.read_text(encoding="utf-8") for p in NOTES.rglob("*.md"))
        self.assertEqual([s.name for s in SHEETS if f"{s.name}.svg" not in text], [])


class Helpers(unittest.TestCase):
    def test_lost_update(self):
        self.assertEqual(run(PRODUCER + CONSUMER)[-1], 5)
        self.assertEqual(run(PRODUCER[:2] + CONSUMER[:2] + PRODUCER[2:] + CONSUMER[2:])[-1], 4)

    def test_vietnamese_decimals(self):
        self.assertEqual([number(v) for v in (9.6, 12.0, 0.25)], ["9,6", "12", "0,2"])

    def test_letters_missing_from_the_handwriting_come_from_the_other_font(self):
        self.assertGreater(text_width("→", 20), 0)

    def test_a_curve_ends_with_a_head(self):
        sheet = Sheet("x", 100, 100, "t", ruled=False)
        sheet.curve((10, 10), (90, 10), 10)
        sheet.curve((10, 10), (90, 10), 10, head=0)
        self.assertEqual(sheet.svg().count("<path"), 3)

    def test_draw_writes_the_wanted_files_into_their_own_section(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(draw.main(["belady", "ktx-xe-buyt"], Path(folder)), 0)
            self.assertEqual(sorted(str(p.relative_to(folder)) for p in Path(folder).rglob("*.svg")), [
                "Hệ điều hành/attachments/minh-hoa/ch08-belady.svg",
                "ZoneB_Dorm/attachments/minh-hoa/ktx-xe-buyt.svg",
            ])
            self.assertEqual(draw.main(["no such figure"], Path(folder)), 1)

    def test_every_section_with_figures_is_a_folder_of_notes(self):
        self.assertEqual([home for home in HOMES if not (NOTES / home).is_dir()], [])


if __name__ == "__main__":
    unittest.main()
