# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên:**Nguyễn Tiến Hùng
- **Lớp:**cntt3
- **Link repository:**https://github.com/nguyentienhung13012007-hub/HN-K25-CNTT3_CTDL-GT_H01
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):**chatgpt
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**phần 4.6:https://chatgpt.com/share/6b29e3f0-a76c-83ec-a9e0-0ea7ae38ccf6
phần 4.7:https://chatgpt.com/share/6b29e51d-f19c-83ec-8ae3-347188cbcb7e
phần 4.8:https://chatgpt.com/share/6b29e6d5-1924-83ec-9cec-af55f3b9713d
## 4.6. Đơn giặt rời hàng chờ

> Chấm trực tiếp trên file cleanpro/hang_doi.py (phương thức roi_hang).

- [ x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file cleanpro/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
Ban đầu: ['CP001', 'CP002', 'CP003', 'CP004']
Rời hàng CP002: True
Sau khi rời: ['CP001', 'CP003', 'CP004']
Rời hàng CP001: True
Sau khi rời: ['CP003', 'CP004']
Rời hàng CP004: True
Sau khi rời: ['CP003']
Số đơn còn lại: 1
Dequeue: CP003
Sau dequeue: []

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("DG-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có DG-111, đơn giặt đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng DG-111, DG-222, DG-333; đơn giặt cuối rời hàng, sau đó thêm DG-444
   roi_hang trả True; to_list() = ['DG-111', 'DG-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm DG-444: to_list() = ['DG-111', 'DG-222', 'DG-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng DG-111, DG-222; gọi roi_hang("DG-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['DG-111', 'DG-222']; size() = 2; head is None: False; tail is None: False
```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng |Đúng |Không có |
| TH2. Hàng chỉ có 1 đơn giặt, đơn giặt đó rời hàng |Đúng |Không có |
| TH3. Đơn giặt cuối rời hàng, sau đó thêm 1 đơn giặt mới |Đúng |Không có |
| TH4. Mã đơn giặt không có trong hàng |Đúng |Không có |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value |O(n) |Phải duyệt tối đa toàn bộ n node để tìm đơn giặt cần xóa. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) |O(n) |Chỉ cần thay đổi liên kết next để bỏ node cần xóa khỏi hàng |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không, độ phức tạp tổng thể vẫn là O(n). Vì danh sách liên kết đôi giúp gỡ node nhanh hơn nhờ có liên kết prev, nhưng bước tìm kiếm đơn giặt vẫn phải duyệt qua danh sách nên vẫn là O(n).