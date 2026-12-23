"""Chapter 2: where the services live in each structure of an operating system."""
from __future__ import annotations

from sketch import BLUE, GRAY, ORANGE, PAPER, SOFT, Sheet


def structures() -> Sheet:
    s = Sheet("ch02-cac-kieu-cau-truc", 760, 600, "Bốn kiểu cấu trúc hệ điều hành: nguyên khối, phân lớp, vi nhân và module; khác nhau ở chỗ dịch vụ nào nằm trong kernel")
    s.text(24, 38, "Dịch vụ nào nằm trong kernel?", 27, anchor="start")
    s.box(452, 20, 24, 18, ORANGE)
    s.text(484, 36, "kernel mode", 19, SOFT, anchor="start")
    s.box(604, 20, 24, 18, BLUE)
    s.text(636, 36, "user mode", 19, SOFT, anchor="start")

    def panel(x: float, y: float, name: str, example: str) -> None:
        s.text(x, y, name, 23, anchor="start", bold=True)
        s.text(x + 344, y, example, 18, SOFT, anchor="end")

    def cell(x: float, y: float, w: float, h: float, text: str, crayon: str = "", size: float = 19) -> None:
        s.box(x, y, w, h, crayon, plain="" if crayon else PAPER)
        s.text(x + w / 2, y + h / 2 + size * 0.33, text, size)

    services = ("tệp", "định thời", "bộ nhớ", "driver")
    # monolithic
    x, y = 24, 84
    panel(x, y, "Nguyên khối", "UNIX đời đầu, Linux")
    cell(x, y + 14, 344, 44, "ứng dụng", BLUE)
    s.box(x, y + 70, 344, 118, ORANGE, gap=11)
    for i, name in enumerate(services):
        cell(x + 12 + i * 82, y + 84, 74, 38, name, size=18)
    for i in range(3):
        s.line((x + 86 + i * 82, y + 103), (x + 94 + i * 82, y + 103), width=2)
    s.text(x + 172, y + 152, "một khối, gọi thẳng nhau", 20)
    s.text(x + 172, y + 176, "nhanh, nhưng một lỗi làm sập cả khối", 19)
    # layered
    x = 392
    panel(x, y, "Phân lớp", "THE")
    for i, name in enumerate(("lớp N: giao diện người dùng", "...", "lớp 1", "lớp 0: phần cứng")):
        cell(x, y + 14 + i * 36, 344, 32, name, (BLUE, ORANGE, ORANGE, GRAY)[i])
    s.text(x + 172, y + 176, "lớp trên chỉ gọi lớp dưới: dễ gỡ lỗi, khó chia lớp", 18, SOFT)
    # microkernel
    x, y = 24, 330
    panel(x, y, "Vi nhân (microkernel)", "Mach, QNX")
    for i, name in enumerate(("ứng dụng", "tệp", "driver")):
        cell(x + i * 118, y + 14, 108, 44, name, BLUE)
    s.box(x, y + 112, 344, 74, ORANGE, gap=11)
    s.lines(x + 172, y + 142, ("chỉ còn: truyền thông điệp (IPC),", "bộ nhớ, định thời CPU"), 20)
    for i in range(3):
        s.arrow((x + 54 + i * 118, y + 62), (x + 54 + i * 118, y + 108), both=True, head=8, width=1.9)
    s.text(x + 172 + 60, y + 92, "thông điệp", 18, SOFT, halo=True)
    s.lines(x + 172, y + 214, ("driver hỏng thì kernel vẫn sống,", "nhưng gửi thông điệp tốn thời gian"), 18, 1.25, color=SOFT)
    # modules
    x = 392
    panel(x, y, "Module nạp được", "Linux, Solaris")
    cell(x, y + 14, 344, 44, "ứng dụng", BLUE)
    s.box(x, y + 70, 200, 116, ORANGE, gap=11)
    s.lines(x + 100, y + 122, ("kernel lõi,", "luôn trong bộ nhớ"), 20)
    for i, name in enumerate(("driver USB", "hệ thống tệp", "card mạng")):
        cell(x + 236, y + 70 + i * 41, 108, 34, name, ORANGE, 18)
        s.arrow((x + 233, y + 87 + i * 41), (x + 205, y + 87 + i * 41), head=8, width=1.9)
    s.lines(x + 172, y + 214, ("cắm vào hay gỡ ra khi máy đang chạy,", "vẫn gọi hàm trực tiếp nên nhanh"), 18, 1.25, color=SOFT)
    return s


FIGURES = (structures,)
