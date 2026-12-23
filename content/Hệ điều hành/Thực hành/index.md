---
title: Thực hành
description: Năm bài thực hành môn Hệ điều hành - lệnh Linux, shell script, tiến trình, định thời CPU và đồng bộ.
---
Mọi chương trình C và shell trong các bài này đều đã được biên dịch và chạy thử trên Ubuntu. Dòng đầu của mỗi chương trình là tên file.

| Bài                                                 | Nội dung                                                                    | Lý thuyết liên quan                             |
| --------------------------------------------------- | --------------------------------------------------------------------------- | ----------------------------------------------- |
| [[TH1 - Shell và các lệnh Linux cơ bản\|TH1]]       | Lệnh cơ bản, đường dẫn, phân quyền, người dùng                              | [[Chương 1 - Tổng quan về hệ điều hành\|Chương 1]] |
| [[TH2 - Lập trình shell script\|TH2]]               | Script, biến, chuyển hướng, pipe, điều kiện, vòng lặp                       | [[Chương 2 - Cấu trúc hệ điều hành\|Chương 2]]  |
| [[TH3 - Biên dịch, tiến trình và tiểu trình\|TH3]]  | gcc, make, gdb, fork, exec, shared memory, signal, pthread                  | [[Chương 3 - Tiến trình\|Chương 3]]             |
| [[TH4 - Mô phỏng định thời CPU\|TH4]]               | Mô phỏng FCFS, SJF, hướng dẫn SRTF và Round Robin                           | [[Chương 4 - Định thời CPU\|Chương 4]]          |
| [[TH5 - Đồng bộ tiến trình\|TH5]]                   | Semaphore, mutex, producer – consumer                                       | [[Chương 5 - Đồng bộ tiến trình\|Chương 5]]     |

> [!tip] Chuẩn bị máy
> Cần Ubuntu (cài thật, máy ảo hoặc WSL trên Windows) và các công cụ biên dịch:
>
> ```sh
> sudo apt update
> sudo apt install build-essential gdb
> ```
