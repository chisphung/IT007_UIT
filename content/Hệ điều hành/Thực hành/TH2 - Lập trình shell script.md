---
title: TH2 - Lập trình shell script
description: Viết và chạy shell script, biến, chuyển hướng vào ra, pipe, tham số, lệnh test và các cấu trúc if, for, while, until, case.
aliases:
  - Hệ điều hành/Thực hành/TH2 - Executing a file in linux
---
> [!abstract] Sau bài này bạn làm được
> - Viết một script và cấp quyền để chạy nó
> - Nối nhiều lệnh với nhau bằng pipe và chuyển hướng
> - Dùng biến, tham số, điều kiện và vòng lặp trong shell

# Sử dụng shell như ngôn ngữ lập trình

Có hai cách dùng: gõ trực tiếp từ **dòng lệnh**, hoặc viết sẵn thành **script**.

## Điều khiển shell bằng dòng lệnh

Gõ đoạn sau vào shell thì vẫn được. Shell đợi cho đến khi người dùng nhập xong cả câu lệnh rồi mới thực hiện:

```sh
for file in *
do
if grep -l 'main()' "$file"
then
more "$file"
fi
done
```

Bất tiện: khi nhấn phím mũi tên lên để xem lại lệnh cũ, cả đoạn bị dồn thành một dòng khó sửa:

```sh
for file in *; do if grep -l 'main()' "$file"; then more "$file"; fi; done
```

Vì vậy nên viết thành script.

## Điều khiển shell bằng script

```sh
#!/bin/sh
# first.sh
# Tìm trong thư mục hiện hành các file chứa chuỗi main().
# Nội dung của file sẽ được hiển thị ra màn hình nếu tìm thấy.
for file in *
do
    if grep -l 'main()' "$file"
    then
        more "$file"
    fi
done
```

- Dòng đầu tiên `#!/bin/sh` cho biết dùng chương trình nào để chạy script, ở đây là `sh` nằm trong thư mục `/bin`. Hai ký tự `#!` phải nằm ngay đầu file, không có khoảng trắng trước dấu `!`
- Các dòng khác bắt đầu bằng `#` là chú thích
- `grep -l` (chữ L thường) in ra **tên file** có chứa chuỗi cần tìm

## Thực thi script

**Cách 1:** cấp quyền thực thi rồi gọi tên file. Dấu `./` nghĩa là file nằm trong thư mục hiện tại.

```sh
chmod +x first.sh
./first.sh
```

**Cách 2:** gọi trình shell với tên file script làm đối số, không cần quyền thực thi.

```sh
/bin/sh first.sh
```

# Biến

Gán bằng dấu `=`, lấy giá trị bằng dấu `$`:

```sh
xinchao=Hello
echo $xinchao
xinchao="Xin chao cac ban"
echo $xinchao
xinchao=12+1
echo $xinchao
```

```text
Hello
Xin chao cac ban
12+1
```

> [!warning] Lưu ý
> - **Hai bên** dấu `=` không được có khoảng trắng
> - Nếu giá trị có khoảng trắng, cần bọc bằng dấu `" "`
> - Kiểu dữ liệu mặc định là chuỗi, nên `12+1` không được tính thành 13. Muốn tính toán thì viết `$((12+1))`

**Đọc dữ liệu nhập vào** bằng lệnh `read`:

```sh
read yourname
echo "Hello $yourname"
```

Nhập `XYZ` thì in ra `Hello XYZ`.

# Các ký tự đặc biệt

## Chuyển hướng vào ra

Mỗi lệnh có ba luồng: **stdin** (đầu vào, số 0), **stdout** (đầu ra, số 1) và **stderr** (thông báo lỗi, số 2). Bình thường cả ba nối với bàn phím và màn hình.

![[th2-chuyen-huong-pipe.svg|Dấu lớn hơn ghi đầu ra vào file, dấu nhỏ hơn lấy đầu vào từ file, dấu gạch đứng nối đầu ra của lệnh trước vào lệnh sau]]

| Ký hiệu   | Ý nghĩa                                                                 |
| --------- | ----------------------------------------------------------------------- |
| `> file`  | Ghi đầu ra vào file, nội dung cũ bị mất                                 |
| `>> file` | Ghi nối đầu ra vào cuối file                                            |
| `< file`  | Lấy đầu vào từ file                                                     |
| `<< word` | Lấy đầu vào là các dòng gõ ngay sau đó, đến khi gặp dòng chỉ có `word`  |
| `2> file` | Ghi thông báo lỗi vào file                                              |
| `2>> file`| Ghi nối thông báo lỗi vào cuối file                                     |

```sh
date > login.time     # ghi kết quả của date vào file login.time
cat < login.time      # cat đọc từ file login.time
```

## Ký tự kiểm soát lệnh

- **`&` (ampersand):** chạy lệnh ở background, tức là không chiếm dòng lệnh
- **`;` (semicolon):** phân cách các lệnh chạy lần lượt. Dùng thêm `( )` để gom kết quả của cả nhóm:

```sh
(date; who) > system.status
cat system.status
```

- **`` ` ` `` (backquotes):** thực hiện lệnh nằm bên trong trước, rồi đặt kết quả vào chỗ đó. Cách viết mới, dễ đọc hơn là `$( )`:

```sh
echo Logged in `date` > login.time
echo Logged in $(date) > login.time
```

- **`|` (pipe):** đầu ra của lệnh trước là đầu vào của lệnh sau. Ví dụ, đếm số người đang đăng nhập:

```sh
who | wc -l
```

- **`' '` và `" "` (quoting):** bọc chuỗi có khoảng trắng. Dấu nháy kép vẫn thay `$biến` bằng giá trị, dấu nháy đơn thì giữ nguyên
- **`\` (backslash):** loại bỏ ý nghĩa đặc biệt của ký tự ngay sau nó

```sh
myvar=Hi
echo "message: $myvar"
echo 'message: $myvar'
echo "message: \$myvar"
```

```text
message: Hi
message: $myvar
message: $myvar
```

# Biến môi trường và tham số

| Biến    | Ý nghĩa                                                                                                                |
| ------- | ---------------------------------------------------------------------------------------------------------------------- |
| `$HOME` | Thư mục chủ của người dùng                                                                                             |
| `$PATH` | Danh sách các thư mục mà shell tìm chương trình cần chạy                                                               |
| `$PS1`  | Dấu nhắc trên dòng lệnh, thường kết thúc bằng `$` với người dùng thường và `#` với root                                 |
| `$PS2`  | Dấu nhắc thứ cấp khi lệnh chưa nhập xong, thường là `>`                                                                |
| `$IFS`  | Internal Field Separator: các ký tự mà shell dùng để tách chuỗi, mặc định là khoảng trắng, Tab và xuống dòng           |
| `$0`    | Tên của script đang chạy                                                                                               |
| `$#`    | Số tham số truyền vào script                                                                                           |
| `$$`    | PID của script đang chạy. PID là duy nhất vào lúc thực thi, nên hay được dùng để đặt tên file tạm                      |
| `$1`, `$2`… | Tham số thứ nhất, thứ hai…                                                                                         |
| `"$@"`  | Tất cả tham số, giữ riêng từng tham số                                                                                 |
| `"$*"`  | Tất cả tham số, nối thành **một** chuỗi, ngăn cách bằng ký tự đầu tiên của `$IFS`                                      |

**Ví dụ về `$@` và `$*`:**

```sh
IFS=A
set foo bar bam     # đặt ba tham số $1, $2, $3
echo "$@"
echo "$*"
unset IFS
echo "$*"
echo $#
```

| Lệnh                         | Kết quả       | Vì sao                                              |
| ---------------------------- | ------------- | --------------------------------------------------- |
| `echo "$@"`                  | `foo bar bam` | Giữ riêng từng tham số                              |
| `echo "$*"`                  | `fooAbarAbam` | Nối các tham số bằng `IFS`, đang là `A`             |
| `echo "$*"` sau `unset IFS`  | `foo bar bam` | Nối bằng ký tự ngăn cách mặc định là khoảng trắng   |
| `echo $#`                    | `3`           | Có ba tham số                                       |

> [!warning]
> Khi gán giá trị thì **không** viết dấu `$`: viết `IFS=A`, không viết `$IFS=A`.

# Cấu trúc điều kiện

## Lệnh test hoặc [ ]

Hai cách viết sau giống nhau:

```sh
if test -f hello.c
then
    echo "Co file hello.c"
fi

if [ -f hello.c ]
then
    echo "Co file hello.c"
fi
```

> [!warning]
> Phải có khoảng trắng sau `[` và trước `]`, vì `[` thật ra là tên của một lệnh.

**So sánh chuỗi**

| Phép so sánh           | Đúng khi                     |
| ---------------------- | ---------------------------- |
| `"$a" = "$b"`          | Hai chuỗi bằng nhau          |
| `"$a" != "$b"`         | Hai chuỗi khác nhau          |
| `-n "$a"`              | Chuỗi không rỗng             |
| `-z "$a"`              | Chuỗi rỗng                   |

**So sánh số**

| Phép so sánh  | Đúng khi             | Viết tắt của      |
| ------------- | -------------------- | ----------------- |
| `a -eq b`     | a bằng b             | equal             |
| `a -ne b`     | a khác b             | not equal         |
| `a -gt b`     | a lớn hơn b          | greater than      |
| `a -ge b`     | a lớn hơn hoặc bằng b | greater or equal |
| `a -lt b`     | a nhỏ hơn b          | less than         |
| `a -le b`     | a nhỏ hơn hoặc bằng b | less or equal    |
| `! biểu-thức` | Biểu thức sai        | not               |

**Kiểm tra file**

| Cú pháp   | Đúng khi file                                          |
| --------- | ------------------------------------------------------ |
| `-e file` | Tồn tại (file hoặc thư mục)                            |
| `-f file` | Là một file thông thường                               |
| `-d file` | Là một thư mục                                         |
| `-s file` | Có kích thước lớn hơn 0                                |
| `-r file` | Đọc được                                               |
| `-w file` | Ghi được                                               |
| `-x file` | Thực thi được                                          |
| `-u file` | Có cờ set-user-ID (chạy với quyền của chủ sở hữu file) |
| `-g file` | Có cờ set-group-ID (chạy với quyền của nhóm)           |

```sh
if [ -r myfile.txt ]; then
    echo "Tap tin co the doc duoc"
else
    echo "Tap tin khong the doc"
fi
```

# Cấu trúc điều khiển

## Lệnh if và elif

`if` kiểm tra điều kiện đúng/sai để chọn lệnh thực thi. `elif` cho phép kiểm tra thêm nhiều điều kiện khác, để không coi mọi câu trả lời khác `yes` là `no`.

```sh
#!/bin/sh
# greeting.sh
echo "Bay gio la buoi sang phai khong? (yes/no)"
read timeofday

if [ "$timeofday" = "yes" ]; then
    echo "Chao buoi sang"
elif [ "$timeofday" = "no" ]; then
    echo "Chao buoi chieu"
else
    echo "Khong hieu '$timeofday', hay nhap yes hoac no"
    exit 1
fi
```

> [!warning] Vấn đề với biến rỗng
> Nếu người dùng chỉ nhấn Enter, `[ $timeofday = "yes" ]` trở thành `[ = "yes" ]` và shell báo lỗi. Vì vậy **luôn đặt biến trong dấu nháy kép**: `[ "$timeofday" = "yes" ]`.

## Lệnh for

Duyệt qua một danh sách giá trị xác định trước:

```sh
for foo in bar fud 13
do
    echo $foo
done
```

```text
bar
fud
13
```

Duyệt qua các file bắt đầu bằng `f` và có đuôi `.sh`:

```sh
for file in f*.sh
do
    echo "$file"
done
```

> [!tip]
> Viết `for file in $(ls f*.sh)` cũng chạy được, nhưng sẽ sai khi tên file có khoảng trắng. Viết `for file in f*.sh` thì luôn đúng.

## Lệnh while

Lặp lại khi điều kiện **còn đúng**, thích hợp khi không biết trước số lần lặp:

```sh
#!/bin/sh
# password.sh
echo "Nhap mat khau:"
read trythis
while [ "$trythis" != "secret" ]
do
    echo "Sai, moi nhap lai:"
    read trythis
done
echo "Dung roi"
```

## Lệnh until

Ngược với `while`: lặp lại **cho đến khi** điều kiện đúng.

```sh
i=1
until [ "$i" -gt 3 ]
do
    echo "Lan $i"
    i=$((i + 1))
done
```

```text
Lan 1
Lan 2
Lan 3
```

## Lệnh case

So một giá trị với nhiều mẫu, gọn hơn nhiều lệnh `elif` liên tiếp. Mỗi nhánh kết thúc bằng `;;`, mẫu `*` khớp với mọi giá trị còn lại:

```sh
#!/bin/sh
# answer.sh
read answer
case "$answer" in
    yes | y | Y) echo "Chao buoi sang" ;;
    n* | N*)     echo "Chao buoi chieu" ;;
    *)           echo "Khong hieu cau tra loi" ;;
esac
```

> [!tip] Ghi nhớ
> - Shell không yêu cầu thụt dòng nhưng nên canh lề để mã dễ đọc
> - Khi xử lý chuỗi nhập liệu, luôn nghĩ đến trường hợp biến rỗng
> - Có thể dùng `printf` thay cho `echo` nếu cần định dạng nâng cao

---

← [[TH1 - Shell và các lệnh Linux cơ bản]] · [[Hệ điều hành/Thực hành/index|Các bài thực hành]] · [[TH3 - Biên dịch, tiến trình và tiểu trình]] →
