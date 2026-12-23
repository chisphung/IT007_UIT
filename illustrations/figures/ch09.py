"""Chapter 9: Linux's buddy allocator, and the two priority scales side by side."""
from __future__ import annotations

from simulate import buddy_split
from sketch import BLUE, GRAY, GREEN, ORANGE, PAPER, SOFT, YELLOW, Sheet


def buddy() -> Sheet:
    total, request = 256, 21
    halves = buddy_split(total, request)
    s = Sheet("ch09-buddy", 760, 372, f"Bộ cấp phát buddy chia khối {total} KB làm đôi liên tiếp tới khối {halves[-1]} KB để phục vụ yêu cầu {request} KB")
    s.text(24, 38, f"Kernel xin {request} KB từ khối {total} KB", 27, anchor="start")
    x, w = 24, 712
    s.box(x, 60, w, 44, YELLOW)
    s.text(x + w / 2, 89, f"{total} KB", 22)
    notes = ("", "khối bên trái còn quá rộng, chia tiếp", f"{halves[-1]} KB vừa đủ: cấp cho kernel, thừa {halves[-1] - request} KB")
    for i, half in enumerate(halves):
        y, wide = 126 + i * 66, w * half / total
        taken = i == len(halves) - 1
        s.line((x + wide, y - 20), (x + wide, y), color=GRAY, width=1.8, dash="3 5")
        s.box(x, y, wide - 2, 44, GREEN if taken else YELLOW)
        s.box(x + wide + 2, y, wide - 2, 44, plain=PAPER)
        s.text(x + wide / 2, y + 29, f"{half} KB", 20)
        s.text(x + wide * 1.5, y + 29, f"{half} KB", 20, SOFT)
        s.text(x + wide * 2 + 14, y + 29, notes[i], 20, anchor="start")
    s.text(x, 340, "Khi trả lại, nếu khối “bạn” cũng đang trống thì hai khối ghép lại thành khối gấp đôi.", 20, anchor="start")
    s.text(x, 364, "khối trắng: còn trống, để dành cho yêu cầu khác", 18, SOFT, anchor="start")
    return s


def priority_scales() -> Sheet:
    s = Sheet("ch09-do-uu-tien", 760, 372, "Thang độ ưu tiên của Linux từ 0 đến 139, số nhỏ chạy trước; của Windows từ 0 đến 31, số lớn chạy trước")
    s.text(24, 38, "Độ ưu tiên: hai hệ điều hành đánh số ngược nhau", 26, anchor="start")
    s.arrow((180, 66), (30, 66), color=SOFT, head=10)
    s.text(192, 72, "phía này được chạy trước", 20, SOFT, anchor="start")
    x, w = 24, 712

    def scale(y: float, name: str, note: str, parts: tuple[tuple[float, str, str, str, str], ...]) -> None:
        s.text(x, y, name, 23, anchor="start", bold=True)
        s.text(x + 104, y, note, 20, SOFT, anchor="start")
        left = float(x)
        for share, title, first, last, crayon in parts:
            wide = share * w
            s.box(left, y + 14, wide, 52, crayon, gap=11)
            if title:
                s.text(left + wide / 2, y + 47, title, 21)
            s.text(left + 4, y + 88, first, 19, SOFT, anchor="start")
            if last:
                s.text(left + wide - 4, y + 88, last, 19, SOFT, anchor="end")
            left += wide

    scale(108, "Linux", "số nhỏ là ưu tiên cao", ((100 / 140, "thời gian thực (real-time)", "0", "99", ORANGE), (40 / 140, "bình thường", "100", "139", BLUE)))
    s.text(736, 218, "nice từ −20 đến 19", 19, SOFT, anchor="end")
    scale(240, "Windows", "số lớn là ưu tiên cao", ((16 / 32, "thời gian thực (real-time)", "31", "16", ORANGE), (15 / 32, "thay đổi được (variable)", "15", "1", BLUE), (1 / 32, "", "0", "", GRAY)))
    s.text(736, 354, "mức 0 dành cho tiểu trình xóa trắng các trang bộ nhớ trống", 19, SOFT, anchor="end")
    return s


FIGURES = (buddy, priority_scales)
