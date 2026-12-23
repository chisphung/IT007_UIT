---
title: Chương 6 - Deadlock
description: Bốn điều kiện của deadlock, đồ thị cấp phát tài nguyên, ngăn và tránh deadlock, giải thuật Banker, phát hiện và phục hồi, kèm ví dụ có lời giải.
aliases:
  - Hệ điều hành/Summarization/Chương 6/index
  - Hệ điều hành/Summarization/Chương 6/0 - Main
  - Hệ điều hành/Summarization/Chương 6/Giải thuật Banker
  - Hệ điều hành/Summarization/Chương 6/Giải thuật yêu cầu tài nguyên
  - Hệ điều hành/Summarization/Chương 6/Phát hiện deadlock
share_link: https://share.note.sx/r5q1mb91#EYZG4X86fm7ok0nWA/dwrrY2Vagbdq8iU4BwEz4LyLQ
share_updated: 2025-04-28T12:25:11+07:00
---
> [!abstract] Chương này trả lời
> - Khi nào các tiến trình chờ nhau mãi mãi?
> - Nhìn đồ thị cấp phát tài nguyên, làm sao biết có deadlock hay không?
> - Hệ điều hành có thể làm gì: ngăn, tránh, phát hiện hay bỏ qua?

# Vấn đề deadlock

> [!info] Deadlock
> Một tiến trình bị deadlock nếu nó đang đợi một sự kiện sẽ **không bao giờ xảy ra**. Thông thường có nhiều hơn một tiến trình liên quan trong một deadlock.

> [!info] Trì hoãn vô hạn định (indefinite postponement)
> Một tiến trình bị trì hoãn lặp đi lặp lại trong một khoảng thời gian dài, trong khi hệ thống vẫn đáp ứng cho những tiến trình khác. Ví dụ: một tiến trình sẵn sàng chạy nhưng không bao giờ nhận được CPU.

## Điều kiện cần để xảy ra deadlock

Phải có **đủ cả bốn** điều kiện cùng lúc:

1. **Loại trừ hỗ tương (mutual exclusion):** ít nhất một tài nguyên được giữ theo chế độ không chia sẻ (nonshareable mode). Ví dụ: máy in không phải là loại tài nguyên chia sẻ được
2. **Giữ và chờ cấp thêm tài nguyên (hold and wait):** một tiến trình đang giữ ít nhất một tài nguyên và đợi thêm tài nguyên do tiến trình khác giữ
3. **Không trưng dụng (no preemption):** tài nguyên không thể bị lấy lại, chỉ có thể được trả lại từ tiến trình đang giữ nó, khi tiến trình đó muốn
4. **Chu trình đợi (circular wait):** tồn tại một tập {P0, P1, …, Pn} các tiến trình đang đợi sao cho P0 đợi một tài nguyên mà P1 giữ, P1 đợi một tài nguyên mà P2 giữ, …, Pn đợi một tài nguyên mà P0 giữ

![[ch06-bon-dieu-kien.svg|Hai tiến trình giữ máy in và máy quét, chờ nhau thành vòng tròn, kèm bốn điều kiện của deadlock]]

![[Pasted image 20250414231203.png|Chu trình đợi giữa ba tiểu trình T1, T2, T3 trên đồ thị cấp phát tài nguyên]]

# Mô hình hóa hệ thống

- Các loại tài nguyên, kí hiệu R1, R2, …, Rm, gồm: CPU cycle (thời gian CPU), không gian bộ nhớ, thiết bị I/O, file, semaphore
- Mỗi loại tài nguyên Ri có Wi **thực thể (instance)**. Ví dụ: hệ thống có 3 máy in giống nhau thì loại "máy in" có 3 thực thể

Giả sử tài nguyên tái sử dụng theo chu kỳ:

1. **Yêu cầu (request):** tiến trình phải chờ nếu yêu cầu không được đáp ứng ngay
2. **Sử dụng (use)**
3. **Hoàn trả (release)**

Các tác vụ yêu cầu và hoàn trả đều là system call. Ví dụ: request/release device, open/close file, allocate/free memory, wait/signal.

## Đồ thị cấp phát tài nguyên (RAG)

RAG (resource allocation graph) là đồ thị có hướng, với tập đỉnh V và tập cạnh E:

- **Đỉnh:** tiến trình P (hình tròn) và loại tài nguyên R (hình chữ nhật, mỗi chấm là một thực thể)
- **Cạnh yêu cầu** Pi → Rj: Pi đang xin một thực thể của Rj
- **Cạnh cấp phát** Rj → Pi: Pi đang giữ một thực thể của Rj

![[Pasted image 20250414231618.png|Ký hiệu trong RAG: tiến trình, loại tài nguyên bốn thực thể, cạnh yêu cầu, cạnh cấp phát]]

> [!important] Mối liên hệ giữa RAG và deadlock
> - RAG **không** chứa chu trình → không có deadlock
> - RAG chứa một hay nhiều chu trình:
> 	- Mỗi loại tài nguyên chỉ có **một** thực thể → chắc chắn deadlock
> 	- Mỗi loại tài nguyên có **nhiều** thực thể → có thể xảy ra deadlock, phải xét tiếp

## Các ví dụ

### Ví dụ 1: không có chu trình

Hệ thống có 3 tiến trình P1 đến P3 và 4 loại tài nguyên R1 (1), R2 (2), R3 (1) và R4 (3). Số trong ngoặc là số thực thể. P1 giữ 1 R2 và yêu cầu 1 R1; P2 giữ 1 R2, 1 R1 và yêu cầu 1 R3; P3 giữ 1 R3.

![[Pasted image 20250414231745.png|RAG của ví dụ 1: không có chu trình]]

Không có chu trình nên không có deadlock. P3 xong thì trả R3 cho P2, P2 xong thì trả R1 cho P1.

### Ví dụ 2: có chu trình và có deadlock

Giống ví dụ 1, nhưng P3 yêu cầu thêm 1 R2.

![[Pasted image 20250414231814.png|RAG của ví dụ 2: thêm cạnh yêu cầu từ P3 đến R2 tạo thành chu trình]]

- P2 đang giữ R2 và cần R3 để thực hiện. Khi P2 xong và trả lại thì P3 mới có R2
- Tuy nhiên, P3 đang giữ R3 và yêu cầu R2. Khi P3 xong và trả lại thì P2 mới có R3
- P2 chờ P3, P3 chờ P2 → deadlock. P1 cũng bị kẹt theo, vì R1 do P2 giữ

### Ví dụ 3: có chu trình nhưng không deadlock

![[Pasted image 20250414231837.png|RAG có chu trình P1, R1, P3, R2 nhưng P2 và P4 không chờ ai]]

P2 và P4 không chờ tài nguyên nào. Khi P4 xong, nó trả lại một thực thể R2 cho P3, và chu trình bị phá vỡ.

### Bài tập 1

Cho một hệ thống có 4 tiến trình P1 đến P4 và 3 loại tài nguyên R1 (3), R2 (2), R3 (2). P1 giữ 1 R1 và yêu cầu 1 R2; P2 giữ 2 R2 và yêu cầu 1 R1 và 1 R3; P3 giữ 1 R1 và yêu cầu 1 R2; P4 giữ 2 R3 và yêu cầu 1 R1.

- Vẽ đồ thị tài nguyên cho hệ thống này?
- Deadlock?
- Chuỗi an toàn (nếu có)?

> [!success]- Lời giải
> ![[ch06-bai-tap-1.svg|Đồ thị cấp phát tài nguyên của bài tập 1 và thứ tự hoàn thành P4, P2, P1, P3.]]
>
> **Đồ thị có chu trình**, ví dụ P1 → R2 → P2 → R1 → P1. Nhưng các loại tài nguyên có nhiều thực thể nên phải xét tiếp:
>
> 1. R1 có 3 thực thể, P1 và P3 giữ 2, còn rảnh **1 R1**
> 2. P4 chỉ cần 1 R1: lấy, chạy xong, trả lại. Còn rảnh 1 R1, 2 R3
> 3. P2 cần 1 R1 và 1 R3: đủ, chạy xong. Còn rảnh 1 R1, 2 R2, 2 R3
> 4. P1 và P3 mỗi tiến trình cần 1 R2: đủ cho cả hai
>
> **Không có deadlock.** Một chuỗi an toàn là ⟨P4, P2, P1, P3⟩. Chuỗi ⟨P4, P2, P3, P1⟩ cũng đúng.

# Các phương pháp giải quyết deadlock

1. **[[Chương 6 - Deadlock#Ngăn deadlock|Ngăn deadlock]]:** không cho phép (ít nhất) một trong **bốn** điều kiện cần của deadlock
2. **[[Chương 6 - Deadlock#Tránh deadlock|Tránh deadlock]]:** các tiến trình cung cấp trước thông tin về tài nguyên nó cần, để hệ thống cấp phát tài nguyên một cách thích hợp
3. **[[Chương 6 - Deadlock#Phát hiện deadlock|Phát hiện deadlock]]** rồi **[[Chương 6 - Deadlock#Phục hồi deadlock\|phục hồi]]:** cho phép hệ thống vào trạng thái deadlock, sau đó mới xử lý
4. **Bỏ qua:** xem như deadlock không bao giờ xảy ra trong hệ thống. Đây là cách được dùng nhiều nhất, kể cả trên Windows và Linux. Deadlock không được phát hiện nên hiệu suất của hệ thống giảm dần; cuối cùng hệ thống có thể ngừng hoạt động và phải khởi động lại

# Ngăn deadlock

Ngăn một trong bốn điều kiện cần:

**Ngăn mutual exclusion**

- Tài nguyên không chia sẻ được (máy in): không làm được, vì nhiều người dùng cùng lúc sẽ gây lỗi
- Tài nguyên chia sẻ được (file chỉ đọc): không cần thiết, vì vốn không gây deadlock

**Ngăn hold and wait**

- Cách 1: mỗi tiến trình yêu cầu **toàn bộ** tài nguyên cần thiết một lần. Đủ thì hệ thống cấp phát, không đủ thì tiến trình bị block
- Cách 2: khi yêu cầu tài nguyên, tiến trình không được giữ tài nguyên nào. Nếu **đang giữ** thì phải trả lại trước khi yêu cầu
- Không thực tế, vì tiến trình khó có thể dự đoán được lượng tài nguyên sẽ dùng

**Ngăn no preemption**

Tiến trình A đang giữ tài nguyên và yêu cầu tài nguyên khác nhưng chưa được cấp phát ngay thì:

- Cách 1: hệ thống lấy lại **mọi** tài nguyên mà A đang giữ. A chỉ bắt đầu lại được khi có đủ các tài nguyên đã bị lấy lại cùng với tài nguyên đang yêu cầu
- Cách 2: hệ thống xem tài nguyên mà A yêu cầu:
	- Nếu nó được giữ bởi một tiến trình khác **cũng đang đợi**, hệ thống lấy lại và cấp phát cho A
	- Nếu nó được giữ bởi tiến trình **không đợi**, A phải đợi, và tài nguyên của A có thể bị lấy lại. Tuy nhiên hệ thống chỉ lấy lại các tài nguyên mà tiến trình khác yêu cầu
- Nguy hiểm: A đang làm việc quan trọng mà bị lấy lại tài nguyên thì có thể gây ra lỗi chương trình

**Ngăn chu trình đợi**

Gán một thứ tự cho tất cả các loại tài nguyên trong hệ thống:

- Tập hợp tài nguyên R = {R1, R2, …, Rm}, hàm ánh xạ F: R → N. Ví dụ F(file) = 1, F(disk) = 5, F(printer) = 12
- Mỗi tiến trình chỉ có thể yêu cầu tài nguyên theo thứ tự **tăng dần** của F
- Khi một tiến trình yêu cầu một thực thể của Rj, nó phải trả lại các tài nguyên Ri có F(Ri) ≥ F(Rj)

> [!example] Ví dụ
> Chuỗi yêu cầu hợp lệ: file → disk → printer. Đang giữ printer mà muốn xin disk thì phải trả printer trước.

Trong bốn cách, đây là cách hợp lý nhất. Vì mọi tiến trình đều đi lên theo cùng một thứ tự, không thể có vòng tròn chờ nhau.

# Tránh deadlock

- Ngăn deadlock sử dụng tài nguyên không hiệu quả. Tránh deadlock vẫn đảm bảo hiệu suất sử dụng tài nguyên tối đa đến mức có thể
- Yêu cầu mỗi tiến trình khai báo số lượng tài nguyên **tối đa** cần để thực hiện công việc
- Trước mỗi lần cấp phát, giải thuật kiểm tra trạng thái cấp phát tài nguyên để đảm bảo hệ thống không rơi vào deadlock
- **Trạng thái cấp phát tài nguyên** được định nghĩa dựa trên số tài nguyên còn lại, số tài nguyên đã được cấp phát và yêu cầu tối đa của các tiến trình

## Trạng thái safe và unsafe

> [!info] Chuỗi an toàn
> Chuỗi tiến trình ⟨P1, P2, …, Pn⟩ là một chuỗi an toàn nếu với mọi i, yêu cầu tối đa về tài nguyên của Pi có thể được thỏa bởi tài nguyên mà hệ thống đang có sẵn, **cộng với** tài nguyên mà tất cả các Pj (j < i) đang giữ.

Nói cách khác: có một thứ tự để từng tiến trình lần lượt lấy đủ tài nguyên, chạy xong và trả lại.

- Trạng thái **safe:** tồn tại một chuỗi an toàn → không deadlock
- Trạng thái **unsafe:** không tồn tại chuỗi an toàn → **có thể** dẫn đến deadlock
- Tránh deadlock là đảm bảo hệ thống không đi đến trạng thái unsafe

![[Pasted image 20250518202608.png|Deadlock là một phần nhỏ nằm trong vùng unsafe, tách khỏi vùng safe]]

**Chọn giải thuật nào?**

- Mỗi loại tài nguyên có **một** thực thể → giải thuật đồ thị cấp phát tài nguyên
- Mỗi loại tài nguyên có **nhiều** thực thể → giải thuật Banker

## Giải thuật Banker

Bắt chước nghiệp vụ ngân hàng: ngân hàng chỉ cho vay khi chắc chắn vẫn đủ tiền để mọi khách hàng lần lượt hoàn tất và trả lại.

**Điều kiện:**

- Mỗi tiến trình phải khai báo số lượng thực thể tối đa của mỗi loại tài nguyên mà nó cần
- Khi tiến trình yêu cầu tài nguyên thì có thể phải đợi
- Khi tiến trình đã có đầy đủ tài nguyên thì phải hoàn trả trong một khoảng thời gian hữu hạn

**Cấu trúc dữ liệu** (n là số tiến trình, m là số loại tài nguyên):

| Tên            | Kiểu           | Ý nghĩa                                                      |
| -------------- | -------------- | ------------------------------------------------------------ |
| **Available**  | Vector dài m   | Available[j] = k: loại Rj có k thực thể sẵn sàng             |
| **Max**        | Ma trận n × m  | Max[i, j] = k: Pi yêu cầu tối đa k thực thể của Rj           |
| **Allocation** | Ma trận n × m  | Allocation[i, j] = k: Pi đã được cấp phát k thực thể của Rj  |
| **Need**       | Ma trận n × m  | Need[i, j] = k: Pi cần thêm k thực thể của Rj                |

$$
\text{Need} = \text{Max} - \text{Allocation}
$$

![[Pasted image 20250415001414.png|Ký hiệu Y nhỏ hơn hoặc bằng X khi mọi phần tử của Y đều không lớn hơn phần tử tương ứng của X]]

### Giải thuật an toàn

1. Gọi Work và Finish là hai vector độ dài m và n. Khởi tạo Work = Available, Finish[i] = false với i = 0, 1, …, n − 1
2. Tìm i thỏa cả hai điều kiện sau. Nếu không tồn tại i như vậy, đến bước 4
	- Finish[i] = false
	- Need<sub>i</sub> ≤ Work (hàng thứ i của Need)
3. Work = Work + Allocation<sub>i</sub>; Finish[i] = true; quay về bước 2
4. Nếu Finish[i] = true với mọi i thì hệ thống đang ở trạng thái safe

### Ví dụ

Có 5 tiến trình P0 → P4 và 3 loại tài nguyên A (10 thực thể), B (5 thực thể), C (7 thực thể). Sơ đồ cấp phát trong hệ thống tại thời điểm T0:

![[Pasted image 20250518203512.png|Bảng Allocation, Max, Available và Need của năm tiến trình tại thời điểm T0.]]

Bắt đầu với Work = Available = (3, 3, 2). Dò từ trên xuống, tiến trình nào có Need ≤ Work thì cho chạy xong và cộng Allocation của nó vào Work, vì khi chạy xong hệ thống thu hồi lại được tài nguyên:

| Bước | Chọn | Need ≤ Work?              | Work sau khi thu hồi                      |
| ---: | ---- | ------------------------- | ----------------------------------------- |
|    1 | P1   | (1, 2, 2) ≤ (3, 3, 2)     | (3, 3, 2) + (2, 0, 0) = (5, 3, 2)         |
|    2 | P3   | (0, 1, 1) ≤ (5, 3, 2)     | (5, 3, 2) + (2, 1, 1) = (7, 4, 3)         |
|    3 | P4   | (4, 3, 1) ≤ (7, 4, 3)     | (7, 4, 3) + (0, 0, 2) = (7, 4, 5)         |
|    4 | P0   | (7, 4, 3) ≤ (7, 4, 5)     | (7, 4, 5) + (0, 1, 0) = (7, 5, 5)         |
|    5 | P2   | (6, 0, 0) ≤ (7, 5, 5)     | (7, 5, 5) + (3, 0, 2) = (10, 5, 7)        |

Hệ thống **an toàn** với chuỗi ⟨P1, P3, P4, P0, P2⟩. Kiểm tra lại: Work cuối cùng bằng đúng tổng số thực thể (10, 5, 7).

> [!note]- Ảnh ghi tay từng bước trong giờ học
> ![[Pasted image 20250415002451.png|Bước một: P1 được chọn, Work thành 5 3 2 rồi xét tiếp P3.]]
> ![[Pasted image 20250415002654.png|Bước hai: P3 được chọn, Work thành 7 4 3.]]
> ![[Pasted image 20250415002722.png|Bước ba: P4 được chọn, Work thành 7 4 5.]]
> ![[Pasted image 20250415002742.png|Bước bốn: P0 được chọn, Work thành 7 5 5.]]
> ![[Pasted image 20250415002801.png|Bước năm: P2 được chọn, Work thành 10 5 7.]]

### Giải thuật yêu cầu tài nguyên

Request<sub>i</sub> là vector yêu cầu của tiến trình Pi. Request<sub>i</sub>[j] = k nghĩa là Pi cần k thực thể của tài nguyên Rj.

1. Nếu Request<sub>i</sub> ≤ Need<sub>i</sub> thì đến bước 2. Nếu không, báo lỗi vì tiến trình đã vượt yêu cầu tối đa
2. Nếu Request<sub>i</sub> ≤ Available thì đến bước 3. Nếu không, Pi phải chờ vì tài nguyên không còn đủ để cấp phát
3. **Giả định** cấp phát tài nguyên cho Pi bằng cách cập nhật trạng thái hệ thống:
	- Available = Available − Request<sub>i</sub>
	- Allocation<sub>i</sub> = Allocation<sub>i</sub> + Request<sub>i</sub>
	- Need<sub>i</sub> = Need<sub>i</sub> − Request<sub>i</sub>
4. Áp dụng giải thuật an toàn lên trạng thái mới:
	- **Safe:** tài nguyên được cấp thực sự cho Pi
	- **Unsafe:** Pi phải đợi, và phục hồi trạng thái cũ (đổi dấu các phép tính ở bước 3)

> [!example] Ví dụ: tại T0, P1 yêu cầu (1, 0, 2)
> - Request ≤ Need: (1, 0, 2) ≤ (1, 2, 2) → đúng
> - Request ≤ Available: (1, 0, 2) ≤ (3, 3, 2) → đúng
> - Giả định cấp phát: Available = (2, 3, 0), Allocation<sub>1</sub> = (3, 0, 2), Need<sub>1</sub> = (0, 2, 0)
> - Chạy giải thuật an toàn: chuỗi ⟨P1, P3, P4, P0, P2⟩ vẫn đúng → safe → **cấp phát cho P1**

![[Pasted image 20250415003700.png|Trạng thái T0, đánh dấu Allocation và Need của P1 cùng Available]]
![[Pasted image 20250415003851.png|Trạng thái mới sau khi giả định cấp phát cho P1 và các giá trị Work ghi tay]]

> [!bug] Lỗi trên slide
> Slide ghi Need của P1 là (1, 1, 2). Theo bảng, giá trị đúng là (1, 2, 2). Kết luận không thay đổi.

### Bài tập có đáp án

**Câu 1.** Cũng với bảng trên, tại t1, P4 yêu cầu (3, 3, 0). Hệ thống có đáp ứng được không?

![[Pasted image 20250415004054.png|Câu hỏi: P4 yêu cầu 3 3 0, đáp án là không]]

> [!success]- Giải thích
> Yêu cầu không vượt Need<sub>4</sub> = (4, 3, 1) và không vượt Available = (3, 3, 2). Nhưng nếu cấp phát thì Available chỉ còn (0, 0, 2). Không tiến trình nào có Need ≤ (0, 0, 2), nên trạng thái mới là **unsafe**. Hệ thống không đáp ứng, P4 phải chờ.

**Câu 2.** Hệ thống có 5 tiến trình và 4 loại tài nguyên:

![[Pasted image 20250415004111.png|Câu hỏi trắc nghiệm chọn phát biểu sai về trạng thái an toàn, có đáp án]]

# Phát hiện deadlock

- Chấp nhận để deadlock xảy ra trong hệ thống
- Định kỳ chạy một giải thuật phát hiện deadlock
- Nếu có deadlock thì dùng cơ chế phục hồi

## Mỗi loại tài nguyên chỉ có một thực thể

Sử dụng **wait-for graph**, là RAG đã bỏ các đỉnh tài nguyên để dễ tìm chu trình hơn:

- Các đỉnh là các tiến trình
- Pi → Pj nếu Pi chờ tài nguyên từ Pj

Có chu trình trong wait-for graph thì có deadlock. Giải thuật phát hiện chu trình có thời gian chạy là O(n²), với n là số đỉnh của đồ thị.

![[Pasted image 20250518212612.png|Bên trái là đồ thị cấp phát tài nguyên, bên phải là wait-for graph tương ứng]]

## Mỗi loại tài nguyên có nhiều thực thể

Gọi n là số tiến trình, m là số loại tài nguyên:

- **Available:** vector độ dài m, số thực thể sẵn sàng của mỗi loại tài nguyên
- **Allocation:** ma trận n × m, số thực thể của mỗi loại tài nguyên đã cấp phát cho mỗi tiến trình
- **Request:** ma trận n × m, yêu cầu **hiện tại** của mỗi tiến trình. Request[i, j] = k nghĩa là Pi đang yêu cầu thêm k thực thể của Rj

Giải thuật giống giải thuật an toàn, nhưng thay Need bằng Request:

1. Work = Available. Finish[i] = false nếu Allocation<sub>i</sub> ≠ 0, ngược lại Finish[i] = true (tiến trình không giữ gì thì không thể gây deadlock)
2. Tìm i sao cho Finish[i] = false và Request<sub>i</sub> ≤ Work. Nếu không có, đến bước 4
3. Work = Work + Allocation<sub>i</sub>; Finish[i] = true; quay về bước 2
4. Nếu còn Finish[i] = false thì hệ thống đang **deadlock**, và Pi là một trong các tiến trình bị deadlock

> [!tip] Need hay Request?
> - **Banker (tránh)** dùng Need: phần tài nguyên tối đa mà tiến trình **còn có thể** xin trong tương lai
> - **Phát hiện** dùng Request: phần tiến trình **đang** xin ngay lúc này

**Ví dụ.** 5 tiến trình P0 → P4, 3 loại tài nguyên A (7), B (2), C (6). Tại T0 không còn tài nguyên nào rảnh:

![[Pasted image 20250415004739.png|Bảng Allocation, Request và Available tại T0 với Available bằng không]]

| Bước | Chọn | Request ≤ Work?       | Work sau khi thu hồi |
| ---: | ---- | --------------------- | -------------------- |
|    1 | P0   | (0, 0, 0) ≤ (0, 0, 0) | (0, 1, 0)            |
|    2 | P2   | (0, 0, 0) ≤ (0, 1, 0) | (3, 1, 3)            |
|    3 | P3   | (1, 0, 0) ≤ (3, 1, 3) | (5, 2, 4)            |
|    4 | P1   | (2, 0, 2) ≤ (5, 2, 4) | (7, 2, 4)            |
|    5 | P4   | (0, 0, 2) ≤ (7, 2, 4) | (7, 2, 6)            |

Chuỗi ⟨P0, P2, P3, P1, P4⟩ cho kết quả Finish[i] = true với mọi i: **không có deadlock**.

![[Pasted image 20250415004836.png|Cũng bảng đó với các giá trị Work và Finish ghi tay]]

Nếu P2 xin thêm 1 thực thể loại C, sau khi P0 xong thì Work = (0, 1, 0) không đủ cho ai. Hệ thống deadlock, gồm P1, P2, P3 và P4.

# Phục hồi deadlock

Khi deadlock xảy ra, hệ thống có thể báo cho người vận hành, hoặc tự động phục hồi bằng cách bẻ gãy chu trình deadlock: chấm dứt tiến trình, hoặc lấy lại tài nguyên.

## Chấm dứt tiến trình

- Chấm dứt tất cả tiến trình bị deadlock, hoặc
- Chấm dứt **lần lượt từng tiến trình** cho đến khi không còn deadlock. Sau mỗi lần, dùng giải thuật phát hiện deadlock để xác định còn deadlock hay không

Chọn tiến trình nào để chấm dứt, dựa trên:

- Độ ưu tiên của tiến trình
- Thời gian đã thực thi và thời gian còn lại
- Loại tài nguyên mà tiến trình đã sử dụng
- Tài nguyên mà tiến trình cần thêm để hoàn tất công việc
- Số lượng tiến trình cần được chấm dứt
- Tiến trình là interactive (tương tác) hay batch (chạy theo lô)

## Lấy lại tài nguyên

Lấy lại tài nguyên từ một tiến trình, cấp phát cho tiến trình khác, cho đến khi không còn deadlock nữa. Có ba vấn đề cần giải quyết:

- **Chọn nạn nhân** để tối thiểu chi phí, có thể dựa trên số tài nguyên sở hữu, thời gian CPU đã tiêu tốn
- **Rollback:** đưa tiến trình bị lấy lại tài nguyên trở về một trạng thái safe trước đó, rồi tiếp tục từ trạng thái đó. Hệ thống cần lưu giữ một số thông tin về trạng thái các tiến trình đang thực thi
- **Đói tài nguyên (starvation):** phải đảm bảo không có tiến trình nào luôn luôn bị chọn làm nạn nhân mỗi khi deadlock xảy ra

---

**Ôn tập:** [[Hệ điều hành/Ôn tập/index|Trang ôn tập]]

← [[Chương 5 - Đồng bộ tiến trình]] · [[Hệ điều hành/index|Mục lục]] · [[Chương 7 - Quản lý bộ nhớ]] →
