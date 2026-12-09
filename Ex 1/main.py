"""Chương trình menu dòng lệnh thẻ thành viên Highlands Coffee. Chạy: python main.py"""
from tich_diem import make_bills, money, total_points, count_big, largest, add_bill, tier


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    """Chức năng 1: mỗi hóa đơn một dòng có số thứ tự, rồi "Điểm: <p> - Hạng: <hạng>"; rỗng in "Chưa có hóa đơn nào."."""
    if not bills:
        print("Chưa có hóa đơn nào.")
        return

    # In từng hóa đơn kèm số thứ tự
    for index, amount in enumerate(bills, start=1):
        print(f"{index}. {money(amount)}")

    points = total_points(bills)
    member_tier = tier(points)
    print(f"Điểm: {points} - Hạng: {member_tier}")


def count_menu(bills):
    """Chức năng 3: hỏi ngưỡng (số nguyên dương), in "Có <k> hóa đơn từ <ngưỡng> trở lên."."""
    threshold_text = input("Ngưỡng (đồng): ").strip()
    try:
        threshold = int(threshold_text)
        if threshold <= 0:
            raise ValueError
    except ValueError:
        print("Lỗi: Ngưỡng phải là số nguyên dương")
        return

    big_count = count_big(bills, threshold)
    print(f"Có {big_count} hóa đơn từ {money(threshold)} trở lên.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    bills = make_bills()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                show_history(bills)
            case "2":
                amount_text = input("Số tiền hóa đơn (đồng): ").strip()
                try:
                    added_amount = add_bill(bills, amount_text)
                    new_points = total_points(bills)
                    print(f"Đã thêm hóa đơn {money(added_amount)}. Điểm mới: {new_points}.")
                except ValueError as err:
                    print(f"Lỗi: {err}")
            case "3":
                count_menu(bills)
            case "4":
                max_bill = largest(bills)
                if max_bill is None:
                    print("Chưa có hóa đơn nào.")
                else:
                    print(f"Hóa đơn lớn nhất: {money(max_bill)}")
            case "5":
                print("Cảm ơn quý khách. Hẹn gặp lại!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()