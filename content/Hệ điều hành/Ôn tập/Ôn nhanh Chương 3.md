---
title: Ôn nhanh Chương 3
description: Tóm tắt cấu trúc tiến trình, PCB, các bước khởi tạo tiến trình và cách đếm số tiến trình khi gọi fork.
aliases:
  - Hệ điều hành/Summarization/Chương 3/index
  - Hệ điều hành/Common Errors/Chương 3
---
Bản tóm tắt để xem lại trước giờ thi. Phần giải thích đầy đủ ở [[Chương 3 - Tiến trình]].

# Một tiến trình bao gồm

| Phần               | Chứa gì                                                                          |
| ------------------ | -------------------------------------------------------------------------------- |
| **Text section**   | Mã chương trình (program code)                                                   |
| **Data section**   | Biến **toàn cục** (global variables)                                             |
| **Heap section**   | Bộ nhớ cấp phát động                                                             |
| **Stack section**  | Dữ liệu tạm thời: tham số hàm, biến **cục bộ**, địa chỉ trả về                   |

Ngoài ra còn có program counter và các thanh ghi của bộ xử lý.

# Các bước khởi tạo một tiến trình

1. Cấp phát một định danh duy nhất (PID)
2. Cấp phát không gian nhớ để nạp tiến trình
3. Khởi tạo khối PCB
4. Thiết lập các mối liên hệ cần thiết, ví dụ sắp PCB vào hàng đợi định thời

# PCB gồm

- Trạng thái tiến trình
- Bộ đếm chương trình
- Các thanh ghi
- Thông tin định thời CPU
- Thông tin quản lý bộ nhớ
- Thông tin kế toán: lượng CPU, thời gian sử dụng
- Thông tin trạng thái I/O

# Yêu cầu của hệ điều hành về quản lý tiến trình

- Hỗ trợ sự thực thi luân phiên giữa nhiều tiến trình
	- Hiệu suất sử dụng CPU
	- Thời gian đáp ứng
- Phân phối tài nguyên hệ thống hợp lý
- Tránh deadlock
- Cung cấp cơ chế giao tiếp, đồng bộ giữa các tiến trình
- Cung cấp cơ chế hỗ trợ user tạo/kết thúc tiến trình

# Đếm tiến trình khi gọi fork

Dạng bài này có trong mọi đề giữa kỳ:

- Mỗi lệnh `fork()` mà **mọi** tiến trình đều chạy qua thì số tiến trình tăng gấp đôi. Vậy n lệnh liên tiếp cho $2^n$ tiến trình
- Nếu `fork()` nằm trong nhánh `if` thì chỉ nhân đôi số tiến trình đi vào nhánh đó
- Muốn đếm số lần in, đếm số tiến trình **đang có** ở mỗi lần đi qua lệnh `printf`

![[ch03-cay-fork.svg|Cây tiến trình của ba lần gọi fork liên tiếp, số tiến trình tăng từ một lên tám]]

> [!warning] Dễ nhầm
> - Từ waiting phải về **ready** trước, không thể vào thẳng running
> - Từ running không bao giờ quay về new

---

← [[Ôn nhanh Chương 2]] · [[Hệ điều hành/Ôn tập/Flashcards/Chương 3|Flashcards Chương 3]] · [[Hệ điều hành/Ôn tập/index|Trang ôn tập]] · [[Ôn nhanh Chương 4]] →
