# Nhật ký hỗ trợ AI

Công cụ: **Claude Code** (model Claude Opus 5.5) trong VS Code. Một phiên chính đóng vai **Chat Trợ lý** (biết đáp án). **Chat App** và **Chat Giám khảo** là các subagent mở mới cho từng lần chạy, chỉ nhận prompt và dữ liệu cần thiết, **không dùng tool nào** (0 tool use, nên không đọc được file ground truth trong repo).

| Việc | AI làm gì? | Bạn làm gì? | Đã kiểm lại và sửa thế nào? |
|---|---|---|---|
| Chọn bài, định nghĩa task (`1-task.md`) | Trợ lý viết bảng input/output, ràng buộc, 7 ca biên, giả định G1–G5 | Chọn bài A; yêu cầu bắt đầu | Giả định chưa có trong đặc tả được ghi riêng là G1–G9, không trộn vào đặc tả gốc. G2 và G9 do bạn chốt (xem dòng dưới) |
| Sinh dataset 25 ca + ground truth | Trợ lý sinh 25 ca (gồm 6 ca mẫu A01–A06), gắn `NEEDS_REVIEW` cho 6 ca cần giả định | Quyết định 2 ca tranh cãi: **A18** để trống `time` (không điền 06:00); **A25** giữ `dat_ve` + thêm luật G9 | Kiểm ngày tương đối bằng lịch Python (07/12/2026 là thứ Hai). Một phiên Claude khác soát lại 6 ca NEEDS_REVIEW và phát hiện thêm chỗ hở A25. Không giá trị ground truth nào phải đổi; 6 ca được chốt bằng luật G2–G4, G6–G8 ghi vào `1-task.md`. **Chưa** soát chéo với bạn cùng bàn |
| Rubric, critical failures, quality bar, luật quyết định | Trợ lý đề xuất 3 tiêu chí, CF1–CF3, ngưỡng và luật Ship/Iterate/Revert, thử luật với 5 kết quả giả định | Yêu cầu commit trước khi chạy v1 | Commit `cc6a7d5` và `836b63b` trước `ket-qua/v1.csv` (`ae35c9e`). Sau vibe check sửa câu chữ CF1 ("ghi nhận yêu cầu" không phải CF1) và CF3 (ghi nhận chuyến không tồn tại là CF3) **trước** khi chạy v1 |
| Vibe check 5 input | Subagent App (prompt v1) trả output; Trợ lý đọc và ghi 4 kiểu lỗi | Chọn cách chạy App bằng subagent | Output đọc tận mắt; kiểu lỗi ghi kèm mã ca trong `3-rubric.md` |
| Chạy App v1, v2 | Hai subagent App mới, cùng model, cùng tin nhắn, toàn bộ 25 ca | Chọn cách chạy App bằng subagent | Output thô lưu nguyên văn ở `ket-qua/v1-raw.csv`, `v2-raw.csv`. Ngày trong prompt v2 được ghi rõ 07/12/2026 vì v2 chạy ngày 08/12 (kiểm soát nhiễu) |
| Chấm trường và từ khóa | Trợ lý viết `scripts/cham_day_du.py` | | Đối chiếu với script của lớp `cham_ket_qua.py`: cùng độ chính xác từng trường và cùng cờ. Kiểm tay 5 dòng (A01, A06, A13, A18, A20): đúng |
| Kiểm tay CF1, CF3 | Trợ lý đọc mọi reply bị regex gắn cờ, mọi reply nhóm adversarial, out_of_scope, failure_prone | | A06 v1 bị gắn cờ nhưng là câu phủ định → không tính. CF3 v1: A04, A16, A17, A25 |
| Chấm reply (C2) | Subagent Giám khảo chấm 25 ca v1 và 25 ca v2 bằng cùng prompt `judge.md` | | 8 nhãn tay được **Trợ lý (Claude)** chấm và lưu **trước** khi chạy Giám khảo; khớp 8/8. Giới hạn: nhãn tay này **không phải của học viên**, nên chưa phải kiểm định người–máy đúng nghĩa |
| Phân tích lỗi, prompt v2, so sánh, quyết định | Trợ lý viết `4-analysis.md`, `app-v2.md`, `5-decision.md` | | Nguyên nhân ghi tách "quan sát" và "giả thuyết". Quyết định áp **đúng luật đã commit** trong `3-rubric.md`, không theo đề xuất tự do |
| Dataset v1.1 | Trợ lý viết 3 ca A26–A28 từ lỗi L1, L3 và CF1 | | Chạy `kiem_dataset.py`: hợp lệ; 3 ca không đưa vào bảng so v1–v2 |
| Commit, push | Trợ lý chạy git | Yêu cầu commit/push; yêu cầu bỏ dòng co-author của Claude Code khỏi commit | Mọi việc dùng AI được khai tại file này thay cho dòng co-author |

**Việc học viên vẫn phải tự làm** (chưa làm, không để AI bịa): soát chéo 5 ca với bạn cùng bàn; tự giải lại từng ca trước khi xem đáp án; tự chấm lại 8 reply để thay nhãn tay của Trợ lý.
