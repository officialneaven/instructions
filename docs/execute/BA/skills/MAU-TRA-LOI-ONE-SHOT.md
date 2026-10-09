# TEMPLATE — Mẫu trả lời One-Shot (điền trước khi code)

> Mẫu bàn giao đề xuất giao diện cho phần có UI: input → nhu cầu/tác vụ → kế hoạch thông tin đã chốt → component/layout/tương tác → acceptance. [Kế hoạch thông tin](MAU-KE-HOACH-THONG-TIN.html#bang-ke-hoach-thong-tin) được điền tại BAData; mẫu này dẫn chiếu cùng bản, không lập nguồn yêu cầu thứ hai.

## Cách dùng
1. Dẫn chiếu input/nguồn và phiên bản BAData; xác định vai trò, bối cảnh, tác vụ, mục tiêu/quyết định và NEED-ID liên quan.
2. Dùng kế hoạch thông tin để khảo sát nhánh và thông tin có thể cần, ghi INFO-ID, giá trị, mức cần/độ chắc, lý do giữ/loại/hoãn và acceptance. Thiếu thông tin thiết yếu chặn phần phụ thuộc; tiếp tục phần độc lập.
3. Với thông tin đã chốt, đề xuất Entity (Item/Record/Relation/Aggregate/Config/Request khi phù hợp), component/token SSOT, thứ bậc/frame, hành động và quyền. Component/layout được chọn theo tác vụ; bảng tra cứu là gợi ý, không quyết định thay nhu cầu.
4. Ghi đề xuất và quyết định vào BAData, để BA/FE/Data/QC xác nhận phần áp dụng theo G1. Tiếp tục trong phạm vi đã được giao; chỉ hỏi người yêu cầu khi còn quyết định ngoài thẩm quyền hoặc input thiết yếu chưa thể xác minh, không yêu cầu duyệt lại mặc định.

---

## Phân tích tính năng

**Tham chiếu:** phiên bản BAData, NEED-ID/REQ-ID/INFO-ID, quyết định còn mở, owner và acceptance tại kế hoạch thông tin. Thêm dòng theo phạm vi thực tế.

| Feature / ID liên quan | Entity | Component / SSOT | Vị trí / thứ bậc / Frame | Hành động và quyền | Non-goal có lý do |
|---|---|---|---|---|---|
| _(tính năng; NEED/REQ/INFO-ID hoặc link)_ | _(entity phù hợp)_ | _(reuse hoặc đề xuất có lý do)_ | _(theo tác vụ và mật độ thông tin)_ | _(xem/tạo/sửa/xóa/duyệt; ai được làm)_ | _(ngoài phạm vi đã chốt; không dùng để giấu phần chưa rõ)_ |

## Layout tỉ lệ

Chọn tỉ lệ từ thông tin ưu tiên, độ dài nội dung và tác vụ trên viewport thực tế. Ví dụ dưới đây chỉ minh họa CSS, không phải layout mặc định.

- _(Màn hình 1)_: `minmax(0,7fr) minmax(0,3fr)` _(ví dụ)_
- _(Màn hình 2)_: `minmax(0,4fr) minmax(0,1fr)` _(ví dụ)_

## Chuỗi tương tác theo tác vụ

Ghi entry point → thông tin cần đọc → quyết định/thao tác → kết quả và phản hồi, gồm nhánh lỗi/điều kiện liên quan. Ví dụ: chọn một lịch → xem chi tiết → phân công khi có quyền → lưu/hủy → kiểm tra kết quả. Modal, inline edit hay trang chi tiết là lựa chọn theo tác vụ và SSOT; không mặc định mọi ô/chip/row đều mở modal.

## Checklist trước khi bàn giao

- ☐ Not done — Nhu cầu/tác vụ và kế hoạch thông tin có phiên bản, ID, nguồn/cách xác minh và quyết định; acceptance kiểm tra được giá trị sử dụng.
- ☐ Not done — Mỗi feature nối về NEED/REQ/INFO-ID; đã chỉ rõ dữ liệu, quan hệ, hành động, ai dùng và phần ngoài phạm vi có lý do.
- ☐ Not done — Mỗi hành động gắn quyền và phản hồi; chỉ rõ điều kiện ẩn/khóa/thông báo theo contract.
- ☐ Not done — Component/token được reuse hoặc có lý do bổ sung; thứ bậc/layout và nhánh tương tác được FE/QC kiểm chứng theo tác vụ.
- ☐ Not done — Giới hạn mật độ có căn cứ từ nội dung/viewport. Mốc 1 Hero · 4 KPI · 8 cột · 4 tab · 8 field · 3 nút chỉ tham khảo; không ép đủ số hay bỏ thông tin thiết yếu để khớp quota.
