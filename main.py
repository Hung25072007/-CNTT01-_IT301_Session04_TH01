from tich_diem import (
    SAMPLE_BILLS,
    tier,
    total_points,
    count_big,
    largest,
    add_bill
)

def format_money(amount):
    return f"{amount:,}".replace(",", ".")

def show_menu():
    print()
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")

def show_history(bills):
    if len(bills) == 0:
        print("Chưa có hóa đơn nào.")
        return

    for i, bill in enumerate(bills, start=1):
        print(f"{i}. {format_money(bill)}đ")

    points = total_points(bills)
    print(f"Điểm: {points} - Hạng: {tier(points)}")

def handle_add_bill(bills):
    try:
        amount = int(input("Số tiền hóa đơn (đồng): "))

        if amount < 1000 or amount > 5000000:
            print("Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000")
            return

        add_bill(bills, amount)

        points = total_points(bills)

        print(
            f"Đã thêm hóa đơn {format_money(amount)}đ. "
            f"Điểm mới: {points}."
        )

    except ValueError:
        print("Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000")

def handle_count_big(bills):
    try:
        threshold = int(input("Ngưỡng (đồng): "))

        if threshold <= 0:
            print("Lỗi: Ngưỡng phải là số nguyên dương")
            return

        result = count_big(bills, threshold)

        print(
            f"Có {result} hóa đơn từ "
            f"{format_money(threshold)}đ trở lên."
        )

    except ValueError:
        print("Lỗi: Ngưỡng phải là số nguyên dương")

def show_largest(bills):
    result = largest(bills)

    if result is None:
        print("Chưa có hóa đơn nào.")
    else:
        print(f"Hóa đơn lớn nhất: {format_money(result)}")

def main():
    bills = SAMPLE_BILLS.copy()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_history(bills)

        elif choice == "2":
            handle_add_bill(bills)

        elif choice == "3":
            handle_count_big(bills)

        elif choice == "4":
            show_largest(bills)

        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

if __name__ == "__main__":
    main()
