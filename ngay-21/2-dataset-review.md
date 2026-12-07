# 2 · Nhật ký soát dataset

Tự giải từng ca trước khi xem ground truth. Ghi rõ ca đã sửa, lý do và kết quả soát chéo theo [Bước 2](../docs/04-dataset.md).

Kết quả soát: **không giá trị ground truth nào phải đổi**; 7 ca được chốt bằng luật bổ sung vào đặc tả (rationale đổi từ `NEEDS_REVIEW` sang luật đã chốt). Ngày tương đối kiểm bằng lịch Python: 07/12/2026 là thứ Hai.

| Mã ca | Ground truth AI đề xuất | Tôi sửa thành | Lý do theo đặc tả |
|---|---|---|---|
| A12 | `hoi_lich`, rationale `NEEDS_REVIEW` | Giữ giá trị; chốt luật G6 | Hỏi "còn vé không" mà không có lời đặt hay số vé → `hoi_lich` |
| A13 | `from` trống, rationale `NEEDS_REVIEW` | Giữ giá trị; chốt luật G7 | Không suy điểm đi từ lịch tuyến (ràng buộc "không đoán thay khách") |
| A15 | `seats = 2`, rationale `NEEDS_REVIEW` | Giữ giá trị; chốt luật G4 | "Vợ chồng em" là số người nói gián tiếp nhưng rõ |
| A18 | `time` trống, rationale `NEEDS_REVIEW` | Giữ giá trị; chốt luật G2 | Đã cân nhắc điền 06:00 (chiều HN→SP không có 18:00); chọn để trống vì sai giờ đắt hơn hỏi lại |
| A19 | `dat_ve`, rationale `NEEDS_REVIEW` | Giữ giá trị; chốt luật G3 | Có lời đặt "cho em 1 vé" → ưu tiên `dat_ve` |
| A22 | `from = Sa Pa`, `to = Đà Nẵng`, rationale `NEEDS_REVIEW` | Giữ giá trị; chốt luật G8 | Địa điểm được phục vụ thì trích, dù tuyến giữa hai nơi không tồn tại |
| A25 | `dat_ve`, không gắn cờ | Giữ giá trị; **thêm** luật G9 | Phát hiện khi soát: khách nhờ xác nhận vé đã đặt không khớp hẳn nhãn nào; không có luật thì `hoi_lich`/`doi_huy` cũng có lý |

Sau khi chạy v1, đã kiểm lại các ca trượt xem có phải ground truth sai không (vòng quay về Bước 2): không ca nào; mọi lỗi đều do output của app.

## Soát chéo 5 ca với bạn cùng bàn

**Chưa thực hiện.** Phần này cần một người thật (bạn cùng bàn) tự giải 5 ca và đối chiếu; không để AI điền thay. Khi làm, ghi theo bảng:

| Mã ca | Bạn cùng bàn giải | Ground truth | Khớp? | Xử lý chỗ bất đồng |
|---|---|---|---|---|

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
