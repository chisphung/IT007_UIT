---
title: Đề thi các năm
description: Chín đề thi môn Hệ điều hành UIT từ 2019 đến 2025, có đáp án đã kiểm tra lại và lời giải phần tự luận.
aliases:
  - Hệ điều hành/Đề thi/Cuối kì/index
---
Mỗi đề gồm ảnh chụp câu hỏi, bảng đáp án nhanh và lời giải phần tự luận. Đáp án khoanh trong ảnh đã được đối chiếu với lý thuyết. Chỗ nào ảnh khoanh nhầm hoặc đề in sai thì có ghi chú màu vàng.

Nguồn đề: kênh YouTube [Dương Computing](https://www.youtube.com/duongcomputing).

# Giữa kỳ (chương 1 đến chương 4)

| Đề                                                          | Trắc nghiệm | Bài định thời                      | Bài `fork()` |
| ----------------------------------------------------------- | ----------: | ---------------------------------- | ------------ |
| [[2019-2020 - Giữa kỳ 1\|Giữa kỳ 1, 2019–2020]]             |          15 | RR (q = 6), SRTF                   | Câu 6        |
| [[2020-2021 - Giữa kỳ 1\|Giữa kỳ 1, 2020–2021]]             |          15 | RR (q = 7), SRTF                   | Câu 8        |
| [[2020-2021 - Giữa kỳ 1 (tiếng Anh)\|Giữa kỳ 1, 2020–2021 (tiếng Anh)]] | 10 | FCFS, SJF                       | Tự luận 1    |
| [[2021-2022 - Giữa kỳ 2\|Giữa kỳ 2, 2021–2022]]             |          14 | RR (q = 5), Priority trưng dụng    | Câu 9, 10    |
| [[2022-2023 - Giữa kỳ 1\|Giữa kỳ 1, 2022–2023]]             |          15 | RR (q = 6), SRTF                   | Câu 11       |
| [[2023-2024 - Giữa kỳ 1\|Giữa kỳ 1, 2023–2024]]             |          16 | RR (q = 5), SJF                    | Tự luận      |
| [[2023-2024 - Giữa kỳ 2\|Giữa kỳ 2, 2023–2024]]             |          12 | RR (q = 6), Priority trưng dụng    | Tự luận 2b   |
| [[2024-2025 - Giữa kỳ 1\|Giữa kỳ 1, 2024–2025]]             |          12 | SRTF, RR (q = 7)                   | Tự luận 1c   |

# Cuối kỳ (chương 5 đến chương 9)

| Đề                                                | Trắc nghiệm | Tự luận                                                   |
| ------------------------------------------------- | ----------: | --------------------------------------------------------- |
| [[2022-2023 - Cuối kỳ 2\|Cuối kỳ 2, 2022–2023]]   |          20 | Best-fit, first-fit, bảng phân trang                      |

# Các dạng bài chắc chắn nên luyện

Nhìn lại tám đề giữa kỳ:

- **Đếm tiến trình hoặc đếm số lần in với `fork()`:** có trong **cả 8 đề**. Cách làm ở [[Hệ điều hành/Ôn tập/Ôn nhanh Chương 3#Đếm tiến trình khi gọi fork|Ôn nhanh Chương 3]]
- **Năm tiến trình, hai giải thuật định thời:** có trong **cả 8 đề**. Round Robin có trong 7 đề, SRTF trong 4 đề, SJF và Priority mỗi loại 2 đề. Cách làm ở [[Chương 4 - Định thời CPU]]

> [!tip] Mẹo khi làm bài định thời
> - Với Round Robin, nên viết ra **hàng đợi** ở mỗi thời điểm hết quantum. Nếu một tiến trình vừa đến đúng lúc tiến trình khác hết quantum thì tiến trình **mới đến** đứng trước trong hàng đợi
> - Với SRTF và Priority trưng dụng, chỉ cần xét lại mỗi khi có tiến trình **mới đến** hoặc có tiến trình **chạy xong**
> - Kiểm tra lại: tổng độ dài các ô trên giản đồ Gantt phải bằng tổng burst time

---

[[Hệ điều hành/Ôn tập/index|Trang ôn tập]] · [[Hệ điều hành/index|Mục lục môn học]]
