# BAData — nguồn đặc tả chung

BA chủ trì nghiệp vụ và tiêu chí nghiệm thu, Data Engineers phối hợp nghiên cứu/thiết kế dữ liệu; Architect điều phối kỹ thuật. Đọc [quy trình](../../../framework/QUY-TRINH-MULTI-AGENT.html), [chu trình xây dựng chung](../../../framework/CHU-TRINH-XAY-DUNG.html) và [BA skills](../../execute/BA/skills/README.html).

- Lưu 5 vòng đặc tả theo `roundXX.md`; vòng cuối là nguồn bàn giao cho Data/BE/FE và chuẩn đối chiếu QC.
- Ghi mã yêu cầu, tính năng, validation, schema, hợp đồng API/socket, phụ thuộc, Agent, tiêu chí đạt, nguồn và phiên bản.
- Với phần có giao diện hoặc thay đổi thông tin người dùng thấy, BA điền [kế hoạch thông tin](../../execute/BA/skills/MAU-KE-HOACH-THONG-TIN.html#bang-ke-hoach-thong-tin) trong đặc tả/vòng hiện hành trước khi khóa thiết kế G1. Truy vết nguồn input → vai trò/bối cảnh/tác vụ → câu hỏi/quyết định → NEED-ID/INFO-ID → dữ liệu và cách trình bày → acceptance/evidence; FE, Data và QC xác nhận phần liên quan theo cùng phiên bản.
- Tách mức cần thiết khỏi độ chắc chắn; ghi các nhánh chính, ngoại lệ, điều kiện và nội dung có thể hữu ích cùng căn cứ giữ/loại/hoãn. Giả thuyết cần owner và cách kiểm chứng, không tự thành yêu cầu đã xác nhận. Phần thiếu thiết yếu chặn phần phụ thuộc; tiếp tục phần độc lập. Thay đổi chỉ kỹ thuật không tác động thông tin/tác vụ người dùng ghi lý do không áp dụng bảng, giữ contract và kiểm chứng kỹ thuật.
- Mỗi chu trình có đầu vào QC về test design/automation, Security về kiểm soát theo phạm vi/rủi ro và Platform về môi trường/build/release/vận hành. Chốt các phần áp dụng một lần tại đây; Data chịu trách nhiệm kỹ thuật schema/migration/tính đúng đắn, Platform thực thi môi trường/git/build/deploy/backup-restore, BA kiểm tra kết quả đáp ứng nhu cầu nghiệp vụ.
- Phân biệt tiêu chí đạt tính năng, cổng phê duyệt release và bằng chứng sau deploy. Product Design/AI Evals chỉ bổ sung khi bài toán hoặc thành phần sản phẩm yêu cầu, ghi rõ điều kiện áp dụng.
- Nội dung mới bổ sung cuối vòng đang mở; vòng đã chốt giữ nguyên. Mâu thuẫn hoặc thay đổi phải được cập nhật tại đây và báo các Agent phụ thuộc.
- TODO dùng `☐ Not done` / `☑ Done`, kèm bằng chứng và cổng tương ứng.

Thư mục `docs/execute/BA/` giữ hướng dẫn vai trò và skills; không tạo bản kế hoạch cạnh tranh. Chưa có đặc tả hoặc báo cáo vòng của dự án cụ thể.
