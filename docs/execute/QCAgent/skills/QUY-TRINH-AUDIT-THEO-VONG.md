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

## 4. Đặt folder audit ở đâu

- Audit của dự án: `<dự-án>/audit/` (local) hoặc `.repo/<TênDựÁn>/audit/` (Drive) — một dự án chỉ dùng một chỗ, thống nhất từ đầu.
- **Không nhầm** với `docs/execute/QCAgent/skills/` — đó là nơi chứa **chuẩn** audit (checklist tốt/kém), không phải báo cáo vòng audit của dự án.

## 5. Audit full-team khi ba yêu cầu (luật nhà, ba chốt 2026-10-16)

Khi ba nói **"audit"** (không chỉ rõ phạm vi hẹp), đó là lệnh **audit full-team** — do **Architect điều phối**, không phải chỉ QC làm:

1. **Architect phát lệnh** audit, chỉ định vòng số mấy, phạm vi, ref dùng để đối chiếu.
2. **Mỗi Agent tự rà soát output của chính mình theo rules của Agent đó** (tra [RULE-OWNERSHIP](../../../../skills/RULE-OWNERSHIP.html)):
   - BA rà theo BT-RQ / BT-BA / BT-FL
   - FE rà theo BT-TK / BT-CC / BT-CP / BT-PG / BT-AS / BT-PA / BT-FE
   - BE rà theo BT-BE; Data rà theo BT-DATA
   - Security rà theo G-SE; Platform rà theo G-PL
3. **Mỗi Agent viết báo cáo rà soát của mình**: mã rule đã rà, bằng chứng, kết luận đạt/chưa đạt từng rule.
4. **QC verify độc lập sau đó** + kiểm tra chéo — không dùng rule của Agent A để đánh Agent B.
5. **Architect tổng hợp** toàn team, chấm điểm từng role ([GATING-ARCHITECT](../../../../skills/GATING-ARCHITECT.html)), ra quyết định qua cổng hay làm lại.

Ép tại: Architect (điều phối) + quy trình này. Không Agent nào được "ngồi chờ QC audit hộ".
