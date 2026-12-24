# Phong cách của trang ghi chú

Đọc file này trước khi viết trang mới hoặc vẽ hình mới. Muốn bắt chước nhanh thì mở ba trang mẫu:

- **Trải nghiệm:** `content/ZoneB_Dorm/index.md`
- **Bài học:** `content/Hệ điều hành/Chương 4 - Định thời CPU.md`
- **Luyện thi:** `content/IELTS/Reading/Cách làm từng dạng câu hỏi.md`

## 1. Câu chữ

- **Người đọc chưa biết gì.** Giải thích mỗi thuật ngữ, chữ viết tắt ngay lần đầu gặp.
- **Tiếng Việt tự nhiên, hiện đại.** Câu ngắn, từ hằng ngày, xưng "mình", gọi người đọc là "bạn".
- **Giữ giọng của người viết.** Khi sửa bài có sẵn thì chỉ sửa ngữ pháp và chỗ sai. Muốn đổi nhiều hơn thì hỏi trước.
- **Đi thẳng vào ý.** Bỏ câu mở bài không có thông tin.

| Nên                                               | Không nên                                                        |
| ------------------------------------------------- | ---------------------------------------------------------------- |
| Ký túc xá (KTX) khu B có hai kiểu phòng.          | KTX có hai kiểu phòng. _(chưa giải thích KTX)_                   |
| Thẻ tháng hết rất nhanh, bạn nên xin sớm.         | Việc đăng ký thẻ tháng cần được tiến hành một cách khẩn trương.  |
| Định thời là chọn tiến trình nào được chạy trước. | Như chúng ta đã biết, định thời đóng vai trò vô cùng quan trọng. |

## 2. Một trang gồm những gì

Bắt đầu từ `content/templates/Ghi chú mới.md`. Thứ tự:

1. `title` và `description`, một câu nói trang này có gì
2. Hộp `[!abstract]`: trang trả lời câu hỏi nào
3. Các mục chính bằng `#`, mỗi mục một ý
4. Hình đặt ngay chỗ cần hiểu, không gom ở cuối
5. Nguồn tham khảo, nếu có dùng
6. `---` rồi `← trang trước · mục lục · trang sau →`

Các hộp dùng đúng một việc: `[!info]` cho định nghĩa, `[!tip]` cho mẹo, `[!warning]` cho chỗ dễ sai, `[!bug]` cho lỗi trong tài liệu gốc. Đáp án để trong hộp đóng sẵn, có dấu `-` như `[!success]-`.

## 3. Hình minh họa

Hình vẽ bằng Python trong `illustrations/`, trông như vẽ tay trên giấy tập.

- **Giấy:** màu kem, có kẻ ô mờ. **Nét:** bút chì hơi run. **Chữ:** Patrick Hand.
- **Màu sáp:** lấy từ `illustrations/sketch.py`, không tự thêm màu mới.

| Màu        | Mã        | Trong phần IELTS |
| ---------- | --------- | ---------------- |
| Xanh dương | `#257de0` | Listening        |
| Xanh lá    | `#00b894` | Reading          |
| Cam        | `#f47230` | Writing          |
| Hồng       | `#ee7fac` | Speaking         |
| Vàng       | `#f2a600` | –                |

- **Một màu, một nghĩa** trong cùng một hình. Có từ ba màu mang nghĩa thì thêm chú thích.
- **Số liệu phải thật:** tính bằng chương trình hoặc đọc từ ghi chú, không gõ tay. Hình chỉ minh họa thì ghi ngay trong hình, ví dụ "vẽ phác, không theo tỉ lệ".
- **Đồ vật có thật thì xem ảnh hoặc hỏi trước khi vẽ.** Lần đầu vẽ giường tầng, cái thang bị vẽ đứng riêng, trong khi thang thật gắn liền vào giường.
- **Hình nào cũng có mô tả** cho người không nhìn thấy: nói hình cho biết điều gì, không chỉ gọi tên.

Thêm một hình: viết hàm trả về `Sheet` trong `illustrations/figures/`, thêm hàm vào `FIGURES` của file đó, rồi chạy:

```bash
python3 illustrations/draw.py ten-hinh
```

## 4. Trung thực

- Thông tin lấy ở đâu thì dẫn nguồn ở đó. Nguồn chung ghi ở mục Tài liệu tham khảo của trang chính.
- Sửa lỗi trong đề, slide hay bài cũ thì ghi rõ sửa gì, vì sao.
- Chưa kiểm tra được thì nói là chưa kiểm tra.
- Có dùng AI thì ghi.
- Không đăng thông tin riêng của người khác: họ tên, mã số sinh viên, số điện thoại.

## 5. Lỗi hay gặp khi viết

| Đừng viết                | Vì sao                                   | Viết                                    |
| ------------------------ | ---------------------------------------- | --------------------------------------- |
| `![[a.png\|Chương 4]]`   | Số ở cuối bị hiểu là cỡ hình             | `![[a.png\|Chương 4 nói về định thời]]` |
| `[[#Mục]]`               | Link trong cùng trang bị hỏng            | `[[Tên trang#Mục]]`                     |
| `[[trang\|**chữ đậm**]]` | Hiện nguyên dấu sao                      | `**[[trang\|chữ đậm]]**`                |
| `title: A: B`            | Hai dấu hai chấm làm hỏng phần đầu trang | `title: A - B`                          |
| `$5`                     | Bị hiểu là công thức                     | `\$5`                                   |

- Đổi tên trang thì thêm đường dẫn cũ vào `aliases` để link cũ vẫn mở được.
- Trong bảng, viết `\|` thay cho `|`, và tiêu đề cột không để trống.

## 6. Trước khi đăng

```bash
cd illustrations && python3 -m unittest discover -s tests -t . && cd ..
npx quartz build --serve
```

Mở trang trên máy tính và điện thoại, cả nền sáng và nền tối. Push lên `main` là trang thật cập nhật ngay.
