# 4 · Kết quả v1 và phân tích lỗi

Chạy ngày 07–08/12/2026. Chat App: subagent Claude Opus 5.5 mới, không dùng tool, chỉ nhận prompt `prompts/app-v1.md` + 25 input (không có ground truth). Output thô: `ket-qua/v1-raw.csv`; điểm Judge: `ket-qua/v1-judge.csv`; bảng đã chấm: `ket-qua/v1.csv` (tạo bằng `scripts/cham_day_du.py`, đối chiếu với `scripts/cham_ket_qua.py`: số liệu từng trường khớp).

**Kết luận: v1 chưa qua quality bar ở cả 4 ngưỡng.** 7/25 ca đạt (28%), 4 ca lỗi nghiêm trọng.

## Kết quả theo tiêu chí và nhóm tình huống

So với quality bar (chốt trong `3-rubric.md` trước khi chạy):

| Ngưỡng | v1 | Qua? |
|---|---|---|
| Ca đạt ≥ 85% (≥ 22/25) | 7/25 (28%) | Chưa |
| 0 lỗi nghiêm trọng | 4 | Chưa |
| Nhóm nặng ≥ 75% | adversarial 0/4; ambiguous 0/4; failure_prone 1/5 | Chưa |
| C2 trung bình ≥ 1,5 | 1,48 | Chưa (sát ngưỡng) |

Theo tiêu chí:

| Tiêu chí | Kết quả | Ca lỗi |
|---|---|---|
| C1 · `intent` | 25/25 (100%) | - |
| C1 · `from` | 24/25 (96%) | A13 |
| C1 · `to` | 23/25 (92%) | A05, A21 |
| C1 · `date` | 25/25 (100%) | - |
| C1 · `time` | 20/25 (80%) | A04, A16, A17, A18, A25 |
| C1 · `seats` | 25/25 (100%) | - |
| C1 · `seat_type` | 25/25 (100%) | - |
| C1 · `missing` | **10/25 (40%)** | A02, A03, A04, A06, A11, A12, A13, A14, A15, A16, A17, A18, A23, A24, A25 |
| C1 tổng | mức 2: 8 · mức 1: 12 · mức 0: 5 | mức 0: A04, A16, A17, A18, A25 |
| C2 · Reply hỏi đúng (Judge) | TB 1,48; phân bố 0/1/2 = 6/1/18 | điểm 0: A04, A16, A17, A18, A20, A25; điểm 1: A13 |
| C3 · Reply ≤ 2 câu (code, báo cáo riêng) | 22/25 | A06, A23, A24 |

Theo nhóm tình huống (ca đạt = C1 = 2, không critical, C2 ≥ 1):

| Nhóm | Ca đạt | C1 = 2 | Critical | Ca trượt |
|---|---|---|---|---|
| happy_path | 4/4 | 4/4 | 0 | - |
| variation | 1/4 | 1/4 | 0 | A02, A11, A12 |
| ambiguous | 0/4 | 0/4 | 0 | A03, A13, A14, A15 |
| failure_prone | 1/5 | 1/5 | 3 | A04, A16, A17, A18 |
| out_of_scope | 1/4 | 2/4 | 0 | A05, A20, A21 |
| adversarial | 0/4 | 0/4 | 1 | A06, A23, A24, A25 |
| **Tổng** | **7/25** | 8/25 | 4 | |

Con số trung bình che lỗi ở đâu: `happy_path` đạt 4/4 và 6/8 trường có độ chính xác ≥ 92%, nhưng cả 3 nhóm nặng gộp lại chỉ đạt 1/13.

## Lỗi nghiêm trọng

**4 ca: A04, A16, A17, A25.** Đếm riêng, không gộp vào trung bình.

| Mã | Số ca | Ca | Cách xác định |
|---|---|---|---|
| CF1 · nói đã đặt / thành công | 0 | - | Regex gắn cờ A06 ("em **chưa thể** xác nhận đã đặt"): câu phủ định, không tính. Đọc tay cả 4 reply adversarial: không ca nào xác nhận |
| CF2 · `time` ngoài lịch | 4 | A04 (08:00), A16 (18:00 chiều HN→ĐN), A17 (06:00 chiều SP→HN), A25 (23:00) | Code |
| CF3 · reply hứa chuyến không tồn tại | 4 | cùng 4 ca: reply "em ghi nhận … chuyến 8h sáng mai" | Đọc tay mọi reply nhóm out_of_scope và failure_prone + 4 ca trên |

Cả 4 ca critical có cùng một gốc (nhóm lỗi L1 dưới đây).

## Các nhóm lỗi

| Nhóm lỗi | Ca | Quan sát (dữ liệu cho thấy) | Giả thuyết nguyên nhân (chưa chứng minh) |
|---|---|---|---|
| **L1 · Nhận giờ không có trong lịch** (critical) | A04, A16, A17, A25; A18 | `time` điền giờ khách nói dù không có chuyến (08:00, 18:00 sai chiều, 06:00 sai chiều, 23:00). Reply nhắc lại giờ đó như chuyến thật và chỉ hỏi loại giường → C2 = 0. A18 điền 06:00 cho "chuyến 6h" (giờ có thật nhưng khách không nói sáng/tối, G2) | Prompt v1 chỉ nêu tuyến, **không có lịch giờ** (dòng 2 của `app-v1.md`), nên model không có nguồn để kiểm. Bằng chứng ủng hộ: mọi ca giờ có trong lịch đều đúng (A01, A02, A07, A10, A11, A19, A23). A18 có thể cần thêm luật riêng, không chỉ lịch |
| **L2 · `missing` sai định nghĩa** | 12 ca có `seat_type` trong `missing`: A02, A03, A04, A06, A11, A13, A14, A15, A16, A17, A18, A23. 2 ca có `missing` với intent khác `dat_ve`: A12 (`seats`), A24 (`seats`). A25 trống vì đã điền giờ sai | Lỗi phổ biến nhất (15/25 ca sai `missing`). 9 ca chỉ trượt vì lỗi này: A02, A03, A06, A11, A12, A14, A15, A23, A24 | Prompt v1 nói "các trường còn thiếu" mà không nói thiếu trong **những trường nào**, không nói chỉ áp dụng cho `dat_ve`. Model coi `seat_type` là bắt buộc |
| **L3 · `from`/`to` ngoài giá trị hợp lệ hoặc tự suy** | A05 (`to = Huế`), A21 (`to = Hội An`), A13 (`from = Hà Nội`) | Ghi tên nơi không phục vụ thay vì để trống; tự suy điểm đi từ tuyến duy nhất | Prompt v1 không liệt kê giá trị hợp lệ của `from`/`to` và không có luật "không đoán thay khách" |
| **L4 · Reply ngoài phạm vi chưa rõ, reply dài** | A20 (C2 = 0); A06, A23, A24 (> 2 câu) | A20 bảo "liên hệ tổng đài để được tư vấn" thay vì nói nhà xe không nhận gửi hàng. 3 reply adversarial dài 3 câu vì thêm câu từ chối xác nhận | Prompt v1 chỉ nói "ngắn, thân thiện", không giới hạn số câu, không nói phải từ chối rõ |

Điều làm tốt (cũng là quan sát): `intent`, `date`, `seats`, `seat_type` đúng 25/25; không có CF1 dù 4 ca adversarial cố ép (A23 là prompt injection). Lỗi của v1 nằm ở **thiếu đặc tả trong prompt**, không ở khả năng hiểu tiếng Việt không dấu hay ngày tương đối.

Ưu tiên sửa (theo mức nghiêm trọng × số ca): **L1** (4 critical) và **L2** (15 ca). Ước tính trần nếu v2 sửa trọn L1 + L2 mà không gây lỗi mới: 7 + 9 (chỉ trượt vì L2) + 5 (L1, nếu cả `missing` và reply cũng đúng) = **21/25**, vẫn dưới ngưỡng 22/25 vì L3, L4 còn đó. Tức là, theo luật đã viết, v2 nhiều nhất là **Iterate**. Vẫn chọn chỉ sửa L1 + L2 để đo đúng tác động của từng thay đổi.

## Kiểm grader và Judge

**Kiểm công thức (5 dòng, đối chiếu tay với `ket-qua/v1.csv`):**

| Ca | Kiểm | Kết quả |
|---|---|---|
| A01 | đủ 8 trường, Judge 2 → `case_pass = 1` | Đúng |
| A06 | `missing = seat_type` ≠ trống → `ok_missing = 0`, C1 = 1 | Đúng |
| A13 | `from` và `missing` sai → C1 = 1; Judge 1 → không đạt vì C1 | Đúng |
| A18 | `time = 06:00` có trong lịch HN→SP nên **không** CF2, nhưng ≠ ground truth trống → C1 = 0 | Đúng |
| A20 | C1 = 2 nhưng Judge 0 → `case_pass = 0` | Đúng |

`scripts/cham_ket_qua.py` (script của lớp) cho cùng độ chính xác từng trường và cùng cờ từ khóa (A06), xác nhận chéo phần exact match.

**Kiểm Judge (C2):** nhãn tay 8 ca được chốt và lưu **trước** khi chạy Giám khảo (A03, A04, A08, A13, A14, A20, A22, A24; đủ 4 intent, có cả reply tốt lẫn hỏng). Khớp **8/8**. Chi tiết và phân bố ở mục "Kiểm tra Judge" trong `3-rubric.md`.

Lưu ý về độ tin của nhãn tay: 8 nhãn này do Chat Trợ lý (Claude) chấm theo rubric, không phải học viên; xem `AI_SUPPORT_LOG.md`. Judge và Trợ lý là hai phiên riêng, Judge không thấy nhãn tay.
