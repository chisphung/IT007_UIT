# IT007 – Ghi chú môn Hệ điều hành

Ghi chú môn Hệ điều hành (IT007) ở Trường Đại học Công nghệ Thông tin, ĐHQG-HCM, viết bằng Obsidian và xuất bản bằng [Quartz](https://quartz.jzhao.xyz/).

**Đọc trên web: https://it-007-uit.vercel.app/**

## Có gì trong này

| Thư mục                             | Nội dung                                                      |
| ----------------------------------- | ------------------------------------------------------------- |
| `content/Hệ điều hành/`             | Chín chương lý thuyết, mỗi chương một file                    |
| `content/Hệ điều hành/Thực hành/`   | Năm bài lab, mã nguồn đã chạy thử                             |
| `content/Hệ điều hành/Ôn tập/`      | Tóm tắt nhanh, flashcards, câu hỏi hay nhầm                   |
| `content/Hệ điều hành/Đề thi/`      | Chín đề thi có đáp án và lời giải                             |
| `content/IELTS/`                    | Ghi chú tự học IELTS                                          |
| `illustrations/`                    | Chương trình vẽ các hình minh họa trong bài                   |

## Đóng góp

Bạn phát hiện lỗi? Hãy mở issue hoặc tạo pull request. Mỗi trang là một file Markdown trong `content/`.

## Chạy thử trên máy

Cần Node.js 22 trở lên.

```bash
npm ci
npx quartz build --serve   # mở http://localhost:8080
```

## Vẽ lại hình minh họa

Các hình trong `content/Hệ điều hành/attachments/minh-hoa/` được vẽ bằng Python. Số liệu trên hình (giản đồ Gantt, lỗi trang, thời gian chờ) do chương trình mô phỏng tính ra, không gõ tay.

```bash
pip install fonttools
python3 illustrations/draw.py            # vẽ lại tất cả
python3 illustrations/draw.py ch04       # chỉ vẽ các hình của chương 4
cd illustrations && python3 -m unittest discover -s tests -t .
```

## Giấy phép

Mã nguồn Quartz của [jackyzha0](https://github.com/jackyzha0/quartz) dùng giấy phép MIT, xem `LICENSE.txt`.
