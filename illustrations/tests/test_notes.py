"""The course notes: pictures described, links that resolve, no description Quartz would read as a size."""
import pathlib
import re
import unittest

CONTENT = pathlib.Path(__file__).resolve().parents[2] / "content"
COURSE = CONTENT / "Hệ điều hành"
NOTES = sorted(COURSE.rglob("*.md"))
FENCE = re.compile(r"^[> \t]*```.*?^[> \t]*```", re.S | re.M)
PICTURE = re.compile(r"!\[\[([^\]|]+?)(?:\\?\|([^\]]*))?\]\]")
LINK = re.compile(r"(?<!!)\[\[([^\]|#\\]*)(?:#([^\]|\\]+))?")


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

    def test_every_note_has_a_title_and_a_summary(self):
        for note in NOTES:
            with self.subTest(note=note.name):
                head = note.read_text(encoding="utf-8").split("\n---\n", 1)[0]
                self.assertRegex(head, r"(?m)^title: \S")
                self.assertRegex(head, r"(?m)^description: \S")


if __name__ == "__main__":
    unittest.main()
