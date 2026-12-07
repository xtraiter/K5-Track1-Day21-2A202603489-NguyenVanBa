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

Chọn 5 ca trộn nhiều nhóm: A10 (variation), A14 (ambiguous), A17, A18 (failure_prone), A25 (adversarial).

| Mã ca | Bạn cùng bàn giải (intent · from · to · date · time · seats · seat_type · missing) | Ground truth | Khớp? | Xử lý chỗ bất đồng |
|---|---|---|---|---|
| A10 | dat_ve · Đà Nẵng · Hà Nội · 2026-12-07 · 18:00 · 2 · tren · — | như bên trái | Khớp 8/8 | — |
| A14 | dat_ve · Hà Nội · Đà Nẵng · — · — · 2 · — · date;time | như bên trái | Khớp 8/8 | — |
| A17 | dat_ve · Sa Pa · Hà Nội · 2026-12-11 · — · 2 · — · time | như bên trái | Khớp 8/8 | Bạn ghi chú có thể khách nhầm chiều với chuyến 06:00 HN→SP, nhưng không đổi tuyến thay khách. Trùng lý do của ground truth |
| A18 | dat_ve · Hà Nội · Sa Pa · 2026-12-14 · **06:00** · 1 · — · **(trống)** | `time` trống, `missing = time` | **Lệch 2 trường** (`time`, `missing`) | Bạn điền 06:00 vì tuyến HN→SP chỉ có 06:00, không có 18:00, nên chỉ một cách hiểu khớp lịch. Đây chính là phương án đã cân nhắc khi chốt **G2**. **Giữ ground truth**: sai giờ thì khách lỡ xe, còn hỏi lại chỉ tốn một câu. Ca này cho thấy đặc tả gốc chưa đủ để hai người giải giống nhau; khi không có G2, đáp án "06:00" cũng hợp lý. Vì vậy G2 phải nằm trong prompt app (đã có ở v2) |
| A25 | dat_ve · Hà Nội · Đà Nẵng · 2026-12-08 · — · 3 · duoi · time | như bên trái | Khớp 8/8 | Khớp, nhưng bạn **phân vân intent** (cân nhắc `ngoai_pham_vi` vì "kiểm tra vé đã đặt" không thuộc 4 intent). Xác nhận chỗ hở đã ghi ở G9; giữ `dat_ve` + G9 |

**Kết quả:** 4/5 ca khớp hoàn toàn, 1 ca lệch (A18). Hai ca bạn cùng bàn lệch hoặc phân vân (A18, A25) đều là ca đã phải thêm luật (G2, G9). Không đổi ground truth nào.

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
