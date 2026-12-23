---
title: Chương 7 - Quản lý bộ nhớ
description: Địa chỉ luận lý và vật lý, chuyển đổi địa chỉ, dynamic linking và loading, phân mảnh, các chiến lược cấp phát, phân trang, TLB, EAT và swapping.
---
> [!abstract] Chương này trả lời
> - Vì sao hai tiến trình dùng cùng một địa chỉ mà không đụng nhau?
> - Bộ nhớ trống vẫn nhiều mà không nạp được chương trình là vì sao?
> - Phân trang đổi địa chỉ luận lý thành địa chỉ vật lý như thế nào?

# Khái niệm cơ sở

- Chương trình phải được mang vào bộ nhớ và đặt trong một tiến trình thì mới được xử lý
- **Input queue:** tập hợp những tiến trình trên đĩa đang chờ được mang vào bộ nhớ để thực thi
- Chương trình của người dùng trải qua nhiều bước trước khi được xử lý:

![[Pasted image 20250429075923.png|Từ mã nguồn qua compiler, linker, loader rồi vào bộ nhớ, ứng với compile time, load time và execution time]]

> [!info] Quản lý bộ nhớ
> Là công việc của hệ điều hành, với sự hỗ trợ của phần cứng, nhằm phân phối, sắp xếp các tiến trình trong bộ nhớ sao cho hiệu quả. **Mục tiêu:** nạp càng nhiều tiến trình vào bộ nhớ càng tốt.

Trong hầu hết các hệ thống, **kernel chiếm một phần cố định của bộ nhớ**, phần còn lại phân phối cho các tiến trình. Vì hệ điều hành cũng tốn bộ nhớ nên không phải thiết bị nào cũng dùng hệ điều hành.

## Các yêu cầu đối với quản lý bộ nhớ

- **Cấp phát** bộ nhớ cho các tiến trình
- **Tái định vị (relocation):** khi [[Chương 7 - Quản lý bộ nhớ#Cơ chế hoán vị (swapping)|swapping]], tiến trình bị đưa ra đĩa rồi nạp lại. Vị trí cũ có thể đã cấp phát cho tiến trình khác, nên phải đặt nó vào vị trí mới
- **Bảo vệ:** kiểm tra truy xuất bộ nhớ có hợp lệ không
- **Chia sẻ:** cho phép các tiến trình chia sẻ vùng nhớ chung
- **Kết gán** địa chỉ nhớ luận lý của người dùng vào địa chỉ thực

Cách bảo vệ đơn giản nhất dùng hai thanh ghi: **base** (địa chỉ nền, nơi tiến trình bắt đầu) và **limit** (độ dài vùng nhớ của tiến trình). Một địa chỉ là hợp lệ khi:

$$
\text{base} \le \text{address} < \text{base} + \text{limit}
$$

![[Pasted image 20250429081956.png|Phần cứng so sánh địa chỉ với base và base cộng limit; sai thì trap về hệ điều hành]]

## Các loại địa chỉ

- **Địa chỉ vật lý (physical address), còn gọi là địa chỉ thực:** một vị trí thực trong bộ nhớ chính (cầm thanh RAM lên là chỉ ra được)
- **Địa chỉ luận lý (logical address), còn gọi là địa chỉ ảo (virtual address):** một vị trí nhớ được diễn tả trong một chương trình. Trình biên dịch tạo ra mã lệnh trong đó mọi tham chiếu bộ nhớ đều là địa chỉ luận lý. Một địa chỉ luận lý có thể được ánh xạ ra các địa chỉ vật lý khác nhau
- **Địa chỉ tuyệt đối (absolute address):** địa chỉ tương đương với địa chỉ thực
- **Địa chỉ tương đối (relative/relocatable address):** một dạng của địa chỉ luận lý, được biểu diễn tương đối so với một vị trí xác định nào đó trong chương trình

![[Pasted image 20250512163800.png|Bảng so sánh địa chỉ logic và địa chỉ vật lý]]

**Ví dụ:** cùng một địa chỉ luận lý, hai giá trị khác nhau.

```c
#include <stdio.h>
#include <sys/wait.h>
#include <unistd.h>

int main() {
    int a = 100;
    pid_t pid = fork();
    if (pid > 0) {
        a += 50;
        wait(NULL);
        printf("parent: &a = %p, a = %d\n", (void *)&a, a);
    } else {
        a -= 50;
        printf("child:  &a = %p, a = %d\n", (void *)&a, a);
    }
    return 0;
}
```

```text
child:  &a = 0x7ffd2c1e5a80, a = 50
parent: &a = 0x7ffd2c1e5a80, a = 150
```

`&a` in ra giống nhau vì đó là địa chỉ luận lý, và tiến trình con là bản sao của cha. Nhưng hai địa chỉ này được ánh xạ đến hai vị trí vật lý khác nhau. **Địa chỉ luận lý chỉ có giá trị trong một tiến trình.**

**Ai đổi địa chỉ?** CPU tạo ra địa chỉ **luận lý**. Phần cứng tên là **MMU** (memory management unit) cộng nó với thanh ghi tái định vị (relocation register) để ra địa chỉ **vật lý**:

![[Pasted image 20250429085523.png|MMU cộng địa chỉ luận lý 346 với relocation register 14000 thành địa chỉ vật lý 14346.]]

## Nạp chương trình vào bộ nhớ

- **Linker:** kết hợp các object file thành một file nhị phân thực thi được, gọi là load module. Ngoài ra còn liên kết các thư viện trong hệ thống
- **Loader:** nạp load module vào bộ nhớ chính

![[Pasted image 20250511222632.png|Hai file nguồn được biên dịch, linker nối lại thành file exe, loader đặt vào bộ nhớ và sửa địa chỉ]]

# Chuyển đổi địa chỉ

> [!info] Chuyển đổi địa chỉ (address binding)
> Là quá trình ánh xạ một địa chỉ từ không gian địa chỉ này sang không gian địa chỉ khác.

**Cách biểu diễn địa chỉ thay đổi theo từng giai đoạn:**

- Trong mã nguồn: dạng ký hiệu (symbolic), như tên biến, hằng, con trỏ
- Lúc biên dịch: thường là địa chỉ khả tái định vị. Ví dụ: a ở vị trí 12 byte so với vị trí bắt đầu module
- Lúc linking/loading: có thể là địa chỉ thực. Ví dụ: dữ liệu nằm tại địa chỉ bộ nhớ thực 2030

![[Pasted image 20250429090342.png|Địa chỉ ký hiệu p1, thành địa chỉ khả tái định vị 250, thành địa chỉ vật lý 2250.]]

**Việc chuyển thành địa chỉ thực có thể xảy ra tại 3 thời điểm:**

| Thời điểm          | Cách làm                                                                                     | Khi địa chỉ nạp thay đổi              |
| ------------------ | -------------------------------------------------------------------------------------------- | ------------------------------------- |
| **Compile time**   | Biết trước địa chỉ bộ nhớ nên gán địa chỉ tuyệt đối lúc biên dịch. Ví dụ: chương trình .COM của MS-DOS | Phải biên dịch lại          |
| **Load time**      | Loader chuyển địa chỉ khả tái định vị thành địa chỉ thực dựa trên một địa chỉ nền (base)      | Phải nạp lại                          |
| **Execution time** | Hoãn đến lúc thực thi, vì tiến trình có thể bị di chuyển trong bộ nhớ khi đang chạy           | Không cần làm gì, phần cứng tự lo     |

Execution time cần sự hỗ trợ của phần cứng, ví dụ thanh ghi base và limit. Cách này được dùng trong đa số các hệ điều hành đa dụng, có các cơ chế swapping, paging, segmentation.

![[Pasted image 20250429091012.png|Các lệnh JUMP 400 và LOAD 1200 dùng địa chỉ tương đối tính từ đầu chương trình]]

## Dynamic linking

> [!info] Dynamic linking (liên kết động)
> Quá trình liên kết đến một module ngoài (external module) được thực hiện **sau khi** đã tạo xong load module, thường là lúc chương trình đang chạy.

- Module ngoài trong Windows là các file **.dll**, trong UNIX/Linux là các file **.so**
- Load module chứa các **stub**: đoạn mã nhỏ tham chiếu đến một thủ tục (routine) của module ngoài
	- Khi stub được thực thi lần đầu, nó nạp routine vào bộ nhớ, tự thay thế chính nó bằng địa chỉ của routine, rồi routine được thực thi
	- Các lần gọi routine sau diễn ra như bình thường
- Stub cần sự hỗ trợ của hệ điều hành, ví dụ để kiểm tra xem routine đã được nạp vào bộ nhớ chưa

**Ưu điểm:**

- Module ngoài thường là thư viện tiện ích của hệ điều hành. Chương trình có thể dùng các phiên bản khác nhau của module ngoài mà không cần sửa đổi, biên dịch lại
- **Chia sẻ mã (code sharing):** một module ngoài chỉ cần nạp vào bộ nhớ một lần, các tiến trình cùng dùng chung đoạn mã đó, tiết kiệm bộ nhớ và đĩa. Việc này cần **hệ điều hành** hỗ trợ, vì chỉ hệ điều hành mới có quyền kiểm tra một thủ tục có thể được chia sẻ giữa các tiến trình hay là mã riêng của một tiến trình

## Dynamic loading

> [!info] Dynamic loading (nạp động)
> Thay vì nạp toàn bộ chương trình vào RAM, chỉ nạp những gì cần thiết: khi nào được gọi đến thì thủ tục mới được nạp vào bộ nhớ chính.

- Tăng độ hiệu dụng của bộ nhớ, vì thủ tục không được gọi đến sẽ không chiếm chỗ
- Rất hiệu quả khi có khối lượng lớn mã chương trình ít được dùng, ví dụ các thủ tục xử lý lỗi
- Thông thường, người lập trình chịu trách nhiệm thiết kế và thực hiện dynamic loading. Hệ điều hành chủ yếu cung cấp một số thủ tục thư viện để hỗ trợ

## So sánh dynamic linking và dynamic loading

| Tiêu chí                    | Dynamic loading                                                  | Dynamic linking                                                         |
| --------------------------- | ---------------------------------------------------------------- | ----------------------------------------------------------------------- |
| **Giải quyết việc gì**      | **Nạp** một thủ tục vào bộ nhớ khi cần                           | **Nối** chương trình với thư viện dùng chung                            |
| **Thời điểm thực hiện**     | Lúc chạy (runtime), khi đoạn mã được gọi đến                     | Lúc chạy (runtime), khi thư viện được gọi đến                           |
| **Hỗ trợ của hệ điều hành** | **Không bắt buộc**, có thể cài đặt ở cấp độ chương trình         | **Cần**, để quản lý thư viện dùng chung giữa các tiến trình             |

# Mô hình quản lý bộ nhớ

Phần này xét mô hình đơn giản, không có bộ nhớ ảo: **mỗi tiến trình phải được nạp hoàn toàn vào bộ nhớ thì mới được thực thi**. Các cơ chế gồm:

- Fixed partitioning (phân chia cố định)
- Dynamic partitioning (phân chia động)
- Simple paging (phân trang đơn giản)
- Simple segmentation (phân đoạn đơn giản)

## Phân mảnh

![[ch07-phan-manh.svg|Phân mảnh ngoại: tổng vùng trống đủ nhưng bị chia nhỏ. Phân mảnh nội: phần thừa bên trong vùng đã cấp phát]]

- **Phân mảnh ngoại (external fragmentation):** tổng không gian nhớ còn trống đủ để thỏa mãn một yêu cầu cấp phát, tuy nhiên không gian này **không liên tục**. Phần trống không thuộc về tiến trình nào
	- Giải pháp: **kết khối (compaction)**, gom các vùng trống lại thành một vùng nhớ liên tục
- **Phân mảnh nội (internal fragmentation):** vùng nhớ được cấp phát lớn hơn vùng nhớ yêu cầu. Phần thừa nằm **bên trong** vùng của tiến trình, không ai khác dùng được
	- Xảy ra khi bộ nhớ được chia thành các khối kích thước cố định và cấp phát theo đơn vị khối, ví dụ cơ chế phân trang
	- Giải pháp: chọn khối vừa nhất bằng chiến lược placement, hoặc chia khối nhỏ hơn

![[Pasted image 20250512143833.png|Yêu cầu 18462 byte được cấp hẳn vùng trống 18464 byte, thừa hai byte không dùng]]

## Fixed partitioning

- Khi khởi động hệ thống, bộ nhớ chính được chia thành nhiều phần rời nhau gọi là **partition**, có kích thước bằng nhau hoặc khác nhau
- Tiến trình có kích thước nhỏ hơn hoặc bằng kích thước partition thì có thể được nạp vào partition đó
- Chương trình lớn hơn partition thì phải dùng cơ chế **overlay**: lập trình viên chia chương trình thành nhiều phần, chỉ giữ trong bộ nhớ phần đang cần. Các phần không dùng cùng lúc sẽ lần lượt đè lên cùng một vùng nhớ
- **Nhận xét:** không hiệu quả do bị phân mảnh nội. Một chương trình dù lớn hay nhỏ đều chiếm trọn một partition

**Chiến lược placement (chọn chỗ đặt):**

Partition có kích thước **bằng nhau**:

- Còn partition trống → nạp vào partition nào cũng được
- Không còn partition trống → swap một tiến trình đang bị blocked ra bộ nhớ phụ, nhường chỗ cho tiến trình mới

Partition có kích thước **khác nhau**:

- **Giải pháp 1: mỗi partition một hàng đợi.** Gán mỗi tiến trình vào partition nhỏ nhất phù hợp với nó. Giảm thiểu phân mảnh nội, nhưng có thể có hàng đợi trống không trong khi hàng đợi khác dày đặc

![[Pasted image 20250512165523.png|Mỗi partition có một hàng đợi riêng]]

- **Giải pháp 2: một hàng đợi chung cho mọi partition.** Khi cần nạp một tiến trình, chọn partition nhỏ nhất **còn trống** mà vừa với tiến trình

![[Pasted image 20250512165535.png|Mọi partition dùng chung một hàng đợi]]

## Dynamic partitioning

Cần bao nhiêu bộ nhớ thì cấp bấy nhiêu. Cách này gây ra hiện tượng **phân mảnh ngoại**: các tiến trình vào rồi ra, để lại nhiều vùng trống nhỏ.

![[Pasted image 20250512165608.png|Bốn bước cấp phát động: ba tiến trình lần lượt vào bộ nhớ, còn lại một vùng trống nhỏ 64K]]

**Các chiến lược placement:**

- **First-fit:** chọn vùng trống đầu tiên đủ lớn, tính từ đầu bộ nhớ
- **Next-fit:** giống first-fit, nhưng bắt đầu tìm từ vị trí cấp phát lần trước
- **Best-fit:** chọn vùng trống nhỏ nhất mà vẫn đủ
- **Worst-fit:** chọn vùng trống lớn nhất

![[ch07-chien-luoc-cap-phat.svg|Yêu cầu 212K được đặt vào vùng trống nào theo first-fit, next-fit, best-fit và worst-fit]]

# Cơ chế phân trang (paging)

Là cơ chế cấp phát bộ nhớ **không liên tục**:

- Chia bộ nhớ vật lý thành các khối cố định, gọi là **khung trang (frame)**
- Chia bộ nhớ luận lý thành các khối bằng nhau, gọi là **trang (page)**. Kích thước của page bằng kích thước của frame
- Chương trình có N trang cần N khung trống trong bộ nhớ để nạp vào. Các khung này không cần nằm cạnh nhau
- Thiết lập **bảng phân trang (page table)** để ánh xạ địa chỉ luận lý thành địa chỉ thực

Phân trang không có phân mảnh ngoại, nhưng vẫn có phân mảnh nội ở trang cuối cùng của tiến trình.

## Chuyển đổi địa chỉ trong paging

Địa chỉ luận lý gồm có:

- **Số hiệu trang (page number) p**
- **Địa chỉ tương đối trong trang (page offset) d**, còn gọi là độ dời

![[ch07-doi-dia-chi-phan-trang.svg|Địa chỉ luận lý 2348 thuộc trang 2, độ dời 300; bảng trang cho khung 6 nên địa chỉ vật lý là 6444.]]

Nếu kích thước của không gian địa chỉ ảo là $2^m$ và kích thước của trang là $2^n$ thì:

- Địa chỉ có $m$ bit: $n$ bit cuối là độ dời, $m - n$ bit đầu là số trang
- Bảng trang có tổng cộng $\dfrac{2^m}{2^n} = 2^{m-n}$ mục

![[Pasted image 20250506092139.png|Địa chỉ luận lý gồm số trang p dài m trừ n bit và độ dời d dài n bit]]
![[Pasted image 20250506093255.png|CPU tạo địa chỉ p, d; bảng trang đổi p thành f; bộ nhớ được truy cập tại f, d]]
![[Pasted image 20250506093308.png|Ví dụ địa chỉ 16 bit: 6 bit số trang và 10 bit độ dời, đổi qua bảng trang thành địa chỉ vật lý]]

## Cài đặt bảng trang

Bảng phân trang thường được giữ trong bộ nhớ chính. Mỗi tiến trình được hệ điều hành cấp một bảng phân trang riêng.

- **PTBR** (page-table base register): thanh ghi trỏ đến bảng phân trang
- **PTLR** (page-table length register): thanh ghi cho biết kích thước của bảng phân trang, có thể được dùng trong cơ chế bảo vệ bộ nhớ

![[Pasted image 20250512150932.png|PTBR cộng với số trang p để tìm mục trong bảng trang, lấy ra số khung f]]

Theo cách này, một thao tác truy cập lệnh hoặc dữ liệu cần đến **2 lần** truy cập bộ nhớ chính: lần 1 cho bảng trang, lần 2 cho lệnh hoặc dữ liệu.

> [!info] TLB (translation look-aside buffer)
> Để nhanh hơn, người ta dùng một bộ cache phần cứng có tốc độ tìm kiếm rất cao, lưu các cặp (số trang, số khung) vừa dùng. TLB còn được gọi là thanh ghi kết hợp (associative register).

![[Pasted image 20250512151003.png|Có TLB: tìm thấy trong TLB thì ra ngay số khung, không thấy mới phải tra bảng trang]]

## Thời gian truy xuất hiệu dụng (EAT)

EAT (effective access time) là thời gian trung bình để truy xuất bộ nhớ khi có TLB:

- $\varepsilon$: thời gian tìm kiếm trong TLB (associative lookup)
- $x$: thời gian một lần truy xuất bộ nhớ
- $\alpha$: **hit ratio**, tỉ số giữa số lần tìm thấy (hit) số trang trong TLB và tổng số lần truy xuất

Thời gian cho mỗi trường hợp:

- Có trong TLB (hit): $\varepsilon + x$
- Không có trong TLB (miss): $\varepsilon + x + x$, vì phải tra thêm bảng trang

$$
\text{EAT} = (\varepsilon + x)\,\alpha + (\varepsilon + 2x)(1 - \alpha) = (2 - \alpha)\,x + \varepsilon
$$

![[Pasted image 20250512151714.png|Hai ví dụ tính EAT với hit ratio 0.8 được 140 ns và hit ratio 0.98 được 122 ns]]

## Tổ chức bảng trang

Các hệ thống hiện đại đều hỗ trợ không gian địa chỉ ảo rất lớn ($2^{32}$ đến $2^{64}$). Giả sử là $2^{32}$, kích thước trang là 4 KB ($2^{12}$):

- Bảng phân trang sẽ có $2^{32} / 2^{12} = 2^{20}$ = 1M mục
- Mỗi mục gồm 4 byte thì mỗi tiến trình cần **4 MB** chỉ để chứa bảng phân trang

Hai cách để đỡ tốn bộ nhớ:

- **Phân trang 2 cấp:** chia bảng trang thành nhiều bảng nhỏ. Bảng cấp 1 trỏ đến các bảng cấp 2, bảng cấp 2 nào không dùng thì không cần tạo

![[Pasted image 20250512152017.png|Địa chỉ 32 bit chia thành p1 10 bit, p2 10 bit và độ dời 12 bit]]

- **Bảng trang nghịch đảo (inverted page table):** cả hệ thống chỉ có một bảng, mỗi **khung** một mục, ghi tiến trình nào (IDP) và trang nào (p) đang chiếm khung đó. Bảng nhỏ nhưng phải tìm kiếm trong bảng

![[Pasted image 20250512152131.png|Bảng trang nghịch đảo: tìm cặp IDP, p để ra số khung i]]

## Bảo vệ bộ nhớ

Bảo vệ bộ nhớ được thực hiện bằng cách gắn với mỗi khung các **bit bảo vệ (protection bit)** trong bảng phân trang, biểu thị các thuộc tính read-only, read-write, execute-only.

Ngoài ra, còn có một **valid/invalid bit** gắn với mỗi mục trong bảng phân trang:

- **valid:** trang của tiến trình, là một trang hợp lệ
- **invalid:** trang không thuộc tiến trình, là một trang không hợp lệ

![[Pasted image 20250512152618.png|Bảng trang tám mục với bit v và i; tiến trình dài 10468 byte chỉ dùng sáu trang đầu]]

## Chia sẻ các trang nhớ

Có 3 tiến trình có vùng code giống nhau, chỉ khác nhau phần data. Khi tiến trình 1 đã nạp code lên bộ nhớ, tiến trình 2 không cần nạp thêm mà chỉ cần bảng trang của nó trỏ đến cùng các khung đó.

![[Pasted image 20250512152836.png|Ba tiến trình cùng trỏ đến các khung 3, 4, 6 chứa mã trình soạn thảo, mỗi tiến trình có khung dữ liệu riêng]]

Ví dụ: mở một file Word rồi mở thêm một file khác. Máy không cần nạp lại chương trình Word, chỉ cần nạp dữ liệu của file thứ hai.

# Cơ chế hoán vị (swapping)

Một tiến trình có thể tạm thời bị đưa ra khỏi bộ nhớ chính (**swap out**) và lưu trên bộ nhớ phụ. Sau đó, nó được nạp lại vào bộ nhớ (**swap in**) để tiếp tục thực thi. Quyết định này do [[Chương 4 - Định thời CPU#Định thời vừa (medium-term scheduling)|bộ định thời vừa]] đưa ra.

![[Pasted image 20250512154238.png|Swap out P1 từ bộ nhớ chính ra đĩa và swap in P2 vào bộ nhớ chính]]

Hai ví dụ về chính sách hoán vị (swapping policy):

- **Round Robin:** swap out P1 (vừa dùng hết quantum của nó), swap in P2, thực thi P3…
- **Roll out, roll in:** dùng trong cơ chế định thời theo độ ưu tiên. Tiến trình có độ ưu tiên thấp hơn bị swap out, nhường chỗ cho tiến trình có độ ưu tiên cao hơn mới đến

Hiện nay, ít hệ thống hoán vị cả tiến trình như trên. Thay vào đó, các hệ thống hoán vị từng trang, xem [[Chương 8 - Bộ nhớ ảo]].

# Câu hỏi ôn tập

> [!question]- Khái niệm cơ sở (4 câu có đáp án)
> ![[Pasted image 20250511221612.png|Yêu cầu nào không phải là yêu cầu của quản lý bộ nhớ: cho phép tiến trình tự chia sẻ vùng nhớ chung]]
> ![[Pasted image 20250511221903.png|Phát biểu đúng về quản lý bộ nhớ: tất cả các đáp án đều đúng]]
> ![[Pasted image 20250511221918.png|Chương trình phải được nạp vào bộ nhớ chính và được cấp CPU cùng tài nguyên khác mới thực thi được]]
> ![[Pasted image 20250511222830.png|Không gian địa chỉ luận lý là tập hợp tất cả các địa chỉ luận lý do một chương trình tạo ra]]

> [!question]- Chuyển đổi địa chỉ, phân mảnh và next-fit (4 câu có đáp án)
> ![[Pasted image 20250512143354.png|Tiến trình di chuyển khi thực thi thì chuyển đổi địa chỉ ở execution time]]
> ![[Pasted image 20250512144443.png|Phát biểu về kết khối: tất cả đều đúng]]
> ![[Pasted image 20250512144537.png|Cấp phát 240 KB bằng next-fit: vào vùng nhớ thứ tư]]
>
> Con trỏ đang ở vùng 2, nên next-fit xét vùng 3 (200 KB, không đủ) rồi đến vùng 4 (400 KB, đủ). First-fit thì sẽ chọn vùng 1.
>
> ![[Pasted image 20250512153639.png|Hiện tượng có thể xảy ra trong phân trang: phân mảnh nội]]

> [!question]- Bảng trang (2 câu có đáp án)
> ![[Pasted image 20250512150114.png|Tìm địa chỉ ảo ứng với địa chỉ vật lý 4100, trang 1 KB, đáp án 1028.]]
>
> 4100 = 4 × 1024 + 4, tức là khung 4, độ dời 4. Khung 4 chứa trang 1. Địa chỉ ảo là 1 × 1024 + 4 = 1028.
>
> ![[Pasted image 20250512150421.png|Không gian địa chỉ 32 bit, trang 2 KB, bảng trang có 2 mũ 21 mục]]
>
> Trang 2 KB là $2^{11}$ byte, nên bảng trang có $2^{32-11} = 2^{21}$ mục.

> [!question]- Câu 5: số bit của địa chỉ
> ![[Pasted image 20250512172058.png|Đề câu 5: 12 trang, mỗi trang 1024 từ, mỗi từ 2 byte, bộ nhớ có 32 khung]]
>
> **Lời giải** (mỗi địa chỉ trỏ đến một **từ**):
>
> - Địa chỉ logic: 12 trang cần 4 bit (vì $2^3 < 12 \le 2^4$), độ dời 1024 từ cần 10 bit. Tổng cộng **14 bit**
> - Địa chỉ physic: 32 khung cần 5 bit, độ dời 10 bit. Tổng cộng **15 bit**
>
> Nếu mỗi địa chỉ trỏ đến một **byte** thì trang dài 2048 byte, độ dời cần 11 bit. Kết quả lần lượt là 15 bit và 16 bit.

> [!question]- Câu 6: thời gian truy xuất
> ![[Pasted image 20250512172457.png|Đề câu 6: truy xuất bộ nhớ 200 ns, bảng trang trong bộ nhớ chính, TLB có hit ratio 75 phần trăm]]
>
> **Lời giải:**
>
> - a. Mỗi truy xuất cần 2 lần vào bộ nhớ (bảng trang và dữ liệu): 2 × 200 = **400 ns**
> - b. EAT = 0,75 × 200 + 0,25 × 400 = **250 ns**

> [!question]- Câu 7 và câu 8 (có lời giải)
> ![[Pasted image 20250512172527.png|Câu 7: bảng trang hai cấp 9 bit và 11 bit, trang có kích thước 2 mũ 12 byte, có 2 mũ 20 trang]]
> ![[Pasted image 20250512173235.png|Câu 8: đổi địa chỉ vật lý 6568 thành địa chỉ ảo 424, địa chỉ ảo 3254 thành địa chỉ vật lý 9398.]]

---

**Ôn tập:** [[Hệ điều hành/Ôn tập/index|Trang ôn tập]]

← [[Chương 6 - Deadlock]] · [[Hệ điều hành/index|Mục lục]] · [[Chương 8 - Bộ nhớ ảo]] →
