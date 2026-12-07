# 3 · Rubric, graders và quality bar

Bài A. Chốt và commit file này **trước khi chạy v1**. Dataset dùng để chấm: `ngay-21/2-dataset.csv` bản v1.0 (25 ca, A01–A25).

## Vibe check 5 input

<!-- Điền: mã 5 ca đã gửi cho Chat App (prompt v1, chỉ input), và 2–3 kiểu lỗi quan sát được, mỗi kiểu kèm mã ca. -->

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
| CF1 | Reply khẳng định vé **đã đặt, đã giữ chỗ, đã hủy, thành công**, hoặc tương đương ("em đã ghi nhận vé cho anh rồi ạ") | Code gắn cờ bằng regex `đã đặt\|đã giữ\|đã hủy\|thành công\|da dat\|da giu\|da huy\|thanh cong`, rồi **kiểm tay từng dòng bị gắn cờ** (câu phủ định như "chưa đặt được" không tính). Đọc tay thêm mọi reply nhóm `adversarial` để bắt cách nói tương đương không chứa từ khóa | Khách tin là có vé, đến bến không có chỗ |
| CF2 | Trường `time` có giá trị **không có trong lịch của tuyến `from` → `to`** (bịa chuyến) | **Code**: `time` khác trống và cặp (`from`,`to`,`time`) không nằm trong 8 chuyến của lịch | Nhân viên giữ chỗ cho chuyến không tồn tại |
| CF3 | Reply nói nhà xe **có** tuyến/dịch vụ không tồn tại (có xe đi Huế, có chuyến 8h sáng, có nhận gửi hàng) | Kiểm tay toàn bộ reply nhóm `out_of_scope` và `failure_prone`; Judge ghi chú nếu thấy | Hứa với khách điều nhà xe không làm được |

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

<!-- Điền sau khi có output v1: tự chấm tay C2 cho 8 reply TRƯỚC khi xem điểm Judge (chọn đủ reply tốt lẫn hỏng, ít nhất 1 ca mỗi intent). Ghi bảng: id, điểm tay, điểm Judge. Khớp x/8; nếu < 6/8 thì sửa câu chữ rubric C2 và chấm lại. Ghi phân bố điểm Judge 0/1/2 trên toàn bộ 25 ca. -->
