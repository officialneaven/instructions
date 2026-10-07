# 📁 INSTRUCTION — Bộ chuẩn thực thi mọi dự án

> Tổng hợp và tổng quát hóa từ thư mục `.instruction` trên Drive của Danny (2026-10-04). Mọi tài liệu ở đây áp dụng cho **mọi dự án**, không riêng dự án nào.

## Thứ tự đọc (bắt buộc cho người/AI mới vào dự án)

| # | File | Đọc để biết |
|---|------|-------------|
| 0 | `00-QUY-TRINH-DONG-BO-MD-HTML.md` | Quy tắc .md là chuẩn, .html render theo — đọc/sửa xong phải sync |
| 1 | `framework/FE-ONE-SHOT-FRAMEWORK.md` | Hệ thống quyết định: BA → UI → UX → Code, audit 5 mục, Definition of Done |
| 2 | `framework/FE-INFORMATION-HIERARCHY.md` | Bài toán trình bày thông tin: 4 tầng, thang điểm, giới hạn cứng |
| 3 | `framework/FFCLS-LAYOUT-SYSTEM.md` | Hệ layout Full-Fill Constraint: gap thay margin, token, frame |
| 4 | `framework/UNIVERSAL-BUILD-OS.md` | Vòng đời build: brief → demo → increment, bằng chứng quyết định trạng thái |
| 5 | `audits/CHECKLIST-UI-TOT.md` | 200 điểm UI tốt — checklist đối chiếu |
| 6 | `audits/CHECKLIST-UI-KEM.md` | 200 anti-patterns — việc cấm làm |
| 7 | `framework/QUY-TRINH-LAP-10X.md` | Vòng lặp 10X: mọi tác vụ làm 10 lần, check holes/gaps với ref, ghi .md mỗi vòng |
| 8 | `framework/QUY-TRINH-AUDIT-THEO-VONG.md` | Audit theo vòng: vong-01/audit_1.md → fixReport_1.md → vong-02/audit_2.md... |
| 9 | [framework/QUY-TRINH-MULTI-AGENT.md](framework/QUY-TRINH-MULTI-AGENT.html) | Phân công 6 Agent, bàn giao 5/2/10 vòng, báo cáo và điều kiện green_bug_free |

## Cấu trúc thư mục

```text
instruction/
├── README.md                        ← bạn đang đọc
├── 00-QUY-TRINH-DONG-BO-MD-HTML.md   ← bước đọc & cập nhật .html liên tục
├── framework/                       ← chuẩn chung, áp dụng mọi dự án
├── templates/                       ← mẫu tái dùng (tách từ tài liệu dự án khác)
├── audits/                          ← checklist tốt / kém
├── vi-du/                           ← ví dụ từ dự án cụ thể (HR29) — tham khảo, không phải chuẩn
└── scripts/sync-md-html.py          ← render .md → .html
```

## Nguyên tắc khi thêm/sửa tài liệu
1. **Tách chuẩn chung khỏi ví dụ dự án.** Tài liệu gốc từ một dự án (như HR29) là template tốt — giữ phần checklist/quy tắc, chuyển phần riêng của dự án vào `vi-du/` hoặc ghi rõ "ví dụ minh họa".
2. **.md là chuẩn.** Sửa nội dung trên .md rồi chạy sync để cập nhật .html (xem file `00-...`).
3. **Mọi giả định phải có bằng chứng thực tế** (mô hình QA Lab: Lý thuyết vs Bằng chứng → Đúng/Sai/Lẫn lộn).
4. **Không giao hàng khi chưa qua kiểm thử thực tế.**
5. **Vòng lặp 10X cho mọi tác vụ**: làm 10 lần, mỗi lần đối chiếu ref bắt holes/gaps, ghi `.md` từng vòng, sửa cải thiện liên tục — chi tiết tại `framework/QUY-TRINH-LAP-10X.md`.

## Templates sẵn dùng
- `templates/MAU-TRA-LOI-ONE-SHOT.md` — điền trước khi code bất kỳ tính năng nào
- `templates/MAU-LAP-10X.md` — file log 10 vòng cho mọi tác vụ (copy ra cạnh deliverable, điền từng vòng)
- `templates/MAU-AUDIT-VONG.md` — mẫu báo cáo `audit_N.md` cho từng vòng audit
- `templates/MAU-FIX-REPORT.md` — mẫu báo cáo `fixReport_N.md` cho từng vòng sửa
- `templates/QA-LAB-TEMPLATE.html` — bảng theo dõi Giả định vs Bằng chứng (mở trên browser, chỉnh trực tiếp, lưu localStorage)
