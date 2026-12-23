---
title: Ôn nhanh Chương 1
description: Tóm tắt phân loại hệ điều hành theo loại máy tính và theo hình thức xử lý.
aliases:
  - Hệ điều hành/Summarization/Chương 1/index
  - Hệ điều hành/Common Errors/Chương 1 - Common Errors
---
Bản tóm tắt để xem lại trước giờ thi. Phần giải thích đầy đủ ở [[Chương 1 - Tổng quan về hệ điều hành]].

# Phân loại dưới góc độ loại máy tính

Hệ điều hành dành cho:

- Mainframe
- Server
- PC
- Thiết bị cầm tay (PDA, điện thoại)
- Hệ thống chuyên biệt (xe hơi, TV)
- Hệ thống thời gian thực (RTOS)

# Phân loại dưới góc độ hình thức xử lý

**Đơn chương (uniprogramming)**

- Tác vụ được thi hành **tuần tự**
- Bộ giám sát thường trực trong bộ nhớ
- CPU và các thao tác nhập xuất xử lý offline
- Spooling: đồng bộ hóa các thao tác bên ngoài

**Đa chương (multiprogramming)** yêu cầu hệ điều hành:

- Định thời công việc (job scheduling)
- Quản lý bộ nhớ (memory management)
- Định thời CPU (CPU scheduling)
- Cấp phát tài nguyên (resource allocation)
- Bảo vệ (protection)

**Chia thời (time-sharing)** yêu cầu hệ điều hành thêm quản lý tiến trình và quản lý file.

**Song song (parallel, tightly coupled system)**: các bộ xử lý dùng chung bộ nhớ

- [[Chương 4 - Định thời CPU#Đa xử lý bất đối xứng (asymmetric multiprocessing)|Đa xử lý bất đối xứng]]
- [[Chương 4 - Định thời CPU#Đa xử lý đối xứng (symmetric multiprocessing, SMP)|Đa xử lý đối xứng]]

**Phân tán (distributed, loosely coupled system)**

- Mỗi processor có bộ nhớ riêng, giao tiếp với nhau qua các kênh nối như mạng, bus tốc độ cao
- Người dùng chỉ nhìn thấy **một hệ thống đơn nhất**
- Ưu điểm: chia sẻ tài nguyên, chia sẻ sức mạnh tính toán, độ tin cậy cao, độ sẵn sàng cao
- Gồm hai mô hình: peer-to-peer và client – server

**Thời gian thực (real-time)**

- **Hard real-time:** yêu cầu nghiêm ngặt về thời gian, dùng trong y tế, quân đội
- **Soft real-time:** có yêu cầu về thời gian nhưng không nghiêm ngặt, dùng trong multimedia, virtual reality

> [!warning] Dễ nhầm
> - "Tightly coupled" là hệ thống **song song**, "loosely coupled" là hệ thống **phân tán**
> - "Tác vụ được thi hành tuần tự" là đặc điểm của **đơn chương**, hay bị đưa vào câu hỏi về đa chương

---

[[Hệ điều hành/Ôn tập/Flashcards/Chương 1|Flashcards Chương 1]] · [[Hệ điều hành/Ôn tập/index|Trang ôn tập]] · [[Ôn nhanh Chương 2]] →
