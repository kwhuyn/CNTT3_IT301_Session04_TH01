# Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy  |
|----|----|----|----|
| 1 |  | stt.`Điểm: <p> - Hạng: <hạng>` | **Lịch sử rỗng, một hóa đơn.** Tổng điểm 0; đếm ra 0; lớn nhất trả `None` (chức năng 1, 4 in `Chưa có hóa đơn nào.`) |
| 2 | số tiền : int  |  **Thêm hóa đơn.** Nhập số tiền; thêm vào cuối; in `Đã thêm hóa đơn <tiền>. Điểm mới: <p>.` | Không phải số nguyên hoặc ngoài khoảng `1.000–5.000.000`: in `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000` |
| 3 | nhập ngưỡng: int | `Có <k> hóa đơn từ <ngưỡng> trở lên.` | **Số tiền, ngưỡng sai.** Số tiền ngoài 1.000–5.000.000 hoặc không phải số nguyên: `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000`; ngưỡng không phải số nguyên dương: `Lỗi: Ngưỡng phải là số nguyên dương`. |
| 4 |  | `Hóa đơn lớn nhất: <tiền>` | Lịch sử rỗng: hàm trả về `None`, in `Chưa có hóa đơn nào.` (1 hóa đơn: trả về chính hóa đơn đó) |
| 5 |  | `Cảm ơn quý khách. Hẹn gặp lại!` |  |
| Menu sai |  |  | In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và hỏi lại.  |
## 2. Luồng chương trình
1. Khởi tạo danh sách hóa đơn ban đầu (`bills`).
2. Bắt đầu vòng lặp chính (`while True`):
    In menu 5 chức năng.
    Đọc lựa chọn từ người dùng.
    Nếu chọn `1`:
      Nếu `bills` rỗng -> in `Chưa có hóa đơn nào.`
      Ngược lại -> in từng hóa đơn kèm số thứ tự, tính tổng điểm bằng `total_points(bills)`, xác định hạng bằng `tier(p)` và in `Điểm: <p> Hạng: <hạng>`.
    Nếu chọn `2`:
      Nhập chuỗi số tiền và kiểm tra xem có phải số nguyên trong đoạn `[1000, 5000000]` hay không.
      Nếu sai -> in `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000`.
      Nếu đúng -> thêm vào cuối `bills`, tính lại tổng điểm và in `Đã thêm hóa đơn <tiền>. Điểm mới: <p>.`.
    Nếu chọn `3`:
      Nhập chuỗi ngưỡng và kiểm tra xem có phải số nguyên dương (`> 0`) hay không.
      Nếu sai -> in `Lỗi: Ngưỡng phải là số nguyên dương`.
      Nếu đúng -> gọi `count_big(bills, threshold)` và in `Có <k> hóa đơn từ <ngưỡng> trở lên.`.
    Nếu chọn `4`:
      Gọi `largest(bills)`.
      Nếu kết quả là `None` -> in `Chưa có hóa đơn nào.`
      Ngược lại -> in `Hóa đơn lớn nhất: <tiền>`.
    Nếu chọn `5`:
      In `Cảm ơn quý khách. Hẹn gặp lại!` và thoát vòng lặp (`break`).
    Trường hợp khác:
      In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại đầu vòng lặp.
## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
| ---- | ---- | ---- | ---- |
| total_points | Danh sách rỗng (`len(bills) == 0`) -> trả về `0` | ​(bills[0] // 10000) + total_points(bills[1:])​ | Mỗi lần gọi đệ quy, độ dài danh sách giảm đi 1 (`bills[1:]`), nên sau $n$ bước chắc chắn chạm danh sách rỗng `[]`. |
| count_big    | Danh sách rỗng (`len(bills) == 0`) -> trả về `0` | ​(1 if bills[0] >= threshold else 0) + count_big(bills[1:], threshold) | Mỗi lần gọi đệ quy, độ dài danh sách giảm đi 1 (`bills[1:]`), nên sau $n$ bước chắc chắn chạm danh sách rỗng `[]`. |
| largest      | Danh sách rỗng -> trả về `None`. Danh sách có 1 phần tử (`len(bills) == 1`) -> trả về `bills[0]` |Gọi `rest_max = largest(bills[1:])`, sau đó so sánh `bills[0]` và `rest_max` để trả về giá trị lớn hơn (không dùng `max()`) | Với danh sách từ 2 phần tử trở lên, mỗi lần gọi đệ quy độ dài giảm đi 1 (`bills[1:]`), nên sau $n - 1$ bước chắc chắn giảm về danh sách có 1 phần tử. |
Chuỗi lời gọi của total_points([45000, 120000, 59000]):
total_points([45000, 120000, 59000])
= (45000 // 10000) + total_points([120000, 59000])
= 4 + (120000 // 10000) + total_points([59000])
= 4 + 12 + (59000 // 10000) + total_points([])
= 4 + 12 + 5 + 0
= 4 + 12 + 5
= 4 + 17
= 21
## 4. Hội viên có 5.000 hóa đơn
Chuyện gì xảy ra: Chương trình sẽ bị dừng đột ngột và báo lỗi
vì: mỗi lần gọi đệ quy tạo ra 1 khung ngăn xếp mới trong bộ nhớ vs 5.000 hóa đơn hàm ph gọi lồng nhau sâu tới 5.001 tầng trc khi chạm điểm dừng