---
title: Chương 1 - Tổng quan về hệ điều hành
description: Hệ điều hành là gì, máy tính hoạt động ra sao, ngắt, phân cấp lưu trữ, kiến trúc máy tính, đơn chương và đa chương, các chế độ hoạt động, phân loại hệ điều hành.
aliases:
  - Hệ điều hành/Summarization/Chương 1/0 - Main
  - Hệ điều hành/Summarization/Chương 1/1- Cấu trúc hệ thống
  - Hệ điều hành/Summarization/Chương 1/2- Hoạt động bên trong máy tính
  - Hệ điều hành/Summarization/Chương 1/3 - Kiến trúc hệ thống máy tính
  - Hệ điều hành/Summarization/Chương 1/4 - Phân loại hệ điều hành
share_link: https://share.note.sx/ticlgnq0#+yz2gbbWxaJlGmQqrw2kHlArNJ3eQvOvRUwtzXLiqTo
share_updated: 2025-04-24T11:47:28+07:00
---
> [!abstract] Chương này trả lời
> - Hệ điều hành là gì và làm những việc gì?
> - CPU biết một thiết bị đã xong việc bằng cách nào?
> - Vì sao máy tính chạy được nhiều chương trình cùng lúc?
> - Có những loại hệ điều hành nào?

# Tổng quan về hệ điều hành

> [!info] Hệ điều hành (operating system)
> Là chương trình trung gian giữa phần cứng máy tính và người dùng, có chức năng **điều khiển** và **phối hợp** việc sử dụng phần cứng, và **cung cấp** các dịch vụ cơ bản cho các ứng dụng.

**Mục tiêu:**

- Giúp người dùng **dễ dàng** sử dụng hệ thống
- Quản lý và cấp phát tài nguyên hệ thống một cách **hiệu quả**

## Cấu trúc hệ thống máy tính

![[Pasted image 20250407162304.png|Bốn thành phần xếp lớp: người dùng, chương trình ứng dụng, hệ điều hành, phần cứng]]

- **Phần cứng:** gồm các tài nguyên cơ bản của máy tính như CPU, bộ nhớ, các thiết bị I/O (nhập/xuất)
- **Hệ điều hành:** phân phối tài nguyên, điều khiển và phối hợp hoạt động của các chương trình trong hệ thống
- **Chương trình ứng dụng:** sử dụng tài nguyên hệ thống để giải quyết một bài toán nào đó của người dùng. Ví dụ: trình biên dịch (compiler), hệ quản trị cơ sở dữ liệu, trò chơi, phần mềm doanh nghiệp
- **Người dùng (users):** con người, máy móc, máy tính khác

# Hoạt động bên trong máy tính

## Bên trong hệ điều hành

> [!info] Nhân (kernel)
> Là chương trình duy nhất luôn chạy tại mọi thời điểm máy tính hoạt động.

Đi kèm với nhân còn có hai loại chương trình:

- **Chương trình hệ thống:** được đóng gói cùng với hệ điều hành nhưng không phải một phần của nhân
- **Chương trình ứng dụng:** tất cả các chương trình không liên quan (associate) đến hoạt động của hệ thống

Ngày nay, một số hệ điều hành còn chứa **middleware**: tập hợp các nền tảng phần mềm (software framework) cung cấp dịch vụ bổ sung cho nhà phát triển ứng dụng, như cơ sở dữ liệu, đa phương tiện, đồ họa.

## CPU, bus và bộ điều khiển thiết bị

CPU (một hoặc nhiều) và các bộ điều khiển thiết bị kết nối với nhau thông qua bus để truy xuất bộ nhớ chia sẻ (shared memory).

![[Pasted image 20250407162924.png|CPU và các bộ điều khiển đĩa, USB, đồ họa cùng nối vào bus hệ thống và bộ nhớ]]

> [!warning] Hai từ dễ nhầm
> - **Device controller** (bộ điều khiển thiết bị) là **phần cứng**, nằm trên thiết bị hoặc bo mạch.
> - **Device driver** (trình điều khiển thiết bị) là **phần mềm** của hệ điều hành, dùng để nói chuyện với device controller.

- Các thiết bị I/O và CPU có thể thực thi đồng thời (concurrently), nhờ vậy ta vừa in vừa gõ bàn phím được
- Mỗi device controller chịu trách nhiệm một loại thiết bị cụ thể và có một bộ đệm (buffer) cục bộ
- Mỗi loại device controller có một device driver tương ứng để hệ điều hành quản lý nó
- CPU di chuyển dữ liệu giữa bộ nhớ chính và các bộ đệm cục bộ
- Khi device controller hoàn tất thao tác, nó báo cho CPU bằng cách phát sinh một ngắt

## Ngắt

> [!info] Ngắt (interrupt)
> Là tín hiệu báo cho CPU biết có việc cần xử lý. CPU tạm dừng việc đang làm, xử lý việc đó, rồi quay lại làm tiếp.

- Ngắt chuyển điều khiển đến **interrupt service routine** (hàm phục vụ ngắt), thông qua **interrupt vector** là bảng chứa địa chỉ của tất cả các hàm này. Có thể xem như một lần gọi hàm
- Kiến trúc ngắt phải lưu địa chỉ của **lệnh bị ngắt**, để quay lại đúng vị trí đó sau khi thực hiện xong
- Ngắt do phần mềm tạo ra, vì có lỗi (ví dụ chia cho 0) hoặc vì người dùng yêu cầu (lời gọi hệ thống), được gọi là **trap** hoặc **exception**
- Hệ điều hành hoạt động định hướng theo ngắt (interrupt-driven): phần lớn thời gian nó chờ, có ngắt thì mới làm việc

![[Pasted image 20250407163410.png|Trục thời gian của ngắt: CPU đang chạy chương trình, thiết bị truyền xong thì báo ngắt, CPU xử lý rồi quay lại]]

## Cấu trúc lưu trữ

Hệ thống lưu trữ được tổ chức phân cấp dựa trên:

- Tốc độ truy xuất
- Chi phí
- Khả năng giữ dữ liệu khi không có nguồn điện

![[Pasted image 20250407163520.png|Tháp phân cấp lưu trữ: thanh ghi và cache ở đỉnh, nhanh và đắt; băng từ ở đáy, chậm và rẻ]]

- **Bộ nhớ chính (main memory):** thiết bị lưu trữ dung lượng lớn duy nhất mà CPU truy xuất trực tiếp
	- Truy xuất ngẫu nhiên (random access): đọc ô nhớ nào cũng được, theo thứ tự bất kỳ, tốc độ như nhau
	- Mất dữ liệu khi không có nguồn điện
	- Được xây dựng dựa trên công nghệ bán dẫn DRAM (Dynamic Random Access Memory)
- **Bộ nhớ thứ cấp (secondary storage):** mở rộng cho bộ nhớ chính, có dung lượng lớn và giữ được dữ liệu khi không có nguồn điện

## Hoạt động của máy tính hiện đại

Máy tính ngày nay theo kiến trúc **Von Neumann**: lệnh và dữ liệu cùng nằm trong bộ nhớ, CPU lần lượt lấy từng lệnh ra thực thi.

![[Pasted image 20250407163734.png|Chu trình của kiến trúc Von Neumann: CPU lấy lệnh và dữ liệu từ bộ nhớ, trao đổi với thiết bị nhập xuất]]

Phân biệt các khái niệm về bộ xử lý:

| Khái niệm      | Nghĩa                                        |
| -------------- | -------------------------------------------- |
| CPU            | Thành phần phần cứng thực thi các lệnh       |
| Processor      | Một con chip chứa một hoặc nhiều CPU         |
| Core           | Đơn vị tính toán cơ bản của CPU              |
| Multicore      | Nhiều lõi tính toán trên cùng một CPU        |
| Multiprocessor | Nhiều bộ xử lý                               |

# Kiến trúc hệ thống máy tính

## Hệ thống đơn bộ xử lý (single-processor)

- Chỉ có **một bộ xử lý đa dụng** (general-purpose processor) với một lõi duy nhất, thực thi các tập lệnh đa dụng, bao gồm các lệnh trong các tiến trình
- Có thể kèm theo các bộ xử lý chuyên biệt: chỉ thực thi được tập lệnh hạn chế và không thể chạy tiến trình

## Hệ thống đa bộ xử lý (multiprocessor)

Tên gọi khác: parallel systems, **tightly-coupled systems** (hệ thống liên kết chặt, vì các bộ xử lý dùng chung bộ nhớ).

**Ưu điểm:**

- Tăng năng suất hệ thống (throughput): càng nhiều bộ xử lý thì càng nhanh xong việc
- Kinh tế: ít tốn kém vì có thể dùng chung tài nguyên
- Độ tin cậy cao: khi một bộ xử lý hỏng thì công việc của nó được chia sẻ cho các bộ xử lý còn lại

**Phân loại** (cách định thời của mỗi loại ở [[Chương 4 - Định thời CPU#Định thời đa bộ xử lý|Chương 4]]):

- **Đa xử lý bất đối xứng:** mỗi bộ xử lý thực thi công việc khác nhau
- **Đa xử lý đối xứng (SMP, symmetric multiprocessing):** các bộ xử lý giống nhau, cùng nối vào một bộ nhớ chính dùng chung, truy cập được mọi thiết bị I/O, và được điều khiển bởi một hệ điều hành duy nhất. Bộ xử lý nào cũng làm được mọi công việc

**Kiến trúc đa xử lý đối xứng**

![[Pasted image 20250407164823.png|SMP: hai bộ xử lý, mỗi bộ có thanh ghi và cache riêng, dùng chung bộ nhớ chính]]

**Thiết kế nhân kép (dual-core)**

![[Pasted image 20250407164849.png|Một chip có hai lõi, mỗi lõi có cache L1 riêng, dùng chung cache L2.]]

**Hệ thống NUMA** (non-uniform memory access): mỗi CPU có bộ nhớ riêng ở gần. Vẫn đọc được bộ nhớ của CPU khác nhưng chậm hơn.

![[Pasted image 20250407164931.png|NUMA: bốn CPU, mỗi CPU gắn với một bộ nhớ và nối với nhau]]

## Hệ thống gom cụm (clustered system)

Là một dạng hệ thống đa bộ xử lý, nhưng gồm nhiều máy tính làm việc với nhau.

- Thường chia sẻ không gian lưu trữ qua mạng lưu trữ khu vực (storage-area network, SAN)
- Cung cấp các dịch vụ có độ sẵn sàng cao (high availability): dịch vụ được cung cấp liên tục cho dù một phần cứng bị hỏng
- Có thể theo cấu trúc bất đối xứng hoặc đối xứng:
	- **Gom cụm bất đối xứng:** một máy ở chế độ hot-standby (chờ sẵn để thay thế), các máy còn lại chạy ứng dụng
	- **Gom cụm đối xứng:** nhiều nút cùng chạy ứng dụng và giám sát lẫn nhau

![[Pasted image 20250407165225.png|Các máy tính trong cụm nối với nhau và cùng dùng một mạng lưu trữ SAN]]

# Đơn chương, đa chương và đa nhiệm

## Đơn chương (uniprogramming)

- Chỉ một công việc/chương trình được nạp vào bộ nhớ tại một thời điểm
- Công việc/chương trình được thi hành tuần tự

Vấn đề: I/O rất chậm so với CPU, nên CPU phải ngồi chờ. Hệ thống đời đầu giảm bớt bằng cách:

- **Xử lý offline:** việc đọc bìa đục lỗ và in ấn giao cho máy phụ, máy chính chỉ làm việc với băng từ
- **Spooling** (Simultaneous Peripheral Operation On-Line): dùng đĩa làm vùng đệm để vừa tính toán vừa nhập/xuất

![[Pasted image 20250408184832.png|Xử lý offline: máy phụ chép dữ liệu từ bìa sang băng từ rồi mới đưa vào máy chính]]

## Đa chương (multiprogramming)

Người dùng muốn chạy nhiều hơn một chương trình tại một thời điểm, nên có hệ thống đa chương. Đa chương tổ chức các công việc, bao gồm mã và dữ liệu, sao cho CPU luôn có thể chọn một để thực thi:

- **Nhiều công việc được nạp đồng thời vào bộ nhớ**
- Một công việc được chọn và chạy bởi bộ định thời công việc (job scheduling)
- Khi một công việc phải chờ (ví dụ chờ I/O), hệ điều hành chuyển sang thực thi công việc khác

Nhờ đó CPU ít có thời gian rảnh và hiệu suất sử dụng CPU tăng lên.

![[ch01-don-chuong-da-chuong.svg|Hai công việc giống nhau: đơn chương mất 16 giây với CPU bận 50%, đa chương mất 10 giây với CPU bận 80%]]

Trong hệ thống đa chương, một công việc đang thực thi được gọi là một **tiến trình (process)**.

![[Pasted image 20250407165618.png|Bộ nhớ của hệ thống đa chương: hệ điều hành nằm trên cùng, bên dưới là nhiều tiến trình]]
![[Pasted image 20250408185036.png|So sánh thời gian chạy theo lô và chạy đa chương]]

## Đa nhiệm (multitasking)

Đa nhiệm là một sự mở rộng của đa chương: CPU chuyển giữa các công việc thường xuyên hơn, để người dùng có thể tương tác với từng công việc khi nó chạy.

> [!tip] Phân biệt nhanh
> - **Đa chương** đổi công việc khi công việc đang chạy phải **chờ**. Mục tiêu: CPU không rảnh.
> - **Đa nhiệm** đổi công việc cả khi nó **hết lượt**. Mục tiêu: người dùng thấy mọi thứ phản hồi nhanh.

# Các chế độ hoạt động

Việc có nhiều chế độ hoạt động cho phép hệ điều hành bảo vệ chính nó và các thành phần khác của hệ thống.

- Hai chế độ cơ bản: **user mode** (chế độ người dùng) và **kernel mode** (chế độ hạt nhân). Có thể mở rộng nhiều hơn hai chế độ
- **Bit chế độ (mode bit)** được thêm vào phần cứng, dùng để phân biệt khi nào hệ thống đang thực thi mã người dùng hay mã hạt nhân:
	- Khi một ứng dụng của người dùng thực thi → bit chế độ là **1**
	- Khi mã trong hạt nhân thực thi → bit chế độ là **0**
- Một số lệnh được thiết kế là **lệnh đặc quyền (privileged instruction)**, chỉ thực thi được ở kernel mode. Ví dụ: lệnh tắt ngắt, lệnh truy cập thiết bị I/O

Khi ứng dụng cần dịch vụ của hệ điều hành, nó phát ra lời gọi hệ thống để chuyển sang kernel mode:

![[Pasted image 20250407165952.png|Tiến trình người dùng gọi lời gọi hệ thống: bit chế độ đổi từ 1 sang 0, kernel làm việc rồi trả về user mode]]

# Phân loại hệ điều hành

> [!important] Hay ra thi
> Nhớ đặc điểm và ví dụ của từng loại, nhất là hệ thống song song và hệ thống phân tán.

![[Pasted image 20250408184333.png|Phân loại hệ điều hành dưới góc độ loại máy tính: máy tính lớn, máy chủ, máy cá nhân, điện thoại, hệ thống nhúng]]

Dưới góc độ hình thức xử lý:

- Hệ thống xử lý theo chương trình: đơn chương và đa chương (đã nói ở trên)
- Hệ thống chia sẻ thời gian (time-sharing)
- Hệ thống song song (parallel system)
- Hệ thống phân tán (distributed system)
- Hệ thống xử lý thời gian thực (real-time, RTOS)

## Hệ thống chia sẻ thời gian

- Là sự mở rộng của hệ thống đa chương
- Mỗi chương trình có một lượng tử thời gian (quantum) nhất định
- Phải tạo cho người dùng cảm giác liên tục, không nhận ra các chương trình đang luân phiên. Nếu máy chỉ có một CPU thì đây là **song song giả (pseudo-parallelism)**: cảm giác nhiều tác vụ được giải quyết cùng một lúc
- Khó khăn: phải giải quyết được thuật toán điều phối, xem [[Chương 4 - Định thời CPU]]

![[Pasted image 20250408185425.png|CPU quay vòng qua các chương trình của nhiều người dùng]]

## Hệ điều hành song song

Còn gọi là parallel, multiprocessor, hay **tightly-coupled** system.

- Hầu hết chạy trên hệ thống đa bộ xử lý với bộ nhớ dùng chung
- Chia chương trình thành nhiều công việc để có thể thực thi đồng thời trên nhiều CPU
- **Ưu điểm:** nhanh; tin cậy, khi một bộ xử lý hỏng thì công việc của nó được chia sẻ cho các bộ xử lý còn lại
- **Nhược điểm:** yêu cầu phần cứng cao, thuật toán khó

![[Pasted image 20250408190341.png|So sánh máy có nhiều chip một lõi và máy có một chip nhiều lõi]]
![[Pasted image 20250408190524.png|So sánh đa xử lý đối xứng và đa xử lý bất đối xứng]]

## Hệ thống phân tán

Còn gọi là distributed system, hay **loosely-coupled** system (liên kết lỏng).

- Mỗi bộ xử lý có bộ nhớ riêng, giao tiếp với nhau qua các kênh nối như mạng, bus tốc độ cao
- Người dùng chỉ thấy một hệ thống đơn nhất
- **Ưu điểm:** chia sẻ tài nguyên (resource sharing), chia sẻ tính toán (computational sharing), độ tin cậy cao (high reliability), độ sẵn sàng cao (high availability)

**Client – server:** server cung cấp dịch vụ, client sử dụng dịch vụ.

![[Pasted image 20250408190813.png|Mô hình client server: nhiều máy khách gửi yêu cầu đến một máy chủ]]

**Peer-to-peer (P2P):** các máy tính ngang hàng nhau, không có cơ sở dữ liệu tập trung. Ví dụ: Gnutella.

![[Pasted image 20250408190203.png|Mô hình P2P: các máy nối trực tiếp với nhau]]

> [!tip] Song song hay phân tán?
> Dùng **chung** bộ nhớ là song song (tightly-coupled). Mỗi máy có bộ nhớ **riêng** là phân tán (loosely-coupled).

## Hệ thống xử lý thời gian thực

Nhiệm vụ phải được thực thi xong trong khoảng thời gian yêu cầu.

- **Hard real-time:** bắt buộc phải xong trong khoảng thời gian yêu cầu. Dùng trong quân đội, hàng không, giao thông, công nghiệp
- **Soft real-time:** chấp nhận thỉnh thoảng trễ. Dùng trong hệ thống truyền thông đa phương tiện

Nhược điểm: đắt, giới hạn, phức tạp. Cách định thời ở [[Chương 4 - Định thời CPU#Định thời theo thời gian thực|Chương 4]].

---

**Ôn tập:** [[Hệ điều hành/Ôn tập/Ôn nhanh Chương 1|Ôn nhanh Chương 1]] · [[Hệ điều hành/Ôn tập/Flashcards/Chương 1|Flashcards Chương 1]]

[[Hệ điều hành/index|Mục lục]] · [[Chương 2 - Cấu trúc hệ điều hành]] →
