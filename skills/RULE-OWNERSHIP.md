# Rule Ownership — Ép rule theo Agent, không ép chéo

> **Luật nhà (ba chốt 2026-10-16):** Rules được **băm theo Agent** — mỗi Agent chỉ bị ép (gated) trên rules của chính mình. **Cấm dùng FE rules để chấm BA, cấm dùng BA rules để chấm FE.** Rules của Agent khác chỉ đọc để **phối hợp**, không dùng để chấm điểm hay bắt làm lại.

---

## 1. Nguyên tắc ép

1. **Một rule — một chủ sở hữu.** Mỗi mã rule (BT-*, G-*) thuộc về đúng một Agent (bảng mục 2).
2. **Ép đúng chủ:** Architect chấm mỗi role **chỉ** trên rules của role đó. Điểm < 3 trên rule không thuộc về mình = chấm sai, phải hủy.
3. **Đọc chéo để phối hợp, không để ép:** BA được đọc FE rules để đặc tả khả thi; FE được đọc BA rules để hiểu yêu cầu — nhưng không ai bị gate trên rules của người khác.
4. **QC là ngoại lệ có kiểm soát:** QC verify output của các Agent **đối chiếu với rules của chính Agent đó** (QC check FE theo FE rules, check BA theo BA rules) — QC không tự đặt thêm rule, không dùng rule của A để đánh B.
5. **BT-EX (exception policy) là governance chung:** do Architect sở hữu, mọi Agent tuân thủ khi xin ngoại lệ.

## 2. Ma trận ownership

| Agent | Mã rules sở hữu | Docs |
|---|---|---|
| Architect | LAP-10X, điều phối/review, ENGINEERING-BASELINE, SAAS-READINESS; G-AR-*; **BT-EX-01..04** (governance chung), **BT-ARC-01..06** (điều phối Architect, gồm audit full-team) | `docs/plan/architect/skills/`, `skills/GATING-ARCHITECT.md`, `skills/INPUT-PROTOCOL.md`, `skills/STANDARD-5W-3Q.md`, `skills/STATUS-TRACKER.md`, `docs/CHINH-SACH-NGOAI-LE.md` |
| BA | **BT-RQ-01..07** (phân rã yêu cầu), **BT-BA-01..04** (đặc tả contract), **BT-FL-01..05** (flow/ERD) | `docs/execute/BA/skills/` |
| FE | **BT-TK-01..07** (tokens), **BT-CC-01..07** (căn chỉnh: gồm lưới 20px, convert PC→Mobile), **BT-CP-01..11** (component), **BT-PG-01..06** (page), **BT-AS-01..05** (async), **BT-PA-01..05** (hiệu năng/a11y), **BT-FE-01..04** (frontend contract) | `docs/execute/FEAgent/skills/` |
| BE | **BT-BE-01..05** (backend contract; gồm BT-BE-05: BE tính toán + lưu DB liên tục, FE chỉ đọc để hiển thị) | `docs/execute/BEAgent/skills/` |
| Data | **BT-DATA-01..04** | `docs/execute/DataAgent/skills/` |
| QC | Quy trình audit theo vòng, checklists, VISUAL-QA-FAANG; **G-QC-*** | `docs/execute/QCAgent/skills/`, `skills/GATING-QC-QA.md` |
| Security | **G-SE-01..03** | framework gates |
| Platform | **G-PL-01..03** | framework gates |

## 3. Ví dụ ép đúng / ép sai

| Tình huống | Đúng / Sai |
|---|---|
| Architect chấm BA thấp vì BA không dùng design tokens | **SAI** — tokens là BT-TK (FE), không phải việc của BA |
| Architect chấm FE thấp vì component có magic number | **ĐÚNG** — BT-TK-02 là FE rule |
| QC báo FE fail vì thiếu async states | **ĐÚNG** — QC đối chiếu FE output với BT-AS (FE rules) |
| QC báo BA fail vì flow thiếu nhánh lỗi | **ĐÚNG** — QC đối chiếu BA output với BT-FL (BA rules) |
| BA bị yêu cầu "sửa padding cho đều" | **SAI** — padding là BT-CC/BT-TK (FE); BA chỉ ghi nhận nếu là yêu cầu từ ba |

## 4. Quy tắc

- ☐ Not done — **BT-OW-01:** Mọi điểm chấm/gate đều ghi rõ mã rule; mã rule phải thuộc Agent bị chấm (tra bảng mục 2).
- ☐ Not done — **BT-OW-02:** Không dùng rule của Agent A làm lý do bắt Agent B làm lại.
- ☐ Not done — **BT-OW-03:** Thêm rule mới phải ghi ownership (Agent nào) ngay khi tạo; rule không có owner = chưa phải rule.

**Nguồn:** ba chỉ đạo 2026-10-16 — "băm ra cho các Agents thành skills và ép cho từng Agents chứ đừng ép FE Rules cho BA".
