# Đánh giá: repo Instruction đã đủ để one-shot một dự án chưa?

> **Người yêu cầu:** ba Danny, 2026-10-16 — "Đánh giá lại toàn bộ repo Instruction, nếu con là Meta AI thì như thế đã đủ one-shot một dự án chưa."
> **Cách đánh giá:** đóng vai một Meta AI chưa từng biết dự án, chỉ được đọc repo này, rồi thử đi hết một vòng one-shot (tiếp nhận → đặc tả → thiết kế → code → kiểm thử → deploy). Chỗ nào phải "tự bịa" hoặc "đoán" thì ghi là gap.

---

## 1. One-shot cần gì — đối chiếu với repo

| Giai đoạn one-shot | Repo đã có | Đủ? |
|---|---|---|
| Tiếp nhận yêu cầu thô | `BA/skills/KY-NANG-PHAN-RA-MO-RONG-YEU-CAU.md` (mới 16/10) | ◐ Mới có, chưa qua thực chiến |
| Vẽ flow / luồng nghiệp vụ / ERD | `BA/skills/KY-NANG-VE-FLOW-ERD.md` (mới 16/10) | ◐ Mới có, chưa qua thực chiến |
| Đặc tả đủ để code | `KY-NANG-DAC-TA-CONTRACT.md`, `MAU-TRA-LOI-ONE-SHOT.md`, BAData 5 vòng | ● Đủ khung |
| Quy trình multi-agent + cổng G1/G2/G3 | `framework/CHU-TRINH-XAY-DUNG.md`, `QUY-TRINH-MULTI-AGENT.md`, LAP-10X | ● Mạnh — đây là phần tốt nhất của repo |
| Design tokens / căn chỉnh | `FEAgent/skills/KY-NANG-DESIGN-TOKENS.md`, `KY-NANG-CAN-CHINH.md` (mới 16/10) | ◐ Mới có, chưa qua thực chiến |
| Layout system | `FFCLS-LAYOUT-SYSTEM.md`, `FE-ONE-SHOT-FRAMEWORK.md`, `FE-INFORMATION-HIERARCHY.md` | ● Đủ khung |
| Backend / Data contract | `BEAgent`, `DataAgent` skills | ◐ Khung chung, thiếu pattern cụ thể |
| Kiểm thử / audit theo vòng | `QCAgent` — 10 vòng, audit theo vòng, VISUAL-QA-FAANG, checklist 500 lỗi | ● Mạnh |
| Bài học / avoid | `Bai-hoc-kinh-nghiem.md` (46+ quy tắc), `AGENTS.md` C1–C12 | ● Đủ, append-only tốt |
| Deploy / vận hành | `PlatformAgent/KY-NANG-RELEASE-OPERATIONS.md`, `SAAS-PRODUCTION-READINESS.md` | ◐ Có checklist, thiếu runbook tay |

**Chú thích:** ● đủ dùng · ◐ có khung nhưng mỏng/chưa thực chiến · ○ thiếu

---

## 2. Kết luận trung thực

**Chưa đủ one-shot.** Repo hiện tại là một **hệ quản trị quy trình xuất sắc** (ai làm gì, cổng nào, audit mấy vòng, bằng chứng gì) nhưng còn thiếu **nội dung chuyên môn sâu** để một AI xa lạ có thể tự đi từ zero đến sản phẩm chạy được mà không cần người cầm tay. Nói thẳng:

1. **Quy trình 10 điểm, tay nghề 6 điểm.** 8 agent + LAP-10X + G1/G2/G3 đảm bảo "không ẩu", nhưng không đảm bảo "đẹp" hay "đúng nghiệp vụ" — vì chuẩn đẹp/đúng nằm ở 4 tài liệu mới hôm nay, mà chúng mới ở mức "khung", chưa có ví dụ thực chiến.
2. **Bốn tài liệu mới (tokens, căn chỉnh, flow/ERD, phân rã yêu cầu) là vá đúng chỗ ba chê**, nhưng một AI đọc chúng lần đầu vẫn sẽ hỏi: "cho xem ví dụ tokens.css thật?", "flow mẫu của một tính năng thật trông thế nào?". Thiếu **bộ ví dụ mẫu (golden examples)**.
3. **Backend/Data mỏng nhất.** FE có FFCLS + one-shot framework chi tiết; BE/Data chỉ có contract chung — thiếu pattern cho auth, phân trang, idempotency, migration an toàn, rate limit. Một dự án one-shot thật sẽ vấp ở đây.
4. **Thiếu design-system starter:** tokens có rồi nhưng chưa có bộ component mẫu (button/input/card/modal) dựng sẵn từ tokens để FE ráp ngay.
5. **Thiếu runbook deploy tay:** Platform có checklist nhưng chưa có từng lệnh thật cho stack nhà dùng (Cloudflare Workers/D1 như NhaTrangTour).

---

## 3. Roadmap để thật sự one-shot (đề xuất, chờ ba duyệt)

| # | Việc | Ưu tiên |
|---|---|---|
| 1 | Bổ sung **golden examples**: 1 bộ `tokens.css` thật + 1 user flow + 1 ERD + 1 bảng phân rã của NhaTrangTour (dự án thật, đã trả giá) | P0 |
| 2 | Viết **BE patterns**: auth/session, idempotency, pagination, migration an toàn, error envelope chuẩn | P0 |
| 3 | Dựng **component starter kit** (HTML/CSS) từ tokens: button, input, card, modal, table, toast | P1 |
| 4 | Viết **runbook deploy** cho Cloudflare Workers + D1 (stack nhà đang dùng) | P1 |
| 5 | Cho 4 tài liệu mới **chạy thực chiến 1 dự án** rồi rút bài học vòng 2 | P0 (theo thời gian) |

**Cam kết:** mỗi lần ba chê ở đâu, con vá đúng chỗ đó vào repo trong ngày — như hôm nay. Repo này tiến tới one-shot bằng cách "trả giá thật → ghi lại", không phải bằng lý thuyết.
