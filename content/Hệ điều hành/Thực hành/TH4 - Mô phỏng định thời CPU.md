---
title: TH4 - Mô phỏng định thời CPU
description: Viết chương trình C mô phỏng giải thuật định thời FCFS và SJF, tính thời gian chờ, đáp ứng và hoàn thành trung bình.
aliases:
  - Hệ điều hành/Thực hành/TH4
---
> [!abstract] Sau bài này bạn làm được
> - Viết chương trình mô phỏng FCFS và SJF
> - Tính thời gian chờ, thời gian đáp ứng và thời gian hoàn thành trung bình
> - Biết cách mở rộng sang SRTF và Round Robin

Ôn lại lý thuyết: [[Chương 4 - Định thời CPU#FCFS|FCFS]] · [[Chương 4 - Định thời CPU#SJF và SRTF|SJF]] · [[Chương 4 - Định thời CPU#Round Robin|Round Robin]].

# Công thức

Với mỗi tiến trình, biết **start** (bắt đầu chạy) và **finish** (chạy xong) thì tính được mọi thứ còn lại:

- Turnaround = finish − arrival
- Waiting = turnaround − burst
- Response = start − arrival

Với giải thuật không trưng dụng như FCFS và SJF, waiting và response luôn bằng nhau, vì đã chạy là chạy một mạch đến khi xong.

# First-Come, First-Served

```c
// fcfs.c
#include <stdio.h>

#define MAX 10

typedef struct {
    int name, arrival, burst;
    int start, finish, done;
} Process;

int readProcesses(Process p[]) {
    int n = 0;
    printf("Enter the number of processes (1-%d): ", MAX);
    if (scanf("%d", &n) != 1 || n < 1 || n > MAX) {
        return 0;
    }
    for (int i = 0; i < n; i++) {
        printf("Enter the Process Name, Arrival Time and Burst Time: ");
        if (scanf("%d%d%d", &p[i].name, &p[i].arrival, &p[i].burst) != 3) {
            return 0;
        }
        p[i].done = 0;
    }
    return n;
}

void printTable(Process p[], int n) {
    double wait = 0, response = 0, turnaround = 0;
    printf("\nPName\tArrive\tBurst\tStart\tFinish\tWait\tResp\tTAT\n");
    for (int i = 0; i < n; i++) {
        int tat = p[i].finish - p[i].arrival;
        printf("%d\t%d\t%d\t%d\t%d\t%d\t%d\t%d\n", p[i].name, p[i].arrival, p[i].burst,
               p[i].start, p[i].finish, tat - p[i].burst, p[i].start - p[i].arrival, tat);
        wait += tat - p[i].burst;
        response += p[i].start - p[i].arrival;
        turnaround += tat;
    }
    printf("Average: wait %.2f, response %.2f, turnaround %.2f\n",
           wait / n, response / n, turnaround / n);
}

/* Xếp theo thời điểm đến. Hai tiến trình đến cùng lúc thì giữ thứ tự nhập. */
void sortByArrival(Process p[], int n) {
    for (int i = 1; i < n; i++) {
        Process key = p[i];
        int j = i - 1;
        while (j >= 0 && p[j].arrival > key.arrival) {
            p[j + 1] = p[j];
            j--;
        }
        p[j + 1] = key;
    }
}

void fcfs(Process p[], int n) {
    int time = 0;
    sortByArrival(p, n);
    for (int i = 0; i < n; i++) {
        if (time < p[i].arrival) {
            time = p[i].arrival;      // CPU rảnh, chờ tiến trình tiếp theo đến
        }
        p[i].start = time;
        time += p[i].burst;
        p[i].finish = time;
    }
}

int main() {
    Process p[MAX];
    int n = readProcesses(p);
    if (n == 0) {
        printf("Invalid input\n");
        return 1;
    }
    fcfs(p, n);
    printTable(p, n);
    return 0;
}
```

**Kết quả** với bộ dữ liệu 5 tiến trình của [[Chương 4 - Định thời CPU|Chương 4]]:

```text
PName   Arrive  Burst   Start   Finish  Wait    Resp    TAT
1       0       12      0       12      0       0       12
2       2       7       12      19      10      10      17
3       5       8       19      27      14      14      22
4       9       3       27      30      18      18      21
5       12      6       30      36      18      18      24
Average: wait 12.00, response 12.00, turnaround 19.20
```

> [!bug] Hai lỗi hay gặp
> **1. Quên sắp xếp theo thời điểm đến.** Khi đó chương trình chạy theo thứ tự nhập. Trong hình dưới, P2 đến lúc 0 nhưng vẫn phải chạy sau P1 đến lúc 1:
>
> ![[Pasted image 20250429141526.png|Kết quả sai: tiến trình 2 đến lúc 0 nhưng bắt đầu lúc 4, sau tiến trình 1.]]
>
> **2. Quên lúc CPU rảnh.** Nếu viết `start[i] = finish[i-1]` thì khi tiến trình trước xong mà tiến trình sau chưa đến, tiến trình sau sẽ "bắt đầu" trước cả khi nó đến, và thời gian chờ thành số âm.

> [!example]- Cách viết khác: dùng hàng đợi ready
> Thay vì sắp xếp trước, có thể mô phỏng đúng như hệ điều hành: `Input` là các tiến trình chưa đến, `ReadyQueue` là hàng đợi ready, `TerminatedArray` là các tiến trình đã xong. Cách này dễ mở rộng sang SRTF và Round Robin.
>
> ![[Pasted image 20250429155903.png|Mã nguồn phần một: khi hàng đợi ready trống, đưa tiến trình tiếp theo vào và tính các mốc thời gian]]
> ![[Pasted image 20250429155916.png|Mã nguồn phần hai: nếu tiến trình tiếp theo đến trước khi tiến trình đang chạy xong thì đưa vào hàng đợi ready]]
> ![[Pasted image 20250429155925.png|Mã nguồn phần ba: tiến trình chạy xong được chuyển sang danh sách đã kết thúc]]

# Shortest Job First

SJF (không trưng dụng): mỗi khi CPU rảnh, chọn trong các tiến trình **đã đến** tiến trình có burst time nhỏ nhất.

Giữ nguyên `Process`, `readProcesses`, `printTable` và `sortByArrival` ở trên, thay hàm `fcfs` bằng hàm sau và gọi `sjf(p, n)` trong `main`:

```c
/* Tiến trình đã đến, chưa chạy, có burst nhỏ nhất. Trả về -1 nếu chưa có ai đến. */
int pickShortest(Process p[], int n, int time) {
    int best = -1;
    for (int i = 0; i < n; i++) {
        if (p[i].done || p[i].arrival > time) {
            continue;
        }
        if (best == -1 || p[i].burst < p[best].burst) {
            best = i;
        }
    }
    return best;
}

void sjf(Process p[], int n) {
    int time = 0, finished = 0;
    sortByArrival(p, n);
    while (finished < n) {
        int i = pickShortest(p, n, time);
        if (i == -1) {
            time++;                   // chưa có tiến trình nào đến
            continue;
        }
        p[i].start = time;
        time += p[i].burst;
        p[i].finish = time;
        p[i].done = 1;
        finished++;
    }
}
```

**Kết quả** với cùng bộ dữ liệu:

```text
PName   Arrive  Burst   Start   Finish  Wait    Resp    TAT
1       0       12      0       12      0       0       12
2       2       7       21      28      19      19      26
3       5       8       28      36      23      23      31
4       9       3       12      15      3       3       6
5       12      6       15      21      3       3       9
Average: wait 9.60, response 9.60, turnaround 16.80
```

Vì đã gọi `sortByArrival` trước, hai tiến trình có burst bằng nhau thì tiến trình đến trước được chọn, đúng theo quy ước của môn học.

# Mở rộng sang SRTF và Round Robin

Cả hai đều **trưng dụng**, nên một tiến trình có thể chạy nhiều đợt. Thêm trường `remaining` (thời gian còn phải chạy, ban đầu bằng `burst`) và `started` (đã chạy lần nào chưa, để chỉ ghi `start` ở lần đầu tiên).

- **SRTF:** cho thời gian tăng từng đơn vị một. Ở mỗi đơn vị, chọn tiến trình đã đến có `remaining` nhỏ nhất, cho chạy 1 đơn vị. Khi `remaining` bằng 0 thì ghi `finish`
- **Round Robin:** dùng một hàng đợi. Mỗi lần lấy tiến trình ở đầu hàng, cho chạy `min(quantum, remaining)`. Sau đó, đưa các tiến trình **vừa đến** trong lúc đó vào hàng đợi **trước**, rồi mới đưa tiến trình đang chạy (nếu chưa xong) vào cuối hàng

Kiểm tra chương trình bằng cách so kết quả với bảng tổng hợp ở [[Chương 4 - Định thời CPU]].

---

← [[TH3 - Biên dịch, tiến trình và tiểu trình]] · [[Hệ điều hành/Thực hành/index|Các bài thực hành]] · [[TH5 - Đồng bộ tiến trình]] →
