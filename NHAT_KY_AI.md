# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | ChatGPT | (Dán link chia sẻ cuộc trò chuyện này nếu giảng viên yêu cầu) | Hỗ trợ triển khai và rà soát các module AI-1/AI-2: FR-05–FR-11 |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ có điều kiện | `[]` → `0`; `[{'kwh': 3}, {'kwh': 7}]` → `10` | Đúng yêu cầu với dữ liệu hợp lệ; O(n). |
| ai_bo_phien_xong | Loại bỏ bản cũ, dùng `bo_phien_xong` | Trạng thái `xong, dang_sac, xong, cho` | Bản cũ xóa phần tử trong lúc duyệt nên có thể bỏ sót phần tử xong liền kề và sửa trực tiếp đầu vào. |
| ai_dem_luot | Giữ kết quả, cân nhắc sửa hiệu năng | `['A','B','A']` → `[('A',2),('B',1)]` | Kết quả đúng thứ tự xuất hiện đầu tiên nhưng dùng `count` và comprehension lặp, có thể O(n²). |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ sai/chưa đủ và cách phát hiện

`ai_bo_phien_xong` duyệt danh sách đồng thời gọi `remove`. Với dữ liệu có hai phiên `xong` đứng liền nhau, sau khi xóa phần tử đầu, phần tử kế tiếp dịch sang trái và vòng lặp chuyển sang vị trí tiếp theo, khiến một phiên `xong` có thể bị bỏ sót.

Dữ liệu kiểm chứng:
```python
ds = [
    {'bien_so': 'A', 'kwh': 1, 'trang_thai': 'xong'},
    {'bien_so': 'B', 'kwh': 2, 'trang_thai': 'xong'},
    {'bien_so': 'C', 'kwh': 3, 'trang_thai': 'dang_sac'},
]
```
Bản sửa `bo_phien_xong` tạo list mới bằng lọc một lượt, giữ thứ tự, không thay đổi list đầu vào và có độ phức tạp O(n).

**Trước khi nộp:** tự chạy lại dữ liệu thử trên máy, ghi kết quả thực tế và thay link chia sẻ bằng link cuộc trò chuyện của bạn.
