"""The IELTS charts count what the notes hold, and the notes describe them with the same numbers."""
import unittest

from figures.ielts_charts import NAMES, essay_prompts, exercises_by_kind, prompts_by_group, told_topics
from figures.ielts_data import (
    EXERCISES, IELTS, PART_TWO, PEOPLE, TASK_TWO, TOLD, Told, count_exercises, opposite_way, read_essay_prompts, read_fits, read_prompts, read_told, same_way,
)
from figures.ielts_speaking import CAST, PROMPTS, TWO_MINUTES
from figures.ielts_writing import FORTY, ROADS, SIXTY

TOLD_SAMPLE = """
# Hay gặp nhất

## Listening

- **Job Applications/Employment Details (9 times):** Tracks involving …
- **Maple Syrup (3 times):** A Part 4 passage (…).

## Writing Task 1

- **Bar Charts (25+ times):** …
- **Tables (~24 times):** …

# Khó nhất theo lời kể

## Listening

- **Climate Change and Allergies (Part 3):** …
"""

PROMPT_SAMPLE = """
# 1. People, Personality & Relationships

*Focus your vocabulary here …*

- Describe a person who often helps others
- Describe a famous person you would like to meet
	- **Bài nói:** [[IELTS/Speaking/x#y|y]]

# 2. Careers

- ==Describe a natural talent you want to improve==
	- **Dàn ý:** [[z]]
- **Describe a perfect job**
	- Research → AI
"""

ESSAY_SAMPLE = """
## 1. Education & Learning (giáo dục)

| Đề | Ý tưởng | Bài viết |
| --- | --- | --- |
| Whether … or not. | [[IELTS/a#1. X\\|mục 1]] |  |
| The effectiveness of … | [[IELTS/a#2. Y\\|mục 2]] | [[IELTS/b\\|b]] |

## 2. Health (sức khỏe)

| Đề | Ý tưởng | Bài viết |
| --- | --- | --- |
| Whether … | [[IELTS/c#1. Z\\|mục 1]] |  |

# Đề trong các bài thi trọn bộ
"""


def words(sheet):
    return [row[-1] for row in sheet.written]


class Reading(unittest.TestCase):
    def test_told_topics_keep_the_sign_in_front_of_the_number(self):
        self.assertEqual(read_told(TOLD_SAMPLE), {
            "Listening": [Told("Job Applications/Employment Details", 9, "9"), Told("Maple Syrup", 3, "3")],
            "Writing Task 1": [Told("Bar Charts", 25, "25+"), Told("Tables", 24, "~24")],
        })

    def test_a_prompt_has_a_talk_or_an_idea_or_nothing(self):
        self.assertEqual(read_prompts(PROMPT_SAMPLE), [("People, Personality & Relationships", ["empty", "talk"]), ("Careers", ["talk", "idea"])])

    def test_essay_prompts_know_whether_an_essay_is_written(self):
        self.assertEqual(read_essay_prompts(ESSAY_SAMPLE), [("giáo dục", [False, True]), ("sức khỏe", [False])])

    def test_the_people_table_gives_the_names_for_each_prompt(self):
        table = "| Đề | Nội dung | Nhân vật |\n| --- | --- | --- |\n| 2 | A friend. | [[x#Minh\\|Minh]], [[x#A\\|Astrid]] |\n| 43 | Nature. | chưa có |\n"
        self.assertEqual(read_fits(table), {2: ["Minh", "Astrid"], 43: []})

    def test_exercises_are_counted_by_the_first_word_of_the_file_name(self):
        self.assertEqual(count_exercises(["Bar - a", "Line - b", "Bar - c", "index"]), {"Bar": 2, "Line": 1})


class Charts(unittest.TestCase):
    def test_every_told_topic_is_on_the_chart_with_its_number(self):
        told, shown = read_told(TOLD.read_text(encoding="utf-8")), words(told_topics())
        self.assertEqual([len(rows) for rows in told.values()], [5, 7, 5, 6])
        for rows in told.values():
            for topic in rows:
                with self.subTest(topic=topic.name):
                    self.assertIn(NAMES[topic.name], shown)
                    self.assertIn(topic.said, shown)
        self.assertEqual({t.name for rows in told.values() for t in rows}, set(NAMES))

    def test_the_prompt_chart_has_every_group_and_the_right_totals(self):
        groups = read_prompts(PART_TWO.read_text(encoding="utf-8"))
        states = [state for _, prompts in groups for state in prompts]
        self.assertEqual((len(groups), len(states)), (8, 49))
        shown = " ".join(words(prompts_by_group()))
        for state, label in (("talk", "đã có bài nói hoặc dàn ý"), ("idea", "mới có ý"), ("empty", "chưa soạn")):
            self.assertIn(f"{label}: {states.count(state)} đề", shown)

    def test_the_notes_describe_the_counts_as_they_are(self):
        kinds = count_exercises(p.stem for p in EXERCISES.glob("*.md"))
        note = (EXERCISES / "index.md").read_text(encoding="utf-8")
        self.assertEqual(sum(kinds.values()), 30)
        for kind, name in (("Bar", "Bar chart"), ("Line", "line graph"), ("Table", "table"), ("Map", "map"), ("Mixed", "mixed")):
            self.assertIn(f"{name} {kinds[kind]} bài", note)
        for count in kinds.values():
            self.assertIn(str(count), words(exercises_by_kind()))

    def test_the_essay_prompts_add_up(self):
        themes = read_essay_prompts(TASK_TWO.read_text(encoding="utf-8"))
        total, done = sum(len(p) for _, p in themes), sum(sum(p) for _, p in themes)
        self.assertEqual((len(themes), total), (10, 67))
        self.assertIn(f"{total} đề, {done} đề đã có bài viết", " ".join(words(essay_prompts())))


class People(unittest.TestCase):
    def test_every_prompt_on_the_figure_has_someone_and_nobody_is_left_out(self):
        fits = read_fits(PEOPLE.read_text(encoding="utf-8"))
        self.assertEqual({number for number, names in fits.items() if set(names) & set(CAST)}, set(PROMPTS))


class Times(unittest.TestCase):
    def test_the_parts_fill_the_whole(self):
        self.assertEqual([sum(minutes for minutes, *_ in plan) for plan in (SIXTY, FORTY)], [60, 40])
        self.assertEqual(sum(seconds for seconds, *_ in TWO_MINUTES), 120)


class Features(unittest.TestCase):
    """What the main-features figure says about the four countries follows from the numbers it draws."""

    def test_highest_and_lowest(self):
        years = range(4)
        top = [max(ROADS, key=lambda c: ROADS[c][y]) for y in years]
        self.assertEqual(top, ["Portugal", "Portugal", "Italy", "Portugal"])
        self.assertEqual({min(ROADS, key=lambda c: ROADS[c][y]) for y in years}, {"UK"})

    def test_similar_and_opposite(self):
        self.assertTrue(same_way(ROADS["Italy"], ROADS["UK"]))
        self.assertFalse(same_way(ROADS["Portugal"], ROADS["USA"]))
        self.assertTrue(opposite_way(ROADS["Portugal"], ROADS["USA"]))
        self.assertFalse(opposite_way(ROADS["Italy"], ROADS["UK"]))

    def test_the_exercise_gives_the_same_numbers(self):
        note = (EXERCISES / "Bar - chi cho đường sá.md").read_text(encoding="utf-8")
        for vietnamese, country in (("Ý", "Italy"), ("Bồ Đào Nha", "Portugal"), ("Anh", "UK"), ("Mỹ", "USA")):
            said = ", ".join(f"{v:g}".replace(".", ",") for v in ROADS[country])
            self.assertIn(f"{vietnamese} {said}", note)


class Folder(unittest.TestCase):
    def test_the_notes_are_where_the_charts_look(self):
        self.assertEqual([p for p in (IELTS, TOLD, PART_TWO, PEOPLE, EXERCISES, TASK_TWO) if not p.exists()], [])


if __name__ == "__main__":
    unittest.main()
