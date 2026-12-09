"""Nghiệp vụ thẻ thành viên Highlands Coffee: lịch sử hóa đơn của một hội viên.

Lịch sử là list số tiền các hóa đơn (đồng), cũ trước mới sau. Các hàm tính toán viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]


def make_bills():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return SAMPLE_BILLS[:]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def total_points(bills):
    """Tổng điểm: mỗi hóa đơn được (số tiền // 10000) điểm. Đệ quy, không vòng lặp."""
    # Trường hợp cơ sở: lịch sử rỗng có 0 điểm
    if not bills:
        return 0
    # Bước đệ quy: điểm hóa đơn đầu + tổng điểm phần còn lại
    first_points = bills[0] // 10000
    return first_points + total_points(bills[1:])


def count_big(bills, threshold):
    """Số hóa đơn có số tiền >= threshold. Đệ quy, không vòng lặp."""
    # Trường hợp cơ sở: lịch sử rỗng có 0 hóa đơn đạt ngưỡng
    if not bills:
        return 0
    # Bước đệ quy: kiểm tra hóa đơn đầu rồi đếm tiếp phần còn lại
    is_big = 1 if bills[0] >= threshold else 0
    return is_big + count_big(bills[1:], threshold)


def largest(bills):
    """Hóa đơn lớn nhất; lịch sử rỗng trả None. Đệ quy, không vòng lặp, không dùng max()."""
    # Trường hợp cơ sở: lịch sử rỗng trả về None
    if not bills:
        return None
    # Trường hợp cơ sở: chỉ có 1 hóa đơn thì đó là hóa đơn lớn nhất
    if len(bills) == 1:
        return bills[0]
    # Bước đệ quy: tìm hóa đơn lớn nhất ở phần còn lại rồi so sánh với phần tử đầu
    rest_largest = largest(bills[1:])
    if bills[0] >= rest_largest:
        return bills[0]
    return rest_largest


def add_bill(bills, amount_text):
    """Thêm hóa đơn vào cuối lịch sử, trả về số tiền. Lỗi (lịch sử giữ nguyên):
    "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"."""
    error_message = "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"
    try:
        if isinstance(amount_text, bool):
            raise ValueError
        amount = int(str(amount_text).strip())
    except ValueError:
        raise ValueError(error_message)

    if amount < 1000 or amount > 5000000:
        raise ValueError(error_message)

    bills.append(amount)
    return amount


def tier(points):
    """Có sẵn. Hạng thẻ theo điểm: dưới 50 "Thành viên", từ 50 "Bạc", từ 100 "Vàng", từ 200 "Kim cương"."""
    if points >= 200:
        return "Kim cương"
    if points >= 100:
        return "Vàng"
    if points >= 50:
        return "Bạc"
    return "Thành viên"