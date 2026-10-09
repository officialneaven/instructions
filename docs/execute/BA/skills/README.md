# Skills — BA Agent

Tài liệu tại đây bổ sung nghiên cứu nghiệp vụ và cách mô tả tính năng; không thay thế [quy trình phối hợp](../../../../framework/QUY-TRINH-MULTI-AGENT.html), yêu cầu dự án hoặc đặc tả đã chốt. Kế hoạch chung của BA và Data Engineers vẫn lưu tại `docs/plan/BAData/roundXX.md`; thư mục BA dẫn chiếu nguồn này, không tạo bản đặc tả thứ hai.

## Tài liệu tham chiếu

- [KY-NANG-DAC-TA-CONTRACT.md](KY-NANG-DAC-TA-CONTRACT.md): Goal/Constraints/Output/Failure, task có owner và hợp đồng kiểm chứng được từ nguồn Btalk.
- [MAU-KE-HOACH-THONG-TIN.md](MAU-KE-HOACH-THONG-TIN.md): nguồn mẫu duy nhất cho chuỗi input → nhu cầu/tác vụ → giá trị thông tin → dữ liệu/hình thức/SSOT → acceptance; bản điền nằm tại BAData, trước quyết định UI.
- [Nền tảng kỹ thuật chung](../../../plan/architect/skills/ENGINEERING-BASELINE.html): chuẩn dùng chung, không chép lại theo từng Agent.
- [MAU-TRA-LOI-ONE-SHOT.md](MAU-TRA-LOI-ONE-SHOT.md): dẫn chiếu kế hoạch thông tin đã chốt để đề xuất component/layout/tương tác theo tác vụ trước khi triển khai phần UI.

## Cách áp dụng

1. Đọc tài liệu trong `skills/` trước khi phân tích và đọc phần mới mỗi khi thư mục được bổ sung. Chọn phần phù hợp bài toán, dữ liệu, validation và hành vi người dùng.
2. Bổ sung việc có mã vào TODO của BA; ghi nguồn, phiên bản, yêu cầu liên quan, tiêu chí đạt và bằng chứng. Các kết luận thay đổi đặc tả phải được cập nhật một lần tại BAData rồi dẫn chiếu khi bàn giao.
3. Giữ `☐ Not done` đến khi kết quả có bằng chứng và đạt cổng bàn giao; sau đó mới ghi `☑ Done`. Không bỏ yêu cầu dự án hoặc coi mẫu đã điền là bằng chứng đã triển khai.
4. Nếu tài liệu skills mâu thuẫn với đầu vào hoặc đặc tả, phối hợp Architect và BAData để chốt, lưu lý do và thông báo thay đổi cho các Agent phụ thuộc.

Chủ đề nên bổ sung khi có tài liệu phù hợp: nghiên cứu nguồn, mô hình nghiệp vụ, mapping yêu cầu, hợp đồng dữ liệu/API và tiêu chí nghiệm thu. Mỗi nguồn mới cần ghi xuất xứ, phiên bản và phạm vi áp dụng.

## Trong mỗi chu trình

Theo [chu trình xây dựng chung](../../../../framework/CHU-TRINH-XAY-DUNG.html), BA sở hữu yêu cầu nghiệp vụ và tiêu chí nghiệm thu, phối hợp QC thiết kế kiểm thử ngay từ đặc tả. Architect điều phối kỹ thuật, các Agent chuyên môn bổ sung ràng buộc; BAData giữ một nguồn đặc tả cho phạm vi/rủi ro, cổng tính năng, release và kiểm chứng sau deploy. Product Design/AI Evals chỉ bổ sung khi điều kiện áp dụng đã chốt.

Với phần có UI, BA dùng kế hoạch thông tin để chốt nhu cầu và giá trị từng nội dung trước layout. BA/FE/Data/QC xác nhận phần áp dụng tại G1; nghiên cứu chuyên sâu của Product Design không thay nghĩa vụ phân tích này. Reuse kế hoạch còn hiệu lực cho thay đổi nhỏ, cập nhật phần bị ảnh hưởng và giữ quyết định/uncertainty có owner tại BAData.

## SaaS production

[Checklist SaaS](../../../plan/architect/skills/SAAS-PRODUCTION-READINESS.html) là nguồn chung bổ sung tenant/quyền, bảo mật, dữ liệu, release/vận hành và evals. Đọc phần thuộc vai trò, chọn mục áp dụng và đưa vào báo cáo có mã/nguồn/bằng chứng; không sao chép checklist thành nguồn đặc tả khác.
