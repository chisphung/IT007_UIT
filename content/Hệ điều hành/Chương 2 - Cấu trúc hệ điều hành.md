---
title: Chương 2 - Cấu trúc hệ điều hành
description: Bảy thành phần của hệ điều hành, các dịch vụ, lời gọi hệ thống và các kiểu cấu trúc nguyên khối, phân lớp, vi nhân, module, lai.
aliases:
  - Hệ điều hành/Summarization/Chương 2/0 - Main
  - Hệ điều hành/Summarization/Chương 2/1 - Cấu trúc hệ thống
---
> [!abstract] Chương này trả lời
> - Hệ điều hành gồm những thành phần nào, mỗi thành phần lo việc gì?
> - Chương trình nhờ hệ điều hành làm việc bằng cách nào?
> - Có mấy cách tổ chức một hệ điều hành, ưu và nhược điểm ra sao?

# Các thành phần của hệ điều hành

| Thành phần                                                                            | Trên Windows, xem bằng |
| ------------------------------------------------------------------------------------- | ---------------------- |
| [[Chương 2 - Cấu trúc hệ điều hành#Quản lý tiến trình|Quản lý tiến trình]]                                                               | Task Manager           |
| [[Chương 2 - Cấu trúc hệ điều hành#Quản lý bộ nhớ chính|Quản lý bộ nhớ chính]]                                                             | Resource Monitor       |
| [[Chương 2 - Cấu trúc hệ điều hành#Quản lý file|Quản lý file]]                                                                     | File Explorer          |
| [[Chương 2 - Cấu trúc hệ điều hành#Quản lý hệ thống I/O|Quản lý hệ thống I/O]]                                                             | Device Manager         |
| [[Chương 2 - Cấu trúc hệ điều hành#Quản lý hệ thống lưu trữ thứ cấp|Quản lý hệ thống lưu trữ thứ cấp]]                                                 | Disk Management        |
| [[Chương 2 - Cấu trúc hệ điều hành#Hệ thống bảo vệ|Hệ thống bảo vệ]]                                                                  | Windows Security       |
| [[Chương 2 - Cấu trúc hệ điều hành#Hệ thống thông dịch lệnh|Hệ thống thông dịch lệnh]]                                                         | Command Prompt         |

## Quản lý tiến trình

Tiến trình là một chương trình đang hoạt động. Để hoàn thành công việc, một tiến trình cần CPU, bộ nhớ, file và thiết bị I/O.

Các nhiệm vụ chính:

- Tạo và hủy tiến trình
- Tạm dừng/thực thi tiếp tiến trình
- Cung cấp các cơ chế:
	- Đồng bộ hoạt động của các tiến trình
	- Giao tiếp giữa các tiến trình
	- Khống chế tắc nghẽn (deadlock)

## Quản lý bộ nhớ chính

Bộ nhớ chính là trung tâm của các thao tác, xử lý. Để nâng cao hiệu suất sử dụng CPU, hệ điều hành cần quản lý bộ nhớ thích hợp.

Các nhiệm vụ chính:

- Theo dõi, quản lý các vùng nhớ đã cấp phát
- Quyết định sẽ nạp chương trình nào khi có vùng nhớ trống
- Cấp phát và thu hồi các vùng nhớ khi cần thiết

![[Pasted image 20250408192345.png|Resource Monitor của Windows: bộ nhớ mỗi tiến trình đang dùng và phần bộ nhớ còn trống]]

## Quản lý file

Hệ thống file gồm file và thư mục. Các dịch vụ chính:

- Tạo và xóa file/thư mục
- Các thao tác xử lý file/thư mục như sao chép, dán
- Ánh xạ file/thư mục vào thiết bị lưu trữ thứ cấp tương ứng
- Sao lưu và phục hồi dữ liệu

## Quản lý hệ thống I/O

Che giấu sự khác biệt của các thiết bị I/O trước người dùng. Có chức năng:

- Cung cấp cơ chế **buffering** (đệm dữ liệu khi hai bên có tốc độ khác nhau), **caching** (giữ bản sao dữ liệu hay dùng ở nơi nhanh hơn), **spooling** (xếp hàng công việc cho thiết bị chỉ phục vụ một người một lúc, ví dụ máy in)
- Cung cấp giao diện chung đến các trình điều khiển thiết bị (device driver)
- Điều khiển các thiết bị phần cứng

![[Pasted image 20250407173439.png|Device Manager của Windows liệt kê các thiết bị]]

## Quản lý hệ thống lưu trữ thứ cấp

Bộ nhớ chính có kích thước nhỏ và là môi trường chứa thông tin không bền vững, nên cần hệ thống lưu trữ thứ cấp để lưu trữ dữ liệu bền vững. Phương tiện thông dụng là HDD và SSD.

Nhiệm vụ của hệ điều hành trong quản lý đĩa:

- Quản lý vùng trống (free space management)
- Cấp phát vùng lưu trữ (storage allocation)
- Định thời đĩa (disk scheduling)

Đĩa được sử dụng thường xuyên, ảnh hưởng đến tốc độ của cả hệ thống, nên cần quản lý hiệu quả.

![[Pasted image 20250407173552.png|Disk Management của Windows hiển thị các ổ đĩa và phân vùng]]

## Hệ thống bảo vệ

Trong hệ thống cho phép nhiều người dùng hay nhiều tiến trình diễn ra đồng thời, cần:

- Kiểm soát việc người dùng đăng nhập/đăng xuất và sử dụng hệ thống
- Kiểm soát việc truy cập các tài nguyên trong hệ thống
- Bảo đảm người dùng/tiến trình chỉ được phép sử dụng các tài nguyên dành cho nó

Các nhiệm vụ của hệ thống bảo vệ:

- Cung cấp cơ chế kiểm soát đăng nhập/xuất
- Phân định truy cập được phép (authorized) và không được phép (unauthorized)
- Cung cấp phương tiện thi hành các chính sách (enforcement of policies): bảo vệ dữ liệu của ai đối với ai

![[Pasted image 20250407173813.png|Windows Security với các mục bảo vệ]]

## Hệ thống thông dịch lệnh

Là giao diện chủ yếu giữa người dùng và hệ điều hành. Ví dụ: shell, giao diện cửa sổ và chuột.

Khi người dùng đăng nhập, bộ thông dịch lệnh (command line interpreter) chạy, chờ nhận lệnh từ người dùng, thực thi lệnh và trả về kết quả. Đường đi của lệnh: lệnh → bộ thông dịch lệnh → hệ điều hành.

Các nhóm lệnh chủ yếu:

- Tạo, hủy và quản lý tiến trình, hệ thống
- Kiểm soát I/O
- Quản lý bộ lưu trữ thứ cấp
- Quản lý bộ nhớ chính
- Truy cập hệ thống file và cơ chế bảo mật

![[Pasted image 20250407174101.png|Cửa sổ Command Prompt của Windows]]

# Các dịch vụ hệ điều hành cung cấp

![[Pasted image 20250407174311.png|Các dịch vụ của hệ điều hành nằm giữa giao diện người dùng, lời gọi hệ thống và phần cứng]]

**Giúp người dùng và chương trình:**

- **Giao diện người dùng:** dòng lệnh (CLI), đồ họa (GUI), màn hình cảm ứng
- **Thực thi chương trình**
- **Thực hiện các thao tác I/O** theo yêu cầu của chương trình
- **Các thao tác trên hệ thống file**
- **Trao đổi thông tin giữa các tiến trình** qua hai cách: bộ nhớ chia sẻ (shared memory) và truyền thông điệp (message passing), xem [[Chương 3 - Tiến trình#Cộng tác giữa các tiến trình|Chương 3]]
- **Phát hiện lỗi:**
	- Trong CPU, bộ nhớ, trên thiết bị I/O
	- Do chương trình: chia cho 0, truy cập đến địa chỉ bộ nhớ không cho phép

**Giúp hệ thống hoạt động hiệu quả:**

- **Cấp phát tài nguyên:** CPU, bộ nhớ chính, ổ đĩa. Hệ điều hành có các chương trình con (routine) tương ứng
- **Accounting:** lưu vết người dùng để tính phí, hoặc đơn giản để thống kê
- **Bảo vệ và an ninh:**
	- Hai tiến trình khác nhau không được ảnh hưởng nhau
	- Kiểm soát được các truy xuất tài nguyên của hệ thống
	- Chỉ người dùng được phép mới truy cập được tài nguyên, ví dụ thông qua tên đăng nhập và mật khẩu

![[Pasted image 20250407174325.png|Danh sách các dịch vụ đang chạy trong công cụ Services của Windows]]

# System call (lời gọi hệ thống)

> [!info] System call
> Là giao diện giữa tiến trình và hệ điều hành: tiến trình gọi system call để nhờ hệ điều hành thực hiện một dịch vụ. Ví dụ: `open`, `read`, `write`.

- Thông thường được viết bằng ngôn ngữ cấp cao và hầu hết được truy cập thông qua các API (hàm có sẵn trong thư viện) chứ không gọi trực tiếp
- Có 3 API thông dụng:
	- **Win32 API** cho Windows
	- **POSIX API** cho các hệ thống theo chuẩn POSIX (bao gồm hầu hết các phiên bản của UNIX, Linux và macOS)
	- **Java API** cho máy ảo Java (JVM)

![[Pasted image 20250407175046.png|Chương trình gọi open(): qua giao diện system call, chuyển sang kernel mode, chạy hàm open rồi trả về]]

**Ba phương pháp truyền tham số khi sử dụng system call:**

1. Qua thanh ghi: nhanh nhất, nhưng số thanh ghi có hạn
2. Qua một vùng nhớ: tham số đặt trong vùng nhớ, địa chỉ của vùng nhớ được gửi đến hệ điều hành qua thanh ghi. Linux dùng cách này khi có nhiều tham số
3. Qua stack: chương trình đẩy (push) tham số vào, hệ điều hành lấy (pop) ra

![[Pasted image 20250407175056.png|Truyền tham số qua một bảng trong bộ nhớ: thanh ghi X chứa địa chỉ của bảng]]

# Các chương trình hệ thống

- **Quản lý hệ thống file:** create, delete, rename, list
- **Thông tin trạng thái:** date, time, dung lượng bộ nhớ trống
- **Soạn thảo file:** file editor
- **Hỗ trợ ngôn ngữ lập trình:** compiler, assembler, interpreter
- **Nạp, thực thi, giúp tìm lỗi chương trình:** loader, debugger
- **Giao tiếp:** email, talk, web browser

Người dùng chủ yếu làm việc thông qua các chương trình hệ thống, không làm việc trực tiếp với system call.

# Cấu trúc hệ thống

Hệ điều hành là một chương trình lớn, có nhiều dạng cấu trúc khác nhau. Câu hỏi chính khi so sánh: **dịch vụ nào nằm trong kernel?**

![[ch02-cac-kieu-cau-truc.svg|Bốn kiểu cấu trúc: nguyên khối, phân lớp, vi nhân và module, khác nhau ở chỗ dịch vụ nào nằm trong kernel]]

| Cấu trúc                   | Ví dụ                    | Ưu điểm                                             | Nhược điểm                                                    |
| -------------------------- | ------------------------ | --------------------------------------------------- | ------------------------------------------------------------- |
| **Đơn giản (simple)**      | MS-DOS                   | Dễ thiết kế và cài đặt                              | Không chia module, một lỗi có thể làm sập cả hệ thống         |
| **Nguyên khối (monolithic)** | UNIX đời đầu           | Hiệu suất cao vì các phần gọi thẳng nhau            | Khó gỡ lỗi và bảo trì vì các phần dính chặt vào nhau (tight coupling) |
| **Phân lớp (layered)**     | THE                      | Phân chia rõ ràng, dễ gỡ lỗi và bảo trì             | Chậm hơn vì phải đi qua từng lớp                              |
| **Vi nhân (microkernel)**  | Mach, QNX, Minix         | An toàn, cô lập được lỗi, dễ mở rộng                | Tốn thời gian chuyển giữa user mode và kernel mode, và truyền thông điệp |
| **Module**                 | Linux, Solaris           | Linh hoạt: nạp/gỡ module khi cần                    | Quản lý phụ thuộc giữa các module có thể phức tạp             |
| **Lai (hybrid)**           | Windows NT, macOS        | Kết hợp ưu điểm của nguyên khối và vi nhân          | Phức tạp, có thể mang nhược điểm của cả hai                   |

## Cấu trúc đơn giản (simple structure)

Hệ điều hành không phân chia thành phần rõ ràng, chương trình có thể trực tiếp gọi đến phần cứng mà không thông qua system call. Ví dụ: MS-DOS.

![[Pasted image 20250408193859.png|MS-DOS: chương trình ứng dụng có thể gọi thẳng xuống trình điều khiển và phần cứng]]

## Nguyên khối (monolithic)

Toàn bộ những phần quan trọng nhất được gói gọn trong kernel. Kernel có giao diện cho chương trình ứng dụng ở phía trên, và giao diện với phần cứng ở phía dưới.

Do giới hạn về chức năng phần cứng thời đó, UNIX đời đầu có cấu trúc rất đơn giản, gồm hai phần tách rời nhau:

- **Nhân:** cung cấp hệ thống file, định thời CPU, quản lý bộ nhớ và một số chức năng khác
- **Chương trình hệ thống (system programs)**

![[Pasted image 20250407175650.png|Cấu trúc UNIX: mọi dịch vụ nằm giữa giao diện system call và giao diện với phần cứng, đó là kernel]]

> [!note] Linux
> Linux dựa theo cấu trúc monolithic, được thiết kế theo dạng module.

## Phân lớp (layered approach)

- Lớp dưới cùng (trong cùng) là phần cứng, lớp trên cùng (ngoài cùng) là giao diện người dùng
- Lớp trên chỉ phụ thuộc lớp dưới: một lớp chỉ gọi các hàm của lớp dưới nó, và các hàm của nó chỉ được gọi bởi lớp trên
- Giữa người dùng và phần cứng có nhiều tầng, nên một yêu cầu phải đi qua tất cả các tầng này
- Ví dụ: hệ điều hành THE

![[Pasted image 20250407175828.png|Cấu trúc phân lớp: lớp 0 là phần cứng ở trong cùng, lớp N là giao diện người dùng ở ngoài cùng]]

## Vi nhân (microkernel)

- Phân chia module theo microkernel (Mach của đại học CMU, thập niên 1980)
- Chuyển một số chức năng của hệ điều hành từ kernel space sang user space. Kernel thu gọn lại thành microkernel, chỉ còn các chức năng tối thiểu: quản lý tiến trình, bộ nhớ và cơ chế giao tiếp giữa các tiến trình
- Các module ở user space giao tiếp với nhau bằng cách truyền thông điệp (message passing)

![[Pasted image 20250407180033.png|Microkernel: hệ thống file và trình điều khiển thiết bị chạy ở user mode, trao đổi thông điệp qua kernel]]

## Module

Nhiều hệ điều hành hiện đại triển khai các **loadable kernel module** (module kernel nạp được khi đang chạy):

- Sử dụng cách tiếp cận hướng đối tượng
- Mỗi thành phần cốt lõi tách biệt nhau, trao đổi thông qua các giao diện (interface)
- Mỗi module khi nạp vào là một phần của nhân

Nhìn chung, cấu trúc module giống với cấu trúc phân lớp nhưng linh hoạt hơn, vì module nào cũng có thể gọi module khác. Ví dụ: Linux, Solaris.

![[Pasted image 20250408201206.png|Solaris: kernel lõi ở giữa, bảy loại module nạp được ở xung quanh]]
![[Pasted image 20250407180210.png|Cấu trúc Linux: ứng dụng và thư viện glibc, giao diện system call, các thành phần kernel, phần cứng]]

## Cấu trúc lai (hybrid)

Hầu hết các hệ điều hành hiện đại không theo một cấu trúc thuần túy nào, mà kết hợp nhiều cách tiếp cận để đáp ứng nhu cầu về hiệu suất, bảo mật và sử dụng:

- **Linux và Solaris:** cấu trúc monolithic (mọi thứ trong không gian địa chỉ kernel) kết hợp với module
- **Windows:** hầu như theo cấu trúc nguyên khối, cộng với cấu trúc vi nhân cho các hệ thống con (subsystem) khác nhau

![[Pasted image 20250407180417.png|Cấu trúc của macOS và iOS]]
![[Pasted image 20250407180426.png|Cấu trúc nhân Darwin của Apple, kết hợp Mach và BSD]]
![[Pasted image 20250407180436.png|Cấu trúc của Android: ứng dụng, framework, thư viện, Linux kernel]]

---

**Ôn tập:** [[Hệ điều hành/Ôn tập/Ôn nhanh Chương 2|Ôn nhanh Chương 2]] · [[Hệ điều hành/Ôn tập/Flashcards/Chương 2|Flashcards Chương 2]]

← [[Chương 1 - Tổng quan về hệ điều hành]] · [[Hệ điều hành/index|Mục lục]] · [[Chương 3 - Tiến trình]] →
