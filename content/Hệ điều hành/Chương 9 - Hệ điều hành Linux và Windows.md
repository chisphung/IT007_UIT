---
title: Chương 9 - Hệ điều hành Linux và Windows
description: Lịch sử, nguyên tắc thiết kế, tiến trình, định thời, giao tiếp và quản lý bộ nhớ trong Linux và Windows 10.
aliases:
  - Hệ điều hành/Đề thi/Cuối kì/2024 - 2025 CK1
share_link: https://share.note.sx/yaf82045#08IpAkSYwiSA+JaA8lq48vZyQdVR5DdsznX0Psy6tg0
share_updated: 2025-07-23T21:20:12+07:00
---
> [!abstract] Chương này trả lời
> - Linux và Windows áp dụng những khái niệm của tám chương trước như thế nào?
> - Hai hệ điều hành giống và khác nhau ở đâu?

> [!important] Có trong đề thi
> Theo lời dặn trên lớp, chương 9 có ít nhất một câu trong đề cuối kỳ.

| Vấn đề            | Linux                                                       | Windows 10                                                     |
| ----------------- | ----------------------------------------------------------- | -------------------------------------------------------------- |
| Cấu trúc nhân     | Nguyên khối, có module nạp được                             | Phân lớp, gồm nhiều module                                     |
| Giấy phép         | Mã nguồn mở, GPL                                            | Thương mại                                                     |
| Tạo tiến trình    | Hai bước: `fork()` rồi `exec()`                             | Một bước: `CreateProcess()`                                    |
| Độ ưu tiên        | 0–139, số **nhỏ** chạy trước                                | 0–31, số **lớn** chạy trước                                    |
| Thông báo sự kiện | Signal                                                      | Thông điệp, sự kiện                                            |
| Giao tiếp nội bộ  | Pipe, shared memory, network                                | LPC (local procedure call), shared memory                      |

# Hệ điều hành Linux

## Tổng quan về Linux

- Linux là một hệ điều hành miễn phí dựa trên UNIX. Nhân Linux được Linus Torvalds bắt đầu phát triển từ 1991, với mục đích ban đầu là tương thích với UNIX, được phát hành dưới dạng mã nguồn mở
- Được thiết kế để hoạt động hiệu quả trên PC và nhiều nền tảng phần cứng khác, được phát triển và duy trì bởi nhiều người dùng trên thế giới
- Có nhiều bản phân phối (distro) khác nhau, bao gồm nhân, các ứng dụng và công cụ quản lý

## Quá trình phát triển nhân Linux

| Phiên bản    | Điểm chính                                                                                                         |
| ------------ | ------------------------------------------------------------------------------------------------------------------ |
| **0.01**     | Không có kết nối mạng, chỉ chạy trên PC với bộ xử lý 80386                                                          |
| **1.0**      | Hỗ trợ TCP/IP, giao tiếp socket tương thích BSD, cải thiện hệ thống tập tin, hỗ trợ thêm nhiều phần cứng            |
| **1.2**      | Phiên bản cuối cùng chỉ dành cho PC                                                                                |
| **2.0**      | Hỗ trợ nhiều kiến trúc (Sun Sparc, PC, PowerMac) và kiến trúc đa bộ xử lý                                          |
| **2.4, 2.6** | Tăng cường hỗ trợ SMP, cải thiện quản lý bộ nhớ, hỗ trợ bộ nhớ 64 bit                                              |
| **3.0**      | Cải thiện khả năng ảo hóa, quản lý bộ nhớ và định thời                                                             |
| **4.0**      | Hỗ trợ thêm nhiều kiến trúc mới, cải thiện cho thiết bị di động và nhiều cải tiến khác                             |

## Hệ thống Linux

Hệ thống Linux bao gồm nhân và các phần mềm khác. Các phần mềm này thường không chỉ dành riêng cho Linux mà còn được dùng trên nhiều hệ điều hành dựa trên UNIX khác. Linux sử dụng nhiều công cụ từ hệ điều hành Berkeley **BSD**, X Window System của **MIT**, và dự án **GNU** của Free Software Foundation.

Việc dùng chung diễn ra theo cả hai hướng:

- **Linux dùng và cải tiến công cụ có sẵn:** hệ thống thư viện chính của Linux bắt đầu từ dự án GNU, với nhiều cải tiến được thực hiện bởi cộng đồng Linux
- **Các dự án khác dùng lại công cụ của Linux:** các công cụ quản lý mạng trên Linux được kế thừa từ 4.3BSD, nhưng các hệ điều hành dựa trên BSD sau này như FreeBSD mượn trở lại mã nguồn từ Linux

## Các bản phân phối Linux

- Là tập hợp các gói phần mềm đã được biên dịch và tiêu chuẩn hóa, bao gồm **hệ thống Linux cơ bản, hệ thống cài đặt, các công cụ quản lý** và **các gói công cụ UNIX phổ biến**
- Các bản phân phối phổ biến là Red Hat (thương mại) và Debian (miễn phí). Một số bản thường gặp khác là Ubuntu (của công ty Canonical) và SUSE
- Định dạng gói RPM có tính tương thích cao và được sử dụng bởi nhiều bản phân phối

## Giấy phép Linux

- Nhân Linux được phân phối dưới giấy phép **GNU General Public License (GPL)**
- Bất kỳ ai sử dụng Linux, hoặc tạo ra phiên bản phát sinh của Linux, không được để sản phẩm là độc quyền. Phần mềm phát hành dưới giấy phép GPL không thể được tái phân phối **chỉ** dưới dạng nhị phân
- Có thể bán các bản phân phối, nhưng phải cung cấp kèm mã nguồn

## Nguyên tắc thiết kế Linux

- Là hệ thống nhiều người dùng, đa tác vụ, với tập đầy đủ các công cụ tương thích với UNIX
	- Hệ thống tập tin tuân theo UNIX. Linux cũng cài đặt đầy đủ mô hình mạng theo tiêu chuẩn của UNIX
	- Giao diện lập trình tuân theo SVR4 UNIX
- Các mục tiêu thiết kế chính là tốc độ, hiệu quả và tiêu chuẩn hóa
- Được thiết kế để đáp ứng các yêu cầu POSIX liên quan: hỗ trợ Pthreads và một tập con của các hàm quản lý tiến trình real-time trong POSIX

## Các thành phần của hệ thống Linux

> [!important] Ba thành phần chính
> Như phần lớn các hệ thống UNIX, hệ thống Linux bao gồm **nhân**, **thư viện hệ thống** và **công cụ hệ thống**.

- **Nhân (kernel):** duy trì các khái niệm trừu tượng của hệ điều hành, như bộ nhớ ảo và tiến trình
	- Mã của nhân thực thi ở kernel mode với đầy đủ quyền truy xuất đến tài nguyên vật lý của máy tính
	- Tất cả mã của nhân và cấu trúc dữ liệu được lưu trên cùng một không gian địa chỉ
- **Thư viện hệ thống (system libraries):** định nghĩa một tập chuẩn các hàm, thông qua đó các ứng dụng tương tác với nhân. Các thư viện này cài đặt nhiều chức năng của hệ điều hành mà không cần đầy đủ quyền như mã của nhân
- **Công cụ hệ thống (system utilities):** các chương trình thực hiện các chức năng quản lý cụ thể

Cách người dùng làm việc với một máy Linux tùy vào loại máy:

- Siêu máy tính (supercomputer) và máy nhúng (embedded computer): chủ yếu từ xa, thông qua SSH, HTTP
- Máy để bàn (desktop): trực tiếp thông qua các thiết bị I/O

## Các module nhân trong Linux

> [!info] Module nhân
> Là các phần mã của nhân có thể biên dịch, nạp và **gỡ bỏ** độc lập với phần còn lại của nhân.

- Một module nhân có thể cài đặt một trình điều khiển thiết bị, một hệ thống tập tin hoặc một giao thức mạng
- Cho phép thiết lập một hệ thống Linux với một nhân tiêu chuẩn tối thiểu, không kèm sẵn trình điều khiển thiết bị nào
- Giao diện của module cho phép bên thứ ba viết và phân phối trình điều khiển thiết bị hoặc hệ thống tập tin của họ, vốn không thể phân phối dưới giấy phép GPL

Phần hỗ trợ module của Linux gồm **4 thành phần**:

- **Module-management system:** cho phép module nạp vào bộ nhớ và giao tiếp với phần còn lại của nhân
- **Module loader and unloader:** các công cụ ở user mode, làm việc với module-management system để nạp một module vào bộ nhớ
- **Driver-registration system:** cho phép các module thông báo với phần còn lại của nhân là có một trình điều khiển mới sẵn sàng
- **Conflict-resolution mechanism:** cho phép các trình điều khiển khác nhau giành lấy tài nguyên phần cứng và bảo vệ tài nguyên này khỏi việc truy xuất không phù hợp từ trình điều khiển khác

## Quản lý tiến trình

UNIX phân chia việc tạo tiến trình và chạy một chương trình thành hai thao tác riêng biệt:

- System call `fork()` tạo ra một tiến trình mới
- Một chương trình mới được chạy sau khi gọi `exec()`

Trên UNIX, một tiến trình chứa tất cả các thông tin mà hệ điều hành phải theo dõi về ngữ cảnh thực thi của một chương trình. Trên Linux, các thuộc tính của tiến trình được chia thành 3 nhóm:

- **Định danh (identity):** PID, quyền của người dùng…
- **Môi trường (environment):** các tham số dòng lệnh và biến môi trường, được kế thừa từ tiến trình cha
- **Ngữ cảnh (context):** trạng thái đang chạy, thay đổi liên tục, như thông tin định thời, danh sách file đang mở, bộ nhớ ảo

## Định thời trên Linux

- Định thời không chỉ là việc chạy và tạm dừng các tiến trình, mà còn bao gồm việc thực thi nhiều tác vụ trong nhân
- Các tác vụ trong nhân gồm các tác vụ được yêu cầu bởi tiến trình đang chạy và các tác vụ nội tại của trình điều khiển thiết bị
- Phiên bản 2.5 giới thiệu bộ định thời **O(1)**, dựa trên độ ưu tiên và trưng dụng. O(1) nghĩa là thời gian chọn tiến trình không phụ thuộc vào số lượng tiến trình
- Từ phiên bản 2.6.23, Linux sử dụng **Completely Fair Scheduler (CFS)**: tiến trình nào được chạy ít thời gian CPU nhất thì chạy tiếp theo

> [!note] Cập nhật ngoài slide
> Từ phiên bản 6.6 (năm 2023), nhân Linux thay CFS bằng bộ định thời EEVDF, vẫn dựa trên ý tưởng chia đều CPU.

![[ch09-do-uu-tien.svg|Thang độ ưu tiên của Linux từ 0 đến 139, số nhỏ chạy trước; của Windows từ 0 đến 31, số lớn chạy trước]]

## Giao tiếp liên tiến trình trên Linux

- Tương tự UNIX, Linux thông báo cho các tiến trình có một sự kiện xảy ra thông qua các **signal**
- Số lượng signal là giới hạn và chúng không chứa thông tin
- Signal có thể được tạo ra bởi tiến trình hoặc nhân. Tuy nhiên, nhân không dùng signal để giao tiếp với tiến trình đang chạy ở kernel mode, mà dùng các trạng thái định thời và cấu trúc `wait_queue`

**Chuyển dữ liệu giữa các tiến trình:**

- **Pipe:** cho phép tiến trình con kế thừa một kênh giao tiếp từ tiến trình cha của nó. Dữ liệu ghi ở một đầu của pipe có thể đọc ở đầu còn lại
- **Network:** UNIX cung cấp một tập các công cụ mạng để gửi dữ liệu đến các tiến trình cục bộ **hoặc** từ xa
- **Shared memory:** cho phép giao tiếp dữ liệu một cách nhanh chóng. Dữ liệu được ghi bởi một tiến trình vào vùng nhớ chia sẻ có thể được đọc ngay lập tức bởi một tiến trình khác, nếu nó đã ánh xạ vùng nhớ đó vào không gian nhớ của nó. Để đạt được tính đồng bộ, shared memory cần được dùng kết hợp với các phương thức giao tiếp khác

Ví dụ chạy được ở [[Hệ điều hành/Thực hành/TH3 - Biên dịch, tiến trình và tiểu trình|TH3]].

## Quản lý bộ nhớ trên Linux

Gồm 2 thành phần:

- Cấp phát và giải phóng bộ nhớ vật lý: trang, nhóm các trang và các khối RAM
- Xử lý bộ nhớ ảo: ánh xạ bộ nhớ vào không gian địa chỉ của các tiến trình đang chạy

### Bộ nhớ vật lý

Tùy thuộc vào đặc điểm phần cứng, Linux chia bộ nhớ thành 4 vùng (zone): `ZONE_DMA`, `ZONE_DMA32`, `ZONE_NORMAL` và `ZONE_HIGHMEM`.

Mỗi vùng có một **page allocator** riêng, chịu trách nhiệm cấp phát và giải phóng tất cả các trang vật lý, cũng như cấp phát một dãy các trang vật lý liên tiếp khi được yêu cầu. Page allocator dùng **hệ thống buddy**:

- Vùng trống kích thước lớn được chia đôi để đáp ứng các yêu cầu cấp phát nhỏ. Hai nửa là "bạn" (buddy) của nhau
- Nếu hai buddy đều trống, chúng được kết hợp lại thành một vùng lớn hơn

![[ch09-buddy.svg|Khối 256 KB được chia đôi liên tiếp tới khối 32 KB để phục vụ yêu cầu 21 KB]]

### Bộ nhớ ảo

Hệ thống bộ nhớ ảo của Linux duy trì không gian địa chỉ cho mỗi tiến trình. Nó tạo các trang ảo theo yêu cầu, quản lý việc nạp các trang từ đĩa và đưa chúng trở về đĩa khi cần. Không gian địa chỉ của một tiến trình có hai góc nhìn:

- **Logical view:** cách bố trí không gian địa chỉ. Không gian địa chỉ gồm một tập các vùng nhớ không chồng lấn nhau, mỗi vùng là một tập các trang liên tục
- **Physical view:** được lưu trong bảng trang của tiến trình và được quản lý bởi một tập các routine

Nhân tạo một không gian địa chỉ ảo **mới** trong hai trường hợp:

- **Khi thực thi một chương trình mới bằng `exec()`:** tiến trình được cung cấp một không gian địa chỉ mới, hoàn toàn trống. Routine nạp chương trình sẽ lấp đầy (populate) không gian này bằng các vùng nhớ ảo
- **Khi tạo một tiến trình mới bằng `fork()`:** tạo ra một bản sao đầy đủ của không gian địa chỉ ảo của tiến trình hiện tại
	- Nhân sao chép các thông tin cấu trúc bộ nhớ ảo của cha, sau đó tạo ra một tập các bảng trang cho con
	- Các bảng trang của cha được sao chép trực tiếp cho con
	- Kết thúc `fork()`, cha và con cùng chia sẻ các trang vật lý. Khi một bên **ghi** vào trang nào thì trang đó mới được chép riêng, gọi là **copy-on-write**

### Hoán vị và phân trang

Hệ thống bộ nhớ ảo cần đưa các trang ra đĩa khi cần thêm bộ nhớ vật lý cho một tác vụ nào đó. Hệ thống phân trang được chia thành 2 phần:

- **Pageout policy:** quyết định trang nào sẽ được ghi ra đĩa và khi nào thực hiện
- **Paging mechanism:** thực hiện việc di chuyển, và đem dữ liệu trang trở lại bộ nhớ vật lý khi cần
	- Trang có thể được đưa đến thiết bị khác, phân vùng khác hoặc tập tin
	- Sử dụng giải thuật **next-fit** để cố gắng ghi các trang vào những khối đĩa liên tục

### Liên kết động

Linux cài đặt [[Chương 7 - Quản lý bộ nhớ#Dynamic linking|cơ chế liên kết động]] ở user mode thông qua một thư viện liên kết đặc biệt:

1. Mỗi chương trình có sử dụng liên kết động chứa một hàm liên kết tĩnh nhỏ, được gọi khi chương trình bắt đầu chạy
2. Hàm này ánh xạ thư viện liên kết vào bộ nhớ
3. Thư viện liên kết xác định các thư viện động mà chương trình yêu cầu, cũng như các biến và hàm mà nó cần
4. Thư viện liên kết ánh xạ các thư viện động này vào phần giữa của bộ nhớ ảo và giải quyết các tham chiếu đến chúng

# Hệ điều hành Windows

## Lịch sử phát triển

- Microsoft bắt đầu phát triển Windows NT từ 1988. Ban đầu hệ điều hành này dự định dùng các hàm (API) của OS/2, sau đó chuyển sang Win32 API vì Windows 3.0 được dùng phổ biến
- Nhiều phiên bản Windows được phát hành rộng rãi. Windows XP là một trong những phiên bản thành công nhất

## Nguyên tắc thiết kế

- **Bảo mật:** nhiều lớp, sử dụng access control list (danh sách quyền truy cập), data execution prevention (DEP, chặn thực thi mã trong vùng dữ liệu), mã hóa hệ thống tập tin, chữ ký số
- **Đáng tin cậy:** sử dụng cơ chế bảo vệ phần cứng đối với bộ nhớ ảo và bảo vệ phần mềm với các tài nguyên của hệ điều hành
- **Dễ mở rộng:** được xây dựng theo kiến trúc phân tầng, các phần gọi nhau qua remote procedure call (RPC) và advanced local procedure call (ALPC)
- **Hiệu năng cao:**
	- Các thành phần của hệ điều hành giao tiếp với nhau thông qua hệ thống truyền thông điệp hiệu năng cao
	- Có cơ chế **trưng dụng**: tiểu trình có độ ưu tiên thấp có thể bị ngắt, cho phép hệ điều hành đáp ứng nhanh với các sự kiện bên ngoài
	- Được thiết kế theo cơ chế **đa xử lý đối xứng**
- **Khả năng tương thích cao:** các ứng dụng được xây dựng theo tiêu chuẩn IEEE 1003.1 (POSIX) có thể được biên dịch để chạy mà không cần thay đổi mã nguồn
- **Di động (portable):** chạy được trên nhiều kiến trúc khác nhau mà không cần thay đổi nhiều
- **Hỗ trợ quốc tế:** nhiều ngôn ngữ khác nhau
- **Sử dụng năng lượng hiệu quả**
- **Hỗ trợ nhiều thiết bị**

## Kiến trúc Windows 10

Hệ thống phân lớp, gồm nhiều module hoạt động ở nhiều cấp quyền khác nhau:

- **Kernel mode:** hardware abstraction layer (HAL), nhân, các tác vụ điều hành (executive)
- **User mode:** tập hợp các hệ thống con (subsystem)
	- Các hệ thống con môi trường mô phỏng các hệ điều hành khác nhau
	- Các hệ thống con bảo vệ cung cấp các chức năng bảo mật

## Các thành phần hệ thống Windows 10

- **Nhân (kernel):** định thời tiểu trình, chuyển ngữ cảnh, đồng bộ tiểu trình, xử lý ngắt và ngoại lệ, chuyển đổi giữa user mode và kernel mode thông qua system call. Phần lớn được cài đặt bằng C, một số ít sử dụng hợp ngữ
- **Hyper-V hypervisor:** cung cấp chức năng ảo hóa
- **HAL (hardware abstraction layer):** che giấu sự khác biệt về phần cứng. Cung cấp giao diện phần cứng ảo cho bộ định thời của nhân, các tác vụ điều hành và trình điều khiển thiết bị
- **Nhân bảo mật (secure kernel):**
	- Là môi trường kernel mode cho các ứng dụng **Trustlet** (ứng dụng cài đặt theo mô hình bảo mật của Windows)
	- Hỗ trợ truy xuất đến các khóa bí mật phần cứng, trusted platform module (TPM)
- **Các tác vụ điều hành (executive):** tập hợp các dịch vụ mà các hệ thống con môi trường sử dụng, tổ chức theo nguyên tắc hướng đối tượng:
	- Quản lý bộ nhớ ảo, tiến trình, I/O, năng lượng
	- Cơ chế plug and play
	- Registry
	- Local procedure call facility

## Quản lý tiến trình và tiểu trình

- Mỗi tiến trình có một không gian địa chỉ ảo riêng, các thông tin về hoạt động của tiến trình và một affinity với một hoặc nhiều bộ xử lý (xem [[Chương 4 - Định thời CPU#Processor affinity|processor affinity]])
- Tiểu trình là đơn vị thực thi được định thời bởi nhân. Mỗi tiểu trình có trạng thái riêng, bao gồm độ ưu tiên, processor affinity và các thông tin thống kê (accounting)
- Có **8 trạng thái** tiểu trình: initializing, ready, deferred-ready, standby, running, waiting, transition và terminated
- Mỗi tiểu trình có hai chế độ thực thi: user mode và kernel mode. Mỗi chế độ sử dụng một stack riêng. Việc chuyển đổi giữa các stack và thay đổi chế độ CPU được thực hiện bởi nhân

## Định thời trên Windows

- Bộ định thời sử dụng **32 độ ưu tiên** để xác định thứ tự thực thi của các tiểu trình, chia thành 2 lớp:
	- Lớp **real-time:** độ ưu tiên từ 16 đến 31
	- Lớp **variable:** độ ưu tiên từ 0 đến 15. Riêng mức 0 dành cho tiểu trình quản lý bộ nhớ của hệ thống
- Đặc điểm của định thời theo độ ưu tiên trên Windows 10:
	- Có xu hướng đem lại thời gian đáp ứng nhanh cho các tiểu trình tương tác đang sử dụng chuột và cửa sổ
	- Cho phép các tiểu trình hướng I/O giữ cho thiết bị I/O **luôn bận**
- Định thời có thể diễn ra khi tiểu trình chuyển sang trạng thái ready hoặc waiting, khi tiểu trình kết thúc, hoặc khi ứng dụng thay đổi độ ưu tiên hoặc processor affinity
- Các tiểu trình real-time được ưu tiên sử dụng CPU, nhưng Windows 10 **không đảm bảo** một tiểu trình real-time sẽ được thực thi trong một khoảng thời gian giới hạn cho trước. Đây là **soft real-time**

## Quản lý bộ nhớ ảo

- Thành phần quản lý bộ nhớ ảo làm việc với kích thước trang bất kỳ, miễn là phần cứng có hỗ trợ kích thước đó
- Cấp phát vùng nhớ gồm 2 bước:
	1. **Dự trữ (reserve)** một phần không gian địa chỉ của tiến trình
	2. **Cấp phát (commit)** bằng cách gán cho phần đó chỗ chứa thật, trong bộ nhớ vật lý hoặc trong các tập tin paging
- Mỗi trang có thể ở một trong **sáu** trạng thái:

| Trạng thái   | Ý nghĩa                                                          |
| ------------ | ---------------------------------------------------------------- |
| **Valid**    | Đang được một tiến trình sử dụng                                 |
| **Free**     | Không được dùng, nội dung cũ vẫn còn                             |
| **Zeroed**   | Trống và đã được ghi đầy số 0, dùng được ngay                    |
| **Standby**  | Vừa bị lấy khỏi tiến trình, vẫn còn bản sao trên đĩa, lấy lại được ngay |
| **Modified** | Đã bị ghi nhưng chưa được chép ra đĩa                            |
| **Bad**      | Phần cứng báo lỗi, không dùng được                               |

**Chuyển đổi địa chỉ ảo** trên hệ thống 32 bit:

- Mỗi tiến trình có một **page directory** chứa 1024 mục (page directory entry, PDE), mỗi mục 4 byte
- Mỗi PDE trỏ đến một **bảng trang**, mỗi bảng trang chứa 1024 mục (page table entry, PTE), mỗi mục 4 byte
- Mỗi PTE trỏ đến một khung trang kích thước 4 KB trong bộ nhớ vật lý
- Địa chỉ 32 bit vì thế được chia thành 10 bit PDE, 10 bit PTE và 12 bit độ dời

![[Pasted image 20250602153645.png|Địa chỉ 32 bit gồm ba phần: PDE, PTE và page offset]]

Khi bật **PAE** (physical address extension), mỗi mục dài 8 byte nên mỗi bảng chỉ còn 512 mục, và có thêm một cấp page directory pointer table:

![[Pasted image 20250602153018.png|Cấu trúc bảng trang ba cấp khi có PAE: bốn con trỏ, mỗi bảng có 512 mục, trang 4 KB]]

## Các thành phần khác của executive

**Quản lý plug and play (PnP)**

- Ghi nhận và đáp ứng khi có các thay đổi về phần cứng
- Khi thiết bị mới được thêm vào, PnP manager nạp các trình điều khiển tương ứng với thiết bị đó
- Theo dõi các tài nguyên được sử dụng bởi từng thiết bị

**Local procedure call facility (LPC)**

- Phương thức giao tiếp giữa hai tiến trình trong cùng một máy tính, xây dựng theo mô hình client – server
- Khi một kênh LPC được tạo ra, một trong 3 kỹ thuật chuyển thông điệp phải được khai báo:
	- **Loại 1:** dành cho các thông điệp ngắn, tối đa 256 byte, chuyển qua hàng đợi thông điệp
	- **Loại 2:** sử dụng một vùng nhớ chia sẻ, không cần sao chép các thông điệp lớn mà chỉ cần trỏ đến vùng nhớ đó
	- **Loại 3:** gọi là quick LPC, được sử dụng bởi thành phần giao diện đồ họa của hệ thống con Win32

**Registry**

- Là cơ sở dữ liệu chứa các thông tin cấu hình, được chia thành các khu vực riêng gọi là **hive**
- Các thông tin hệ thống, thiết lập của người dùng, thông tin của phần mềm, các tùy chọn bảo mật và khởi động được lưu trong các hive riêng biệt
- Windows tạo ra các điểm phục hồi hệ thống (system restore point) trước khi thực hiện các thay đổi trên registry, để phục hồi lại phiên bản trước đó nếu có sự cố xảy ra

# Câu hỏi ôn tập

> [!question]- Sáu câu trắc nghiệm có đáp án
> ![[Pasted image 20250527153952.png|Mỗi bản phân phối Linux gồm hệ thống Linux cơ bản, hệ thống cài đặt, công cụ quản lý và gói công cụ UNIX phổ biến]]
> ![[Pasted image 20250527154024.png|Phát biểu sai: Linux là hệ điều hành có thu phí dựa trên UNIX]]
> ![[Pasted image 20250527155443.png|Module nhân là các phần mã của nhân có thể biên dịch, nạp và gỡ độc lập]]
> ![[Pasted image 20250527155715.png|Hệ thống Linux bao gồm ba thành phần chính]]
> ![[Pasted image 20250527163244.png|Linux thông báo sự kiện cho tiến trình qua signal]]
> ![[Pasted image 20250527163300.png|Nhân Linux tạo không gian địa chỉ mới khi một tiến trình gọi exec]]

---

**Ôn tập:** [[Hệ điều hành/Ôn tập/index|Trang ôn tập]] · [[Hệ điều hành/Đề thi/index|Đề thi các năm]]

← [[Chương 8 - Bộ nhớ ảo]] · [[Hệ điều hành/index|Mục lục]]

**Chúc bạn 10 điểm!**
