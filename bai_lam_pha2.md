# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên:*Ngô Việt Dũng*
- **Lớp:*CNTT5*
- **Link repository:*https://github.com/vietdungn353-ops/HN-K25-CNTT5-CTDL-GT_H09*
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):*Gemini*
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:*https://share.gemini.google/cV1OofkHZr6t*

## 4.6. Khách tiêm rời hàng chờ

> Chấm trực tiếp trên file vaxpoint/hang_doi.py (phương thức roi_hang).

- [X] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file vaxpoint/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
FAILED test_roi_hang.py::test_roi_khach_tiem_cuoi_hang - AttributeError: 'NoneType' object has no attribute 'next' and no __dict__ for setting new at...
FAILED test_roi_hang.py::test_roi_khach_tiem_dau_hang - AttributeError: 'NoneType' object has no attribute 'next' and no __dict__ for setting new at...
2 failed, 1 warning in 0.08s

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("VX-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có VX-111, khách tiêm đó rời hàng
   Lỗi: AttributeError 'NoneType' object has no attribute 'next' and no __dict__ for setting new attributes
TH3. Hàng VX-111, VX-222, VX-333; khách tiêm cuối rời hàng, sau đó thêm VX-444
   Lỗi: AttributeError 'NoneType' object has no attribute 'next' and no __dict__ for setting new attributes
TH4. Hàng VX-111, VX-222; gọi roi_hang("VX-999") (không có trong hàng)
   Lỗi: AttributeError 'NoneType' object has no attribute 'next' and no __dict__ for setting new attributes

```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | |
| TH2. Hàng chỉ có 1 khách tiêm, khách tiêm đó rời hàng | Sai | Không kiểm chứng được `roi_hang` do `enqueue` (Pha 1) lỗi `AttributeError` khi `self.tail` đang là `None` |
| TH3. Khách tiêm cuối rời hàng, sau đó thêm 1 khách tiêm mới | Sai | Không kiểm chứng được `roi_hang` và `enqueue` sau đó do `enqueue` (Pha 1) lỗi `AttributeError` khi `self.tail` đang là `None` |
| TH4. Mã tiêm chủng không có trong hàng | Sai | Không kiểm chứng được `roi_hang` do `enqueue` (Pha 1) lỗi `AttributeError` khi `self.tail` đang là `None` |[cite: 2, 5, 8]

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | $O(n)$ | Trường hợp xấu nhất phải duyệt hết $n$ node từ đầu hàng mới tìm thấy hoặc xác định không có giá trị cần tìm. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | $O(1)$ | Chỉ cần đổi vài liên kết con trỏ và cập nhật biến kích thước trong số phép toán không đổi. |[cite: 2, 3, 7]

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?
Không giảm, độ phức tạp tổng thể của roi_hang vẫn là $O(n)$ vì vẫn phải duyệt tuần tự từ đầu hàng để tìm node có giá trị value (con trỏ prev chỉ giúp gỡ node nhanh hơn trong $O(1)$ sau khi đã tìm thấy, chứ không rút ngắn bước tìm kiếm theo giá trị).
