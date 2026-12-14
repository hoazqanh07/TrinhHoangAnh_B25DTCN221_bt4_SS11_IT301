# Phân tích và thiết kế: Quay lại, Tiến tới VnExpress

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| :--- | :--- | :--- | :--- |
| **1. Xem bài đang đọc** | `choice = "1"` (`str`) | `Đang đọc: <mã>` (mặc định `A100`) | Không có bẫy (không làm đổi `back`, `forward`). |
| **2. Mở bài** | `choice = "2"`, `text` (`str`, vd: `"a201"`) | `Đang đọc: <mã>` (viết hoa, đẩy bài cũ vào `back`, xóa `forward`) | - Sai dạng: `Lỗi: Mã bài phải có dạng A và 3 chữ số`<br>- Trùng bài đang đọc: `Lỗi: Bạn đang đọc bài <mã>` |
| **3. Quay lại** | `choice = "3"` (`str`) | `Đang đọc: <mã>` (lấy cuối `back`, đẩy bài cũ vào `forward`) | - `back` rỗng: `Lỗi: Không có bài để quay lại` |
| **4. Tiến tới** | `choice = "4"` (`str`) | `Đang đọc: <mã>` (lấy đỉnh `forward`, đẩy bài cũ vào `back`) | - `forward` rỗng: `Lỗi: Không có bài để tiến tới` |
| **5. Xem lịch sử** | `choice = "5"`, `sub_choice` (`str`: `"1"` hoặc `"2"`) | Danh sách `back` hoặc `forward` (bài tới trước đứng trước); rỗng in `(trống)` | - Nhập sai menu phụ: `Lỗi: Lựa chọn không hợp lệ`<br>- Không làm thay đổi dữ liệu `back`, `forward`. |
| **6. Thoát / Nhập sai** | `choice` (`str`) | `6` -> Thoát vòng lặp và kết thúc chương trình | - Khác `1-6`: `Lỗi: Lựa chọn không hợp lệ` |

## 2. Luồng chương trình

1. Khởi tạo đối tượng `reader = Reader()` (`current = "A100"`, `back = deque(maxlen=5)`, `forward = []`).
2. Bắt đầu vòng lặp vô hạn `while True`:
   * In menu chính (`1` đến `6`) và đọc `choice = input().strip()`.
   * Dùng khối `try ... except ValueError as err`:
     * `choice == "1"`: In `Đang đọc: {reader.current}`.
     * `choice == "2"`: Nhập `text`, gọi `visit(reader, text)` -> in `Đang đọc: <mã>`.
     * `choice == "3"`: Gọi `go_back(reader)` -> in `Đang đọc: <mã>`.
     * `choice == "4"`: Gọi `go_forward(reader)` -> in `Đang đọc: <mã>`.
     * `choice == "5"`: In menu phụ (`1`: `back`, `2`: `forward`), gọi `history(reader, which)` và in kết quả (hoặc `(trống)`).
     * `choice == "6"`: Thoát vòng lặp (`break`).
     * Các trường hợp khác: In `Lỗi: Lựa chọn không hợp lệ`.
   * Nếu phát sinh `ValueError`: Bắt ngoại lệ và in `Lỗi: {err}`, tiếp tục vòng lặp mà không dừng chương trình.

## 3. Trạng thái sau từng thao tác

| Thao tác | `current` | `back` (cũ -> mới) | `forward` (đáy -> đỉnh) |
| :--- | :--- | :--- | :--- |
| Khởi tạo ban đầu | `"A100"` | `[]` | `[]` |
| Chọn `3` (Quay lại - lỗi rỗng) | `"A100"` | `[]` | `[]` |
| Chọn `2`, nhập `a201` | `"A201"` | `["A100"]` | `[]` |
| Chọn `2`, nhập `A202` | `"A202"` | `["A100", "A201"]` | `[]` |
| Chọn `2`, nhập `A202` (lỗi trùng bài) | `"A202"` | `["A100", "A201"]` | `[]` |
| Chọn `3` (Quay lại) | `"A201"` | `["A100"]` | `["A202"]` |
| Chọn `2`, nhập `A305` (xóa `forward`) | `"A305"` | `["A100", "A201"]` | `[]` |

## 4. `deque(maxlen)` và Big-O

* **Tại sao xóa đầu `list` (`pop(0)`) chậm và dễ sai:** `list` lưu trữ liền kề trong bộ nhớ nên `pop(0)` phải dịch chuyển toàn bộ $N - 1$ phần tử còn lại sang trái ($O(N)$). Ngoài ra, phải tự viết điều kiện kiểm tra đầy `len(back) == 5` trước khi thêm; viết sai thứ tự hoặc nhầm `pop()` cuối sẽ xóa nhầm bài vừa đọc.
* **Cơ chế của `deque(maxlen=5)`:** Khi đã đủ 5 phần tử, lệnh `append(x)` tự động đẩy phần tử cũ nhất ở đầu trái ra ngoài và chèn phần tử mới vào cuối phải trong 1 bước nguyên tử.
* **Độ phức tạp Big-O:**
  * `visit` (Mở bài): **$O(1)$** (`append` vào `deque` tốn $O(1)$, `forward.clear()` tối đa 5 phần tử nên là hằng số $O(1)$).
  * `go_back` (Quay lại): **$O(1)$** (`back.pop()` và `forward.append()` đều ở cuối cấu trúc).
  * `go_forward` (Tiến tới): **$O(1)$** (`forward.pop()` và `back.append()` đều ở cuối cấu trúc).
  * `history` (Xem lịch sử): **$O(1)$** (duyệt ngược tối đa 5 phần tử cố định).