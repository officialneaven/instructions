# Nền tảng kỹ thuật chung — chắt lọc từ Btalk

Áp dụng cho 8 vai trò theo task contract và stack thực tế. Nguồn là nhóm `standards.universal` trong [reviewer.yaml](../../../../-old/references/Btalk-skills-2026-10-07/reviewer.yaml), [be-dev.yaml](../../../../-old/references/Btalk-skills-2026-10-07/be-dev.yaml), [fe-dev.yaml](../../../../-old/references/Btalk-skills-2026-10-07/fe-dev.yaml), [qc.yaml](../../../../-old/references/Btalk-skills-2026-10-07/qc.yaml). Đây là bản diễn giải dùng chung, không phải cấu hình chạy Agent. Xem [đánh giá và nguồn](../../../maintenance/2026-10-07-BTALK-SKILLS-REVIEW.html).

## Chuẩn áp dụng

| Mã nguồn | Cách áp dụng và bằng chứng |
|---|---|
| U-01, U-12, U-20 | Đọc kiến trúc/codemap hiện hành, BAData, trạng thái, findings và đầu ra bước trước; khám phá → lập kế hoạch → thực thi. Cập nhật báo cáo và checkpoint khi bàn giao, không dựa vào trí nhớ của model. |
| U-02–05, U-08, U-13 | Diff tập trung đúng acceptance; tận dụng phần có sẵn, chia thay đổi theo khả năng review. Không thêm abstraction, sửa ngoài phạm vi hoặc tạo bản tài liệu cạnh tranh; mở rộng phạm vi phải có quyết định được ghi lại. |
| U-06–07 | Validation ở ranh giới tin cậy và nơi bảo vệ bất biến dữ liệu; bao phủ mọi input theo BAData. Chọn lỗi/nhánh có căn cứ, không bỏ validation chỉ vì client đã kiểm tra. |
| U-09–10 | Dọn phần hết dùng khi thuộc task và đã đánh giá phụ thuộc; thay đổi compatibility có kế hoạch/version. Giữ yêu cầu, dữ liệu và lịch sử cần thiết; không tự xóa phần chưa hiểu. |
| U-14–15 | Hàm/module có trách nhiệm rõ; tách khi giúp kiểm tra hoặc review, không áp một giới hạn dòng tùy tiện. Ghi lý do/quyết định đáng lưu, tránh comment lặp lại code. |
| U-16–18 | Một nguồn chuẩn cho path/config và hợp đồng liên lớp; chốt tên trường, kiểu, đơn vị, null/default, version và owner. API/schema đổi thì báo bên phụ thuộc, kiểm chứng tích hợp. |
| U-19 | Dọn connection, subscription, timer và worker; kiểm chứng shutdown/cancel/reconnect theo luồng thực tế. Không coi việc process thoát là bằng chứng không mất dữ liệu. |
| U-11 | Chạy kiểm tra phù hợp và giữ kết quả gắn commit/môi trường. Build đạt là điều kiện cần; runtime, dữ liệu, visual và bảo mật phải có bằng chứng riêng. |

## Cách đưa vào công việc

- ☐ Not done — **BASE-01:** Chọn mã áp dụng trong task contract, chỉ rõ owner, tiêu chí và test/evidence; ghi lý do cho phần không áp dụng.
- ☐ Not done — **BASE-02:** Đối chiếu diff và đầu ra với acceptance, findings và hợp đồng; chuyển vấn đề cho owner, kiểm chứng bản sửa độc lập.
- ☐ Not done — **BASE-03:** Giữ `☐ Not done` cho thiếu/FAIL/hết hiệu lực; chỉ `☑ Done` khi đạt cổng. Quy tắc vòng và release theo [chu trình chung](../../../../framework/CHU-TRINH-XAY-DUNG.html), không lấy nguyên timeout/quota/skip stage của Btalk.

Các quy ước Python, React, cơ sở dữ liệu hoặc cloud chỉ áp dụng khi dự án dùng chúng. Roo Code tool names, ports, trading schema và hằng số Btalk không phải mặc định của SaaS khác.
