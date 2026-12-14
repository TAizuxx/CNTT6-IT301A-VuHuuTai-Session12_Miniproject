# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** (Tự điền)
- **Lớp:** (Tự điền)
- **Link repository:** (Tự điền sau khi tạo GitHub repo)
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** (Ghi thông tin máy thực tế)

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | LinkedQueue tự cài bằng Node | enqueue O(1), dequeue O(1), roi_hang O(n) | FIFO; thêm cuối và lấy đầu nhanh | List: pop(0) O(n); deque không đáp ứng yêu cầu tự cài Node |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai LinkedQueue và bộ đếm | goi_xe O(1) | Tách hai mức ưu tiên, giới hạn 3 xe ưu tiên liên tiếp | Một hàng duy nhất khó bảo đảm chính sách ưu tiên |
| Xe rời hàng chờ (FR-07) | Duyệt LinkedQueue | O(n) | Cần tìm và bỏ node theo biển số | Mảng/list cần dịch phần tử khi xóa |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | List + hai LinkedStack | dat_lich O(n), huy_lich O(n); undo/redo phụ thuộc thao tác list | Stack phù hợp LIFO cho lịch sử thao tác | Queue không phù hợp vì cần hoàn tác thao tác gần nhất |
| Danh sách 5 xe vừa gọi (FR-06) | collections.deque(maxlen=5) | append O(1) | Tự loại xe cũ nhất khi vượt quá 5 | List cần xóa phần tử đầu |
| Tính tiền theo bậc (FR-08) | Đệ quy trên danh sách bậc giá | O(b), b là số bậc | Đề yêu cầu đệ quy, không dùng vòng lặp | Vòng lặp không đúng ràng buộc đề |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Nối node mới trực tiếp qua tail. |
| LinkedQueue.dequeue | O(1) | Dời head sang node kế tiếp. |
| LinkedQueue.roi_hang | O(n) | Có thể phải duyệt toàn bộ node để tìm giá trị. |
| LichSac.huy_lich | O(n) | Tìm vị trí biển số trong danh sách lịch. |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Cần chèn lại biển số vào vị trí đã lưu trong list. |
| TramSac.xe_den | O(n) | Kiểm tra biển số có trong hai hàng trước khi thêm. |
| TramSac.goi_xe | O(1) | Chọn hàng theo bộ đếm và dequeue ở đầu. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
CHƯA ĐO – chạy chức năng 10 trên máy cá nhân và dán kết quả thực tế vào đây.
```

Nhận xét: hoàn thiện sau khi có số đo thực tế cho n = 20.000, 40.000, 80.000. Không sử dụng số liệu giả.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng với dữ liệu hợp lệ | O(n) | Duyệt mỗi phiên một lần và cộng kWh. |
| ai_bo_phien_xong | Sai | O(n²) trong trường hợp xấu | Xóa phần tử khi đang duyệt có thể bỏ sót phần tử xong liền kề; đồng thời sửa list đầu vào. |
| ai_dem_luot | Đúng kết quả, chưa tối ưu | O(n²) | Dùng count và tạo danh sách khóa đã thấy lặp lại. |

**Trước khi nộp:** điền thông tin cá nhân, số đo thực tế, link repository; tự hoàn thiện và kiểm thử phần AI-0 theo quy định không dùng AI.
