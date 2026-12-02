# QuanLyDiem_Python

Ứng dụng quản lý điểm sinh viên viết bằng Python, hỗ trợ đọc dữ liệu từ tệp đầu vào, xử lý/tính toán điểm và xuất kết quả ra tệp.

## Yêu cầu môi trường

- Hệ điều hành: Linux / Ubuntu (hoặc Termux trên Android)
- Ngôn ngữ: Python 3.x (`python3`)

## Cấu trúc thư mục dự án

- `data/`: Dữ liệu mẫu đầu vào
- `result/`: Kết quả xuất ra sau khi chạy chương trình
- `src/`: Mã nguồn chính của chương trình
- `tests/`: Các tệp kiểm thử (unit test)
- `.gitignore`: Danh sách tệp/thư mục loại trừ khỏi Git
- `LICENSE`: Giấy phép mã nguồn mở
- `README.md`: Tài liệu hướng dẫn dự án

## Hướng dẫn chạy chương trình và chạy kiểm thử

Chạy chương trình chính từ thư mục gốc dự án:

```bash
python3 src/main.py
## Hướng dẫn chạy chương trình
Chạy lệnh sau tại thư mục gốc dự án:
python3 src/main.py

## Chạy kiểm thử
python3 -m unittest discover -s tests

