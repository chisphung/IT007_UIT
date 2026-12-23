---
title: TH1 - Shell và các lệnh Linux cơ bản
description: Các lệnh Linux hay dùng, đường dẫn, tạo và sửa file, phân quyền với chmod và quản lý người dùng.
aliases:
  - Hệ điều hành/Thực hành/TH1 - Shell and Commands structure on Linux
share_link: https://share.note.sx/wpjsf2kp#6+dl0+lbHe5YXfpXlrSNP+wiO5yBc8MKd55QDnQ1Ra8
share_updated: 2025-04-28T19:37:57+07:00
---
> [!abstract] Sau bài này bạn làm được
> - Di chuyển giữa các thư mục, tạo, xem, sửa, xóa file bằng dòng lệnh
> - Đọc và đặt quyền của file bằng `chmod`
> - Tạo người dùng mới

> [!info] Shell
> Là chương trình nhận lệnh người dùng gõ vào, nhờ hệ điều hành thực hiện, rồi in kết quả ra màn hình. Shell hay gặp nhất trên Linux là `bash`.

# Lệnh cơ bản

| Lệnh          | Công dụng                                                          |
| ------------- | ------------------------------------------------------------------ |
| `pwd`         | In ra thư mục hiện tại                                             |
| `ls`          | Liệt kê file và thư mục trong thư mục hiện tại                     |
| `ls -l`       | Liệt kê kèm thuộc tính: quyền, chủ sở hữu, kích thước, ngày sửa    |
| `echo $SHELL` | In ra shell mặc định của người dùng                                |
| `man ls`      | Mở hướng dẫn của lệnh `ls`, nhấn `q` để thoát                      |

Có thể ghép nhiều tùy chọn. Ví dụ `ls -laht /etc`:

- `l`: liệt kê chi tiết
- `a`: cả file ẩn (tên bắt đầu bằng dấu chấm)
- `h`: kích thước dễ đọc (KB, MB)
- `t`: sắp xếp theo thời gian sửa, mới nhất ở trên

# Đường dẫn trong Linux

| Ký hiệu | Ý nghĩa                                               |
| ------- | ----------------------------------------------------- |
| `/`     | Thư mục gốc (root directory)                          |
| `~`     | Thư mục chủ (home) của người dùng, ví dụ `/home/user` |
| `.`     | Thư mục hiện tại                                      |
| `..`    | Thư mục cha                                           |

- **Đường dẫn tuyệt đối:** tính từ thư mục gốc, bắt đầu bằng `/`. Ví dụ `/home/user/LAB1/a.txt`
- **Đường dẫn tương đối:** tính từ thư mục hiện tại. Ví dụ `LAB1/a.txt` hoặc `../a.txt`

Lệnh `cd` dùng để di chuyển:

```sh
cd ~        # về thư mục chủ
cd ..       # lên thư mục cha
cd /etc     # đến một đường dẫn tuyệt đối
cd -        # quay lại thư mục vừa rời khỏi
```

# Tạo và sửa file

- `touch a.txt`: tạo file rỗng. Nếu file đã có thì chỉ cập nhật thời gian sửa
- `nano a.txt`: trình soạn thảo đơn giản. Các phím tắt hiện ở cuối màn hình, trong đó `^` nghĩa là phím Ctrl. Ví dụ `^O` để lưu, `^X` để thoát
- `vi a.txt`: trình soạn thảo có nhiều chế độ
	- Nhấn `i` để bắt đầu nhập chữ, nhấn `Esc` để trở về chế độ lệnh
	- `:wq` để lưu và thoát, `:q` để thoát, `:q!` để thoát mà không lưu
	- `/chuỗi` để nhảy đến chuỗi cần tìm, nhấn `n` để đến chỗ tiếp theo

# Làm việc với file và thư mục

| Lệnh             | Công dụng                                                                       |
| ---------------- | ------------------------------------------------------------------------------- |
| `mkdir LAB1`     | Tạo thư mục                                                                     |
| `mkdir -p a/b/c` | Tạo luôn các thư mục cha còn thiếu, không báo lỗi nếu thư mục đã có             |
| `mkdir -m 777 d` | Tạo thư mục với quyền 777                                                       |
| `cp nguồn đích`  | Chép file, thêm `-r` để chép cả thư mục                                         |
| `mv nguồn đích`  | Di chuyển hoặc đổi tên                                                          |
| `rm a.txt`       | Xóa file, thêm `-r` để xóa thư mục và mọi thứ bên trong                         |
| `cat a.txt`      | In nội dung file ra màn hình                                                    |
| `echo chữ`       | In chữ ra màn hình                                                              |

> [!warning] `rm` không có thùng rác
> File xóa bằng `rm` không khôi phục lại được. Hãy kiểm tra kỹ đường dẫn, nhất là khi dùng `rm -r`.

**Ghi kết quả vào file** (chi tiết ở [[TH2 - Lập trình shell script#Chuyển hướng vào ra|TH2]]):

```sh
echo "dong 1" > a.txt     # ghi mới, nội dung cũ bị mất
echo "dong 2" >> a.txt    # ghi nối vào cuối file
cat a.txt > b.txt         # chép nội dung a.txt sang b.txt
cat a.txt >> b.txt        # nối nội dung a.txt vào cuối b.txt
```

# Phân quyền với chmod

Mỗi file có quyền cho ba nhóm: **u** (user, chủ sở hữu), **g** (group, cùng nhóm), **o** (others, những người khác). Có ba quyền, mỗi quyền ứng với một số:

| Quyền       | Chữ | Số  |
| ----------- | --- | --- |
| Đọc         | `r` | 4   |
| Ghi         | `w` | 2   |
| Thực thi    | `x` | 1   |

Cộng các số lại để có quyền của một nhóm. Ví dụ **`chmod 755 file`**:

| Nhóm             | Số  | Cách tính | Quyền |
| ---------------- | --- | --------- | ----- |
| Chủ sở hữu (`u`) | 7   | 4 + 2 + 1 | `rwx` |
| Cùng nhóm (`g`)  | 5   | 4 + 0 + 1 | `r-x` |
| Người khác (`o`) | 5   | 4 + 0 + 1 | `r-x` |

Cũng có thể viết bằng chữ, trong đó `a` (all) là cả ba nhóm:

```sh
chmod a+r file         # thêm quyền đọc cho tất cả
chmod a+x file         # thêm quyền thực thi cho tất cả
chmod a+rwx file       # thêm mọi quyền cho tất cả
chmod u=rwx,go= file   # chủ sở hữu có mọi quyền, group và others không có quyền nào
chmod 777 file         # tất cả người dùng có mọi quyền
```

> [!tip]
> Hạn chế dùng 777 vì ai cũng sửa được file. File script thường chỉ cần 755, file văn bản chỉ cần 644.

# Quản lý người dùng

Các lệnh này cần quyền quản trị, nên thêm `sudo` ở trước.

| Lệnh                      | Công dụng                                                                      |
| ------------------------- | ------------------------------------------------------------------------------ |
| `useradd -m tên`          | Thêm người dùng. Tùy chọn `-m` để chắc chắn người dùng mới có thư mục home     |
| `adduser tên`             | Cách dễ hơn trên Ubuntu, Debian: hỏi từng thông tin và tự tạo thư mục home     |
| `passwd tên`              | Đặt mật khẩu                                                                   |
| `usermod tùy-chọn tên`    | Thay đổi thông tin người dùng                                                  |
| `userdel tên`             | Xóa người dùng, thêm `-r` để xóa luôn thư mục home                             |

**Ví dụ:** tạo ba người dùng `user1`, `user2`, `user3`.

```sh
sudo useradd -m user1
sudo passwd user1
```

Lặp lại hai lệnh trên cho `user2` và `user3`, rồi kiểm tra bằng `ls /home`.

---

[[Hệ điều hành/Thực hành/index|Các bài thực hành]] · [[TH2 - Lập trình shell script]] →
