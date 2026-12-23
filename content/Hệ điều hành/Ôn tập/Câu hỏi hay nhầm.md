---
title: Câu hỏi hay nhầm
description: Những câu trong đề thi Hệ điều hành dễ chọn sai, kèm giải thích và nguồn lý thuyết.
aliases:
  - Hệ điều hành/List câu hỏi trước giờ G
---
Danh sách câu hỏi mình thắc mắc trước giờ thi, nay đã có câu trả lời.

# Chuyển ngữ cảnh hay lập lịch CPU?

![[Pasted image 20250421161151.png|Việc tiến trình chuyển CPU cho tiến trình khác, lưu trạng thái cũ và nạp trạng thái mới được gọi là gì]]

> [!success]- Trả lời
> **c. Chuyển ngữ cảnh.** Đề mô tả đúng định nghĩa của chuyển ngữ cảnh: lưu trạng thái của tiến trình cũ, nạp trạng thái của tiến trình mới.
>
> Lập lịch CPU (định thời CPU) là việc **chọn** tiến trình chạy kế tiếp. Chuyển ngữ cảnh diễn ra sau khi đã chọn xong. Khi đề mô tả một việc cụ thể thì chọn đúng tên của việc đó, không chọn khái niệm rộng hơn.

![[Pasted image 20250420193949.png|Question 9: what can CPU do while changing context, ảnh khoanh CPU scheduling]]

> [!success]- Trả lời câu 9
> **c. PCB loading and storing.** Trong lúc chuyển ngữ cảnh, CPU lưu PCB của tiến trình cũ và nạp PCB của tiến trình mới. Video của kênh YouTube Dương Computing chọn a, nhưng định thời đã xong trước khi chuyển ngữ cảnh, nên a không khớp với chữ "while changing context".

# Round Robin: 12 hay 13 tiến trình?

![[Pasted image 20250421203954.png|Round Robin với quantum mười mili giây, thời gian chờ lâu nhất là một trăm hai mươi mili giây, hỏi số tiến trình trong hàng đợi ready]]

> [!success]- Trả lời
> **D. 13**, theo công thức trên lớp: có n tiến trình trong hàng đợi ready thì không ai phải chờ quá (n − 1) × q. Từ (n − 1) × 10 = 120 suy ra n = 13.
>
> Vì sao có người chọn 12? Nếu xem như có thêm một tiến trình **đang chạy** ngoài 12 tiến trình trong hàng đợi, thì tiến trình cuối hàng cũng chờ 12 × 10 = 120 ms. Nhưng [[2019-2020 - Giữa kỳ 1|đề 2019–2020]] hỏi cùng một kiểu (10 tiến trình trong hàng đợi ready, đáp án 90 ms), nên theo cách ra đề này thì là 13.

# Một tiến trình nằm ở hai hàng đợi?

![[Pasted image 20250407234540.png|Slide các hàng đợi running, ready và waiting, trong đó tiến trình số mười một xuất hiện ở cả ready và waiting, kèm câu hỏi có trường hợp sai không]]

> [!success]- Trả lời
> Có sai. Tiến trình 11 nằm ở **cả** hàng đợi ready và hàng đợi waiting, trong khi tại một thời điểm một tiến trình chỉ ở **một** trạng thái.

# Các cặp khái niệm dễ lẫn

| Khái niệm                         | Khác với                              | Phân biệt                                                                                          |
| --------------------------------- | ------------------------------------- | -------------------------------------------------------------------------------------------------- |
| **Chế độ quyết định**             | Hàm chọn lựa                          | Chế độ quyết định cho biết **khi nào** chọn. Hàm chọn lựa cho biết chọn **ai**                     |
| **Hướng người dùng**              | Hướng hệ thống                        | Đáp ứng, hoàn thành, chờ là hướng người dùng. Tận dụng CPU, thông lượng, công bằng là hướng hệ thống |
| **Multilevel Queue**              | Multilevel Feedback Queue             | Chỉ có Feedback mới cho tiến trình di chuyển giữa các hàng đợi                                     |
| **Phân mảnh nội**                 | Phân mảnh ngoại                       | Nội: thừa bên trong vùng đã cấp. Ngoại: các vùng trống rời rạc, không liên tục                     |
| **Ngăn deadlock**                 | Tránh deadlock                        | Ngăn: phá một trong 4 điều kiện. Tránh: kiểm tra trạng thái an toàn trước khi cấp phát             |
| **Trạng thái không an toàn**      | Deadlock                              | Không an toàn thì **có thể** dẫn đến deadlock, chưa chắc đã deadlock                               |
| **LRU**                           | LFU                                   | LRU xét **lần dùng gần nhất**, LFU xét **số lần** dùng                                             |
| **Zombie**                        | Orphan                                | Zombie: con xong trước, cha chưa `wait()`. Orphan: cha xong trước, con còn chạy                    |

---

[[Hệ điều hành/Ôn tập/index|Trang ôn tập]] · [[Hệ điều hành/Đề thi/index|Đề thi các năm]]
