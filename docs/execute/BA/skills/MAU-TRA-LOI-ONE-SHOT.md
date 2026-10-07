# TEMPLATE — Mẫu trả lời One-Shot (điền trước khi code)

> Tách từ Phụ lục của `FE-ONE-SHOT-FRAMEWORK.md`. Áp dụng cho **mọi dự án**: nhận input tính năng → điền mẫu này → mới được code.

## Cách dùng
1. Nhận danh sách tính năng từ người yêu cầu (khuyến nghị 5 tính năng/lần giao).
2. Với mỗi tính năng: xác định Entity (Item/Record/Relation/Aggregate/Config/Request), Component (theo bảng tra cứu ở framework), Frame chiếm, Hành động + Quyền, Non-goal.
3. Điền bảng dưới, gửi người yêu cầu duyệt **trước khi code**.

---

## Phân tích tính năng

| # | Feature | Entity | Component | Frame chiếm | Hành động | Quyền | Non-goal |
|---|---------|--------|-----------|-------------|-----------|-------|----------|
| 1 | _(tên tính năng)_ | _(1 trong 6 entity)_ | _(theo bảng tra cứu)_ | _(tỉ lệ frame)_ | _(xem/tạo/sửa/xóa/duyệt)_ | _(view/create/edit/delete/approve)_ | _(tối đa 3)_ |
| 2 | | | | | | | |
| 3 | | | | | | | |
| 4 | | | | | | | |
| 5 | | | | | | | |

## Layout tỉ lệ
- _(Màn hình 1)_: `minmax(0,7fr) minmax(0,3fr)` _(ví dụ)_
- _(Màn hình 2)_: `minmax(0,4fr) minmax(0,1fr)` _(ví dụ)_

## Chuỗi tương tác chung
Click bất kỳ ô/chip/row → Modal giữa → Edit từng mục (nếu có quyền) → Save/Cancel

## Checklist trước khi gửi mẫu này
- ☐ Not done - Mỗi feature đã trả lời đủ 6 câu BA (thực thể, dữ liệu, quan hệ, hành động, ai dùng, không làm gì)
- ☐ Not done - Mỗi hành động đã gắn quyền (không quyền = không render nút)
- ☐ Not done - Mỗi feature có tối đa 3 non-goal
- ☐ Not done - Layout tuân thủ giới hạn cứng: 1 Hero · 4 KPI · 8 cột · 4 tab · 8 field · 3 nút
