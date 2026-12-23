---
title: Ôn nhanh Chương 4
description: Tóm tắt các bộ định thời, tiêu chuẩn định thời và các giải thuật FCFS, SJF, Priority, Round Robin, HRRN, Multilevel Queue.
aliases:
  - Hệ điều hành/Summarization/Chương 4/index
  - Hệ điều hành/Common Errors/Chương 4
---
Bản tóm tắt để xem lại trước giờ thi. Phần giải thích đầy đủ ở [[Chương 4 - Định thời CPU]].

# CPU-bound và I/O-bound

- Tiến trình **CPU-bound** cần nhiều thời gian CPU, ở trạng thái running nhiều hơn
- Tiến trình **I/O-bound** cần nhiều thời gian I/O và ít thời gian CPU, ở trạng thái waiting nhiều hơn

# Các bộ định thời

| Bộ định thời                      | Quyết định điều gì                                                                              |
| --------------------------------- | ----------------------------------------------------------------------------------------------- |
| **Dài** (long-term, job scheduler) | Chương trình nào được chấp nhận nạp vào hệ thống. Điều khiển mức độ đa chương, cố duy trì xen lẫn CPU-bound và I/O-bound |
| **Vừa** (medium-term)             | Tiến trình nào được swap in, swap out khỏi bộ nhớ chính                                         |
| **Ngắn** (short-term, CPU scheduler) | Tiến trình nào trong **ready queue** được chiếm CPU kế tiếp                                  |

Bộ định thời ngắn được gọi khi có ngắt thời gian, ngắt ngoại vi, lời gọi hệ thống hoặc signal.

**Dispatcher** chuyển quyền điều khiển CPU cho tiến trình được chọn: chuyển ngữ cảnh, chuyển về user mode, nhảy đến vị trí thích hợp trong chương trình (theo PC trong PCB). Thời gian để dừng một tiến trình và khởi động tiến trình khác gọi là **dispatch latency**.

# Các tiêu chuẩn định thời

| Hướng người dùng                 | Hướng hệ thống                                                       |
| -------------------------------- | -------------------------------------------------------------------- |
| Thời gian đáp ứng → **cực tiểu** | Tận dụng CPU → cực đại                                               |
| Thời gian hoàn thành → cực tiểu  | Thông lượng (số tiến trình hoàn tất trong một đơn vị thời gian) → cực đại |
| Thời gian chờ → cực tiểu         | Công bằng                                                            |

# Yếu tố của giải thuật định thời

- **Hàm chọn lựa:** chọn tiến trình **nào** trong ready queue
- **Chế độ quyết định:** chọn **thời điểm** thực thi hàm chọn lựa, gồm trưng dụng và không trưng dụng
- Service time = burst time: thời gian tiến trình cần CPU

# Các giải thuật

**SJF**

- Tiến trình có CPU burst lớn sẽ đói nếu có nhiều tiến trình có CPU burst nhỏ
- Bản không trưng dụng không phù hợp với hệ thống time-sharing
- Ngầm định độ ưu tiên theo burst time, nên CPU-bound có độ ưu tiên thấp hơn I/O-bound. Nhưng khi một tiến trình không thực hiện I/O được chạy thì nó độc chiếm CPU cho đến khi kết thúc
- Ước lượng burst time bằng trung bình hàm mũ (exponential averaging)

**Priority**

- Vấn đề: trì hoãn vô hạn định (đói)
- Giải pháp: **aging**, độ ưu tiên của tiến trình tăng theo thời gian chờ

**Round Robin**

- q lớn: RR trở thành FCFS. q nhỏ: tốn nhiều chi phí chuyển ngữ cảnh
- Thời gian đợi trung bình khá lớn, thời gian hoàn thành thường cao hơn SJF, nhưng **thời gian đáp ứng** tốt hơn
- Thời gian hoàn thành trung bình không chắc được cải thiện khi q lớn
- Có lợi cho CPU-bound: tiến trình I/O-bound chỉ dùng một phần quantum rồi bị blocked để đợi I/O, còn CPU-bound dùng hết quantum rồi quay lại ready queue
- Giả thiết ngầm là các tiến trình có tầm quan trọng **ngang nhau**, nên không dùng được nếu muốn có độ ưu tiên khác nhau
- Có n tiến trình trong ready queue thì không ai phải chờ quá (n − 1) × q

**Highest Response Ratio Next (HRRN)**

$$
\text{Response Ratio} = \frac{\text{waiting} + \text{burst}}{\text{burst}}
$$

- Chọn tiến trình có tỉ số **lớn nhất**. Tiến trình ngắn được ưu tiên, nhưng tiến trình dài chờ lâu thì tỉ số cũng tăng, nên không bị đói

**Multilevel Queue**

- Ready queue được chia thành nhiều hàng đợi, ví dụ foreground và background
- Tiến trình được gán **cố định** vào một hàng đợi, mỗi hàng đợi có giải thuật riêng
- Định thời giữa các hàng đợi:
	- Fixed priority: phục vụ từ hàng đợi ưu tiên cao đến thấp, có thể gây đói
	- Time slice: ví dụ 80% cho foreground dùng RR, 20% cho background dùng FCFS

**Multilevel Feedback Queue**

- Cho phép tiến trình **di chuyển** giữa các hàng đợi, sử dụng chế độ trưng dụng
- Sau một thời gian, tiến trình I/O-bound và tiến trình tương tác nằm ở hàng đợi ưu tiên cao, CPU-bound nằm ở hàng đợi ưu tiên thấp
- Tiến trình chờ quá lâu được chuyển lên hàng đợi cao hơn (aging)
- Cần quyết định: số lượng hàng đợi, giải thuật của mỗi hàng đợi, khi nào chuyển hàng đợi, tiến trình mới vào hàng đợi nào

> [!tip] Luyện tập
> Mọi đề giữa kỳ đều có một bài 5 tiến trình với hai giải thuật. Xem lời giải ở [[Hệ điều hành/Đề thi/index|trang đề thi]].

---

← [[Ôn nhanh Chương 3]] · [[Hệ điều hành/Ôn tập/index|Trang ôn tập]] · [[Câu hỏi hay nhầm]] →
