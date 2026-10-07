# BAData — nguồn đặc tả chung

BA chủ trì nghiệp vụ và tiêu chí nghiệm thu, Data Engineers phối hợp nghiên cứu/thiết kế dữ liệu; Architect điều phối kỹ thuật. Đọc [quy trình](../../../framework/QUY-TRINH-MULTI-AGENT.html), [chu trình xây dựng chung](../../../framework/CHU-TRINH-XAY-DUNG.html) và [BA skills](../../execute/BA/skills/README.html).

- Lưu 5 vòng đặc tả theo `roundXX.md`; vòng cuối là nguồn bàn giao cho Data/BE/FE và chuẩn đối chiếu QC.
- Ghi mã yêu cầu, tính năng, validation, schema, hợp đồng API/socket, phụ thuộc, Agent, tiêu chí đạt, nguồn và phiên bản.
- Mỗi chu trình có đầu vào QC về test design/automation, Security về kiểm soát theo phạm vi/rủi ro và Platform về môi trường/build/release/vận hành. Chốt các phần áp dụng một lần tại đây; Data chịu trách nhiệm kỹ thuật schema/migration/tính đúng đắn, Platform thực thi môi trường/git/build/deploy/backup-restore, BA kiểm tra kết quả đáp ứng nhu cầu nghiệp vụ.
- Phân biệt tiêu chí đạt tính năng, cổng phê duyệt release và bằng chứng sau deploy. Product Design/AI Evals chỉ bổ sung khi bài toán hoặc thành phần sản phẩm yêu cầu, ghi rõ điều kiện áp dụng.
- Nội dung mới bổ sung cuối vòng đang mở; vòng đã chốt giữ nguyên. Mâu thuẫn hoặc thay đổi phải được cập nhật tại đây và báo các Agent phụ thuộc.
- TODO dùng `☐ Not done` / `☑ Done`, kèm bằng chứng và cổng tương ứng.

Thư mục `docs/execute/BA/` giữ hướng dẫn vai trò và skills; không tạo bản kế hoạch cạnh tranh. Chưa có đặc tả hoặc báo cáo vòng của dự án cụ thể.
