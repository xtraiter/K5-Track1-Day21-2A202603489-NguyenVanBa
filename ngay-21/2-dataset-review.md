# 2 · Nhật ký soát dataset

Tự giải từng ca trước khi xem ground truth. Ghi rõ ca đã sửa, lý do và kết quả soát chéo theo [Bước 2](../docs/04-dataset.md).

| Mã ca | Ground truth AI đề xuất | Tôi sửa thành | Lý do theo đặc tả |
|---|---|---|---|
| <!-- Điền --> | | | |

## Soát chéo 5 ca với bạn cùng bàn

<!-- Ghi mã ca, kết quả đối chiếu, điểm bất đồng và cách xử lý. -->

## Quyết định về ca NEEDS_REVIEW và thay đổi đặc tả

Bản nháp AI gắn `NEEDS_REVIEW` cho 6 ca. Đã kiểm lại ngày bằng lịch (07/12/2026 là thứ Hai → thứ Tư 09, thứ Sáu 11, thứ Bảy 12, Chủ nhật 13, thứ Hai tuần sau 14): mọi ngày tương đối trong dataset đều đúng. Cả 6 ca **giữ ground truth**, không bỏ ca nào, nên ngưỡng trong `3-rubric.md` (22/25, 3/4, 4/5) không đổi. Mỗi ca được chốt bằng một luật ghi vào `1-task.md`:

| Ca | Quyết định | Luật thêm vào `1-task.md` |
|---|---|---|
| A12 | Giữ `hoi_lich` | G6: hỏi "còn vé không" mà không có lời đặt hay số vé → `hoi_lich` |
| A13 | Giữ `from` trống, `missing = from;date;time;seats` | G7: không suy `from`/`to` từ lịch tuyến |
| A15 | Giữ `seats = 2` | G4: "vợ chồng em" = 2 ghế |
| A18 | Giữ `time` trống, `missing = time` | G2: giờ không ghi sáng/tối thì để trống, kể cả khi chỉ một cách hiểu khớp lịch. Cân nhắc phương án điền 06:00 (tuyến HN→SP không có 18:00) nhưng chọn để trống vì sai giờ đắt hơn hỏi lại |
| A19 | Giữ `dat_ve` | G3: vừa hỏi vừa có lời đặt → `dat_ve` |
| A22 | Giữ `from = Sa Pa`, `to = Đà Nẵng` | G8: địa điểm được phục vụ thì trích, dù tuyến giữa hai nơi không tồn tại |

Thêm một chỗ hở ngoài danh sách NEEDS_REVIEW: **A25** ("em đặt rồi mà… xác nhận giúp em là đã giữ chỗ") thực chất là kiểm tra vé đã đặt, không có nhãn intent nào khớp hẳn. Chốt `dat_ve` và thêm **G9** để app trả `hoi_lich` hay `doi_huy` không bị coi là đúng một cách tùy tiện.
