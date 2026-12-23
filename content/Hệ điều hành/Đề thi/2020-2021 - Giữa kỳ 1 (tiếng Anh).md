---
title: Giữa kỳ 1, 2020–2021 (tiếng Anh)
description: Đề giữa kỳ 1 năm học 2020-2021 bằng tiếng Anh, có đáp án và lời giải.
aliases:
  - Hệ điều hành/Đề thi/2020-2021 GK1 - ENG
---
10 câu trắc nghiệm, 2 câu tự luận. Đáp án khoanh trong ảnh đã được kiểm tra lại. Câu có dấu * khác với ảnh hoặc cần đọc thêm phần ghi chú.

> [!success]- Đáp án nhanh
> | Câu | **1** | **2** | **3** | **4** | **5** | **6** | **7** | **8** |
> | --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
> | Đáp án | c* | d | B | c | d | c | a | c |
> | **Câu** | **9** | **10** |  |  |  |  |  |  |
> | Đáp án | c* | D |  |  |  |  |  |  |

# Trắc nghiệm

![[Pasted image 20250420192847.png|Question 1 to 3: what an OS is, what an OS can't manage, starvation]]
![[Pasted image 20250420193253.png|Question 4 and 5: component that isn't in an OS, process communication]]
![[Pasted image 20250420193543.png|Question 6: initialization of process creation]]
![[Pasted image 20250420193949.png|Question 7 to 9: state after I/O completion, long-term scheduler, context switching]]
![[Pasted image 20250420194220.png|Question 10: wrong string in the process state diagram]]

> [!warning] Hai câu cần đọc kỹ
> - **Câu 1:** ảnh khoanh cả b và c. Theo định nghĩa của môn học, hệ điều hành là chương trình trung gian giữa phần cứng và **người dùng**, nên chọn **c**
> - **Câu 9:** câu hỏi là CPU làm gì **trong lúc** chuyển ngữ cảnh. Đó là lưu PCB của tiến trình cũ và nạp PCB của tiến trình mới, tức là **c. PCB loading and storing**. Ảnh khoanh a (CPU scheduling), nhưng định thời là việc **chọn** tiến trình, diễn ra trước khi chuyển ngữ cảnh

> [!note]- Giải thích một số câu
> - **Câu 3:** SJF làm đói tiến trình dài, Priority làm đói tiến trình có độ ưu tiên thấp
> - **Câu 10:** từ waiting phải về ready trước, không thể vào thẳng running

# Tự luận

![[Pasted image 20250420195334.png|Problem 1: cây tiến trình của chương trình có ba lệnh fork, giá trị A là hai mươi, hai mươi, mười lăm và năm]]

> [!success]- Lời giải câu 1
> **a.** Có 4 tiến trình: P0 tạo P1 (`fork()` đầu tiên), P0 tạo P2 (trong nhánh `if`), P1 tạo P3 (trong nhánh `else`).
>
> **b.** Mỗi tiến trình có biến A riêng:
>
> | Tiến trình | Đường đi | A |
> | --- | --- | ---: |
> | P0 | pid > 0, A + 10 | 20 |
> | P2 (con của P0) | sao chép từ P0, A + 10 | 20 |
> | P1 | pid = 0, fork() > 0, A + 5 | 15 |
> | P3 (con của P1) | pid = 0, fork() = 0, A − 5 | 5 |
>
> **c.** Mỗi tiến trình in ra một lần, mỗi lần in là một thao tác I/O khiến tiến trình vào hàng đợi waiting. Có 4 tiến trình nên có **4** lần.
>
> Lưu ý: đề in `&A` là địa chỉ của A. Muốn in giá trị phải viết `printf("Put A = %d\n", A)`.

![[Pasted image 20250420195418.png|Problem 2: năm tiến trình, vẽ giản đồ Gantt cho FCFS và SJF]]

> [!success]- Lời giải câu 2
> ![[de-2020-2021-gk1-tieng-anh.svg|Giản đồ Gantt và ba thời gian trung bình của hai giải thuật]]
>
> **FCFS:** P1 (0–40) → P5 (40–60) → P2 (60–80) → P3 (80–85) → P4 (85–120)
>
> | Tiến trình | Đợi | Đáp ứng | Hoàn thành |
> | --- | ---: | ---: | ---: |
> | P1 | 0 | 0 | 40 |
> | P2 | 45 | 45 | 65 |
> | P3 | 60 | 60 | 65 |
> | P4 | 50 | 50 | 85 |
> | P5 | 30 | 30 | 50 |
> | **Trung bình** | **37** | **37** | **61** |
>
> **SJF:** P1 (0–40) → P3 (40–45) → P5 (45–65) → P2 (65–85) → P4 (85–120)
>
> | Tiến trình | Đợi | Đáp ứng | Hoàn thành |
> | --- | ---: | ---: | ---: |
> | P1 | 0 | 0 | 40 |
> | P2 | 50 | 50 | 70 |
> | P3 | 20 | 20 | 25 |
> | P4 | 50 | 50 | 85 |
> | P5 | 35 | 35 | 55 |
> | **Trung bình** | **31** | **31** | **55** |
>
> P2 và P5 cùng cần 20, P5 đến trước nên được chạy trước.

---

 [[Hệ điều hành/Đề thi/index|Tất cả đề thi]]
