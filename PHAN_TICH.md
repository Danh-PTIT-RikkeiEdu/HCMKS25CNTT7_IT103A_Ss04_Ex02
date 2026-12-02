# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Nhập tiền gửi và lãi suất | Tiền gửi (str), lãi suất (str) | Đã lưu: gửi <tiền>, lãi <lãi>%/năm. | Nhập sai tiền hoặc lãi suất: Lỗi: <thông báo tương ứng> |
| 2. Số dư sau n tháng | Số tháng 1-600 (str) | Sau <n> tháng: <tiền> | Chưa nhập ở mục 1: Chưa nhập tiền gửi và lãi suất (chức năng 1).; ngoài 1-600: Lỗi: Số tháng phải là số nguyên từ 1 đến 600 |
| 3. Số tháng để đạt mục tiêu | Số tiền mục tiêu (str) | Cần <k> tháng để đạt <tiền>. | Mục tiêu <= gốc: 0 tháng; lãi/tháng = 0: Lỗi: Số dư không tăng, không bao giờ đạt mục tiêu; quá 600 tháng: Lỗi: Cần hơn 600 tháng để đạt mục tiêu |
| 4. Bảng số dư cuối mỗi năm | Số năm 1-50 (str) | Năm 1..k: <tiền> | Chưa nhập ở mục 1: Chưa nhập tiền gửi và lãi suất (chức năng 1).; ngoài 1-50: Lỗi: Số năm phải là số nguyên từ 1 đến 50 |
| 5. Thoát | Không nhập | Cảm ơn quý khách đã sử dụng dịch vụ Techcombank! | Menu sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

1. Khởi tạo principal = None và rate_bp = None.
2. Lặp vô hạn: in menu chính, đọc lựa chọn 1-5 bằng match case.
3. Chọn 1: nhập và lưu tiền gửi, lãi suất. Chọn 2, 3, 4: kiểm tra đã nhập mục 1 chưa rồi gọi hàm đệ quy tương ứng. Chọn 5: chào tạm biệt và thoát.
4. Mọi lỗi nhập liệu đều được bắt bằng try/except ValueError để in thông báo lỗi rồi quay lại menu.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| balance_after | months <= 0 trả về principal | Tính lãi tháng này rồi gọi balance_after(principal + interest, rate_bp, months - 1) | months giảm 1 mỗi lần gọi nên chắc chắn về 0 |
| months_to_reach | principal >= target trả về months; months >= 600 hoặc lãi <= 0 thì báo lỗi ngay | Gọi months_to_reach(principal + interest, rate_bp, target, months + 1) | Nếu lãi <= 0 dừng ngay; nếu lãi > 0 thì months tăng tới khi đạt target hoặc chạm mốc 600 |
| yearly_table | years <= 0 trả về [] | Tính số dư cuối năm 1 bằng balance_after(..., 12) rồi ghép với yearly_table(..., years - 1) | years giảm 1 mỗi lần gọi nên chắc chắn về 0 |

## 4. Độ sâu đệ quy và giới hạn 600 tháng

Hàm months_to_reach gọi đệ quy tối đa 601 tầng (từ months = 0 tới months = 600). Vì Python mặc định giới hạn độ sâu call stack khoảng 1000 tầng, việc chặn ở mốc 600 tháng giúp hàm dừng an toàn trước khi vượt giới hạn và không bị lỗi RecursionError.
