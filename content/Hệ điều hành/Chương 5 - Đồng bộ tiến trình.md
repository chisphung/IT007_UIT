---
title: Chương 5 - Đồng bộ tiến trình
description: Race condition, vùng tranh chấp, các giải pháp phần mềm và phần cứng, mutex, semaphore, monitor, và ba bài toán đồng bộ kinh điển.
share_link: https://share.note.sx/36kjz4le#kdIz0OHPuMYC0yBQZ1MFWX7wCxuABKEtq9PC+H1jbgY
share_updated: 2025-04-01T09:16:57+07:00
---
> [!abstract] Chương này trả lời
> - Vì sao hai tiến trình cùng sửa một biến lại cho kết quả sai?
> - Một lời giải đúng phải thỏa mãn những yêu cầu nào?
> - Mutex, semaphore và monitor khác nhau ra sao, dùng thế nào?

# Race condition

## Bài toán producer – consumer

- **Producer** (bên sản xuất) luôn tăng số lượng sản phẩm, **consumer** (bên tiêu thụ) giảm số lượng sản phẩm
- Biến toàn cục `count` dùng để quản lý lượng sản phẩm này
- Mỗi bên chạy trong một vòng `while(1)`. Hai tiến trình thực thi đồng thời, CPU chuyển qua lại giữa chúng

Biến `count` trong trường hợp này được gọi là **dữ liệu chia sẻ (shared data)**.

Sản phẩm được đặt trong một **bộ đệm vòng (circular buffer)** có `BS` ô. Vị trí kế tiếp được tính theo công thức sau, để quay lại vị trí ban đầu khi đi hết mảng:

```c
index = (index + 1) % BS;
```

![[Pasted image 20250323125719.png|Mã của producer tăng count và consumer giảm count trong vòng lặp]]

### Vì sao kết quả sai?

`count++` và `count--` trông như một lệnh, nhưng CPU phải làm ba bước: đưa dữ liệu từ RAM vào thanh ghi (register), tính toán trên thanh ghi, sau đó ghi lại vào `count`.

![[Pasted image 20250323131714.png|count++ và count-- tách thành ba lệnh máy: nạp vào thanh ghi, tính, ghi lại]]

Nếu CPU chuyển sang tiến trình khác ở giữa ba bước này, ví dụ khi quantum chỉ đủ cho 2 lệnh, thì một lần cập nhật bị mất:

![[ch05-race-condition.svg|Chạy lần lượt cho kết quả 5; bị ngắt sau mỗi hai lệnh cho kết quả sai là 4.]]

![[Pasted image 20250323131959.png|Slide: thứ tự thực thi khi hai tiến trình chạy lần lượt]]
![[Pasted image 20250323132129.png|Slide: thứ tự thực thi khi quantum bằng hai chu kỳ, dữ liệu không nhất quán]]

Dữ liệu không còn nhất quán (data inconsistency), vì các lệnh bị đan xen nhau.

## Bài toán cấp phát PID

- Hai tiến trình P0 và P1 cùng gọi hàm `fork()`
- Biến `next_available_pid` được kernel sử dụng để tạo ra PID cho tiến trình mới
- P0 và P1 đồng thời yêu cầu PID cho tiến trình con và nhận được **kết quả giống nhau**

![[Pasted image 20250323132939.png|P0 và P1 cùng gọi fork, cả hai con đều nhận PID 2615.]]

Vì vậy cần có một cơ chế để ngăn P0 và P1 đồng thời yêu cầu cấp PID.

> [!info] Race condition (tranh chấp)
> Là hiện tượng các tiến trình truy cập đồng thời vào dữ liệu được chia sẻ, và kết quả cuối cùng phụ thuộc vào **thứ tự** thực thi của các tiến trình đó. Race condition có thể dẫn đến dữ liệu không nhất quán.

**Cách giải quyết:** đảm bảo mỗi thời điểm chỉ có một tiến trình được thao tác trên dữ liệu chia sẻ. Muốn vậy, cần cơ chế **đồng bộ** hoạt động của các tiến trình.

# Vấn đề vùng tranh chấp

> [!info] Vùng tranh chấp (critical section, CS)
> Là đoạn code mà tiến trình thực hiện thao tác lên dữ liệu được chia sẻ, ví dụ thay đổi, cập nhật, ghi. Khi một tiến trình đang ở trong vùng tranh chấp thì các tiến trình khác không được thao tác trên dữ liệu đó.

Mỗi tiến trình có dạng sau. *Entry section* xin phép vào, *exit section* báo đã ra, *remainder section* (RS) là phần code còn lại.

![[Pasted image 20250323134417.png|Cấu trúc của tiến trình: entry section, critical section, exit section, remainder section]]

## Yêu cầu dành cho lời giải

Một lời giải đúng phải thỏa mãn **ba** yêu cầu:

1. **Mutual exclusion** (loại trừ hỗ tương): khi tiến trình P đang thực thi trong vùng CS của nó, không tiến trình nào khác được vào vùng CS tương ứng
2. **Progress** (tiến triển): một tiến trình đang ở ngoài vùng CS không được **cản trở** tiến trình khác vào vùng CS
3. **Bounded waiting** (chờ đợi có giới hạn): thời gian chờ để được vào vùng tranh chấp phải có hạn định, không tiến trình nào chờ mãi mãi

> [!warning] Hai tình trạng cần tránh
> - **Deadlock:** P chờ Q, Q cũng chờ P, cả hai cùng đứng yên. Xem [[Chương 6 - Deadlock]]
> - **Starvation (đói):** một tiến trình cứ bị tiến trình khác chen trước, không bao giờ tới lượt

![[Pasted image 20250323135412.png|Bảng so sánh starvation và deadlock]]

# Các nhóm giải pháp

> [!info] Thao tác đơn nguyên (atomic)
> Là thao tác không bị chia cắt: đã bắt đầu thì chạy đến hết, không bị xen ngang.

![[ch05-cac-giai-phap.svg|Ba nhóm giải pháp: phần mềm, phần cứng, và công cụ của hệ điều hành cùng ngôn ngữ lập trình]]

Có thể phân loại theo cách chờ:

- **Busy waiting:** tiến trình chờ bằng vòng lặp, vẫn tiêu thụ CPU trong khi chờ. Không đòi hỏi sự trợ giúp của hệ điều hành
- **Sleep and wakeup:** tiến trình từ bỏ CPU khi chưa được vào vùng CS, tới lượt thì được đánh thức. Cần hệ điều hành hỗ trợ

![[Pasted image 20250518175214.png|Bảng so sánh busy waiting với sleep and wakeup]]

# Giải pháp phần mềm

Các giải pháp này chỉ giả sử rằng load (đọc một biến) và store (ghi một biến) là hai thao tác đơn nguyên.

## Giải pháp 1: biến turn (luân phiên)

- Dành cho 2 tiến trình Pi và Pj
- Hai tiến trình chia sẻ một biến `turn`, cho biết tiến trình nào tới lượt. `turn` được khởi tạo là i

![[Pasted image 20250323140224.png|Mã của tiến trình Pi dùng biến turn]]

```c
while (turn == j);   /* chưa tới lượt mình thì chờ */
/* critical section */
turn = j;            /* nhường lượt cho Pj */
/* remainder section */
```

> [!tip] Đọc vòng lặp chờ thế nào cho đúng?
> `while (turn == j);` có thân rỗng. Khi `turn` còn bằng j, Pi quay mãi trong vòng lặp, đó là busy waiting. Khi `turn` đổi thành i, điều kiện sai và Pi đi tiếp vào vùng CS. Đừng viết ngược thành `while (turn == i);`: khi đó Pi dừng lại đúng lúc tới lượt mình.

![[Pasted image 20250323140402.png|Trong vòng lặp chờ có một thao tác load, trong exit section có một thao tác store]]

### Kiểm tra tính đảm bảo

- **Mutual exclusion:** đảm bảo, vì `turn` không thể vừa bằng i vừa bằng j

![[Pasted image 20250323141023.png|Giải thích: turn chỉ mang một giá trị tại một thời điểm nên chỉ một tiến trình được vào]]

- **Progress:** không đảm bảo. Hai tiến trình bắt buộc phải thay phiên nhau. Giả sử remainder section của P1 rất dài còn của P0 rất ngắn. P0 đã trả lượt cho P1, giờ muốn vào lại, nhưng P1 chưa cần vào nên chưa trả `turn = 0`. P0 phải chờ dù không ai ở trong vùng CS
- **Bounded waiting:** không đảm bảo. P0 không biết phải chờ bao lâu, vì điều đó phụ thuộc vào remainder section của P1

![[Pasted image 20250323141440.png|Ví dụ bounded waiting không được đảm bảo khi remainder section của P1 rất dài]]

Một biến thể khác dùng biến cờ hiệu `flag` thay cho `turn`. Nó đảm bảo mutual exclusion nhưng không đảm bảo progress: nếu cả hai cùng đặt cờ thì cả hai chờ nhau.

![[Pasted image 20250512162257.png|So sánh giải thuật luân phiên dùng turn và giải thuật cờ hiệu dùng flag]]

## Giải pháp Peterson

Kết hợp cả hai ý tưởng trên, dành cho 2 tiến trình. Hai tiến trình cùng chia sẻ:

- `turn`: tiến trình nào đến lượt
- `flag[2]` (kiểu bool): tiến trình đã sẵn sàng vào vùng CS chưa

```c
flag[i] = true;                  /* tôi muốn vào */
turn = j;                        /* nhưng nhường bạn trước */
while (flag[j] && turn == j);    /* chờ khi bạn muốn vào và đang là lượt bạn */
/* critical section */
flag[i] = false;                 /* tôi đã ra */
/* remainder section */
```

![[Pasted image 20250323142532.png|Mã của tiến trình Pi trong giải pháp Peterson, có chú thích từng bước]]
![[Pasted image 20250323152702.png|Đoạn giải thích giải pháp Peterson trong giáo trình tiếng Anh]]

### Đánh giá

- **Mutual exclusion:** đảm bảo. Nếu cả hai cùng muốn vào thì `turn` chỉ giữ lại giá trị được ghi sau cùng, nên chỉ một tiến trình thoát được vòng lặp chờ
- **Progress:** đảm bảo. Nếu P0 không vào CS thì `flag[0]` là false, P0 không ngăn cản P1 vào CS, và ngược lại
- **Bounded waiting:** đảm bảo. P1 phải chờ tối đa một lần P0 vào vùng tranh chấp. CS thường rất nhỏ nên thời gian chờ sẽ không dài

### Giải pháp Peterson và kiến trúc hiện đại

Để chạy nhanh hơn, máy tính hiện đại có thể **sắp xếp lại** các lệnh không phụ thuộc nhau. Với tiến trình đa tiểu trình, việc này có thể dẫn đến kết quả không nhất quán hoặc không dự đoán được.

![[Pasted image 20250323145023.png|Thread 1 chờ flag rồi in x; thread 2 gán x bằng 100 rồi bật flag]]

Kết quả kỳ vọng được in ra là 100. Nhưng nếu thread 2 bị sắp xếp lại, bật `flag` trước khi gán `x`, thì thread 1 có thể in ra 0:

![[Pasted image 20250323145251.png|Thread 2 sau khi bị sắp xếp lại: flag được bật trước, x được gán sau]]

Để đảm bảo giải pháp Peterson thực hiện được đúng, ta phải có [[Chương 5 - Đồng bộ tiến trình#Memory barrier|Memory barrier]].

## Giải thuật Bakery

Dùng được cho **n** tiến trình. Ý tưởng giống lấy số ở tiệm bánh:

- Mỗi tiến trình nhận một con số, tiến trình giữ số nhỏ nhất được vào CS
- Nếu hai tiến trình có cùng số thì so sánh chỉ số tiến trình: Pi vào trước Pj nếu i < j
- Khi ra khỏi CS, tiến trình đặt lại số của mình bằng 0

![[Pasted image 20250512162617.png|Mã và giải thích giải thuật Bakery]]

# Giải pháp phần cứng

## Cấm ngắt

Trước khi vào CS thì gọi `disable_interrupts()`, ra khỏi CS thì gọi `enable_interrupts()`. Không có ngắt thì CPU không thể chuyển sang tiến trình khác.

- **Hệ thống một bộ xử lý:** đảm bảo mutual exclusion, nhưng ảnh hưởng đến các thành phần dùng ngắt như system clock
- **Hệ thống nhiều bộ xử lý:** **không** đảm bảo. Chỉ CPU thực thi lệnh bị cấm ngắt, các CPU khác vẫn truy cập được bộ nhớ chia sẻ

![[Pasted image 20250512162700.png|So sánh cấm ngắt trên hệ thống một bộ xử lý và nhiều bộ xử lý]]

## Chỉ thị TSL (Test and Set Lock)

Phần cứng cung cấp một lệnh **đơn nguyên**: đọc giá trị cũ của `lock`, đồng thời đặt `lock = true`.

```c
while (TestAndSet(&lock));   /* giá trị cũ là true: đã có người khóa, chờ */
/* critical section */
lock = false;
/* remainder section */
```

- Đảm bảo mutual exclusion
- **Không** đảm bảo bounded waiting: tiến trình nào được vào CS kế tiếp là tùy ý, nên có thể xảy ra starvation

![[Pasted image 20250512162733.png|Mã của TestAndSet, cách dùng và đặc điểm]]

## Giải thuật Swap

Tương tự TSL, nhưng lệnh đơn nguyên ở đây là hoán đổi giá trị của hai biến: biến chia sẻ `lock` và biến cục bộ `key`. Tiến trình nào đổi được `key` thành false, tức là thấy `lock` đang false, thì được vào CS.

![[Pasted image 20250512162632.png|Mã của lệnh Swap, cách dùng và đặc điểm]]

## Memory barrier

> [!info] Memory model
> Là quy tắc cho biết khi một bộ xử lý ghi vào bộ nhớ thì các bộ xử lý khác thấy thay đổi đó **khi nào**.

Hai mô hình bộ nhớ phổ biến:

- **Sắp xếp mạnh (strongly ordered):** thay đổi trên một bộ xử lý được các bộ xử lý khác biết ngay lập tức
- **Sắp xếp yếu (weakly ordered):** thay đổi trên một bộ xử lý có thể không được các bộ xử lý khác biết ngay lập tức

![[Pasted image 20250324131236.png|Định nghĩa hai mô hình bộ nhớ trong giáo trình tiếng Anh]]

**Memory barrier** là một lệnh bắt buộc mọi thay đổi trong bộ nhớ phải được truyền tải đến tất cả các bộ xử lý khác. Khi lệnh này được thực hiện, mọi thao tác load và store phía **trước** nó phải hoàn thành rồi các thao tác load và store phía **sau** mới được thực hiện. Do đó, dù các lệnh có bị sắp xếp lại, chúng cũng không vượt qua được memory barrier.

Quay lại ví dụ ở phần Peterson, thêm memory barrier thì thread 1 chắc chắn in ra 100:

![[Pasted image 20250323175142.png|Đặt memory barrier giữa hai lệnh của thread 1 và giữa hai lệnh của thread 2.]]

# Mutex lock

> [!info] Mutex
> Viết tắt của *mutual exclusion*. Xem vùng CS là một căn phòng thì mutex là ổ khóa của phòng đó.

- `acquire()`: xin khóa. Nếu khóa không có sẵn (`available == false`) thì phải chờ; nếu có thì lấy khóa, đặt `available = false`
- `release()`: trả khóa, đặt `available = true`
- Hai thao tác này phải được thực hiện đơn nguyên

![[Pasted image 20250324132028.png|Mã của acquire và release trong mutex dùng busy waiting]]

Mutex chờ bằng busy waiting còn được gọi là **spinlock**.

## Mutex không busy waiting

Để tránh busy waiting, ta cho tiến trình ngủ khi khóa đang đóng, và đánh thức khi khóa được mở. Hệ điều hành cung cấp hai thao tác:

- **block:** chuyển tiến trình từ running → waiting. Trong lúc đó CPU chạy được tiến trình khác
- **wakeup:** chuyển tiến trình từ waiting → ready

![[Pasted image 20250324132403.png|Thay while bằng if và block trong acquire, thêm wakeup trong release]]

## Cách sử dụng mutex lock

![[Pasted image 20250324132940.png|Năm bước: khai báo và khởi tạo, xin khóa, thực hiện CS, mở khóa, hủy khóa]]

- Mutex lock thường được khai báo toàn cục và được khởi tạo trong hàm `main`
- Cần xác định đúng vùng tranh chấp trước, rồi mới đặt `acquire` và `release` quanh nó

![[Pasted image 20250324134656.png|Ví dụ pthread, phần 1: khai báo mutex và hai tiểu trình tăng, giảm count]]
![[Pasted image 20250324134704.png|Ví dụ pthread, phần 2: khởi tạo mutex, tạo hai tiểu trình, hủy mutex trong main]]

**Nhược điểm:** tại một thời điểm chỉ có **một** tiến trình truy cập được vào CS. Khi cần đồng bộ nhiều tiến trình hoặc nhiều tài nguyên, phải có công cụ linh hoạt hơn.

# Semaphore

> [!info] Semaphore
> Là một công cụ đồng bộ linh hoạt hơn mutex. Về bản chất, semaphore là một biến số nguyên, ngoài lúc khởi tạo thì chỉ có thể truy cập qua hai thao tác đơn nguyên: `wait()` và `signal()`, còn gọi là `P()` và `V()`.

Hãy hình dung semaphore là **số bàn trống** của một quán ăn:

- `wait()`: xin một tài nguyên, giống như xin một bàn. Số bàn trống **giảm** 1
- `signal()`: trả lại một tài nguyên, giống như trả bàn. Số bàn trống **tăng** 1

![[ch05-semaphore-ban-trong.svg|Semaphore bằng 2 như quán có hai bàn: khách thứ ba phải ngủ chờ tới khi có người trả bàn]]

![[Pasted image 20250324135759.png|Định nghĩa wait và signal dùng busy waiting]]

## Phân loại semaphore

- **Counting semaphore:** giá trị là một số nguyên không giới hạn
- **Binary semaphore:** chỉ mang giá trị 0 và 1, hoạt động giống mutex

## Hiện thực semaphore

Bản thân semaphore cũng là dữ liệu chia sẻ. Hai thao tác `S--` và `S++` cùng tác động lên một biến, nên `wait()` và `signal()` cũng là vùng tranh chấp. Phải đảm bảo không có hai tiến trình cùng lúc ở trong `wait()` và `signal()` của cùng một semaphore.

![[Pasted image 20250324140755.png|Nhận xét về busy waiting trong vùng tranh chấp của semaphore]]

### Semaphore không busy waiting

Mỗi semaphore gồm hai thành phần:

- **Giá trị** (`value`)
- **Danh sách** các tiến trình đang bị blocked trên semaphore đó (`list`), thường giải phóng theo thứ tự FIFO

Hệ điều hành cung cấp hai thao tác `block()` và `wakeup()` như ở phần mutex.

```c
wait(semaphore *S) {
    S->value--;
    if (S->value < 0) {
        /* thêm tiến trình này vào S->list */
        block();
    }
}

signal(semaphore *S) {
    S->value++;
    if (S->value <= 0) {
        /* lấy một tiến trình P ra khỏi S->list */
        wakeup(P);
    }
}
```

![[Pasted image 20250324141334.png|So sánh định nghĩa wait và signal có busy waiting và không busy waiting]]
![[Pasted image 20250324141845.png|Ví dụ ba tiến trình A, B, C cùng dùng một semaphore khởi tạo là một: giá trị giảm tới âm hai rồi tăng trở lại]]

> [!important] Đọc giá trị của semaphore S
> - `S->value >= 0`: số lần các tiến trình có thể gọi `wait(S)` mà không bị blocked. S = 5 thì gọi được 5 lần
> - `S->value < 0`: giá trị tuyệt đối là số tiến trình đang đợi trên S. S = −5 thì có 5 tiến trình đang đợi

**Bảo vệ `wait(S)` và `signal(S)` bằng cách nào?**

- **Hệ thống một bộ xử lý:** cấm ngắt. Cách này không làm việc trên hệ thống nhiều bộ xử lý
- **Hệ thống nhiều bộ xử lý:** dùng giải pháp phần mềm (Dekker, Peterson) hoặc phần cứng (TestAndSet, Swap)

Vùng tranh chấp của `wait(S)` và `signal(S)` rất nhỏ, khoảng 10 lệnh, nên chi phí busy waiting ở đây rất thấp.

## Ứng dụng của semaphore

### Đảm bảo mutual exclusion

- Semaphore hoạt động như một khóa mutex, bảo vệ CS bằng `wait()` và `signal()`
- **Khởi tạo bằng 1:** chỉ tiến trình nào gọi `wait()` trước mới được vào CS
- Nếu khởi tạo lớn hơn 1, sẽ có hơn một tiến trình gọi `wait()` mà không bị blocked, cùng vào vùng tranh chấp. Khi đó loại trừ hỗ tương không được đảm bảo

![[Pasted image 20250329175756.png|Ba tiến trình dùng chung semaphore sem1 khởi tạo bằng một để bảo vệ CS]]

### Đảm bảo thứ tự thực thi

Đồng bộ P1 và P2 sao cho S1 luôn thực thi trước S2. **Khởi tạo `synch = 0`**:

```c
/* P1 */            /* P2 */
S1;                 wait(synch);
signal(synch);      S2;
```

- Nếu P1 chạy trước: S1 xong, `signal()` tăng `synch` lên 1, P2 qua được `wait()`
- Nếu P2 chạy trước: `synch` đang bằng 0 nên P2 bị blocked ở `wait()`. Khi P1 làm xong S1 và gọi `signal()`, P2 mới được đánh thức

![[Pasted image 20250329182513.png|S1 rồi signal synch ở P1; wait synch rồi S2 ở P2.]]

**Mở rộng: hai chiều.** Cần A1 và B1 đều xong trước A2 và B2. Mỗi tiến trình báo cho bên kia bằng một semaphore riêng, cả hai khởi tạo bằng 0:

![[Pasted image 20250329184424.png|Lời giải: A1, signal s1, wait s2, A2 ở tiến trình A; B1, signal s2, wait s1, B2 ở tiến trình B]]

### Đảm bảo điều kiện

Đồng bộ producer và consumer sao cho `sells <= products`:

1. **Dựa vào điều kiện, xác định tài nguyên:** số lần `sells` được tăng là số hàng còn lại trong kho (stock)
2. **Xác định số lượng semaphore:** quản lý một tài nguyên, nên cần một semaphore
3. **Đặt `wait()` và `signal()`:** bán thì xin hàng, làm ra thì trả hàng vào kho
4. **Dựa vào trạng thái ban đầu, xác định giá trị khởi tạo:** kho rỗng, nên `sem = 0`

```c
/* Bán hàng */      /* Sản xuất */
wait(sem);          products++;
sells++;            signal(sem);
```

Chương trình chạy được nằm ở [[Hệ điều hành/Thực hành/TH5 - Đồng bộ tiến trình|TH5]].

## Dùng sai semaphore có thể gây deadlock

![[Pasted image 20250329185716.png|P1 gọi wait S rồi wait Q; P2 gọi wait Q rồi wait S]]
![[Pasted image 20250329185856.png|Thứ tự thực thi khiến P1 và P2 cùng bị blocked, dẫn đến deadlock]]

**Giải quyết:** cho hai tiến trình xin các semaphore theo **cùng một thứ tự**.

![[Pasted image 20250329185920.png|Đổi thứ tự hai lệnh wait của P1 cho giống P2.]]

# Monitor

> [!info] Monitor
> Là một kiểu dữ liệu trừu tượng, đóng gói dữ liệu chia sẻ cùng các hàm thao tác trên nó. Ngôn ngữ lập trình tự đảm bảo mỗi thời điểm chỉ một tiến trình ở trong monitor.

Monitor gồm:

- **Local variables:** các biến khai báo trong monitor, chỉ có thể truy cập bởi các hàm của monitor
- **Procedures:** tập các thao tác do lập trình viên định nghĩa và **được thực thi theo mutual exclusion**. Các thủ tục này truy cập được các biến nội bộ ở trên
- **Initialization code:** mã khởi tạo

![[Pasted image 20250329190354.png|Mã giả của một monitor: biến chia sẻ, các thủ tục và mã khởi tạo]]

**Hiện thực monitor** bằng semaphore: mỗi thủ tục được bọc giữa `wait(mutex)` và `signal(mutex)`, nên mutual exclusion được đảm bảo cho từng thủ tục.

![[Pasted image 20250329190614.png|Hiện thực monitor với semaphore mutex khởi tạo bằng một]]

**Đặc điểm của monitor:**

![[Pasted image 20250329190713.png|Mô hình monitor: dữ liệu chia sẻ, các thao tác, và hàng đợi các tiến trình muốn vào]]
![[Pasted image 20250329190911.png|Tiến trình vào monitor bằng cách gọi thủ tục; mỗi thời điểm chỉ một tiến trình được vào]]

## Condition variable

Condition variable cho phép tiến trình **đợi bên trong monitor**.

- Khai báo: `condition x, y;`
- Chỉ có hai thao tác:
	- `x.wait()`: tiến trình gọi thao tác này sẽ bị blocked trên x, cho đến khi có tiến trình khác gọi `x.signal()`
	- `x.signal()`: phục hồi **một** tiến trình đang bị blocked trên x. Nếu không có tiến trình nào bị blocked thì **không có tác dụng**

> [!warning] Khác với semaphore
> `signal()` của semaphore luôn tăng giá trị, nên "để dành" được cho lần `wait()` sau. `x.signal()` của condition variable không để dành được.

Ví dụ đảm bảo S1 thực thi trước S2 bằng monitor:

![[Pasted image 20250330152108.png|Monitor có biến done và condition x: F1 làm S1, đặt done rồi signal; F2 nếu done còn false thì wait rồi làm S2.]]
![[Pasted image 20250330152336.png|Câu hỏi trắc nghiệm: khi có condition variable, tiến trình có thể chờ thêm trong hàng chờ của biến điều kiện]]

# Liveness

> [!info] Liveness
> Là thuật ngữ để chỉ một tập các tính chất mà hệ thống phải thỏa mãn để đảm bảo tiến trình thực sự chạy được.

Khi dùng mutex hay semaphore, một tiến trình có thể phải chờ đợi vô thời hạn. Như vậy là vi phạm progress và bounded waiting. Chờ đợi không giới hạn là ví dụ tiêu biểu của việc liveness thất bại.

- **Deadlock:** hai hay nhiều tiến trình chờ đợi không giới hạn một sự kiện, mà sự kiện đó chỉ có thể được tạo ra bởi một trong các tiến trình đang chờ. Xem [[Chương 6 - Deadlock]]
- **Starvation:** một tiến trình có thể không bao giờ được thoát ra khỏi hàng đợi của semaphore mà nó đang chờ
- **Priority inversion** (đảo ngược độ ưu tiên): tiến trình có độ ưu tiên thấp giữ khóa mà tiến trình có độ ưu tiên cao đang cần. Có thể giải quyết bằng *priority inheritance protocol*: tạm nâng độ ưu tiên của tiến trình đang giữ khóa để nó mau xong

# Các bài toán đồng bộ kinh điển

## Bounded-buffer

- Khi **thêm** một phần tử vào mảng, phải đảm bảo mảng chưa đầy
- Khi **xóa** một phần tử khỏi mảng, phải đảm bảo mảng không rỗng

![[Pasted image 20250330213207.png|Mảng đầy thì không thể thêm tiếp; mảng rỗng thì không thể xóa tiếp]]

**Bước 1: xác định tài nguyên và vùng tranh chấp**

- Tài nguyên 1: số vị trí có thể thêm (ô trống)
- Tài nguyên 2: số vị trí có thể xóa (ô đầy)
- Vùng tranh chấp: đoạn code truy cập mảng `buffer` và biến `count`, cần mutual exclusion

![[Pasted image 20250330213618.png|Vùng tranh chấp của producer và consumer là phần truy cập buffer và count]]

**Bước 2: khởi tạo semaphore**

| Semaphore | Ý nghĩa                        | Khởi tạo |
| --------- | ------------------------------ | -------: |
| `empty`   | Số ô còn trống                 |        n |
| `full`    | Số ô đã đầy                    |        0 |
| `mutex`   | Bảo vệ vùng tranh chấp         |        1 |

![[Pasted image 20250330213717.png|empty đếm ô trống, full đếm ô đầy; ban đầu mảng rỗng nên empty bằng n và full bằng không]]

**Bước 3: đặt wait và signal**

- `wait(empty)`: còn ô trống nào để thêm không?
- `wait(full)`: còn ô đầy nào để xóa không?
- `signal(full)`: vừa thêm một phần tử, có thêm một ô đầy
- `signal(empty)`: vừa xóa một phần tử, có thêm một ô trống

![[Pasted image 20250330214921.png|Mã producer: wait empty, wait mutex, thêm vào buffer, signal mutex, signal full]]
![[Pasted image 20250330221622.png|Mã consumer: wait full, wait mutex, lấy khỏi buffer, signal mutex, signal empty]]

> [!warning] Không được đổi thứ tự hai lệnh wait
> Nếu gọi `wait(mutex)` trước `wait(empty)`, khi mảng đầy thì producer ngủ mà vẫn giữ `mutex`. Consumer không vào được để lấy bớt: deadlock. Thứ tự hai lệnh `signal` thì không gây deadlock.

## Readers – Writers

Dữ liệu được chia sẻ giữa các tiến trình đang thực thi đồng thời:

- **Reader:** chỉ đọc dữ liệu, không cập nhật
- **Writer:** có thể vừa đọc vừa ghi dữ liệu

**Yêu cầu:** cho phép nhiều reader cùng đọc đồng thời, nhưng chỉ một writer được phép truy cập dữ liệu tại một thời điểm.

| Tiêu chí        | Biến thể 1: ưu tiên reader                                        | Biến thể 2: ưu tiên writer                                               |
| --------------- | ----------------------------------------------------------------- | ------------------------------------------------------------------------ |
| Quy tắc         | Khi một reader đang đọc, các reader khác cũng được vào đọc chung  | Khi một writer đang chờ, không reader mới nào được vào                   |
| Ai có thể bị đói | Writer                                                           | Reader                                                                   |

![[Pasted image 20250406170539.png|Biến thể 1: R1 đang đọc, các reader đến sau vẫn vào được, writer W1 phải chờ]]

### Lời giải biến thể 1

Các dữ liệu được chia sẻ:

- Cơ sở dữ liệu, biến, mảng…
- `rw_mutex`: semaphore khởi tạo là 1, bảo vệ dữ liệu
- `read_count`: khởi tạo là 0, đếm số reader đang đọc
- `mutex`: semaphore khởi tạo là 1, bảo vệ `read_count`

![[Pasted image 20250406170952.png|Mã reader: reader đầu tiên gọi wait rw_mutex, reader cuối cùng gọi signal rw_mutex]]
![[Pasted image 20250406211812.png|Mã writer: wait rw_mutex, cập nhật dữ liệu, signal rw_mutex]]

- Reader **đầu tiên** khóa dữ liệu thay cho cả nhóm, reader **cuối cùng** mở khóa
- Nếu một writer đang ở trong CS và có n reader đang đợi, thì **một** reader đợi trong hàng đợi của `rw_mutex`, và **n − 1** reader còn lại đợi trong hàng đợi của `mutex`
- Khi writer thực thi `signal(rw_mutex)`, hệ thống có thể phục hồi một trong các reader đang đợi hoặc một writer đang đợi

## Dining Philosophers (bữa ăn của các triết gia)

- Giả sử có n triết gia ngồi quanh một chiếc bàn tròn với tô cơm ở giữa
- Họ chỉ dành thời gian để làm hai việc: suy nghĩ và ăn, không tương tác với người bên cạnh
- Thi thoảng một triết gia sẽ cầm lên hai chiếc đũa (mỗi lần một chiếc). Phải có đủ hai chiếc mới ăn được, ăn xong thì trả lại
- Số chiếc đũa cũng là n

![[Pasted image 20250406213826.png|Năm triết gia quanh bàn tròn, giữa hai người có một chiếc đũa]]

Với 5 triết gia, dữ liệu được chia sẻ là tô cơm và mảng semaphore `chopstick[5]`, tất cả được khởi tạo là 1.

![[Pasted image 20250406214039.png|Đánh số triết gia và đũa: triết gia thứ i dùng đũa i và đũa i cộng một]]
![[Pasted image 20250406214132.png|Mã của triết gia thứ i: chờ đũa trái, chờ đũa phải, ăn, trả đũa trái, trả đũa phải]]

> [!warning] Lời giải này có thể deadlock
> Nếu cả 5 triết gia cùng lúc cầm chiếc đũa bên trái thì không còn chiếc nào cho tay phải. Tất cả chờ nhau mãi mãi.

**Một số giải pháp tránh deadlock:**

- Cho phép tối đa 4 triết gia ngồi vào bàn
- Chỉ cho phép triết gia cầm đũa khi cả hai chiếc đũa sẵn sàng. Hành động cầm đũa phải nằm trong CS
- Giải pháp bất đối xứng: triết gia ở vị trí lẻ cầm đũa bên trái trước rồi đến bên phải, triết gia ở vị trí chẵn cầm đũa bên phải trước rồi đến bên trái

Lưu ý: các giải pháp này tránh được deadlock, nhưng starvation vẫn có thể xảy ra.

### Giải pháp sử dụng monitor

Triết gia chỉ cầm đũa khi cả hai chiếc đã sẵn sàng.

- `enum {THINKING, HUNGRY, EATING} state[5];` lưu trạng thái của từng triết gia
- Triết gia thứ i chỉ có thể đặt `state[i] = EATING` khi cả hai người kế bên đang không ăn:

![[Pasted image 20250406214713.png|Điều kiện để ăn: state của người bên trái và của người bên phải đều khác EATING]]

- `condition self[5];` cho phép triết gia thứ i tự trì hoãn khi đang đói nhưng chưa thể cầm đũa:

![[Pasted image 20250406214851.png|Khai báo và cách dùng condition self trong monitor của bài toán triết gia]]

---

**Ôn tập:** [[Hệ điều hành/Ôn tập/index|Trang ôn tập]] · **Thực hành:** [[Hệ điều hành/Thực hành/TH5 - Đồng bộ tiến trình|TH5 - Đồng bộ tiến trình]]
**Đọc thêm:** [Bài giảng của thầy cô khoa Khoa học và Kỹ thuật Máy tính, Đại học Bách khoa TP.HCM](http://www.cse.hcmut.edu.vn/~hungnq/courses/lopchuyendoi)

← [[Chương 4 - Định thời CPU]] · [[Hệ điều hành/index|Mục lục]] · [[Chương 6 - Deadlock]] →
