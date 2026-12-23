---
title: Chương 3 - Tiến trình
description: Tiến trình là gì, các trạng thái, PCB, hàng đợi và bộ định thời, tạo tiến trình với fork và exec, giao tiếp giữa các tiến trình, tiểu trình.
aliases:
  - Hệ điều hành/Summarization/Chương 3/0 - Main
  - Hệ điều hành/Summarization/Chương 3/1 - Trạng thái tiến trình
  - Hệ điều hành/Summarization/Chương 3/2 - Tạo tiến trình
  - Hệ điều hành/Summarization/Chương 3/3 - Giao tiếp giữa các tiến trình
  - Hệ điều hành/Summarization/Chương 3/4 - Tiểu trình
---
> [!abstract] Chương này trả lời
> - Chương trình và tiến trình khác nhau thế nào?
> - Hệ điều hành ghi nhớ một tiến trình bằng cách nào?
> - `fork()` làm gì, và ba lệnh `fork()` liên tiếp tạo ra bao nhiêu tiến trình?
> - Tiểu trình khác tiến trình ở điểm nào?

# Khái niệm cơ bản

> [!info] Tiến trình (process)
> Là một chương trình đang thực thi.

- **Chương trình** là thực thể **bị động**, lưu trên ổ đĩa dưới dạng tập tin thực thi (executable file)
- **Tiến trình** là thực thể **chủ động**. Chương trình trở thành tiến trình khi tập tin thực thi được nạp vào bộ nhớ

![[Pasted image 20250408203556.png|So sánh chương trình nằm trên đĩa và tiến trình đang chạy trong bộ nhớ]]

Một tiến trình bao gồm:

- **Text section:** mã chương trình (program code)
- **Data section:** các biến toàn cục (global variables)
- **Program counter và các thanh ghi:** program counter (bộ đếm chương trình) giữ địa chỉ của lệnh kế tiếp
- **Heap section:** bộ nhớ cấp phát động, ví dụ bằng `malloc()`
- **Stack section:** dữ liệu tạm thời, gồm tham số của hàm, địa chỉ trả về, biến cục bộ

![[Pasted image 20250407230551.png|Bộ nhớ của tiến trình: stack ở trên lớn dần xuống, heap ở dưới lớn dần lên, dưới cùng là data và text]]

**Layout bộ nhớ của một chương trình C**

![[Pasted image 20250407230613.png|Chương trình C và vị trí của từng biến trong text, data, heap và stack]]

**Các bước nạp chương trình vào bộ nhớ**

1. Các file nguồn (.c, .h) đi qua **compiler/assembler**, thành những file đối tượng (object file)
2. Các object file đi qua **linker**, thành load module (tập tin thực thi)
3. Load module đi qua **loader**, thành **process image** nằm trong bộ nhớ chính

![[Pasted image 20250407230638.png|Từ mã nguồn qua compiler, linker, loader đến ảnh của tiến trình trong bộ nhớ]]

> [!important] Hay ra thi: các bước khởi tạo tiến trình
> 1. Cấp phát một định danh duy nhất (process ID, viết tắt là PID) cho tiến trình
> 2. Cấp phát không gian nhớ để nạp tiến trình
> 3. Khởi tạo khối dữ liệu PCB cho tiến trình
> 4. Thiết lập các mối liên hệ cần thiết (ví dụ: sắp xếp PCB vào hàng đợi định thời)

> [!note] Hệ điều hành thì sao?
> Khi bật máy, kernel được nạp vào bộ nhớ trước tiên. Kernel rồi mới tạo tiến trình đầu tiên. Trên Linux, đó là `init` (hoặc `systemd`) với PID bằng 1.

# Trạng thái tiến trình

- **new:** tiến trình vừa được tạo
- **ready:** tiến trình đã có đủ tài nguyên, chỉ cần CPU
- **running:** các lệnh của tiến trình đang được thực thi
- **waiting** (hay blocked): tiến trình đợi I/O hoàn tất hoặc đợi tín hiệu
- **terminated:** tiến trình đã kết thúc

![[Pasted image 20250407230903.png|Sơ đồ năm trạng thái và các mũi tên chuyển trạng thái]]

> [!warning] Không có đường đi thẳng từ waiting sang running
> I/O xong thì tiến trình về **ready** rồi mới chờ đến lượt chạy.

**Ví dụ 1.** Cho đoạn code như sau:

![[Pasted image 20250407233440.png|Chương trình test.c in một dòng bằng printf rồi thoát]]

- Biên dịch chương trình trong Linux: `gcc test.c -o test`
- Thực thi chương trình: `./test`
- Trong hệ thống sẽ có một tiến trình test được tạo ra, thực thi và kết thúc

Chuỗi trạng thái của tiến trình test (trường hợp tốt nhất): new → ready → running → waiting (do chờ I/O khi gọi `printf`) → ready → running → terminated.

**Ví dụ 2.** Cho đoạn chương trình có vòng lặp sau:

![[Pasted image 20250407233642.png|Chương trình có vòng lặp gọi printf nhiều lần]]
![[Pasted image 20250407233655.png|Chuỗi trạng thái tương ứng: mỗi lần in lại đi qua waiting, ready, running]]

# Process control block (PCB)

> [!info] PCB
> Là khối dữ liệu chứa thông tin của một tiến trình. Mỗi tiến trình trong hệ thống đều được cấp phát một PCB. Đây là một trong các cấu trúc dữ liệu quan trọng nhất của hệ điều hành.

PCB gồm:

- Định danh tiến trình (PID)
- Trạng thái tiến trình: new, ready, running…
- Bộ đếm chương trình (program counter)
- Các thanh ghi
- Thông tin định thời CPU: độ ưu tiên…
- Thông tin quản lý bộ nhớ
- Thông tin thống kê (accounting): lượng CPU đã dùng, thời gian sử dụng
- Thông tin trạng thái I/O: thiết bị, file đang mở

![[Pasted image 20250408204137.png|Bảng tiến trình trỏ tới các PCB và ý nghĩa của từng trường trong PCB]]
![[Pasted image 20250407234024.png|Các trường của một PCB]]

## Chuyển ngữ cảnh (context switch)

> [!info] Chuyển ngữ cảnh
> Là quá trình CPU chuyển từ tiến trình này đến tiến trình khác: **lưu** trạng thái của tiến trình cũ vào PCB của nó, rồi **nạp** trạng thái của tiến trình mới từ PCB của tiến trình mới.

![[Pasted image 20250407235132.png|CPU chuyển từ P0 sang P1 rồi quay lại: mỗi lần đều lưu vào PCB cũ và nạp từ PCB mới]]

Trong lúc chuyển ngữ cảnh, hệ thống không làm được việc gì cho người dùng, nên thời gian này là phí tổn.

# Định thời tiến trình

**Yêu cầu đối với hệ điều hành về quản lý tiến trình:**

- Hỗ trợ sự thực thi luân phiên giữa nhiều tiến trình, sao cho:
	- Hiệu suất sử dụng CPU tối đa
	- Thời gian đáp ứng tối thiểu
- Phân phối tài nguyên hệ thống hợp lý
- Tránh deadlock, trì hoãn vô hạn định
- Cung cấp cơ chế giao tiếp và đồng bộ hoạt động các tiến trình
- Cung cấp cơ chế hỗ trợ người dùng tạo/kết thúc tiến trình

**Tại sao phải định thời?**

- **Đa chương:** có vài tiến trình cùng ở trong bộ nhớ. Mục tiêu: tận dụng tối đa CPU
- **Chia thời gian (time-sharing):** người dùng tương tác với mỗi chương trình đang thực thi. Mục tiêu: giảm tối thiểu thời gian đáp ứng

![[Pasted image 20250407234540.png|Các PCB nối với nhau thành hàng đợi]]

## Các hàng đợi định thời

- **Job queue** (hàng đợi công việc): mọi tiến trình trong hệ thống
- **Ready queue** (hàng đợi sẵn sàng): các tiến trình trong bộ nhớ chính, chỉ chờ CPU
- **Device queue** (hàng đợi thiết bị): các tiến trình đang chờ một thiết bị I/O

![[Pasted image 20250407234647.png|Ready queue và các device queue, mỗi hàng đợi là một danh sách liên kết các PCB]]

**Lưu đồ hàng đợi của định thời tiến trình**

![[Pasted image 20250407234715.png|Tiến trình từ ready queue vào CPU, rồi quay lại vì hết quantum, chờ I/O, chờ tiến trình con hoặc chờ ngắt]]

## Bộ định thời

| Bộ định thời                                  | Chuyển trạng thái        | Chạy khi nào                                                                  |
| --------------------------------------------- | ------------------------ | ----------------------------------------------------------------------------- |
| Dài (long-term, job scheduler)                | new → ready              | Không thường xuyên, ví dụ khi một tiến trình kết thúc. Có thời gian để tính toán kỹ |
| Vừa (medium-term)                             | Đưa ra/vào bộ nhớ chính  | Khi hệ thống quá tải                                                          |
| Ngắn (short-term, CPU scheduler)              | ready → running          | Rất thường xuyên, khoảng 100 ms một lần, nên phải thật nhanh                  |

**Bộ định thời vừa** có trong một số hệ điều hành (như hệ thống time-sharing) để điều chỉnh mức độ đa chương của hệ thống:

- Chuyển tiến trình từ bộ nhớ sang đĩa (**swap out**)
- Chuyển tiến trình từ đĩa vào bộ nhớ (**swap in**)

Khi hệ thống quá tải, nó đưa một vài tiến trình ra ngoài trong vài giây, để các công việc nhỏ và nhanh kết thúc sớm.

![[Pasted image 20250407235049.png|Lưu đồ hàng đợi có thêm bộ định thời vừa: tiến trình bị swap out rồi được swap in trở lại]]

Các tiến trình có thể **hướng I/O** hoặc **hướng CPU**. Thời gian thực hiện của chúng khác nhau nên cần kết hợp hài hòa. Chi tiết về bộ định thời và các giải thuật ở [[Chương 4 - Định thời CPU]].

# Các tác vụ đối với tiến trình

Một tiến trình có thể tạo nhiều tiến trình mới thông qua một system call tạo tiến trình (ví dụ hàm `fork` trong UNIX). Ví dụ: khi người dùng đăng nhập hệ thống, một bộ thông dịch lệnh (shell) sẽ được tạo ra cho người dùng đó.

Tiến trình được tạo là **tiến trình con** của tiến trình tạo ra nó (**tiến trình cha**). Quan hệ cha – con tạo thành một cây tiến trình.

![[Pasted image 20250407235545.png|Cây tiến trình trong Linux: gốc là init với PID bằng 1, các nhánh là login, sshd, bash]]

## Tạo tiến trình

- **Tài nguyên:** tiến trình con nhận từ hệ điều hành hoặc từ tiến trình cha. Cha và con có thể chia sẻ mọi tài nguyên, hoặc con chỉ chia sẻ một phần tài nguyên của cha
- **Trình tự thực thi:** cha và con thực thi đồng thời (concurrently), hoặc cha đợi đến khi các tiến trình con kết thúc
- **Không gian địa chỉ:** được nhân bản từ cha, hoặc được khởi tạo từ một chương trình mới

### Hàm fork()

`fork()` tạo một tiến trình con là bản sao của tiến trình cha:

- Sao chép toàn bộ mã của tiến trình cha
- Sao chép giá trị của các biến đã được tạo
- **Bắt đầu thực thi tại vị trí mà nó được tạo ra**, tức là ngay sau lệnh `fork()`, không chạy lại từ đầu `main()`

Giá trị trả về của hàm `fork()` thuộc một trong ba trường hợp:

| Giá trị trả về | Ý nghĩa                                                          |
| -------------- | ---------------------------------------------------------------- |
| Lớn hơn 0      | Đây là tiến trình **cha**. Giá trị này là PID của tiến trình con |
| Bằng 0         | Đây là tiến trình **con**                                        |
| Nhỏ hơn 0      | Hàm `fork()` thất bại, không có tiến trình con                   |

> [!example] Hay ra thi: đếm số tiến trình
> Sau mỗi lệnh `fork()`, **mọi** tiến trình đang có đều nhân đôi. Với $n$ lệnh `fork()` liên tiếp (không nằm trong `if`), có tất cả $2^n$ tiến trình, trong đó $2^n - 1$ tiến trình mới.

![[ch03-cay-fork.svg|Ba lệnh fork() liên tiếp: số tiến trình tăng từ 1 lên 2, 4 rồi 8.]]

### Họ hàm exec()

Nạp một chương trình mới vào không gian địa chỉ của tiến trình gọi hàm:

- Chương trình mới được ghi đè lên chương trình cũ
- Tiến trình thực thi chương trình mới thay vì mã ban đầu. Nếu `exec()` thành công thì các lệnh phía sau nó **không bao giờ được chạy**
- PID không đổi, vì vẫn là tiến trình cũ

![[Pasted image 20250408000341.png|Ví dụ dùng execl để thay chương trình đang chạy bằng một chương trình khác]]

Trong UNIX/Linux, `fork()` tạo một tiến trình mới, sau đó `exec()` nạp một chương trình mới vào không gian nhớ của tiến trình đó:

![[Pasted image 20250408000529.png|Cha gọi fork rồi wait; con gọi exec rồi exit; cha chạy tiếp]]

### Ví dụ tạo tiến trình với fork()

```c
#include <stdio.h>
#include <stdlib.h>
#include <sys/wait.h>
#include <unistd.h>

int main(int argc, char *argv[]) {
    pid_t pid = fork(); /* tạo tiến trình mới */

    if (pid > 0) {
        printf("This is parent process\n");
        wait(NULL); /* đợi tiến trình con kết thúc */
        exit(0);
    } else if (pid == 0) {
        printf("This is child process\n");
        fflush(stdout); /* in ngay, vì exec sẽ xóa cả vùng đệm của printf */
        execlp("/bin/ls", "ls", NULL);
        /* chỉ tới được đây khi execlp thất bại */
        perror("execlp");
        exit(-1);
    } else { /* pid < 0 */
        printf("Fork error\n");
        exit(-1);
    }
}
```

![[Pasted image 20250408001145.png|Sau fork có hai bản sao: tiến trình cha nhận pid lớn hơn 0, tiến trình con nhận pid bằng 0.]]

## Kết thúc tiến trình

- **Tự kết thúc:** khi thực hiện xong lệnh cuối và gọi system call `exit()`
- **Do tiến trình khác kết thúc:** tiến trình này phải có đủ quyền, ví dụ là tiến trình cha. Trong UNIX/Linux, nó gửi tín hiệu bằng `kill()` với tham số là PID của tiến trình cần kết thúc

Hệ điều hành thu hồi tất cả các tài nguyên của tiến trình kết thúc (vùng nhớ, bộ đệm I/O). Nếu cha hoặc con kết thúc không đúng thứ tự thì sinh ra tiến trình zombie hoặc orphan, xem [[Hệ điều hành/Thực hành/TH3 - Biên dịch, tiến trình và tiểu trình|TH3]].

# Cộng tác giữa các tiến trình

> [!info] IPC (interprocess communication)
> Giao tiếp liên tiến trình là cơ chế do hệ điều hành cung cấp, giúp các tiến trình giao tiếp với nhau và đồng bộ hoạt động.

Hai mô hình IPC:

![[Pasted image 20250410162329.png|Hai mô hình IPC: truyền thông điệp qua kernel, và dùng chung một vùng nhớ]]

| Tiêu chí         | Shared memory (bộ nhớ chia sẻ)                     | Message passing (truyền thông điệp)          |
| ---------------- | -------------------------------------------------- | -------------------------------------------- |
| Cách làm         | Một vùng nhớ dùng chung giữa các tiến trình        | Gửi và nhận thông điệp                       |
| Ai điều khiển    | Các tiến trình, không phải hệ điều hành            | Hệ điều hành, qua system call                |
| Cần chú ý        | Phải tự đồng bộ khi cùng truy xuất, xem [[Chương 5 - Đồng bộ tiến trình\|Chương 5]] | Chậm hơn, vì mỗi thông điệp đi qua kernel |

## Message passing

**Đặt tên (naming)**

- **Giao tiếp trực tiếp:**
	- `send(P, msg)`: gửi thông điệp đến tiến trình P
	- `receive(Q, msg)`: nhận thông điệp đến từ tiến trình Q
- **Giao tiếp gián tiếp** thông qua mailbox hay port:
	- `send(A, msg)`: gửi thông điệp đến mailbox A
	- `receive(B, msg)`: nhận thông điệp từ mailbox B

**Đồng bộ hóa (synchronization)**

- **Blocking send/receive:** đợi đến khi thông điệp được nhận/có thông điệp để nhận
- **Non-blocking send/receive:** không đợi, làm tiếp việc khác

**Vùng đệm (buffering):** dùng một hàng đợi để tạm chứa các thông điệp.

- **Zero capacity** (no buffering): không chứa được, bên gửi phải đợi bên nhận
- **Bounded capacity:** độ dài của hàng đợi là giới hạn, đầy thì bên gửi phải đợi
- **Unbounded capacity:** độ dài của hàng đợi không giới hạn

# Tiểu trình

> [!info] Tiểu trình (thread)
> Là một đơn vị cơ bản sử dụng CPU. Mỗi tiểu trình có **riêng**: thread ID, program counter, các thanh ghi, stack. Các tiểu trình trong cùng một tiến trình dùng **chung**: code, data và tài nguyên (file đang mở).

![[Pasted image 20250408213702.png|So sánh tiến trình đơn tiểu trình và đa tiểu trình: thanh ghi và stack riêng, code, data và file chung]]

## PCB và TCB trong mô hình đa tiểu trình

PCB giữ phần chung của cả tiến trình. Mỗi tiểu trình có một **TCB** (thread control block) giữ phần riêng của nó.

![[Pasted image 20250410162829.png|Một PCB chung và nhiều TCB, mỗi TCB gắn với stack của một tiểu trình]]

## Lợi ích của tiến trình đa tiểu trình

- **Đáp ứng nhanh:** một tiểu trình bị chờ thì tiểu trình khác vẫn trả lời người dùng
- **Chia sẻ tài nguyên:** dùng chung bộ nhớ và file mà không cần IPC
- **Tiết kiệm:** tạo và chuyển đổi tiểu trình rẻ hơn tiến trình
- **Khả năng mở rộng:** tận dụng được nhiều lõi

## Đồng thời và song song

- **Thực thi đồng thời (concurrency):** tạo ra cảm giác các công việc được thực thi song song, nhưng thực tế chỉ có một công việc được thực thi tại một thời điểm
- **Thực thi song song (parallelism):** nhiều công việc được thực thi cùng lúc, bằng cách sử dụng nhiều lõi xử lý

![[Pasted image 20250408214218.png|Đồng thời trên một lõi: bốn tiểu trình luân phiên. Song song trên hai lõi: hai tiểu trình chạy cùng lúc]]

## Phân loại tiểu trình

- **Tiểu trình người dùng (user thread):** thực thi mã trong user mode, được thư viện quản lý mà không cần sự hỗ trợ từ hạt nhân
- **Tiểu trình hạt nhân (kernel thread):** được hệ điều hành hỗ trợ và quản lý trực tiếp, thông qua system call

![[Pasted image 20250408214435.png|Tiểu trình người dùng ở trên, tiểu trình hạt nhân ở dưới]]

## Các mô hình đa tiểu trình

Mô hình cho biết các user thread được gắn với kernel thread như thế nào.

| Mô hình                       | Ưu điểm                                            | Nhược điểm                                                                       |
| ----------------------------- | -------------------------------------------------- | -------------------------------------------------------------------------------- |
| **Many-to-one** (nhiều – một) | Đơn giản, tạo tiểu trình không cần vào kernel      | Một tiểu trình bị blocked thì tất cả bị blocked; không chạy song song được. Ít được sử dụng |
| **One-to-one** (một – một)    | Tính đồng thời tốt hơn many-to-one, một tiểu trình bị blocked không ảnh hưởng tiểu trình khác | Số lượng tiểu trình của mỗi tiến trình có thể bị hạn chế. Được Linux và Windows sử dụng |
| **Many-to-many** (nhiều – nhiều) | Linh hoạt, tạo được nhiều user thread           | Khó cài đặt                                                                      |

> [!important] Không có mô hình một – nhiều (one-to-many)
> Chỉ có một user thread thì không còn gọi là đa tiểu trình.

![[Pasted image 20250408214545.png|Many-to-one: nhiều user thread gắn vào một kernel thread]]
![[Pasted image 20250408214856.png|One-to-one: mỗi user thread có một kernel thread riêng]]
![[Pasted image 20250408214924.png|Many-to-many: nhiều user thread chia nhau một số kernel thread]]

---

**Ôn tập:** [[Hệ điều hành/Ôn tập/Ôn nhanh Chương 3|Ôn nhanh Chương 3]] · [[Hệ điều hành/Ôn tập/Flashcards/Chương 3|Flashcards Chương 3]] · **Thực hành:** [[Hệ điều hành/Thực hành/TH3 - Biên dịch, tiến trình và tiểu trình|TH3 - Biên dịch, tiến trình và tiểu trình]]
**Đọc thêm:** [Processes, John Bell, UIC](https://www.cs.uic.edu/~jbell/CourseNotes/OperatingSystems/3_Processes.html)

← [[Chương 2 - Cấu trúc hệ điều hành]] · [[Hệ điều hành/index|Mục lục]] · [[Chương 4 - Định thời CPU]] →
