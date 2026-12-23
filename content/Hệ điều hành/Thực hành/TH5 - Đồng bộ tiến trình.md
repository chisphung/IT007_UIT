---
title: TH5 - Đồng bộ tiến trình
description: Phân biệt song song và đồng thời, dùng semaphore và mutex của POSIX để đồng bộ tiểu trình, bài toán producer - consumer.
aliases:
  - Hệ điều hành/Thực hành/TH5 - Process Synch
  - Hệ điều hành/Thực hành/attachments/TH5
---
> [!abstract] Sau bài này bạn làm được
> - Phân biệt parallelism và concurrency
> - Dùng semaphore để quyết định việc nào chạy trước, việc nào chạy sau
> - Dùng mutex để bảo vệ biến dùng chung

Lý thuyết của bài này nằm ở [[Chương 5 - Đồng bộ tiến trình]].

# Song song và đồng thời

**Parallelism (song song):** nhiều việc **thực sự chạy cùng một lúc**, mỗi việc trên một core khác nhau của CPU.

![[Pasted image 20250524122923.png|Bộ định thời chia tiến trình cho bốn core; Process A chạy trên core 1 cùng lúc với Process B trên core 2.]]

**Concurrency (đồng thời):** nhiều việc cùng **đang được xử lý**, nhưng có thể chỉ thay phiên nhau trên một core. Công việc của bộ định thời là sắp xếp tiến trình nào chạy trước, tiến trình nào chạy sau.

![[Pasted image 20250524123001.png|Chỉ có một core: Process B phải nằm trong hàng đợi trong khi Process A chạy]]

Dù song song hay đồng thời, các tiến trình dùng chung dữ liệu đều cần được **đồng bộ**, vì ta không biết trước tiến trình nào thực thi trước.

# Semaphore

Semaphore dùng để đồng bộ việc chạy trước, chạy sau. Khai báo thư viện và biên dịch:

```c
#include <semaphore.h>
```

```sh
gcc example_semaphore.c -o example_semaphore -pthread
```

> [!note]
> Một số tài liệu thêm `-lrt`. Cờ này chỉ cần cho các hàm shared memory như `shm_open()` trên hệ thống cũ.

| Hàm                                                          | Công dụng                                                                                        |
| ------------------------------------------------------------ | ------------------------------------------------------------------------------------------------ |
| `int sem_init(sem_t *sem, int pshared, unsigned int value);` | Khởi tạo semaphore với giá trị `value`                                                           |
| `int sem_wait(sem_t *sem);`                                  | Nếu giá trị lớn hơn 0 thì trừ đi 1 và chạy tiếp. Nếu bằng 0 thì bị block cho đến khi lớn hơn 0  |
| `int sem_post(sem_t *sem);`                                  | **Cộng thêm 1** vào giá trị. Nếu có tiểu trình đang bị block ở `sem_wait()` thì đánh thức một tiểu trình |
| `int sem_getvalue(sem_t *sem, int *valp);`                   | Ghi giá trị hiện tại của semaphore vào `*valp`                                                   |
| `int sem_destroy(sem_t *sem);`                               | Hủy semaphore. Phải chắc chắn không còn ai dùng nó nữa                                           |

- Tất cả trả về **0** nếu thành công, **-1** nếu thất bại
- Tham số `pshared` của `sem_init()`:
	- Bằng 0: semaphore được chia sẻ giữa các **tiểu trình** của cùng một tiến trình. Cần đặt nó ở nơi mọi tiểu trình đều truy xuất được, như biến toàn cục hoặc bộ nhớ cấp phát động
	- Khác 0: semaphore được chia sẻ giữa các **tiến trình**. Cần đặt nó trong vùng nhớ chia sẻ (shared memory)
- Trên Linux, giá trị của semaphore không bao giờ âm. Đây là điểm khác với [[Chương 5 - Đồng bộ tiến trình#Semaphore|semaphore trong lý thuyết]], nơi giá trị âm cho biết số tiến trình đang chờ

## Ví dụ: không bán nhiều hơn số đã làm ra

Hai tiểu trình chạy song song: A bán hàng (`sells++`), B làm ra hàng (`products++`). Yêu cầu là luôn có `products >= sells`.

![[Pasted image 20250524125649.png|Process A lặp vô hạn lệnh sells cộng cộng, Process B lặp vô hạn lệnh products cộng cộng]]

Nếu không đồng bộ, A có thể chạy trước và bán khi chưa có hàng. Dùng một semaphore đếm **số hàng còn lại**, khởi tạo bằng 0:

```c
// example_semaphore.c
#include <pthread.h>
#include <semaphore.h>
#include <stdio.h>

int sells = 0, products = 0;
sem_t sem;

void *processA(void *mess) {
    while (1) {
        sem_wait(&sem);        // còn hàng mới được bán
        sells++;
        printf("Sells = %d\n", sells);
    }
}

void *processB(void *mess) {
    while (1) {
        products++;
        printf("Products = %d\n", products);
        sem_post(&sem);        // thêm một món hàng
    }
}

int main() {
    pthread_t pA, pB;
    sem_init(&sem, 0, 0);
    pthread_create(&pA, NULL, &processA, NULL);
    pthread_create(&pB, NULL, &processB, NULL);
    pthread_join(pA, NULL);
    pthread_join(pB, NULL);
    return 0;
}
```

Chương trình chạy mãi, nhấn Ctrl + C để dừng.

# Mutex

Mutex (mutual exclusion, loại trừ tương hỗ) giống một semaphore chỉ có hai giá trị, thêm một quy định: **tiểu trình nào khóa thì tiểu trình đó mở**.

![[Pasted image 20250524162136.png|Các bước dùng mutex: khởi tạo, xin khóa, chỉ một tiểu trình khóa được, vào vùng tranh chấp, mở khóa, hủy mutex]]

| Hàm                                                                                     | Công dụng                                                                        |
| --------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| `pthread_mutex_t mutex;`                                                                | Khai báo                                                                         |
| `int pthread_mutex_init(pthread_mutex_t *mutex, const pthread_mutexattr_t *attr);`      | Khởi tạo. `attr` là các thuộc tính, để `NULL` nếu muốn mặc định                  |
| `int pthread_mutex_lock(pthread_mutex_t *mutex);`                                       | Khóa. Nếu mutex đang bị khóa thì chờ                                             |
| `int pthread_mutex_unlock(pthread_mutex_t *mutex);`                                     | Mở khóa                                                                          |
| `int pthread_mutex_destroy(pthread_mutex_t *mutex);`                                    | Hủy mutex                                                                        |

> [!warning] Giá trị trả về khác với semaphore
> Các hàm `pthread_mutex_*` trả về 0 nếu thành công, và trả về thẳng **mã lỗi** (một số dương) nếu thất bại, không phải -1.

## Vì sao cần mutex

Lệnh `products++` trông như một bước, nhưng CPU thực hiện ba bước: **nạp** giá trị từ bộ nhớ, **tính** giá trị mới, **ghi** trở lại. Nếu tiểu trình vừa nạp xong mà hết time slice, tiểu trình khác xen vào nạp cùng giá trị cũ. Cả hai cùng tính trên giá trị cũ, nên kết quả ghi lại bị sai. Đây là **race condition**, xem hình minh họa ở [[Chương 5 - Đồng bộ tiến trình]].

```c
// example_mutex.c
#include <pthread.h>
#include <stdio.h>

int products = 0;
pthread_mutex_t mutex;

void *processA(void *mess) {
    while (1) {
        pthread_mutex_lock(&mutex);
        if (products > 0) {
            products--;
        }
        printf("SELL process | products = %d\n", products);
        pthread_mutex_unlock(&mutex);
    }
}

void *processB(void *mess) {
    while (1) {
        pthread_mutex_lock(&mutex);
        products++;
        printf("PRODUCE process | products = %d\n", products);
        pthread_mutex_unlock(&mutex);
    }
}

int main() {
    pthread_t pA, pB;
    pthread_mutex_init(&mutex, NULL);
    pthread_create(&pA, NULL, &processA, NULL);
    pthread_create(&pB, NULL, &processB, NULL);
    pthread_join(pA, NULL);
    pthread_join(pB, NULL);
    return 0;
}
```

Cả việc kiểm tra `products > 0` lẫn việc trừ đi đều phải nằm trong vùng được khóa. Nếu chỉ khóa phần trừ, giá trị có thể đã thay đổi ngay sau khi kiểm tra.

# Bài toán producer – consumer

Producer thêm dữ liệu vào một bộ đệm (buffer) có n ô, consumer lấy dữ liệu ra.

![[Pasted image 20250524213434.png|Hai tài nguyên: empty khởi tạo bằng n, full khởi tạo bằng không, và mutex khởi tạo bằng một]]

- `empty`: số ô **trống**, khởi tạo là n. `wait(empty)` kiểm tra còn ô trống để thêm hay không
- `full`: số ô **đầy**, khởi tạo là 0. `wait(full)` kiểm tra còn ô đầy để lấy hay không
- `mutex`: khởi tạo là 1, đảm bảo chỉ một bên sửa buffer tại một thời điểm

![[Pasted image 20250524212956.png|Producer: wait empty, wait mutex, thêm, signal mutex, signal full. Consumer: wait full, wait mutex, lấy ra, signal mutex, signal empty]]

- Producer xong thì gọi `signal(full)`, vì vừa có thêm một ô đầy
- Consumer xong thì gọi `signal(empty)`, vì vừa có thêm một ô trống

> [!warning] Thứ tự của hai lệnh wait
> Phải gọi `wait(empty)` **trước** `wait(mutex)`. Nếu ngược lại, khi buffer đầy, producer giữ mutex và ngủ chờ ô trống, còn consumer không lấy được mutex để lấy dữ liệu ra. Cả hai chờ nhau mãi: deadlock.

```c
// producer_consumer.c
#include <pthread.h>
#include <semaphore.h>
#include <stdio.h>

#define N 3
#define ITEMS 10

int buffer[N];
int in = 0, out = 0;
sem_t empty, full, mutex;

void *producer(void *arg) {
    for (int item = 1; item <= ITEMS; item++) {
        sem_wait(&empty);
        sem_wait(&mutex);
        buffer[in] = item;
        in = (in + 1) % N;
        printf("Produced %d\n", item);
        sem_post(&mutex);
        sem_post(&full);
    }
    return NULL;
}

void *consumer(void *arg) {
    for (int i = 0; i < ITEMS; i++) {
        sem_wait(&full);
        sem_wait(&mutex);
        int item = buffer[out];
        out = (out + 1) % N;
        printf("Consumed %d\n", item);
        sem_post(&mutex);
        sem_post(&empty);
    }
    return NULL;
}

int main() {
    pthread_t p, c;
    sem_init(&empty, 0, N);
    sem_init(&full, 0, 0);
    sem_init(&mutex, 0, 1);
    pthread_create(&p, NULL, producer, NULL);
    pthread_create(&c, NULL, consumer, NULL);
    pthread_join(p, NULL);
    pthread_join(c, NULL);
    sem_destroy(&empty);
    sem_destroy(&full);
    sem_destroy(&mutex);
    return 0;
}
```

---

← [[TH4 - Mô phỏng định thời CPU]] · [[Hệ điều hành/Thực hành/index|Các bài thực hành]]
