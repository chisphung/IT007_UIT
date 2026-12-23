---
title: Chương 8 - Bộ nhớ ảo
description: Bộ nhớ ảo, phân trang theo yêu cầu, lỗi trang và cách xử lý, các giải thuật thay trang FIFO, OPT, LRU và nghịch lý Belady.
---
> [!abstract] Chương này trả lời
> - Vì sao chương trình lớn hơn RAM vẫn chạy được?
> - Lỗi trang là gì, hệ điều hành xử lý ra sao?
> - Khi hết khung trống thì bỏ trang nào ra?

# Tổng quan về bộ nhớ ảo

Nhận xét: không phải tất cả các phần của một tiến trình đều cần được nạp vào bộ nhớ chính tại cùng một thời điểm. Ví dụ:

- Đoạn mã điều khiển các lỗi hiếm khi xảy ra
- Các mảng, danh sách, bảng được cấp phát tĩnh nhiều hơn yêu cầu thực sự
- Một số tính năng ít khi được dùng của một chương trình
- Ngay cả khi cần cả chương trình thì cũng có đoạn chưa cần dùng ngay

> [!info] Bộ nhớ ảo (virtual memory)
> Là một kỹ thuật cho phép xử lý một tiến trình **không được nạp toàn bộ** vào bộ nhớ vật lý. Ý tưởng này gần với [[Chương 7 - Quản lý bộ nhớ#Dynamic loading|dynamic loading]], nhưng do hệ điều hành và phần cứng tự làm.

**Ưu điểm:**

- Số lượng tiến trình trong bộ nhớ nhiều hơn
- Một tiến trình có thể thực thi ngay cả khi kích thước của nó lớn hơn bộ nhớ thực
- Giảm nhẹ công việc của lập trình viên

**Không gian tráo đổi (swap space)** là phần bộ nhớ phụ dùng để chứa các trang tạm thời đưa ra khỏi bộ nhớ chính. Ví dụ:

- Swap partition trong Linux
- File `pagefile.sys` trong Windows

# Cài đặt bộ nhớ ảo

Có hai kỹ thuật:

- **Demand paging:** phân trang theo yêu cầu
- **Demand segmentation:** phân đoạn theo yêu cầu

Phần cứng quản lý bộ nhớ phải hỗ trợ paging và/hoặc segmentation. Hệ điều hành phải quản lý sự di chuyển của trang/đoạn giữa bộ nhớ chính và bộ nhớ thứ cấp.

Chương này chỉ quan tâm đến paging. Khác với [[Chương 7 - Quản lý bộ nhớ#Cơ chế phân trang (paging)|phân trang ở chương 7]], nơi **tất cả** các trang đều được nạp vào bộ nhớ chính, ở đây chỉ một phần các trang nằm trong bộ nhớ chính.

# Phân trang theo yêu cầu

> [!info] Demand paging
> Các trang của tiến trình chỉ được nạp vào bộ nhớ chính khi được yêu cầu: cần trang nào thì nạp trang đó.

Khi có một tham chiếu đến một trang không có trong bộ nhớ chính (valid bit là *invalid*), phần cứng gây ra một ngắt gọi là **page-fault trap**. Ngắt này kích hoạt **page-fault service routine (PFSR)** của hệ điều hành:

1. Chuyển tiến trình về trạng thái **blocked**
2. Phát ra một yêu cầu đọc đĩa để nạp trang được tham chiếu vào một khung trống. Trong khi đợi I/O, một tiến trình khác được cấp CPU để thực thi
3. Sau khi I/O hoàn tất, đĩa gây ra một ngắt đến hệ điều hành. PFSR cập nhật bảng trang và chuyển tiến trình về trạng thái **ready**

## Lỗi trang và các bước xử lý

> [!info] Lỗi trang (page fault)
> Xảy ra khi tiến trình truy xuất một trang hiện không có trong bộ nhớ chính. Đây là chuyện bình thường, không phải lỗi của chương trình.

![[Pasted image 20250512160623.png|Sáu bước xử lý lỗi trang: tham chiếu, trap, tìm trang trên đĩa, nạp vào khung trống, cập nhật bảng trang, chạy lại lệnh]]

Ví dụ, chương trình thực thi lệnh `load M`:

1. **Tham chiếu:** tìm trang chứa M trong bảng trang. Bit là `i` (invalid), tức là trang chưa có trong bộ nhớ chính
2. **Trap:** báo cho hệ điều hành có lỗi trang. Hệ điều hành chuyển **tiến trình** từ running sang waiting
3. Hệ điều hành tìm trang còn thiếu trong bộ nhớ phụ
4. Tìm một khung còn trống và nạp trang vào khung đó
5. Cập nhật lại bảng trang
6. **Chạy lại** lệnh `load M`

## Khi cần thay thế trang

![[Pasted image 20250512160641.png|Hai tiến trình đã dùng hết các khung; tiến trình 1 cần trang B nhưng không còn khung trống]]

Nếu ở bước 2 của PFSR không tìm được khung trống thì phải thay trang:

1. Xác định vị trí trên đĩa của trang đang cần
2. Tìm một khung trống:
	- Nếu có khung trống thì dùng nó
	- Nếu không có thì dùng một giải thuật thay trang để chọn một **trang hy sinh (victim page)**. Ghi trang này lên đĩa, cập nhật bảng trang và bảng khung tương ứng
3. Đọc trang đang cần vào khung vừa trống, cập nhật bảng trang và bảng khung
4. Tiếp tục tiến trình

![[Pasted image 20250512160909.png|Bốn bước thay trang: đưa trang hy sinh ra đĩa, đổi bit thành invalid, đưa trang cần vào, cập nhật bảng trang]]

**Hai vấn đề cần giải quyết:**

- **Cấp phát khung (frame-allocation algorithm):** cấp cho tiến trình bao nhiêu khung của bộ nhớ thực?
- **Thay trang (page-replacement algorithm):** chọn trang nào để thay? Mục tiêu là số lỗi trang nhỏ nhất

# Giải thuật thay trang

Giải thuật thay trang được đánh giá bằng cách cho nó chạy trên một **chuỗi tham chiếu bộ nhớ (memory reference string)** và đếm số lỗi trang.

Để có chuỗi này, lấy từng địa chỉ chia cho kích thước trang và giữ phần nguyên. Ví dụ trang dài 100, địa chỉ 0432 thuộc trang 4:

![[Pasted image 20250512161353.png|Đổi chuỗi địa chỉ với trang dài 100 thành chuỗi trang 0, 4, 2, 6, 3, 1, 1, 1, 6, 1 và tiếp tục]]

> [!tip] Cách đếm
> Truy xuất trang mà trang **không** có trong khung nào thì tính một lỗi trang, **kể cả** những lần đầu tiên khi các khung còn trống.

| Giải thuật                      | Bỏ trang nào?                                             | Nhận xét                                                                 |
| ------------------------------- | --------------------------------------------------------- | ------------------------------------------------------------------------ |
| **FIFO** (First-In, First-Out)  | Trang được nạp vào bộ nhớ **sớm nhất**                    | Dễ cài đặt, nhưng có thể bỏ nhầm trang đang được dùng nhiều             |
| **OPT** (optimal)               | Trang sẽ được tham chiếu **trễ nhất trong tương lai**     | Ít lỗi trang nhất. Không thực tế vì không biết trước tương lai, chỉ dùng để so sánh |
| **LRU** (Least Recently Used)   | Trang **lâu nhất chưa được dùng** (nhìn về quá khứ)       | Gần với OPT, được dùng rộng rãi. Cần phần cứng hỗ trợ ghi nhớ lần dùng cuối |

> [!warning] LRU khác LFU
> LRU nhìn **thời điểm** dùng gần nhất, không đếm **số lần** dùng. Bỏ trang được dùng ít lần nhất là một giải thuật khác, tên là LFU (Least Frequently Used).

**Ví dụ.** Chuỗi tham chiếu 7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1 với 3 khung trang:

![[ch08-thay-trang.svg|Cùng một chuỗi truy cập với 3 khung trang: FIFO có 15 lỗi trang, OPT có 9, LRU có 12.]]

Cách làm LRU ở vị trí thứ tư: các khung đang chứa 7, 0, 1 và cần nạp trang 2. Trang 7 lâu nhất chưa được dùng nên bị thay. Đến vị trí thứ tám cần nạp trang 4: các khung chứa 2, 0, 3, trong đó trang 2 lâu nhất chưa được dùng, nên trang 2 bị thay, dù nó sắp được cần đến ngay sau đó.

> [!note]- Lời giải FIFO và OPT trên slide
> ![[Pasted image 20250512174118.png|Bảng thay trang FIFO có 15 lỗi trang]]
> ![[Pasted image 20250512174704.png|Bảng thay trang OPT có 9 lỗi trang]]

## Nghịch lý Belady

> [!info] Nghịch lý Belady
> Với một số giải thuật như FIFO, số lỗi trang có thể **tăng** khi tăng số khung trang.

Với chuỗi 1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5, FIFO có 9 lỗi trang khi có 3 khung, nhưng lên tới 10 lỗi khi có 4 khung:

![[ch08-belady.svg|Số lỗi trang theo số khung: FIFO tăng từ 9 lên 10 khi có thêm khung thứ tư, LRU không bao giờ tăng]]

| Số khung trang | 1   | 2   | 3     | 4      | 5   | 6   |
| -------------- | --- | --- | ----- | ------ | --- | --- |
| FIFO           | 12  | 12  | **9** | **10** | 5   | 5   |
| LRU            | 12  | 12  | 10    | 8      | 5   | 5   |

LRU và OPT không bị nghịch lý này, vì các trang có mặt khi dùng n khung luôn có mặt khi dùng n + 1 khung.

# Câu hỏi ôn tập

> [!question]- Đâu không phải là ưu điểm của bộ nhớ ảo?
> ![[Pasted image 20250512155659.png|Đáp án: cho phép các tiến trình được tự chia sẻ vùng nhớ chung không phải là ưu điểm của bộ nhớ ảo]]

---

**Ôn tập:** [[Hệ điều hành/Ôn tập/index|Trang ôn tập]]

← [[Chương 7 - Quản lý bộ nhớ]] · [[Hệ điều hành/index|Mục lục]] · [[Chương 9 - Hệ điều hành Linux và Windows]] →
