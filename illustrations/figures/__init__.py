"""One module per chapter. Each figure is a function that returns a finished Sheet."""
from . import ch01, ch02, ch03, ch04, ch05, ch06, ch07, ch08, ch09, exams, labs

MODULES = (ch01, ch02, ch03, ch04, ch05, ch06, ch07, ch08, ch09, exams, labs)
FIGURES = tuple(figure for module in MODULES for figure in module.FIGURES)
