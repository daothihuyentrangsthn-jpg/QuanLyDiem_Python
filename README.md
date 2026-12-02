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

## Hướng dẫn chạy chương trình và chạy kiểm 
Chạy lệnh sau tại thư mục gốc dự án:
python3 src/main.py

## Chạy kiểm thử
python3 -m unittest discover -s tests

## Mô tả định dạng dữ liệu đầu vào và ví dụ kết quả

- Định dạng dữ liệu đầu vào (data/): Các tệp dữ liệu văn bản/CSV chứa thông tin sinh viên và điểm thành phần/môn học theo cấu trúc dữ liệu mẫu trong thư mục data/.
- Ví dụ kết quả (result/): Sau khi chạy python3 src/main.py, chương trình tính toán điểm/xếp loại và xuất tệp kết quả ra thư mục result/ (ví dụ danh sách sinh viên kèm điểm trung bình/tổng kết và kết quả đạt/không đạt).

## Thông tin tác giả

- Họ tên: Dao Thi Huyen Trang 
- Mã sinh viên: 2400611
- Lớp: K4818 CNTT1
