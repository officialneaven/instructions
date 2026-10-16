# Chính sách ngoại lệ (Exception Policy)

> **Vấn đề gốc (distill từ ChatGPT 2026-10-16):** standard không có cơ chế ngoại lệ thì sẽ **mục rữa** theo một trong hai cách: hoặc team lách luật âm thầm (standard thành giấy), hoặc standard phình to vì cố cover mọi case (standard thành bách khoa toàn thư không ai đọc). Ngoại lệ phải là **bản ghi có quản trị**, không phải lời xin phép miệng.
> **Nguyên tắc:** Ngoại lệ nhỏ nhất có thể, có owner, có lý do, có thời hạn. Không ngoại lệ nào được override an toàn / bảo mật / accessibility.

---

## 1. Format bản ghi ngoại lệ

```yaml
exception:
  id: FE-EX-0042
  standard: B  # chuẩn nào (A/B/C/...)
  rule: approved-spacing-scale
  scope:
    component: checkout-totals
  reason: "Optical alignment với tabular numerals cần nudge 2px"
  owner: fe-platform
  expires: 2026-12-31  # null nếu là ngoại lệ vĩnh viễn có ADR
```

## 2. Chính sách

1. **Phạm vi nhỏ nhất có thể** — một component, một rule, không blanket exception.
2. **Không bao giờ** override: an toàn, bảo mật, accessibility, toàn vẹn dữ liệu.
3. Mọi exception đều có **owner + reason** — không reason thì không phải exception, là vi phạm.
4. Exception **tạm thời** phải có expiry; hết hạn → CI fail sau grace period cho đến khi gia hạn hoặc sửa.
5. Exception **vĩnh viễn** phải có ADR hoặc cập nhật standard — không được "tạm" mãi mãi.
6. **Chống exception creep:** cùng một rule bị exception quá 3 lần trong 6 tháng → xem lại rule (có thể rule sai, không phải team lười).

## 3. Quy trình

```
Phát hiện cần ngoại lệ
  → Viết exception record (format mục 1)
  → Architect duyệt (rủi ro thấp) / ba duyệt (rủi ro cao)
  → Merge kèm record → CI theo dõi expiry
  → Hết hạn: gia hạn có lý do mới, hoặc sửa code cho đúng chuẩn, hoặc nâng thành ADR
```

## 4. Quy tắc

- ☐ Not done — **BT-EX-01:** Mọi điểm không tuân chuẩn đều có exception record hoặc được sửa cho đúng chuẩn — không có "để đó tính sau".
- ☐ Not done — **BT-EX-02:** Exception tạm thời có expiry; CI fail khi hết hạn chưa xử lý.
- ☐ Not done — **BT-EX-03:** Không exception nào chạm vào an toàn/bảo mật/a11y/toàn vẹn dữ liệu.
- ☐ Not done — **BT-EX-04:** Review định kỳ: rule nào bị exception nhiều → sửa rule.

## 5. Bằng chứng bàn giao

- Registry exception (file hoặc bảng) với đầy đủ id/standard/rule/scope/reason/owner/expires.
- CI check expiry PASS.

**Nguồn:** distill từ ChatGPT 2026-10-16 (prompt 3 + follow-up) — "Define an exception policy or the standards will decay".
