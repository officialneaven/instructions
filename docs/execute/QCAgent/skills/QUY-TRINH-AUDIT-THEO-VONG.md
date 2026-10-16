# Quy trình Audit theo vòng — audit_N → fixReport_N → audit_N+1

> Chuẩn của Danny (2026-10-06): **mỗi lần audit là một vòng riêng, nằm trong folder riêng**. Fix xong lại audit lại — vòng mới, số mới, không ghi đè vòng cũ. Lịch sử audit phải đọc được từ đầu đến cuối như một cuốn sổ.

**Áp dụng trong instruction hiện hành:** báo cáo canonical là `docs/execute/QCAgent/roundXX.md`, ảnh/artifact trong `roundXX/`; các mẫu `audit_N`/`fixReport_N` bên dưới có thể dùng làm artifact được dẫn chiếu, không tạo nguồn nghiệm thu thứ hai. Một vòng 0 finding là vòng đạt; điều kiện đóng nghiệm thu vẫn cần đủ 10 vòng còn hiệu lực theo [quy trình 8 Agent](../../../../framework/QUY-TRINH-MULTI-AGENT.html). Giữ các ví dụ folder bên dưới để tham chiếu phương pháp/lịch sử.

## 1. Cấu trúc folder

```text
<TênDựÁn>/audit/
  vong-01/
    audit_1.md         ← kết quả audit vòng 1 (holes/gaps so với ref)
    fixReport_1.md     ← đã sửa gì cho các findings vòng 1
  vong-02/
    audit_2.md         ← audit lại sau fix: verify + tìm lỗi mới/hồi quy
    fixReport_2.md
  vong-03/
    audit_3.md
    fixReport_3.md
  ...
```

## 2. Nội dung từng file

### audit_N.md — báo cáo audit vòng N
- **ref** dùng để audit (checklist, chuẩn, spec...). Không có ref = không audit.
- **Phạm vi** vòng này audit những gì.
- **Bảng findings**: mỗi dòng một hole/gap — ID, mô tả, ref yêu cầu gì, thực tế ra sao, mức độ (blocker/major/minor), bằng chứng (ảnh, log, câu lệnh).
- **Kết luận vòng**: PASS / FAIL + số findings còn mở.

Mẫu: `docs/execute/QCAgent/skills/MAU-AUDIT-VONG.md`.

### fixReport_N.md — báo cáo sửa cho vòng N
- Ứng với từng finding của `audit_N.md`: nguyên nhân gốc, cách sửa, file đã đổi, cách verify (lệnh/bằng chứng).
- Finding nào chưa sửa được: ghi rõ lý do + hẹn vòng nào sửa.
- Đề nghị kiểm tra cho `audit_N+1`.

Mẫu: `docs/execute/QCAgent/skills/MAU-FIX-REPORT.md`.

### audit_N+1.md — audit lại sau fix
- **Verify lại** từng fix của `fixReport_N` (đóng finding hoặc mở lại).
- **Check hồi quy**: sửa chỗ này có làm hỏng chỗ khác không.
- **Tìm findings mới** (ref có thể đã được bổ sung sau vòng N).
- Bắt buộc đọc `audit_N.md` và `fixReport_N.md` trước — audit lại là kiểm chứng, không phải làm lại từ số 0.

## 3. Quy tắc bắt buộc

1. **Không ghi đè.** Vòng mới = số mới = folder mới (`vong-02`, `vong-03`...).
2. **Đủ cặp.** Mỗi vòng audit phải có `fixReport` đi kèm — kể cả khi 0 finding thì ghi "không có gì để sửa, đề nghị cho vòng sau".
3. **Số thứ tự liên tục**, không nhảy số, không tái dùng số cũ.
4. **audit_N+1 luôn dẫn chiếu audit_N** — trong file ghi rõ "kiểm chứng fixReport_N".
5. **Dừng khi** `audit_N` cho kết quả 0 finding mở.
6. **Kết hợp vòng lặp 10X** (`docs/plan/architect/skills/QUY-TRINH-LAP-10X.md`): với tác vụ kiểm thử, mỗi vòng audit là một vòng trong LAP-10X — findings chính là holes/gaps của vòng đó.
7. **Chính sách thoát thống nhất (reconcile GOV-02, 2026-10-16):** "10 vòng sạch" của QC và "dừng khi hết findings" không mâu thuẫn — task vẫn chạy đủ 10 vòng theo LAP-10X; khi `audit_N` đạt 0 finding mở thì **dừng chu kỳ fix**, các vòng còn lại chuyển thành **vòng hồi quy / mở rộng edge case** (không audit lại cùng checklist). Định nghĩa "xong" có thẩm quyền duy nhất: đủ 10 vòng + vòng cuối 0 finding mở + bằng chứng đã pin theo build.
8. **Bằng chứng gắn với đúng build (reconcile QC-01, 2026-10-16):** mọi evidence (screenshot, log, test) phải ghi rõ **build hash/version** được kiểm; evidence của build cũ không dùng để PASS build mới. **Người build không tự approve release** — approve release là Architect + ba (human).

## 4. Đặt folder audit ở đâu

- Audit của dự án: `<dự-án>/audit/` (local) hoặc `.repo/<TênDựÁn>/audit/` (Drive) — một dự án chỉ dùng một chỗ, thống nhất từ đầu.
- **Không nhầm** với `docs/execute/QCAgent/skills/` — đó là nơi chứa **chuẩn** audit (checklist tốt/kém), không phải báo cáo vòng audit của dự án.

## 5. Phạm vi audit — 4 mức (luật nhà, ba chốt 2026-10-16; revise 2026-10-16 theo audit ChatGPT: không mặc định full-team)

Không phải mọi lệnh "audit" đều là full-team. Architect xác định phạm vi theo 4 mức:

| Mức | Phạm vi | Ai làm |
|---|---|---|
| **Audit component** | 1 component / 1 file / 1 rule cụ thể | Owner tự kiểm + QC độc lập có mục tiêu |
| **Audit tính năng** | 1 tính năng end-to-end (các layer liên quan) | Owners các layer + QC tích hợp |
| **Audit release** | 1 đợt release / 1 milestone | Review đầy đủ specialist (FE/BE/Data/QC/Security/Platform) |
| **Audit toàn hệ thống** | Toàn bộ hệ thống hoặc toàn bộ instruction | Full-team: mỗi Agent tự rà theo rules của mình, QC verify độc lập, Architect tổng hợp |

Quy tắc gọi:
- Ba nói "audit" không chỉ rõ phạm vi → Architect **xác nhận phạm vi** với ba (mặc định đề xuất: mức hẹp nhất bao phủ công việc vừa xong). Không tự mặc định full-team.
- **Full-team chỉ khi ba gọi rõ** "audit full-team" / "audit toàn hệ thống".
- Mỗi Agent được gọi chỉ rà theo rules của chính Agent đó (tra [RULE-OWNERSHIP](../../../../skills/RULE-OWNERSHIP.html)), viết báo cáo riêng; QC verify độc lập sau; Architect tổng hợp + chấm điểm + quyết định qua cổng.
