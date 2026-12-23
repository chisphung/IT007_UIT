"""The notes on the site: pictures described, links that resolve, no description Quartz would read as a size."""
import pathlib
import re
import unittest

CONTENT = pathlib.Path(__file__).resolve().parents[2] / "content"
SECTIONS = ("Hệ điều hành", "IELTS", "ZoneB_Dorm")
EMPTY = {"Plan.md"}  # a draft with nothing in it yet, not on the site
NOTES = [CONTENT / "index.md", *(p for name in SECTIONS for p in sorted((CONTENT / name).rglob("*.md")) if p.name not in EMPTY)]
FENCE = re.compile(r"^[> \t]*```.*?^[> \t]*```", re.S | re.M)
PICTURE = re.compile(r"!\[\[([^\]|]+?)(?:\\?\|([^\]]*))?\]\]")
LINK = re.compile(r"(?<!!)\[\[([^\]|#\\]*)(?:#([^\]|\\]+))?")
STYLED_LINK = re.compile(r"\[\[[^\]|]*\|[^\]]*[*`=][^\]]*\]\]")
CROWDED_TITLE = re.compile(r"^((?:> ?){2,})\[!\w+\][+-]?([^\n]*)\n\1(?!\s*(?:$|[-*] |\d+\. ))([^\n]{0,40})", re.M)
TABLE_HEAD = re.compile(r"^[> \t]*\|(.+)\|[ \t]*\n[> \t]*\|[ :|-]+\|[ \t]*$", re.M)


def text(note):
    return FENCE.sub("", note.read_text(encoding="utf-8"))


def target(name, note):
    if not name:
        return note
    for candidate in (CONTENT / f"{name}.md", note.parent / f"{name}.md"):
        if candidate.exists():
            return candidate
    found = [p for p in CONTENT.rglob("*.md") if p.stem == name]
    return found[0] if len(found) == 1 else None


class Notes(unittest.TestCase):
    def test_every_picture_has_a_description(self):
        for note in NOTES:
            for name, alt in PICTURE.findall(text(note)):
                with self.subTest(note=note.name, picture=name):
                    self.assertTrue(alt.strip(), "no description")
                    self.assertIsNone(re.search(r"\d$", alt), f"ends in a number, Quartz takes it as a width: {alt}")

    def test_every_picture_exists(self):
        files = {p.name for p in CONTENT.rglob("*") if p.is_file()}
        for note in NOTES:
            for name, _ in PICTURE.findall(text(note)):
                with self.subTest(note=note.name, picture=name):
                    self.assertIn(name.split("/")[-1], files)

    def test_links_lead_to_a_note_and_a_heading(self):
        for note in NOTES:
            for name, heading in LINK.findall(text(note)):
                with self.subTest(note=note.name, link=name, heading=heading):
                    found = target(name, note)
                    self.assertIsNotNone(found, "no such note, or more than one")
                    if heading:
                        self.assertIn(heading.strip(), re.findall(r"^#+ (.+?)\s*$", text(found), re.M))

    def test_links_to_the_same_page_name_the_page(self):
        """Quartz leaves [[#Heading]] as it is, and the browser then finds no such place."""
        for note in NOTES:
            with self.subTest(note=note.name):
                self.assertNotRegex(text(note), r"(?<!!)\[\[#")

    def test_links_are_styled_from_outside(self):
        """Bold or code inside [[page|name]] cuts it in pieces, and the brackets show on the page."""
        for note in NOTES:
            with self.subTest(note=note.name):
                self.assertEqual(STYLED_LINK.findall(text(note)), [])

    def test_every_table_column_has_a_name(self):
        for note in NOTES:
            for head in TABLE_HEAD.findall(text(note)):
                with self.subTest(note=note.name, head=head):
                    self.assertNotIn("", [cell.strip() for cell in re.split(r"(?<!\\)\|", head)])

    def test_titles_of_inner_callouts_stand_alone(self):
        """In a callout inside another, a picture right under the title joins it, and shows even when the box is closed."""
        for note in NOTES:
            with self.subTest(note=note.name):
                self.assertEqual(CROWDED_TITLE.findall(text(note)), [])

    def test_quotes_in_tables_are_curly(self):
        """Quartz curls straight quotes itself, and at the start of a cell it picks the closing one."""
        for note in NOTES:
            for row in re.findall(r"^[> \t]*\|.*$", text(note), re.M):
                with self.subTest(note=note.name, row=row[:60]):
                    self.assertNotIn('"', re.sub(r"\[\[.*?\]\]|`[^`]*`", "", row))

    def test_quotes_in_callout_titles_are_curly(self):
        """Quartz leaves the quotes in a callout title as they were typed."""
        for note in NOTES:
            for title in re.findall(r"^[> \t]*\[!\w+\][+-]?(.*)$", text(note), re.M):
                with self.subTest(note=note.name, title=title):
                    self.assertNotRegex(re.sub(r"`[^`]*`", "", title), "[\"']")

    def test_every_note_has_a_title_and_a_summary(self):
        for note in NOTES:
            with self.subTest(note=note.name):
                head = note.read_text(encoding="utf-8").split("\n---\n", 1)[0]
                self.assertRegex(head, r"(?m)^title: \S")
                self.assertRegex(head, r"(?m)^description: \S")
                for line in re.findall(r"(?m)^(?:title|description): (.+)$", head):
                    self.assertNotIn(": ", line.strip("\"'") if line[0] not in "\"'" else "", "a second colon breaks the header")


if __name__ == "__main__":
    unittest.main()
