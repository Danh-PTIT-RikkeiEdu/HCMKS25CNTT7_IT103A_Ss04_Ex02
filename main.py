"""Chương trình menu dòng lệnh tiết kiệm tích lũy Techcombank. Chạy: python main.py"""
from tiet_kiem import money, parse_money, parse_rate, balance_after, months_to_reach, yearly_table


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    """Đọc một số nguyên từ low đến high; sai báo ValueError(message)."""
    text = input(prompt).strip()
    if not text.isdigit():
        raise ValueError(message)
    value = int(text)
    if value < low or value > high:
        raise ValueError(message)
    return value


def main():
    """Vòng lặp menu. Chức năng 2-4 cần nhập thông tin ở chức năng 1 trước."""
    principal = None
    rate_bp = None

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                principal_text = input("Tiền gửi (đồng): ")
                rate_text = input("Lãi suất (%/năm): ")
                try:
                    new_principal = parse_money(principal_text)
                    new_rate = parse_rate(rate_text)
                    principal = new_principal
                    rate_bp = new_rate
                    whole = rate_bp // 100
                    frac = rate_bp % 100
                    if frac < 10:
                        rate_str = f"{whole}.0{frac}"
                    else:
                        rate_str = f"{whole}.{frac}"
                    print(f"Đã lưu: gửi {money(principal)}, lãi {rate_str}%/năm.")
                except ValueError as err:
                    print(f"Lỗi: {err}")
            case "2":
                if principal is None:
                    print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                else:
                    try:
                        months = read_count("Số tháng: ", 1, 600, "Số tháng phải là số nguyên từ 1 đến 600")
                        bal = balance_after(principal, rate_bp, months)
                        print(f"Sau {months} tháng: {money(bal)}")
                    except ValueError as err:
                        print(f"Lỗi: {err}")
            case "3":
                if principal is None:
                    print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                else:
                    try:
                        target_text = input("Số tiền mục tiêu (đồng): ")
                        target = parse_money(target_text)
                        months = months_to_reach(principal, rate_bp, target)
                        print(f"Cần {months} tháng để đạt {money(target)}.")
                    except ValueError as err:
                        print(f"Lỗi: {err}")
            case "4":
                if principal is None:
                    print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                else:
                    try:
                        years = read_count("Số năm: ", 1, 50, "Số năm phải là số nguyên từ 1 đến 50")
                        table = yearly_table(principal, rate_bp, years)
                        for i in range(len(table)):
                            print(f"Năm {i + 1}: {money(table[i])}")
                    except ValueError as err:
                        print(f"Lỗi: {err}")
            case "5":
                print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
