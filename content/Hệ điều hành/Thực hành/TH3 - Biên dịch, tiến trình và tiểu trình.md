---
title: TH3 - Biên dịch, tiến trình và tiểu trình
description: Bốn bước biên dịch của gcc, Makefile, gỡ lỗi với GDB, tạo tiến trình với fork và exec, shared memory, tiểu trình với pthread và signal.
aliases:
  - Hệ điều hành/Thực hành/TH3
share_link: https://share.note.sx/sq8qfpoa#NkKSNsXIRK3aKQ6j5AI9HFPs5HLfcKcRaa8rbrYm43g
share_updated: 2025-05-05T21:21:33+07:00
---
> [!abstract] Sau bài này bạn làm được
> - Biên dịch chương trình C với `gcc` và `make`, tìm lỗi với `gdb`
> - Tạo, theo dõi và kết thúc tiến trình
> - Cho các tiến trình trao đổi dữ liệu qua shared memory và signal
> - Tạo, dừng, chờ tiểu trình bằng thư viện pthread

Lý thuyết của bài này nằm ở [[Chương 3 - Tiến trình]].

# Ôn lại: đếm và phân loại file

Cho một thư mục chứa hàng nghìn ảnh có nhiều định dạng. Hãy đếm số ảnh của mỗi định dạng.

![[Pasted image 20250426145421.png|Kết quả của lệnh ls: thư mục có hàng trăm file ảnh png và jpg]]

```sh
ls Pictures/ | wc -l          # đếm tất cả
ls Pictures/*.png | wc -l     # chỉ đếm file png
```

Lệnh `wc` (word count) đếm dòng, từ và ký tự. Tùy chọn `-l` (chữ L thường) là chỉ đếm số dòng.

**Phân loại ảnh JPG và PNG vào hai thư mục:**

```sh
#!/bin/sh
# classify.sh
if [ ! -d "JPG" ]; then
    mkdir JPG
fi

if [ ! -d "PNG" ]; then
    mkdir PNG
fi

for image in *.png
do
    mv "$image" PNG
done

for image in *.jpg
do
    mv "$image" JPG
done

exit 0
```

# Biên dịch với gcc

`gcc` biến mã nguồn C thành file chạy được qua bốn bước:

![[th3-bon-buoc-gcc.svg|Bốn bước của gcc: tiền xử lý, biên dịch, hợp dịch, liên kết, cùng tùy chọn và file tạo ra ở mỗi bước]]

```sh
gcc -E hello.c -o hello.i     # sau tiền xử lý (preprocessing)
gcc -S hello.c                # sau biên dịch (compiling): hello.s, mã hợp ngữ
gcc -c hello.c                # sau hợp dịch (assembling): hello.o, mã máy
gcc hello.o -o hello          # sau liên kết (linking): file thực thi
```

Bình thường chỉ cần `gcc hello.c -o hello`, gcc tự làm cả bốn bước.

## Makefile

Khi chương trình có nhiều file, viết sẵn các lệnh vào file tên là `Makefile` rồi gọi `make`. Mỗi mục có dạng `target: những thứ nó phụ thuộc`, bên dưới là lệnh cần chạy.

> [!warning]
> Dòng lệnh dưới mỗi target phải bắt đầu bằng **một dấu Tab**, không được dùng khoảng trắng.

```makefile
all: hello run

hello: main.c hello.c
	gcc main.c hello.c -o hello

run: hello
	./hello

clean:
	rm -f hello

.PHONY: all run clean
```

```sh
make          # chạy target đầu tiên, ở đây là all
make all      # thực hiện hello rồi run
make clean    # xóa file đã biên dịch
```

![[Pasted image 20250426152036.png|Kết quả của make all: chương trình hello được chạy]]

- Tên target thường là **tên file** được tạo ra. `make` so thời gian sửa: nếu `main.c` hoặc `hello.c` mới hơn `hello` thì biên dịch lại, còn không thì bỏ qua
- `all`, `run`, `clean` không phải là file. Nếu trong thư mục tình cờ có file tên là `clean`, `make` sẽ tưởng target này đã xong. Khai báo chúng trong `.PHONY` để `make` luôn thực hiện

## Gỡ lỗi với GDB

Chương trình tính giai thừa sau đây biên dịch được nhưng cho kết quả sai:

```c
// factorial.c
#include <stdio.h>

int main() {
    int i, num, j;
    printf("Enter the number: ");
    scanf("%d", &num);

    for (i = 1; i < num; i++)
        j = j * i;

    printf("The factorial of %d is %d\n", num, j);
    return 0;
}
```

Chạy từng bước với `gdb` để tìm lỗi:

```sh
gcc -g factorial.c -o factorial   # -g: kèm thông tin gỡ lỗi
gdb factorial
```

```text
(gdb) break 9        # dừng ở dòng 9, trước vòng lặp
(gdb) run
(gdb) print j        # xem giá trị của j
(gdb) next           # chạy dòng tiếp theo
(gdb) continue       # chạy tiếp đến điểm dừng sau
(gdb) quit
```

> [!success]- Lời giải
> Có hai lỗi:
> - `j` chưa được khởi tạo, nên `print j` cho ra một giá trị bất kỳ, hay gặp là 0, và nhân với 0 thì luôn bằng 0. Sửa khai báo thành `j = 1`
> - Vòng lặp dừng quá sớm, thiếu lần nhân với `num`. Sửa `i < num` thành `i <= num`

# Tiến trình trong Linux

## Trạng thái và cách xem

| Ký hiệu trong `ps`, `top` | Trạng thái                                             |
| ------------------------- | ------------------------------------------------------ |
| `R`                       | Running: đang chạy hoặc sẵn sàng chạy                  |
| `S`, `D`                  | Waiting: đang chờ một sự kiện, ví dụ chờ I/O           |
| `T`                       | Stopped: đang tạm dừng (suspend)                       |
| `Z`                       | Zombie: đã kết thúc nhưng tiến trình cha chưa thu dọn  |

```sh
top          # theo dõi liên tục các tiến trình đang chạy
ps           # các tiến trình của terminal hiện tại, vào lúc gọi lệnh
ps aux       # mọi tiến trình trong hệ thống
```

## Foreground và background

- **Foreground (tiền cảnh):** mặc định, tiến trình chạy ở foreground và tương tác được với người dùng. Mỗi terminal chỉ có một tiến trình foreground
- **Background (hậu cảnh):** có thể có nhiều tiến trình. Thêm dấu `&` ở cuối lệnh để chạy ở background

| Lệnh             | Công dụng                                                               |
| ---------------- | ----------------------------------------------------------------------- |
| `./count.sh &`   | Chạy ở background, in ra số công việc và PID                            |
| `jobs`           | Liệt kê các công việc của terminal, thêm `-l` để xem PID                |
| `Ctrl + Z`       | **Tạm dừng** tiến trình đang ở foreground                               |
| `bg %1`          | Cho công việc số 1 đang tạm dừng chạy tiếp ở background                 |
| `fg %1`          | Đưa công việc số 1 ra foreground                                        |
| `kill -STOP 3565`| Tạm dừng tiến trình có PID 3565                                         |
| `kill -CONT 3565`| Cho tiến trình đó chạy tiếp                                             |

![[Pasted image 20250426153549.png|Chạy count.sh ở background, tạm dừng bằng kill STOP rồi xem lại bằng jobs]]

Nếu tiến trình background cần đọc từ bàn phím, nó sẽ bị dừng lại cho đến khi được đưa ra foreground.

## Tiến trình zombie và orphan

Khi tiến trình con kết thúc, tiến trình cha được thông báo qua tín hiệu **SIGCHLD**. Tiến trình cha cần gọi `wait()` hoặc `waitpid()` để lấy kết quả và giải phóng PCB của con.

![[th3-zombie-orphan.svg|Zombie: con kết thúc trước mà cha chưa gọi wait. Orphan: cha kết thúc trước, con được tiến trình init nhận nuôi]]

- **Zombie:** con đã kết thúc nhưng cha chưa gọi `wait()`. Con không còn chạy, chỉ còn PCB, và hiện trong `ps` với trạng thái `Z`
- **Orphan (mồ côi):** cha kết thúc trong khi con vẫn còn chạy. Trên Linux, con được một tiến trình khác nhận nuôi, thường là tiến trình có PID 1 (init hoặc systemd). Tiến trình này sẽ gọi `wait()` khi con kết thúc

> [!note]
> Một số hệ điều hành khác kết thúc luôn tất cả tiến trình con khi cha kết thúc, gọi là **cascading termination**. Linux không tự làm như vậy.

## Tạo tiến trình

### fork()

Tạo ra một tiến trình mới, là tiến trình con của tiến trình gọi `fork()`:

```c
// example_fork.c
#include <stdio.h>
#include <sys/wait.h>
#include <unistd.h>

int main() {
    pid_t pid = fork();

    if (pid < 0) {
        perror("fork");
        return 1;
    }
    if (pid == 0) {
        printf("Child: fork() returned %d, my PID is %d\n", pid, getpid());
    } else {
        wait(NULL);
        printf("Parent: fork() returned %d, the PID of my child\n", pid);
    }
    return 0;
}
```

`fork()` trả về 0 trong tiến trình con, trả về PID của con trong tiến trình cha, và trả về số âm nếu thất bại.

### execl()

**Thay thế** chương trình của tiến trình đang gọi bằng một chương trình khác. Không có tiến trình nào mới được tạo ra, PID giữ nguyên:

```c
// example_execl.c
#include <stdio.h>
#include <unistd.h>

int main() {
    execl("/bin/ls", "ls", "-l", NULL);
    perror("execl");
    return 1;
}
```

Hai dòng cuối chỉ chạy khi `execl()` thất bại, vì nếu thành công thì chương trình cũ không còn nữa.

### system()

Chạy một lệnh shell và **chờ** lệnh đó xong rồi mới chạy tiếp:

```c
// example_system.c
#include <stdio.h>
#include <stdlib.h>

int main() {
    printf("Hello IT007! These are the files here:\n");
    fflush(stdout);
    system("ls -l");
    printf("Done\n");
    return 0;
}
```

Hàm này kết hợp ba việc: `fork()` tạo tiến trình con, `execl()` để con chạy `/bin/sh -c "lệnh"`, và `waitpid()` để chờ con.

> [!tip]
> `fflush(stdout)` đẩy hết chữ đang chờ in ra màn hình. Thiếu dòng này thì khi ghi kết quả vào file, dòng chào có thể nằm sau kết quả của `ls`.

## Kết thúc tiến trình

**Trong chương trình:** gọi `exit()` để kết thúc tiến trình và hoàn trả tài nguyên. Tiến trình ở trạng thái zombie cho đến khi cha gọi `wait()` hoặc `waitpid()`.

**Từ bàn phím:**

| Phím       | Tín hiệu    | Tác dụng                                                     |
| ---------- | ----------- | ------------------------------------------------------------ |
| `Ctrl + C` | **SIGINT**  | Ngắt, thường làm tiến trình kết thúc                         |
| `Ctrl + Z` | **SIGTSTP** | Tạm dừng tiến trình, dùng `bg` hoặc `fg` để chạy tiếp        |
| `Ctrl + \` | **SIGQUIT** | Kết thúc và ghi lại core dump (ảnh chụp bộ nhớ để gỡ lỗi)    |

**Từ dòng lệnh:** `kill PID` gửi SIGTERM, yêu cầu tiến trình kết thúc. `kill -9 PID` gửi SIGKILL, bắt buộc kết thúc ngay.

# Giao tiếp liên tiến trình

Các tiến trình cần cộng tác với nhau thì phải chia sẻ được dữ liệu. Có hai mô hình cơ bản: **shared memory** và **message passing** (xem [[Chương 3 - Tiến trình]]).

## Shared memory

**Bước 1: Tạo đối tượng shared memory**

```c
fd = shm_open(name, O_CREAT | O_RDWR, 0666);
```

- `name`: tên của vùng nhớ chia sẻ, các tiến trình dùng chung tên này
- `O_CREAT | O_RDWR`: tạo mới nếu chưa có, mở để đọc và ghi
- `0666`: quyền truy cập, giống `chmod`. Số 6 là `rw`, số 7 là `rwx`

**Bước 2: Đặt độ lớn của shared memory**

```c
ftruncate(fd, 4096);
```

- `fd`: đối tượng vùng nhớ chia sẻ
- `4096`: độ lớn tính bằng byte

**Bước 3: Ánh xạ vùng nhớ vào không gian địa chỉ của tiến trình**

```c
ptr = mmap(0, SIZE, PROT_READ | PROT_WRITE, MAP_SHARED, fd, 0);
```

- `0`: để hệ điều hành tự chọn địa chỉ bắt đầu ánh xạ
- `SIZE`: kích thước vùng nhớ, ở đây là 4096
- `PROT_READ | PROT_WRITE`: cho phép đọc và ghi
- `MAP_SHARED`: tiến trình khác thấy được những thay đổi trên vùng nhớ
- `fd`: đối tượng vùng nhớ chia sẻ
- `0`: vị trí bắt đầu ánh xạ, tính từ đầu vùng nhớ

**Bước 4: Thu hồi**

```c
munmap(ptr, SIZE);     // gỡ ánh xạ
close(fd);
shm_unlink(name);      // xóa vùng nhớ chia sẻ
```

**Ví dụ:** Process A tạo shared memory, ghi "Hello Process B" rồi chờ. Process B đọc dữ liệu, sau đó cập nhật vùng nhớ với chuỗi "Hello Process A".

```c
// process_a.c
#include <fcntl.h>
#include <stdio.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>

#define SIZE 4096
#define NAME "/it007_shm"
#define GREETING "Hello Process B"

int main() {
    int fd = shm_open(NAME, O_CREAT | O_RDWR, 0666);
    ftruncate(fd, SIZE);
    char *ptr = mmap(0, SIZE, PROT_READ | PROT_WRITE, MAP_SHARED, fd, 0);
    if (ptr == MAP_FAILED) {
        perror("mmap");
        return 1;
    }

    strcpy(ptr, GREETING);
    while (strcmp(ptr, GREETING) == 0) {
        printf("Waiting for Process B...\n");
        fflush(stdout);
        sleep(1);
    }
    printf("Process A read: %s\n", ptr);

    munmap(ptr, SIZE);
    close(fd);
    shm_unlink(NAME);
    return 0;
}
```

```c
// process_b.c
#include <fcntl.h>
#include <stdio.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>

#define SIZE 4096
#define NAME "/it007_shm"

int main() {
    int fd = shm_open(NAME, O_RDWR, 0666);
    if (fd < 0) {
        perror("Run process_a first");
        return 1;
    }
    char *ptr = mmap(0, SIZE, PROT_READ | PROT_WRITE, MAP_SHARED, fd, 0);
    if (ptr == MAP_FAILED) {
        perror("mmap");
        return 1;
    }

    printf("Process B read: %s\n", ptr);
    strcpy(ptr, "Hello Process A");

    munmap(ptr, SIZE);
    close(fd);
    return 0;
}
```

```sh
gcc process_a.c -o process_a -lrt
gcc process_b.c -o process_b -lrt
./process_a &
./process_b
```

> [!note]
> Hai tiến trình ở đây chờ nhau bằng cách kiểm tra liên tục, và A có thể đọc khi B chưa ghi xong. Chương trình thật cần dùng semaphore để đồng bộ, xem [[TH5 - Đồng bộ tiến trình]].

## Signal

> [!info] Signal
> Là tín hiệu mà hệ điều hành hoặc một tiến trình khác gửi đến một tiến trình để báo có sự kiện xảy ra.

| Tên signal  | Số  | Ý nghĩa                                                                          |
| ----------- | --- | -------------------------------------------------------------------------------- |
| **SIGHUP**  | 1   | Terminal bị đóng                                                                 |
| **SIGINT**  | 2   | Người dùng nhấn Ctrl + C                                                         |
| **SIGQUIT** | 3   | Người dùng nhấn Ctrl + \\                                                        |
| **SIGFPE**  | 8   | Có phép toán không hợp lệ, ví dụ chia cho 0                                      |
| **SIGKILL** | 9   | Phải kết thúc ngay lập tức, không thể bắt hay bỏ qua, không kịp dọn dẹp          |
| **SIGALRM** | 14  | Đồng hồ báo thức đặt bằng `alarm()` đã hết giờ                                   |
| **SIGTERM** | 15  | Yêu cầu kết thúc, lệnh `kill` gửi tín hiệu này theo mặc định                     |

Dùng hàm `signal()` để đăng ký một hàm xử lý (handler):

```c
// example_signal.c
#include <signal.h>
#include <stdio.h>
#include <unistd.h>

volatile sig_atomic_t loop_forever = 1;

void on_sigint(int signum) {
    loop_forever = 0;
}

int main() {
    signal(SIGINT, on_sigint);   // nhận được SIGINT thì gọi on_sigint
    while (loop_forever) {
        pause();                 // ngủ cho đến khi có signal
    }
    printf("\nCtrl+C is pressed\n");
    return 0;
}
```

- Hàm xử lý luôn nhận một tham số kiểu `int`, là số của signal
- `volatile sig_atomic_t` báo cho trình biên dịch biết biến này có thể bị thay đổi bất cứ lúc nào

# Tiểu trình trong Linux

> [!tip] Biên dịch
> Chương trình dùng pthread cần thêm cờ `-pthread`: `gcc example_thread.c -o example_thread -pthread`

## Tạo tiểu trình

```c
int pthread_create(pthread_t *thread, const pthread_attr_t *attr,
                   void *(*start_routine)(void *), void *arg);
```

- `thread`: nơi lưu định danh của tiểu trình, có vai trò như PID của tiến trình
- `attr`: các thuộc tính của tiểu trình, dùng `NULL` nếu muốn mặc định
- `start_routine`: con trỏ đến hàm mà tiểu trình sẽ thực thi. Hàm này nhận `void *` và trả về `void *`
- `arg`: đối số truyền vào hàm đó

Nếu tạo thành công, hàm trả về 0, ngược lại trả về một mã lỗi khác 0.

```c
// example_thread.c
#include <pthread.h>
#include <stdio.h>

void *thread_print(void *message) {
    while (1) {
        printf("Hello, How are you?\n");
    }
}

int main() {
    pthread_t idthread;              // định danh cho tiểu trình tạo ra
    pthread_create(&idthread,
                   NULL,             // thuộc tính mặc định
                   &thread_print,    // hàm mà tiểu trình thực thi
                   NULL);            // không truyền đối số
    while (1) {
        printf("I'm fine, and you?\n");
    }
    return 0;
}
```

Khi chạy, hai tác vụ được thực hiện đồng thời: tiểu trình mới in "Hello, How are you?", còn `main` in "I'm fine, and you?". Hai câu xuất hiện xen kẽ theo từng đợt, tùy cách hệ điều hành định thời. Nhấn Ctrl + C để dừng.

![[Pasted image 20250428221855.png|Màn hình đầy dòng I'm fine, and you? do tiểu trình main đang được chạy]]

## Dừng tiểu trình

Gọi `pthread_exit()` để dừng tiểu trình đang chạy. Tiểu trình cũng tự kết thúc khi hàm của nó `return`.

```c
// example_thread_selfexit.c
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

#define NUM_THREADS 2

void *thread_print(void *threadid) {
    long tid = (long)threadid;
    printf("Hello IT007! I'm thread #%ld!!!\n", tid);
    pthread_exit(NULL);
}

int main() {
    pthread_t threads[NUM_THREADS];

    for (long tID = 0; tID < NUM_THREADS; tID++) {
        printf("I'm main thread: create thread: #%ld\n", tID);
        int check = pthread_create(&threads[tID], NULL, thread_print, (void *)tID);
        if (check != 0) {
            printf("ERROR %d\n", check);
            exit(1);
        }
    }
    sleep(100);
    pthread_exit(NULL);
}
```

![[Pasted image 20250428223649.png|Kết quả: main tạo hai tiểu trình, mỗi tiểu trình in một lời chào]]

Trong lúc `main` đang ngủ, mở một terminal khác để xem các tiểu trình. Tùy chọn `-H` cho hiện từng tiểu trình:

```sh
pidof example_thread_selfexit     # in ra PID, ví dụ 15312
top -H -p 15312
```

![[Pasted image 20250428223820.png|Lệnh top chỉ còn một tiểu trình main, vì hai tiểu trình kia đã kết thúc]]

**Nếu đổi chỗ:** đặt `sleep(100)` vào `thread_print` thay cho `main`, để `main` gọi `pthread_exit()` trước:

![[Pasted image 20250428224031.png|Lệnh top cho thấy tiểu trình main ở trạng thái Z, hai tiểu trình còn lại ở trạng thái S]]

- Tiểu trình `main` đã kết thúc, ở trạng thái zombie (`Z`)
- Hai tiểu trình còn lại đang ngủ (`S`)
- Tiến trình chỉ kết thúc khi tiểu trình cuối cùng kết thúc

> [!warning]
> Nếu `main` kết thúc bằng `return` hoặc `exit()` thay vì `pthread_exit()`, cả tiến trình kết thúc và mọi tiểu trình còn lại bị dừng theo.

## Hợp và gỡ tiểu trình

- **Hợp:** `pthread_join(thread, &retval)` làm tiểu trình đang gọi **chờ** đến khi `thread` kết thúc, giống `waitpid()` với tiến trình. Hàm trả về 0 nếu thành công. Giá trị mà tiểu trình kia trả về được lưu vào `retval` (dùng `NULL` nếu không cần)
- **Gỡ:** `pthread_detach(thread)` báo rằng không ai cần chờ tiểu trình này. Tài nguyên của nó được tự động thu hồi khi kết thúc

![[th3-pthread-join.svg|Gọi join ngay trong vòng lặp tạo thì các tiểu trình chạy lần lượt; tạo hết rồi mới join thì chúng chạy cùng lúc]]

```c
// example_thread_join.c
#include <pthread.h>
#include <stdio.h>
#include <unistd.h>

#define NUM_THREADS 2

void *thread_print(void *threadid) {
    long tid = (long)threadid;
    printf("Hello IT007! I'm thread #%ld\n", tid);
    sleep(2);
    return NULL;
}

int main() {
    pthread_t threads[NUM_THREADS];

    for (long tID = 0; tID < NUM_THREADS; tID++) {
        pthread_create(&threads[tID], NULL, thread_print, (void *)tID);
    }
    for (long tID = 0; tID < NUM_THREADS; tID++) {
        pthread_join(threads[tID], NULL);
    }
    printf("All threads are done\n");
    return 0;
}
```

Chương trình này chạy trong 2 giây vì hai tiểu trình ngủ cùng lúc. Nếu đặt `pthread_join()` ngay trong vòng lặp đầu tiên, `main` phải đợi tiểu trình #0 xong rồi mới tạo tiểu trình #1, nên mất 4 giây:

![[Pasted image 20250428224935.png|Kết quả khi gọi join trong vòng lặp: tạo và chạy xong tiểu trình 0 rồi mới tạo tiểu trình 1, theo đúng thứ tự]]

## Truyền dữ liệu cho tiểu trình

`pthread_create()` chỉ nhận một đối số. Muốn truyền nhiều giá trị thì gom chúng vào một `struct` rồi truyền địa chỉ của nó:

```c
// example_thread_structure.c
#include <pthread.h>
#include <stdio.h>

struct char_print_params {
    char character;
    int count;
};

void *char_print(void *args) {
    struct char_print_params *p = (struct char_print_params *)args;   // ép kiểu
    for (int i = 0; i < p->count; i++) {
        printf("%c\n", p->character);
    }
    return NULL;
}

int main() {
    pthread_t tid;
    struct char_print_params th_args;
    th_args.character = 'X';
    th_args.count = 5;
    pthread_create(&tid, NULL, &char_print, &th_args);   // truyền đối số
    pthread_join(tid, NULL);
    return 0;
}
```

![[Pasted image 20250428225856.png|Kết quả: năm dòng, mỗi dòng một chữ X]]

---

← [[TH2 - Lập trình shell script]] · [[Hệ điều hành/Thực hành/index|Các bài thực hành]] · [[TH4 - Mô phỏng định thời CPU]] →
