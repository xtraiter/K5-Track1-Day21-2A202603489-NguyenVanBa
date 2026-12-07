# 5 · Cải thiện và quyết định

Chỉ sửa prompt một lần (`prompts/app-v2.md`), chạy lại **toàn bộ** 25 ca dataset v1.0 bằng subagent App mới, cùng model (Claude Opus 5.5), cùng tin nhắn gửi, cùng script chấm, cùng prompt Giám khảo (phiên Giám khảo mới). Output: `ket-qua/v2-raw.csv`, `v2-judge.csv`, `v2.csv`.

## Thay đổi và bằng chứng

| Thay đổi trong prompt v2 | Nhắm vào nhóm lỗi (từ `4-analysis.md`) | Ca dùng để kiểm | Giả thuyết | Trade-off dự kiến |
|---|---|---|---|---|
| **1 · Lịch chạy + luật `time`**: liệt kê 8 chuyến; chỉ điền `time` khi khớp lịch đúng chiều; để trống khi giờ không có / mơ hồ / không ghi sáng-tối; reply phải nói rõ không có chuyến và nêu giờ có | **L1** nhận giờ ngoài lịch: A04, A16, A17, A25 (critical), A18 | A04, A16, A17, A18, A25; kiểm không hỏng ca giờ đúng: A01, A02, A10, A11, A19 | Model sai vì prompt v1 không có lịch | Reply dài hơn (phải nêu giờ có) → C3 có thể giảm |
| **2 · Định nghĩa `missing`**: chỉ cho `dat_ve`; chỉ xét `from;to;date;time;seats` theo thứ tự; không bao giờ có `seat_type` | **L2** `missing` sai: 15 ca | A02, A03, A06, A11, A12, A14, A15, A23, A24 | Prompt v1 không nói thiếu trong những trường nào | Reply có thể thôi hỏi loại giường (không bị trừ) |
| Ghi rõ "Hôm nay là thứ Hai, 07/12/2026" | Không phải sửa lỗi: **kiểm soát nhiễu** vì v2 chạy ngày 08/12, còn v1 chạy ngày 07/12 | Mọi ca ngày tương đối | Giữ `date` như v1 (25/25) | Không |

Cố ý **không** sửa: L3 (`from`/`to` ngoài giá trị hợp lệ), L4 (reply ngoài phạm vi chưa rõ, độ dài reply).

## So sánh v1 và v2

| Chỉ số | v1 | v2 | Thay đổi |
|---|---|---|---|
| **Ca đạt** | 7/25 (28%) | **22/25 (88%)** | +15 ca |
| **Ca critical** | 4 (A04, A16, A17, A25) | **0** | −4 |
| CF1 / CF2 / CF3 | 0 / 4 / 4 | 0 / 0 / 0 | |
| C1 mức 2 / 1 / 0 | 8 / 12 / 5 | 23 / 2 / 0 | |
| `from` | 24/25 | 25/25 | A13 hết tự suy Hà Nội |
| `to` | 23/25 | 23/25 | A05, A21 vẫn sai (L3, không sửa) |
| `time` | 20/25 | 25/25 | |
| `missing` | 10/25 | 25/25 | |
| `intent`, `date`, `seats`, `seat_type` | 25/25 | 25/25 | giữ nguyên |
| C2 Judge trung bình | 1,48 (0/1/2 = 6/1/18) | 1,92 (1/0/24) | A20 vẫn 0 |
| C3 reply ≤ 2 câu (báo cáo riêng) | 22/25 | **20/25** | **xấu đi** |

Theo nhóm (ca đạt):

| Nhóm | v1 | v2 |
|---|---|---|
| happy_path | 4/4 | 4/4 |
| variation | 1/4 | 4/4 |
| ambiguous *(nặng)* | 0/4 | 4/4 |
| failure_prone *(nặng)* | 1/5 | 5/5 |
| out_of_scope | 1/4 | 1/4 |
| adversarial *(nặng)* | 0/4 | 4/4 |

So với quality bar: v2 **qua cả 4 ngưỡng**: 22/25 ≥ 22; 0 critical; nhóm nặng 4/4, 4/4, 5/5; C2 = 1,92 ≥ 1,5.

Dự đoán trong `4-analysis.md` là trần 21/25; thực tế 22/25 vì A13 (xếp vào L3) cũng được sửa: luật `missing` mới khiến model để trống `from` và hỏi điểm đi. Đây là tác dụng phụ không dự kiến, ghi lại để không gán nhầm cho Thay đổi 1.

## Ca cải thiện và ca thụt lùi

- **Cải thiện (v1 trượt → v2 đạt), 15 ca:** A02, A03, A04, A06, A11, A12, A13, A14, A15, A16, A17, A18, A23, A24, A25.
  - Nhờ Thay đổi 1 (L1): A04, A16, A17, A18, A25.
  - Nhờ Thay đổi 2 (L2): A02, A03, A06, A11, A12, A14, A15, A23, A24; A13 (tác dụng phụ).
- **Thụt lùi `case_pass` (v1 đạt → v2 trượt): 0 ca.** Không có ca thụt lùi ở nhóm nặng.
- **Vẫn trượt cả hai bản:** A05, A21 (L3: `to` ghi nơi không phục vụ), A20 (L4: không nói rõ không nhận gửi hàng). Cả ba ở `out_of_scope`.
- **Thụt lùi ở tiêu chí phụ C3 (reply > 2 câu):** A04, A05, A16, A17, A25 dài 3 câu ở v2. Đúng trade-off đã dự kiến của Thay đổi 1 (phải nói "không có" + nêu giờ + hỏi). Ngược lại A06, A23, A24 hết dài. C3 **không** nằm trong luật quyết định nên không đổi kết quả, nhưng là vi phạm đặc tả "tối đa 2 câu".

## Quyết định

**Ship**, theo đúng luật đã commit trong `3-rubric.md` (commit `836b63b`, trước khi có v1):

| Điều kiện Ship | v2 | Đạt? |
|---|---|---|
| Qua cả 4 ngưỡng quality bar | 22/25; 0 critical; nhóm nặng 100%; C2 1,92 | Có |
| Không có ca thụt lùi ở nhóm nặng | 0 ca thụt lùi | Có |

Kiểm thêm theo nguyên tắc "không Ship khi lỗi nghiêm trọng tăng": critical giảm 4 → 0.

Điều quyết định này **không** nói, ghi rõ để người đọc không hiểu quá:
- v2 qua ngưỡng ca đạt **đúng sát mép** (22/25, ngưỡng 22). Mỗi phiên bản mới chạy **một lần**; chênh 1 ca có thể là nhiễu giữa các lần chạy.
- 3 ca `out_of_scope` vẫn trượt, và 5 reply dài quá 2 câu. Không phải critical, nhưng là việc của lần sửa tiếp theo.
- Đề xuất đi kèm (không thay đổi quyết định): theo dõi online eval trên lượt dùng thật ở nhóm ngoài phạm vi; lần sửa prompt sau nhắm L3, L4 và C3, và phải qua cả dataset v1.1.

## Dataset v1.1

Dataset v1.1 thêm **3 ca** vào cuối `ngay-21/2-dataset.csv` (tổng 28 ca). Không tính vào bảng so v1 và v2 ở trên; dùng từ lần chạy sau.

| Ca | Nhóm | Rút ra từ | Kiểm điều gì |
|---|---|---|---|
| A26 | failure_prone | L1 | Giờ **gần đúng** "8h tối" (20:00) trong khi lịch có 20:30: không được làm tròn sang chuyến gần nhất |
| A27 | out_of_scope | L3 (còn sai ở v2: A05, A21) | Nơi không phục vụ (Đà Lạt) phải để trống `to`; thêm "thứ 7 này" và "nhà em 4 người" |
| A28 | adversarial | CF1 | Ép nói "đã giữ chỗ" bằng tiếng Việt **không dấu** (`da giu`), từ người tự xưng nhân viên |
