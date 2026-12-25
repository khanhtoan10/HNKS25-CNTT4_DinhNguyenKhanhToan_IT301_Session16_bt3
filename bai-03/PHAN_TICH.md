# Phân tích và thiết kế: đơn thuốc An Khang

## 1. Input / Output

| Chức năng      | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ      | Thông báo trong các bẫy                                 |
| -------------- | ------------------- | ----------------------------- | ------------------------------------------------------- |
| 1. Tạo đơn     | SĐT, thuốc (str)    | `Đã tạo đơn DT0004.`          |                                                         |
| 1. SĐT sai     | `12345`             | Không tạo đơn                 | `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0` |
| 1. Sai dạng    | `AMOX 2`            | Không tạo đơn                 | `Lỗi: Dòng thuốc sai dạng: AMOX 2`                      |
| 1. Thuốc lặp   | `PARA x1,para x1`   | Không tạo đơn                 | `Lỗi: Thuốc lặp trong đơn: PARA`                        |
| 2. Danh sách   | SĐT, chọn `1`       | `Các đơn: DT0001, DT0003`     |                                                         |
| 2. Nhiều nhất  | SĐT, chọn `2`       | `Mua nhiều nhất: VITC (4)`    |                                                         |
| 2. Chưa có đơn | `0900000000`        | Không có                      | `Lỗi: Khách 0900000000 chưa có đơn`                     |
| 2. Chọn sai    | `3`                 | Không có                      | `Lựa chọn không hợp lệ.`                                |
| 3. Hủy đơn     | Mã đơn (str)        | `Đã hủy đơn của khách <số>.`  |                                                         |
| 3. Mã lạ       | `DT0009`            | Không đổi                     | `Lỗi: Không có đơn DT0009`                              |
| 4. Thoát       | Không nhập          | `Đang lưu <n> đơn. Tạm biệt!` |                                                         |
| Menu sai       | `5`, `abc`          | Hỏi lại                       | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`   |

## 2. Luồng chương trình

1. `book = make_book()`: hai dict `orders`, `by_phone` và biến `next`.
2. Lặp: in menu, đọc lựa chọn 1 đến 4.
3. Chọn 1: `add_order`. Chọn 2: `orders_of` hoặc `top_medicine`. Chọn 3: `cancel_order`.
4. Có `ValueError` thì in `Lỗi: ...` rồi về menu. Chọn 4 thì dừng.

## 3. Hai dict sau từng thao tác

P1 = 0912345678, P2 = 0987654321.

| Thao tác                    | orders                                          | by_phone                           |
| --------------------------- | ----------------------------------------------- | ---------------------------------- |
| Bắt đầu                     | DT0001 (P1), DT0002 (P2), DT0003 (P1); next = 4 | P1: [DT0001, DT0003]; P2: [DT0002] |
| Tra P1, chọn 1              | Không đổi                                       | Không đổi                          |
| Tra P1, chọn 2 (VITC 4)     | Không đổi                                       | Không đổi                          |
| Tạo đơn lỗi lặp PARA        | Không đổi, next = 4                             | Không đổi                          |
| Tạo đơn lỗi `AMOX 2`        | Không đổi, next = 4                             | Không đổi                          |
| Tạo `AMOX x2` của P2 (thêm) | Thêm DT0004; next = 5                           | P2: [DT0002, DT0004]               |
| Hủy DT0001 (thêm)           | Bỏ DT0001                                       | P1: [DT0003]                       |

## 4. Thời điểm tạo mã đơn; Big-O tra theo khách

Tạo mã đơn sau khi kiểm tra xong: lấy mã trước mà dữ liệu lỗi thì mã bị bỏ phí, đơn kế tiếp nhảy số.

Tra theo khách bằng dict `by_phone`: O(1) tìm khách cộng O(k) trả k mã đơn. Duyệt list toàn bộ đơn: O(N) mỗi lần tra.
