---
title: Ôn nhanh Chương 2
description: Tóm tắt bảy thành phần của hệ điều hành, các dịch vụ và lời gọi hệ thống.
aliases:
  - Hệ điều hành/Summarization/Chương 2/index
  - Hệ điều hành/Common Errors/Chương 2 - Common Errors
---
Bản tóm tắt để xem lại trước giờ thi. Phần giải thích đầy đủ ở [[Chương 2 - Cấu trúc hệ điều hành]].

# Các thành phần của hệ điều hành

Đề thi hay hỏi "… là chức năng của thành phần nào?", nên cần nhớ từng việc thuộc về đâu.

| Thành phần                        | Nhiệm vụ chính                                                                                                                                        |
| --------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Quản lý tiến trình**            | Tạo và hủy, tạm dừng và thực thi tiếp tiến trình. Cung cấp cơ chế đồng bộ, giao tiếp giữa các tiến trình, khống chế tắc nghẽn                          |
| **Quản lý bộ nhớ chính**          | Theo dõi vùng nhớ đã cấp phát. Quyết định nạp chương trình nào khi có vùng nhớ trống. Cấp phát và thu hồi vùng nhớ                                    |
| **Quản lý file**                  | Tạo, xóa, xử lý file và thư mục. **Ánh xạ** file/thư mục vào thiết bị thứ cấp. Sao lưu và phục hồi dữ liệu                                              |
| **Quản lý hệ thống I/O**          | Che giấu sự khác biệt của các thiết bị. Buffering, caching, spooling. Cung cấp **giao diện chung** đến các trình điều khiển thiết bị                   |
| **Quản lý lưu trữ thứ cấp**       | Quản lý không gian trống trên đĩa, **cấp phát không gian lưu trữ**, định thời cho đĩa                                                                 |
| **Hệ thống bảo vệ**               | Kiểm soát đăng nhập/đăng xuất. Bảo đảm user và tiến trình chỉ dùng tài nguyên dành cho nó. Phân định truy cập hợp pháp và bất hợp pháp                 |
| **Hệ thống thông dịch lệnh**      | Giao diện chủ yếu giữa người dùng và hệ điều hành: nhận lệnh quản lý tiến trình, I/O, bộ nhớ, file                                                     |

Để hoàn thành công việc, một tiến trình cần: CPU, bộ nhớ, file, thiết bị I/O.

# Các dịch vụ hệ điều hành cung cấp

- Thực thi chương trình
- Thực hiện các thao tác I/O theo yêu cầu của chương trình
- Các thao tác trên hệ thống file
- Trao đổi thông tin giữa các tiến trình qua message passing hoặc shared memory
- Phát hiện lỗi
	- Trong CPU, bộ nhớ, các thiết bị I/O
	- Do chương trình: chia cho 0, truy cập đến địa chỉ bộ nhớ không cho phép
- Các dịch vụ giúp tăng hiệu suất hệ thống:
	- **Cấp phát tài nguyên:** CPU, bộ nhớ chính, ổ đĩa
	- **Kế toán (accounting):** lưu vết user để tính phí hoặc đơn giản để thống kê
- **Bảo vệ (protection):** hai tiến trình khác nhau không được ảnh hưởng nhau, kiểm soát các truy xuất tài nguyên của hệ thống
- **An ninh (security):** chỉ các user được phép mới truy cập được tài nguyên của hệ thống

# Lời gọi hệ thống

- Là giao diện (interface) giữa **tiến trình** và hệ điều hành
- Thông thường ở dạng thư viện nhị phân hoặc giống như các lệnh hợp ngữ
- Trong các ngôn ngữ cấp cao, chương trình thường gọi qua API của thư viện lập trình, thư viện này gọi tiếp lời gọi hệ thống
- **Ba phương pháp truyền tham số:**
	- Qua thanh ghi
	- Qua một vùng nhớ, địa chỉ của vùng nhớ được gửi đến hệ điều hành qua thanh ghi
	- Qua stack

> [!warning] Dễ nhầm
> - "Cấp phát không gian lưu trữ" thuộc về quản lý **lưu trữ thứ cấp**, không phải bộ nhớ chính
> - Lời gọi hệ thống nối hệ điều hành với **tiến trình**, không phải với người dùng

---

← [[Ôn nhanh Chương 1]] · [[Hệ điều hành/Ôn tập/Flashcards/Chương 2|Flashcards Chương 2]] · [[Hệ điều hành/Ôn tập/index|Trang ôn tập]] · [[Ôn nhanh Chương 3]] →
