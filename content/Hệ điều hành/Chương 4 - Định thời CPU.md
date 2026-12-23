---
title: Chương 4 - Định thời CPU
description: Các loại định thời, tiêu chuẩn đánh giá, các giải thuật FCFS, SJF, SRTF, Priority, RR, HRRN, hàng đợi nhiều cấp, định thời tiểu trình và thời gian thực.
aliases:
  - Hệ điều hành/Summarization/Chương 4/0 - Main
  - Hệ điều hành/Summarization/Chương 4/1 - Các khái niệm cơ bản về định thời
  - Hệ điều hành/Summarization/Chương 4/2 - Các loại định thời
  - Hệ điều hành/Summarization/Chương 4/3 - Các tiêu chuẩn định thời CPU
  - Hệ điều hành/Summarization/Chương 4/4 - Các giải thuật định thời
  - Hệ điều hành/Summarization/Chương 4/4.2 First-Come, First-served
  - Hệ điều hành/Summarization/Chương 4/4.3 Shortest Job First
  - Hệ điều hành/Summarization/Chương 4/4.4 Priority Scheduling
  - Hệ điều hành/Summarization/Chương 4/4.5 Round Robin
  - Hệ điều hành/Summarization/Chương 4/4.6 Highest Response Ratio Next
  - Hệ điều hành/Summarization/Chương 4/4.7 Multilevel Queue Scheduling
  - Hệ điều hành/Summarization/Chương 4/4.8 Multilevel Feedback Queue
  - Hệ điều hành/Summarization/Chương 4/4.9 Định thời tiểu trình
  - Hệ điều hành/Summarization/Chương 4/4.10 Định thời theo thời gian thực
---
> [!abstract] Chương này trả lời
> - Nhiều tiến trình cùng muốn chạy mà chỉ có một CPU: chọn ai?
> - Thế nào là một cách chọn tốt?
> - Mỗi giải thuật định thời cho kết quả khác nhau ra sao trên cùng một ví dụ?

Trong hệ thống đa nhiệm, nhiều chương trình thực thi đồng thời. Nhưng tại một thời điểm, trên mỗi CPU chỉ có một tiến trình được thực thi. Vì vậy cần giải quyết vấn đề phân chia, lựa chọn tiến trình thực thi.

> [!info] Định thời (scheduling)
> Định thời là chiến lược lựa chọn tiến trình phù hợp để thực thi, sao cho có hiệu quả cao nhất.

# Khái niệm cơ bản

Một tiến trình thường chạy trên CPU một lúc, rồi chờ nhập/xuất (I/O), rồi lại cần CPU. Chu kỳ này lặp lại cho đến khi tiến trình kết thúc.

> [!info] Burst time (CPU burst)
> Burst time là thời gian một tiến trình cần CPU trong một chu kỳ CPU – I/O. Có tài liệu gọi là service time.

| Tiêu chí            | Tiến trình hướng CPU (CPU-bound)     | Tiến trình hướng I/O (I/O-bound)              |
| ------------------- | ------------------------------------ | --------------------------------------------- |
| Cần gì nhiều        | Thời gian thực thi trên CPU          | Thời gian chờ các thao tác I/O                |
| Ở trạng thái nào lâu | Running                              | Waiting                                       |
| Xong nhanh hay chậm do | Tốc độ thực thi của CPU            | Chu kỳ đợi cho các thao tác I/O               |
| Ví dụ               | Tính tổng từ 1 đến một triệu         | Đếm số ký tự trong một tệp                    |

Chương trình hướng CPU:

```c
#include <stdio.h>

int main() {
    long long start = 1, end = 1000000, total = 0;
    for (long long i = start; i <= end; i++) {
        total += i;
    }
    printf("Sum of numbers from %lld to %lld is %lld\n", start, end, total);
    return 0;
}
```

Chương trình hướng I/O:

```c
#include <stdio.h>

int main() {
    FILE *fp;
    char filename[] = "example.txt";
    int total = 0, ch;

    fp = fopen(filename, "r");
    if (fp == NULL) {
        printf("Failed to open file %s\n", filename);
        return 1;
    }
    while ((ch = fgetc(fp)) != EOF) {
        total++;
    }
    fclose(fp);
    printf("Total number of characters in file %s is %d\n", filename, total);
    return 0;
}
```

# Các loại định thời

Bộ định thời giúp sắp xếp công việc cho CPU. Có ba bộ định thời, mỗi bộ quyết định một việc khác nhau.

![[Pasted image 20250409180733.png|Vị trí của bộ định thời dài, vừa và ngắn trên sơ đồ trạng thái tiến trình]]

## Định thời dài (long-term scheduling)

Còn được gọi là job scheduler, sắp xếp công việc cho toàn bộ hệ thống.

- Xác định chương trình nào được chấp nhận nạp vào hệ thống để thực thi, nhờ đó **điều khiển mức độ đa chương của hệ thống**. Càng nhiều tiến trình được tạo ra thì phần thời gian CPU của mỗi tiến trình càng nhỏ.
- Thường cố gắng duy trì xen lẫn giữa tiến trình hướng CPU và tiến trình hướng I/O.

## Định thời vừa (medium-term scheduling)

- Quyết định tiến trình nào được đưa vào (swap in) và đưa ra khỏi (swap out) bộ nhớ chính trong quá trình thực thi của hệ thống.
- Được thực hiện bởi thành phần quản lý bộ nhớ, xem [[Chương 7 - Quản lý bộ nhớ]].

## Định thời ngắn (short-term scheduling)

Còn được gọi là **định thời CPU**.

- Xác định tiến trình nào trong ready queue (hàng đợi sẵn sàng) sẽ được chiếm CPU để thực thi kế tiếp.
- Với hệ thống có kernel hỗ trợ đa tiểu trình (multithreaded kernel), hệ điều hành chọn kernel thread được chiếm CPU.

Bộ định thời ngắn được gọi khi có một trong các sự kiện sau:

- Ngắt thời gian (clock interrupt)
- Ngắt I/O (I/O interrupt)
- Lời gọi hệ thống (system call)
- Tín hiệu đồng bộ hóa, xem [[Chương 5 - Đồng bộ tiến trình]]

Sau đó, quyền điều khiển CPU được chuyển cho tiến trình được chọn. Quá trình chuyển đổi gồm:

1. Chuyển ngữ cảnh (context switch), xem [[Chương 3 - Tiến trình]]
2. Chuyển sang user mode
3. Nhảy đến vị trí thích hợp trong chương trình ứng dụng để chạy tiếp (địa chỉ này là giá trị PC lưu trong PCB)

> [!info] Dispatch latency
> Công việc trên gây ra phí tổn. Dispatch latency là thời gian để dừng một tiến trình và khởi động một tiến trình khác.

| Tiêu chí              | Dài                                         | Vừa                                    | Ngắn                                          |
| --------------------- | ------------------------------------------- | -------------------------------------- | --------------------------------------------- |
| Chọn gì               | Chương trình nào được vào hệ thống          | Tiến trình nào ở trong bộ nhớ chính    | Tiến trình sẵn sàng nào được chiếm CPU        |
| Chạy khi nào          | Trước khi tiến trình thực thi, không thường xuyên | Thỉnh thoảng                     | Rất thường xuyên, sau mỗi ngắt hoặc hết quantum |
| Mục tiêu              | Mức độ đa chương hợp lý, cân bằng hai loại tiến trình | Giảm tải bộ nhớ              | CPU luôn bận, đáp ứng nhanh                   |

# Các tiêu chuẩn định thời CPU

## Hướng người dùng

- **Thời gian đáp ứng (response time):** khoảng thời gian từ lúc tiến trình gửi yêu cầu thực thi đến khi yêu cầu được đáp ứng lần đầu tiên → **cực tiểu**. Quan trọng với hệ thống tương tác.
- **Thời gian hoàn thành (turnaround time):** khoảng thời gian từ lúc một tiến trình được nạp vào hệ thống đến khi tiến trình đó kết thúc → **cực tiểu**.
- **Thời gian đợi (waiting time):** tổng thời gian một tiến trình đợi trong ready queue → **cực tiểu**.

![[Pasted image 20250409182553.png|Trục thời gian của tiến trình P: đến lúc r, chạy lần đầu lúc t0, chạy ba đoạn E1, E2, E3 và kết thúc lúc f]]

Gọi $R$, $F$ và $W$ lần lượt là thời gian đáp ứng, thời gian hoàn thành và thời gian đợi của tiến trình P. Khi đó:

$$
R = t_0 - r \qquad F = f - r \qquad W = f - r - E
$$

Trong đó:

- $r$ là thời điểm P đến, $t_0$ là thời điểm P được chạy lần đầu, $f$ là thời điểm P kết thúc
- $E = E_1 + E_2 + E_3$ là thời gian P cần thực thi trên CPU (burst time)

> [!tip] Công thức cần nhớ
> Thời gian đợi = thời gian hoàn thành − burst time

## Hướng hệ thống

- **Khả năng tận dụng CPU (processor utilization):** định thời sao cho CPU càng bận càng tốt → **cực đại**
- **Tính công bằng (fairness):** tất cả tiến trình phải được đối xử như nhau
- **Thông lượng (throughput):** số tiến trình hoàn tất công việc trong một đơn vị thời gian → **cực đại**

# Các giải thuật định thời

Một giải thuật định thời gồm hai yếu tố:

- **Hàm chọn lựa (selection function):** chọn tiến trình nào trong ready queue
- **Chế độ quyết định (decision mode):** thời điểm thực thi hàm chọn lựa
	- **Không trưng dụng (non-preemptive):** tiến trình chạy cho đến khi kết thúc hoặc tự chờ I/O, không bị cắt ngang
	- **Trưng dụng (preemptive):** tiến trình có thể bị ngắt ngang để nhường cho tiến trình khác

Cả chương dùng chung một ví dụ. Độ ưu tiên: số nhỏ là ưu tiên cao.

| Tiến trình | Thời điểm đến | Burst time | Độ ưu tiên |
| ---------- | ------------: | ---------: | ---------: |
| P1         |             0 |         12 |          2 |
| P2         |             2 |          7 |          1 |
| P3         |             5 |          8 |          5 |
| P4         |             9 |          3 |          4 |
| P5         |            12 |          6 |          3 |

![[ch04-so-sanh-giai-thuat.svg|Giản đồ Gantt của cùng năm tiến trình dưới sáu giải thuật định thời, kèm thời gian chờ, đáp ứng và hoàn thành trung bình]]

| Giải thuật              | Trưng dụng? | Đợi TB | Đáp ứng TB | Hoàn thành TB | Có thể đói (starvation)? |
| ----------------------- | ----------- | -----: | ---------: | ------------: | ------------------------ |
| [[Chương 4 - Định thời CPU#FCFS|FCFS]]               | Không       |     12 |         12 |          19,2 | Không                    |
| [[Chương 4 - Định thời CPU#SJF và SRTF\|SJF]]   | Không       |    9,6 |        9,6 |          16,8 | Có                       |
| [[Chương 4 - Định thời CPU#SJF và SRTF\|SRTF]]  | Có          |    7,4 |        2,6 |          14,6 | Có                       |
| [[Chương 4 - Định thời CPU#Priority|Priority]]           | Có (hoặc không) | 10,6 |      9,2 |          17,8 | Có                       |
| [[Chương 4 - Định thời CPU#HRRN|HRRN]]               | Không       |     11 |         11 |          18,2 | Không                    |
| [[Chương 4 - Định thời CPU#Round Robin|Round Robin]], q = 4 | Có          |   15,4 |        5,8 |          22,6 | Không                    |

> [!info] Đói (starvation)
> Một tiến trình bị đói khi nó sẵn sàng chạy nhưng cứ bị tiến trình khác chen trước, có thể không bao giờ được thực thi.

## FCFS

First-Come, First-Served: tiến trình nào yêu cầu CPU trước sẽ được cấp phát CPU trước. Tiến trình thực thi cho đến khi kết thúc hoặc bị blocked do I/O.

- **Chế độ quyết định:** không trưng dụng
- **Hiện thực:** hàng đợi FIFO, giống khách xếp hàng ở ngân hàng hay bưu điện
	- Tiến trình mới xuất hiện được thêm vào cuối hàng đợi
	- Tiến trình được chọn để xử lý được lấy từ đầu hàng đợi
- **Nhược điểm:** một tiến trình dài đứng đầu làm mọi tiến trình ngắn phía sau phải chờ (convoy effect)

![[Pasted image 20250409183804.png|Lời giải ví dụ bằng FCFS trên slide]]

## SJF và SRTF

Shortest Job First: công việc ngắn thực hiện trước. Có hai chế độ:

- **SJF**, không trưng dụng: khi CPU rảnh, chọn tiến trình có burst time ngắn nhất trong hàng đợi
- **SRTF** (Shortest Remaining Time First), trưng dụng: khi có tiến trình mới xuất hiện với CPU burst nhỏ hơn thời gian còn lại (remaining time) của tiến trình đang thực thi, tiến trình mới sẽ được chọn và tiến trình đang thực thi sẽ bị dừng lại

![[Pasted image 20250409185431.png|Lời giải ví dụ bằng SJF không trưng dụng trên slide]]
![[Pasted image 20250409185456.png|Lời giải ví dụ bằng SRTF trên slide]]

> [!important] Hay gặp trong đề thi: hai tiến trình bằng nhau
> Trong SRTF, nếu tiến trình mới có thời gian cần chạy **bằng** thời gian còn lại của tiến trình đang thực thi thì giữ tiến trình hiện tại. Chuyển sang tiến trình mới chỉ tốn thêm một lần chuyển ngữ cảnh.

**Nhận xét:**

- Có thể xảy ra starvation: tiến trình có CPU burst lớn sẽ đói nếu các tiến trình có burst nhỏ liên tục đến
- SJF không trưng dụng không phù hợp cho hệ thống time-sharing
- SJF ngầm định ra độ ưu tiên theo burst time
- Tiến trình hướng CPU có độ ưu tiên thấp hơn tiến trình hướng I/O. Nhưng khi một tiến trình không làm I/O đã được chạy, nó độc chiếm CPU cho đến khi kết thúc

**Làm sao biết trước burst time?** Hệ điều hành không biết, chỉ dự đoán được từ những lần trước bằng trung bình mũ (exponential averaging):

$$
\tau_{n+1} = \alpha \, t_n + (1 - \alpha)\, \tau_n
$$

- $t_n$ là burst time thật của lần chạy thứ $n$, $\tau_n$ là giá trị đã dự đoán cho lần đó
- $\alpha$ từ 0 đến 1, càng lớn thì lần chạy gần nhất càng quan trọng

> [!example] Ví dụ
> Với $\alpha = 0{,}5$, dự đoán ban đầu $\tau_0 = 10$, các burst thật là 6, 4, 6, 4. Các dự đoán tiếp theo lần lượt là 8, 6, 6, 5.

## Priority

Mỗi tiến trình được gán một độ ưu tiên. CPU sẽ được cấp cho tiến trình có độ ưu tiên cao nhất. Có hai chế độ: trưng dụng và không trưng dụng.

> [!warning] Đọc kỹ đề
> Có nơi quy ước số nhỏ là ưu tiên cao, có nơi ngược lại. Linux và Windows cũng đánh số ngược nhau, xem [[Chương 9 - Hệ điều hành Linux và Windows]].

Việc gán độ ưu tiên có thể dựa vào:

- Yêu cầu bộ nhớ
- Số lượng tệp được mở
- Tỉ lệ thời gian dùng cho I/O trên thời gian sử dụng CPU
- Các yêu cầu bên ngoài, ví dụ số tiền người dùng trả khi thực thi công việc

**Hạn chế:** trì hoãn vô hạn định, tiến trình có độ ưu tiên thấp có thể không bao giờ được thực thi.

**Giải pháp:** làm mới (aging), độ ưu tiên của tiến trình sẽ tăng theo thời gian chờ.

![[Pasted image 20250409191239.png|Lời giải ví dụ bằng Priority trưng dụng trên slide]]

## Round Robin

Mỗi tiến trình nhận một khoảng thời gian chạy gọi là **quantum time** (q). Hết quantum mà chưa xong thì tiến trình bị ngắt, quay về cuối hàng đợi, và CPU chuyển sang tiến trình khác. RR luôn là trưng dụng.

Gọi $n$ là số lượng tiến trình trong ready queue. Không có tiến trình nào phải chờ quá $(n-1)q$ đơn vị thời gian cho đến lượt kế tiếp của nó.

> [!important] Hay gặp trong đề thi: hai trường hợp dễ nhầm
> - Tiến trình xong sớm khi quantum vẫn còn: chuyển ngay sang tiến trình khác, không chờ hết quantum.
> - Một tiến trình **mới đến đúng lúc** quantum của tiến trình trước kết thúc: xếp tiến trình mới vào hàng đợi trước, tiến trình vừa hết quantum xếp sau. Cách này giảm thời gian đáp ứng trung bình và giảm khả năng bị đói.

![[Pasted image 20250409192123.png|Lời giải ví dụ bằng Round Robin với quantum bằng 4 trên slide]]

**Hiệu suất:**

- q lớn: RR trở thành FCFS
- q không được quá nhỏ, vì tốn phí chuyển ngữ cảnh
- Thời gian đợi trung bình của RR thường khá lớn, **nhưng** thời gian đáp ứng trung bình nhỏ
- Thời gian hoàn thành trung bình thường cao hơn SJF, và không chắc sẽ được cải thiện khi quantum lớn hơn

![[Pasted image 20250409195404.png|Đồ thị thời gian hoàn thành trung bình theo quantum: đường lên xuống chứ không giảm đều]]

- RR có lợi cho tiến trình hướng CPU. Tiến trình hướng I/O chỉ dùng một phần quantum rồi bị blocked để đợi I/O, còn tiến trình hướng CPU dùng hết quantum rồi quay lại ngay ready queue
- RR ngầm giả thiết tất cả tiến trình có tầm quan trọng ngang nhau. Không thể dùng RR nếu muốn các tiến trình có độ ưu tiên khác nhau

Khi chuyển tiến trình, hệ điều hành dùng CPU chứ không phải tiến trình của người dùng: dừng thực thi, lưu tất cả thông tin, nạp thông tin của tiến trình sắp chạy.

## HRRN

Highest Response Ratio Next: chọn tiến trình kế tiếp có tỉ số phản hồi (response ratio) lớn nhất. Không trưng dụng.

$$
\text{response ratio} = \frac{\text{waiting time} + \text{burst time}}{\text{burst time}}
$$

- Tiến trình ngắn được ưu tiên, vì mẫu số nhỏ
- Tiến trình dài chờ càng lâu thì tỉ số càng lớn, nên cuối cùng cũng được chạy: không bị đói

![[ch04-hrrn.svg|Tại thời điểm 12, HRRN tính tỉ số phản hồi của bốn tiến trình đang chờ và chọn P2 vì tỉ số lớn nhất]]

![[Pasted image 20250409195918.png|Công thức HRRN và ví dụ trên slide]]

## Multilevel Queue

Ready queue được chia thành nhiều hàng đợi riêng biệt theo một số tiêu chuẩn như:

- Đặc điểm và yêu cầu định thời của tiến trình
- Foreground (tương tác với người dùng) hay background (chạy nền)

Tiến trình được gán **cố định** vào một hàng đợi, mỗi hàng đợi sử dụng giải thuật định thời riêng.

Hệ điều hành cần phải định thời cho cả các hàng đợi:

- **Fixed priority scheduling:** phục vụ từ hàng đợi có độ ưu tiên cao đến thấp. Có thể starvation
- **Time slice:** mỗi hàng đợi được nhận một khoảng thời gian chiếm CPU và phân phối cho các tiến trình trong hàng đợi khoảng thời gian đó. Ví dụ: 80% cho hàng đợi foreground định thời bằng RR và 20% cho hàng đợi background định thời bằng FCFS

![[Pasted image 20250409200627.png|Ready queue chia thành nhiều hàng đợi theo độ ưu tiên, từ tiến trình hệ thống xuống tiến trình của sinh viên]]

## Multilevel Feedback Queue

Vấn đề của multilevel queue là tiến trình không thể chuyển từ hàng đợi này sang hàng đợi khác. Cách khắc phục là cơ chế **feedback**: cho phép tiến trình di chuyển một cách thích hợp giữa các hàng đợi.

- Phân loại tiến trình dựa trên các đặc tính về CPU burst
- Sử dụng chế độ trưng dụng
- Sau một khoảng thời gian, tiến trình hướng I/O và tiến trình tương tác sẽ ở các hàng đợi có độ ưu tiên cao hơn, còn tiến trình hướng CPU sẽ ở các hàng đợi có độ ưu tiên thấp hơn
- Một tiến trình đã chờ quá lâu ở một hàng đợi có độ ưu tiên thấp có thể được chuyển đến hàng đợi có độ ưu tiên cao hơn (aging)

![[Pasted image 20250409200942.png|Ba hàng đợi có feedback: quantum 8, quantum 16 và FCFS]]

Khi thiết kế cần trả lời:

- Số lượng hàng đợi bao nhiêu là thích hợp?
- Dùng giải thuật nào ở mỗi hàng đợi?
- Làm sao để xác định thời điểm cần chuyển một tiến trình đến hàng đợi cao hơn hoặc thấp hơn?
- Khi tiến trình yêu cầu được xử lý thì đưa vào hàng đợi nào là hợp lý nhất?

# Định thời tiểu trình

> [!important] Phần đọc thêm vẫn có trong đề
> Theo lời giảng viên trên lớp, đề thi có ít nhất một câu nằm ở phần định thời tiểu trình hoặc định thời theo thời gian thực.

Trên các hệ điều hành hiện đại có hỗ trợ tiểu trình, đối tượng được định thời là tiểu trình, không phải tiến trình.

| Tiêu chí          | Tiểu trình người dùng (user thread)                 | Tiểu trình hạt nhân (kernel thread)         |
| ----------------- | --------------------------------------------------- | ------------------------------------------- |
| Ai định thời      | Thư viện quản lý tiểu trình                         | Hệ điều hành, trên tất cả CPU khả dụng      |
| Phạm vi cạnh tranh | Bên trong tiến trình: process-contention scope (PCS) | Toàn hệ thống: system-contention scope (SCS) |
| Cách thực hiện    | Thường bằng độ ưu tiên do người lập trình đặt       | Bằng giải thuật định thời của kernel        |

## Định thời đa bộ xử lý

Định thời CPU trở nên phức tạp hơn khi hệ thống có nhiều bộ xử lý. Khái niệm đa bộ xử lý có thể là một trong các dạng sau:

- CPU có nhiều lõi vật lý (multicore CPU)
- Lõi có nhiều luồng xử lý (multithreaded core)
- Hệ thống NUMA (non-uniform memory access), xem [[Chương 1 - Tổng quan về hệ điều hành]]
- Đa xử lý không đồng nhất (heterogeneous multiprocessing)

### Đa xử lý bất đối xứng (asymmetric multiprocessing)

- Tất cả các thao tác định thời, xử lý I/O được thực hiện bởi một bộ xử lý gọi là master server
- Các bộ xử lý còn lại chỉ thực thi user code
- **Ưu điểm:** đơn giản, chỉ một bộ xử lý truy xuất dữ liệu hệ thống, không cần chia sẻ dữ liệu
- **Nhược điểm:** master server có thể thành nút thắt cổ chai (bottleneck), làm giảm hiệu năng của hệ thống

![[Pasted image 20250416161828.png|So sánh đa xử lý đối xứng và đa xử lý bất đối xứng]]

### Đa xử lý đối xứng (symmetric multiprocessing, SMP)

Mỗi bộ xử lý tự định thời cho nó. Có hai cách tổ chức các tiểu trình cần định thời:

![[Pasted image 20250415212416.png|Hình a: các lõi dùng chung một ready queue. Hình b: mỗi lõi có hàng đợi riêng]]

- **Một ready queue chung (hình a):** nhiều bộ xử lý có thể chọn cùng một tiểu trình, nên hàng đợi trở thành vùng tranh chấp và phải có cơ chế khóa. Hiệu năng có thể giảm do nghẽn cổ chai
- **Mỗi bộ xử lý một hàng đợi riêng (hình b):** không bị các vấn đề khi dùng chung một hàng đợi, nên đây là hướng tiếp cận phổ biến trên các hệ thống SMP. Vấn đề mới là khối lượng công việc của các bộ xử lý có thể rất khác nhau

### Cân bằng tải (load balancing)

Một bộ xử lý có quá nhiều tải trong khi các bộ xử lý khác rỗi thì hệ thống không hiệu quả. Cân bằng tải phân phối khối lượng công việc (workload) đều nhau cho các CPU. Có hai cách:

- **Push migration:** một tác vụ đặc biệt kiểm tra định kỳ tải của từng CPU. Nếu có CPU quá tải, hệ thống di chuyển tác vụ từ CPU đó sang các CPU khác
- **Pull migration:** CPU rỗi kéo các tác vụ đang chờ từ CPU bận

### Processor affinity

> [!info] Processor affinity
> Khi một tác vụ chạy trên một bộ xử lý, bộ nhớ đệm (cache) của bộ xử lý đó lưu dữ liệu mà tác vụ truy xuất. Vì vậy tác vụ có tính liên kết với bộ xử lý.

Cân bằng tải làm mất lợi ích này. Khi một tác vụ được dời sang bộ xử lý khác:

- Cache của bộ xử lý mới phải nạp lại (repopulate)
- Cache của bộ xử lý cũ phải được giải phóng (invalidate)

Có hai dạng liên kết:

- **Liên kết mềm (soft affinity):** hệ thống cố giữ tác vụ chỉ chạy trên bộ xử lý đó, nhưng không đảm bảo
- **Liên kết cứng (hard affinity):** cho phép tiến trình chọn một tập các bộ xử lý mà nó có thể chạy trên đó

![[Pasted image 20250415214205.png|Đặt processor affinity cho một tiến trình trong Task Manager của Windows]]

# Định thời theo thời gian thực

> [!info] Hệ thống thời gian thực (real-time system)
> Là hệ thống mà kết quả không chỉ cần đúng, còn phải có **trước một hạn chót (deadline)**.

- **Soft real-time:** tác vụ quan trọng được ưu tiên trước, nhưng không cam kết xong đúng hạn. Trễ thì chất lượng giảm, ví dụ phát video
- **Hard real-time:** phải xong trước hạn chót. Trễ hạn coi như hỏng, ví dụ túi khí ô tô

Khi một sự kiện xảy ra, hệ thống mất một khoảng thời gian mới phản ứng được, gọi là **độ trễ sự kiện (event latency)**. Nó gồm hai phần:

- **Interrupt latency:** từ lúc CPU nhận ngắt đến lúc trình phục vụ ngắt bắt đầu chạy
- **Dispatch latency:** thời gian dừng tiến trình cũ và khởi động tiến trình thời gian thực. Muốn phần này nhỏ thì kernel phải cho phép trưng dụng

Tác vụ thời gian thực thường **định kỳ (periodic)**: cứ mỗi chu kỳ $p$, nó cần CPU trong thời gian $t$ và phải xong trước hạn chót $d$, với $0 \le t \le d \le p$.

## Rate Monotonic

- Độ ưu tiên **cố định**: chu kỳ càng ngắn thì ưu tiên càng cao
- Trưng dụng
- Với $N$ tác vụ, chắc chắn đúng hạn nếu tổng mức dùng CPU không vượt quá $N(2^{1/N} - 1)$. Với hai tác vụ, con số này là khoảng 83%

## Earliest Deadline First (EDF)

- Độ ưu tiên **thay đổi liên tục**: hạn chót càng gần thì ưu tiên càng cao
- Trưng dụng
- Về lý thuyết, đúng hạn miễn là tổng mức dùng CPU không quá 100%

> [!example] Ví dụ
> P1 có chu kỳ 50 ms, mỗi lần cần 25 ms. P2 có chu kỳ 80 ms, mỗi lần cần 35 ms. Hạn chót là lúc chu kỳ tiếp theo bắt đầu.
>
> Tổng mức dùng CPU: $\frac{25}{50} + \frac{35}{80} \approx 94\%$. Con số này vượt 83% nên Rate Monotonic không cam kết được, nhưng chưa tới 100% nên EDF vẫn đáp ứng.

![[ch04-thoi-gian-thuc.svg|Rate Monotonic để P2 trễ hạn ở thời điểm 80, EDF đáp ứng mọi hạn chót]]

- **Rate Monotonic:** tại thời điểm 50, P1 có chu kỳ ngắn hơn nên giành CPU của P2. Tới hạn 80, P2 mới chạy được 30 trong 35 ms: trễ hạn
- **EDF:** tại thời điểm 50, hạn của P2 là 80, gần hơn hạn 100 của P1, nên P2 được chạy tiếp và xong ở thời điểm 60

---

**Ôn tập:** [[Hệ điều hành/Ôn tập/Ôn nhanh Chương 4|Ôn nhanh Chương 4]] · **Thực hành:** [[Hệ điều hành/Thực hành/TH4 - Mô phỏng định thời CPU|TH4 - Mô phỏng định thời CPU]]
**Đọc thêm:** [CPU Scheduling, John Bell, UIC](https://www.cs.uic.edu/~jbell/CourseNotes/OperatingSystems/6_CPU_Scheduling.html)

← [[Chương 3 - Tiến trình]] · [[Hệ điều hành/index|Mục lục]] · [[Chương 5 - Đồng bộ tiến trình]] →
