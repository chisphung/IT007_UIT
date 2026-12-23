"""One module per chapter or topic. Each figure is a function that returns a finished Sheet."""
from . import (
    ch01, ch02, ch03, ch04, ch05, ch06, ch07, ch08, ch09, dorm, exams, ielts_charts, ielts_passages, ielts_speaking, ielts_start, ielts_words, ielts_writing, labs,
)

# the section of the notes that shows the figures: the modules that draw them
HOMES = {
    "Hệ điều hành": (ch01, ch02, ch03, ch04, ch05, ch06, ch07, ch08, ch09, exams, labs),
    "IELTS": (ielts_start, ielts_passages, ielts_speaking, ielts_writing, ielts_words, ielts_charts),
    "ZoneB_Dorm": (dorm,),
}
FIGURES = tuple(figure for modules in HOMES.values() for module in modules for figure in module.FIGURES)
