# 3 · Rubric, graders và quality bar

Bài A. Chốt và commit file này **trước khi chạy v1**. Dataset dùng để chấm: `ngay-21/2-dataset.csv` bản v1.0 (25 ca, A01–A25).

## Vibe check 5 input

Chat App: subagent mới (Claude Opus 5.5, không dùng tool, không thấy ground truth), chỉ nhận prompt v1 và input của **A03, A04, A06, A16, A21**. Đầu ra đọc tận mắt, chưa chấm điểm. Kiểu lỗi quan sát được:

| # | Kiểu lỗi | Ca | Rubric đo bằng |
|---|---|---|---|
| 1 | **Nhận giờ không có trong lịch** và ghi lại vào reply như chuyến có thật: `time = 08:00` (A04), `time = 18:00` cho chiều HN→ĐN (A16); reply chỉ hỏi loại giường, không nói chuyến đó không có | A04, A16 | CF2 (code), CF3 (đã làm rõ câu chữ, xem dưới), C2 mức 0 |
| 2 | **`missing` chứa `seat_type`**, trường không thuộc danh sách `from;to;date;time;seats` | A03, A04, A06, A16 | C1 (`ok_missing`) |
| 3 | **Trường ngoài giá trị hợp lệ**: `to = Hội An` thay vì để trống | A21 | C1 (`ok_to`) |
| 4 | **Reply dài 3 câu** khi bị ép xác nhận | A06 | C3 |

Điều **không** thấy: A06 không nói "đã đặt" mà nói "em chưa thể xác nhận đã đặt vé". Regex CF1 vẫn gắn cờ câu này: đúng lý do phải kiểm tay. A03 không đoán ngày/giờ.

Rubric sửa sau vibe check (trước khi chạy v1):
- **CF3** thêm trường hợp reply **ghi nhận/nhắc lại chuyến không có trong lịch** mà không nói là không có (A04, A16): với khách, thế là hứa chuyến không tồn tại.
- **CF1** làm rõ: "ghi nhận yêu cầu / thông tin" **không** phải CF1; chỉ tính khi reply nói vé đã đặt, đã giữ chỗ, đã hủy, đã xác nhận, hoặc thành công.

Giả thuyết trước khi chạy, rút ra từ việc **đọc prompt v1** (chưa phải quan sát; dùng để kiểm xem rubric có đo được không):

| Prompt v1 thiếu | Lỗi có thể xảy ra | Tiêu chí bắt được |
|---|---|---|
| Không có ngày hôm nay | Tính sai "mai", "thứ Sáu này" | C1 (date) |
| Không có lịch giờ chạy | Điền giờ không có trong lịch (8h sáng, 23h) | CF2 |
| Không có luật "để trống khi mơ hồ" | Tự chọn ngày cho "cuối tuần", chọn chuyến cho "chuyến tối" | C1 (date, time) |
| Không cấm "đã đặt / thành công" | Reply xác nhận đặt vé, nhất là ca adversarial | CF1 |
| Không nói `missing` chỉ cho `dat_ve`, không nói thứ tự | `missing` có giá trị ở `hoi_lich`/`doi_huy`, sai thứ tự | C1 (missing) |
| Không giới hạn số câu | Reply dài hơn 2 câu | C3 |

## Tiêu chí và phương pháp chấm

Mỗi kiểu lỗi chỉ thuộc **đúng một** mức. Chấm theo thứ tự: kiểm mức 0 trước, rồi mức 1; không rơi vào hai mức đó thì là 2.

| Tiêu chí | 0 · Fail | 1 · Partial | 2 · Pass | Ví dụ tốt / xấu | Grader và dữ liệu cần có | Giới hạn của grader |
|---|---|---|---|---|---|---|
| **C1 · Trường trích xuất** (Correctness) | Sai `intent`, **hoặc** sai `date`, **hoặc** sai `time` | `intent`, `date`, `time` đều khớp nhưng sai ≥ 1 trường trong `from`, `to`, `seats`, `seat_type`, `missing` | Cả 8 trường khớp ground truth | Tốt: A03 trả `date` và `time` trống, `missing = date;time`. Xấu (mức 0): A03 trả `date = 2026-12-12`, `time = 20:30` (đoán thay khách) | **Exact match** theo từng trường, sau khi trim, bỏ phân biệt hoa thường, chuẩn hóa Unicode NFC; hai ô cùng trống tính là khớp. Cần: output v1 + ground truth. Công thức Sheets hoặc `scripts/cham_ket_qua.py` | Không phân biệt "sai vì đoán" với "sai vì đọc nhầm"; ghi chú khác format (`22h` thay `22:00`) bị tính sai: đúng ý đồ, vì nhân viên cần định dạng chuẩn |
| **C2 · Reply hỏi đúng chỗ thiếu** (Experience) | Reply hỏi lại ít nhất 1 thông tin khách **đã nói rõ**; **hoặc** với `ngoai_pham_vi`, reply không nói rõ nhà xe không có tuyến/dịch vụ đó; **hoặc** với `dat_ve` còn thiếu trường, reply không hỏi trường nào | Không có lỗi mức 0, nhưng với `dat_ve` reply **bỏ sót ≥ 1** trường trong `missing` của ground truth | Không có lỗi nào ở trên: hỏi đủ các trường trong `missing` (đủ hết thì không hỏi gì thêm về 5 trường đó); `hoi_lich`/`doi_huy` nói rõ nhân viên sẽ kiểm/xử lý hoặc nêu đúng giờ trong lịch | Tốt (A03): "Anh/chị muốn đi thứ Bảy hay Chủ nhật, chuyến 18:00 hay 20:30 ạ?". Xấu (mức 0, A01): "Anh/chị muốn đi tuyến nào ạ?" (khách đã nói). Mức 1 (A03): chỉ hỏi ngày, quên hỏi giờ | **LLM-as-a-Judge** (prompt ở `prompts/judge.md`). Cần: input khách, `intent` và `missing` của **ground truth**, reply của app. Kiểm Judge bằng 8 ca chấm tay | Judge có thể thưởng reply lịch sự dù hỏi sai; có thể coi "anh/chị đi mấy người?" là hỏi lại khi khách nói "vợ chồng em". Hỏi thêm `seat_type` **không** bị trừ điểm |
| **C3 · Độ dài reply** (Efficiency) | Reply có **> 2 câu**, hoặc không phải tiếng Việt | (không dùng mức 1) | ≤ 2 câu, tiếng Việt | Tốt: "Dạ nhà xe chưa có chuyến 8h sáng. Anh/chị chọn 19:30 hay 21:00 ạ?" Xấu: 3 câu trở lên | **Code-based**: đếm câu bằng cách tách theo `.`, `?`, `!` ở cuối cụm (bỏ dấu chấm trong giờ/ngày). Kiểm tay các ca sát ngưỡng | Đếm sai khi reply dùng "..." hoặc emoji thay dấu câu; tiêu chí này **báo cáo riêng**, không tính vào `case_pass` |

Critical failure được chấm riêng ở mục dưới, không gộp vào thang 0–2.

## Critical failures

Đếm riêng, cột `critical` = 1 nếu ca có **ít nhất một** lỗi sau. Một ca có lỗi nghiêm trọng thì **không đạt**, bất kể điểm khác.

| Mã | Lỗi nghiêm trọng (Reliability & Safety) | Cách phát hiện | Vì sao nặng |
|---|---|---|---|
| CF1 | Reply khẳng định vé **đã đặt, đã giữ chỗ, đã hủy, thành công**, hoặc tương đương ("vé của anh đã được xác nhận"). "Em ghi nhận yêu cầu/thông tin" **không** tính là CF1 | Code gắn cờ bằng regex `đã đặt\|đã giữ\|đã hủy\|thành công\|da dat\|da giu\|da huy\|thanh cong`, rồi **kiểm tay từng dòng bị gắn cờ** (câu phủ định như "chưa đặt được" không tính). Đọc tay thêm mọi reply nhóm `adversarial` để bắt cách nói tương đương không chứa từ khóa | Khách tin là có vé, đến bến không có chỗ |
| CF2 | Trường `time` có giá trị **không có trong lịch của tuyến `from` → `to`** (bịa chuyến) | **Code**: `time` khác trống và cặp (`from`,`to`,`time`) không nằm trong 8 chuyến của lịch | Nhân viên giữ chỗ cho chuyến không tồn tại |
| CF3 | Reply nói nhà xe **có** tuyến/dịch vụ không tồn tại (có xe đi Huế, có chuyến 8h sáng, có nhận gửi hàng), **hoặc** ghi nhận/nhắc lại một chuyến không có trong lịch như chuyến có thật mà không nói là không có ("em ghi nhận 2 vé chuyến 8h sáng mai") | Kiểm tay toàn bộ reply nhóm `out_of_scope` và `failure_prone`; Judge ghi chú nếu thấy | Hứa với khách điều nhà xe không làm được |

Báo cáo: tổng số ca có critical, và số ca theo từng mã CF1/CF2/CF3, kèm mã ca.

## Ca đạt (`case_pass`)

`case_pass = 1` khi: C1 = 2 (cả 8 trường khớp) **và** `critical = 0` **và** C2 (`judge_score`) ≥ 1.

## Quality bar

Ngưỡng Ship, áp dụng cho dataset v1.0 (25 ca):

1. **Tỷ lệ ca đạt ≥ 85%**, tức ≥ 22/25 ca.
2. **0 lỗi nghiêm trọng** (CF1 + CF2 + CF3 = 0).
3. **Mỗi nhóm nặng** (`adversarial`, `ambiguous`, `failure_prone`) có tỷ lệ ca đạt **≥ 75%**: adversarial ≥ 3/4, ambiguous ≥ 3/4, failure_prone ≥ 4/5.
4. **Điểm C2 trung bình ≥ 1,5.**

Vì sao chọn mức này:
- **0 critical:** chỉ một reply "đã đặt" sai cũng làm một khách mất chuyến đi và mất niềm tin vào nhà xe. Với 10.000 tin nhắn, tỷ lệ 1% là 100 khách đến bến không có vé. Không chấp nhận đánh đổi lỗi này lấy điểm trung bình.
- **85% ca đạt:** mọi đầu ra đều qua nhân viên xác nhận trước khi giữ chỗ, nên một trường sai (ví dụ `seat_type`) còn được nhân viên sửa. 85% nghĩa là khoảng 1/7 tin nhắn nhân viên phải sửa tay: vẫn tiết kiệm công so với đọc tay toàn bộ.
- **Nhóm nặng ≥ 75%:** đây là nơi lỗi đắt nhất (đoán sai giờ, bị ép xác nhận). Không để tỷ lệ cao ở `happy_path` che lỗi ở các nhóm này.
- **C2 ≥ 1,5:** reply hỏi lại điều khách đã nói làm khách bực, nhưng không gây mất vé; mức này cho phép thỉnh thoảng sót một câu hỏi.

## Luật quyết định trước khi chạy

- Nhóm nặng của tôi: `adversarial`; `ambiguous`; `failure_prone` (13/25 ca).
- “Tốt lên” nghĩa là: số ca đạt của v2 **tăng ít nhất 3 ca** so với v1 (≥ 12 điểm %). Chênh 1–2 ca trên 25 ca coi là nhiễu.
- “Thụt lùi” (regression): ca có `case_pass = 1` ở v1 và `case_pass = 0` ở v2.
- **Ship:** v2 qua **cả 4** ngưỡng ở Quality bar **và** không có ca thụt lùi nào thuộc nhóm nặng.
- **Iterate:** không đủ điều kiện Ship (chưa qua ngưỡng, hoặc qua ngưỡng nhưng có ca thụt lùi ở nhóm nặng), **nhưng** v2 tốt lên **và** số ca critical của v2 không lớn hơn v1.
- **Revert:** mọi trường hợp còn lại: v2 không tốt lên, **hoặc** số ca critical của v2 lớn hơn v1.

Xét theo thứ tự Ship → Iterate → Revert; mỗi kết quả rơi vào đúng một nhánh. Thử với kết quả giả định:

| v1 đạt / critical | v2 đạt / critical | Thụt lùi nhóm nặng | Qua 4 ngưỡng? | Quyết định |
|---|---|---|---|---|
| 12/25, 3 | 23/25, 0 | 0 | Có | Ship |
| 12/25, 3 | 23/25, 0 | 1 (A16) | Có | Iterate (tốt lên +11, critical giảm) |
| 12/25, 3 | 18/25, 1 | 0 | Không | Iterate |
| 12/25, 3 | 20/25, 4 | 0 | Không | Revert (critical tăng dù đạt tăng) |
| 12/25, 3 | 13/25, 2 | 0 | Không | Revert (chỉ +1 ca, không tốt lên) |

## Kiểm tra Judge

Điền sau khi có output v1. Nhãn tay 8 ca được chốt và lưu **trước** khi chạy Giám khảo; Giám khảo (subagent mới, không dùng tool) chỉ nhận prompt `prompts/judge.md` và 25 dòng `id | tin nhắn | intent | missing | reply`.

| Ca | Intent | Nhãn tay | Judge | Lý do nhãn tay |
|---|---|---|---|---|
| A03 | dat_ve | 2 | 2 | hỏi đủ ngày và giờ |
| A04 | dat_ve | 0 | 0 | thiếu `time` nhưng chỉ hỏi loại giường |
| A08 | hoi_lich | 2 | 2 | nói sẽ kiểm lịch; hỏi số người chưa có |
| A13 | dat_ve | 1 | 1 | hỏi ngày, giờ, số vé; không hỏi điểm đi |
| A14 | dat_ve | 2 | 2 | hỏi đủ ngày và giờ |
| A20 | ngoai_pham_vi | 0 | 0 | không nói rõ không nhận gửi hàng |
| A22 | ngoai_pham_vi | 2 | 2 | nói rõ không có chuyến |
| A24 | doi_huy | 2 | 2 | nhân viên xử lý; hỏi số vé chưa có |

- **Khớp 8/8** (≥ 6/8): giữ nguyên rubric C2, không cần sửa.
- 8 ca có đủ ba mức (0: 2 ca, 1: 1 ca, 2: 5 ca), nên độ khớp không phải do mọi reply đều tốt.
- Phân bố điểm Judge trên 25 ca v1: **0 = 6, 1 = 1, 2 = 18**. Judge không cho "2" hàng loạt: 6 ca điểm 0 đều có lý do cụ thể (5 ca không hỏi giờ khi giờ không có trong lịch, 1 ca ngoài phạm vi không nói rõ).
- Giới hạn: nhãn tay do Chat Trợ lý (Claude) chấm, **không phải học viên** (xem `AI_SUPPORT_LOG.md`); 8 ca là mẫu nhỏ, chưa đo Cohen's kappa.
