"""The food chart says what the tables of the food note say."""
import unittest

from figures.dorm_places import NOTE, Dish, food_chart, read_dishes

SAMPLE = """
# Ăn gì, ở đâu

## Khu B

| Món        | Ở đâu        | Điểm | Ghi chú |
| ---------- | ------------ | ---- | ------- |
| Bánh cuốn  | Đường chính  | 7.5  |         |
| Bánh mì    |              |      | hôm có hôm không |

## Xa hơn một chút

| Món | Ở đâu | Điểm | Ghi chú |
| --- | ----- | ---- | ------- |
| Cháo ếch | Gần [VQCX+Q8M](https://plus.codes/7P28VQCX+Q8M), Linh Trung | 8.5 | |

## Đã nghỉ hoặc dời đi

| Món | Ở đâu | Điểm | Ghi chú |
| --- | ----- | ---- | ------- |
| Xôi | Trước cổng | 8 | Chị dời đi đâu rồi |

# Cafe
- Quán A
"""


class Food(unittest.TestCase):
    def test_reads_the_rated_dishes_with_their_place(self):
        self.assertEqual(read_dishes(SAMPLE), [
            Dish("Bánh cuốn", "Khu B", 7.5, True),
            Dish("Cháo ếch", "Linh Trung", 8.5, True),
            Dish("Xôi", "Trước cổng", 8.0, False),
        ])

    def test_every_rated_dish_of_the_note_is_on_the_chart(self):
        dishes = read_dishes(NOTE.read_text(encoding="utf-8"))
        words = {row[-1] for row in food_chart().written}
        self.assertGreater(len(dishes), 10)
        self.assertEqual([dish.name for dish in dishes if dish.name not in words], [])

    def test_best_dish_comes_first(self):
        written = [row[-1] for row in food_chart().written]
        order = [written.index(dish.name) for dish in sorted((d for d in read_dishes(NOTE.read_text(encoding="utf-8")) if d.open), key=lambda d: -d.score)]
        self.assertEqual(order, sorted(order))


if __name__ == "__main__":
    unittest.main()
