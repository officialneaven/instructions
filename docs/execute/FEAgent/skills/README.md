# Skills — FE Agent

Tài liệu tại đây bổ sung cách thiết kế và triển khai giao diện; không thay thế [quy trình phối hợp](../../../../framework/QUY-TRINH-MULTI-AGENT.html), yêu cầu dự án hoặc đặc tả hiện hành tại `docs/plan/BAData/roundXX.md`.

## Tài liệu tham chiếu

- [KY-NANG-FRONTEND-CONTRACT.md](KY-NANG-FRONTEND-CONTRACT.md): component/runtime, API contract, trạng thái và accessibility; chắt lọc từ Btalk, bổ sung cho các tài liệu thiết kế bên dưới.
- [Nền tảng kỹ thuật chung](../../../plan/architect/skills/ENGINEERING-BASELINE.html): chuẩn dùng chung, không chép lại theo từng Agent.
- [Kế hoạch thông tin lấy người dùng làm trung tâm](../../BA/skills/MAU-KE-HOACH-THONG-TIN.html): ba bảng nhu cầu, thông tin và cách trình bày được điền tại BAData; nguồn chốt `NEED-ID`/`INFO-ID`, điều kiện, mức chắc chắn và acceptance.
- [FE-ONE-SHOT-FRAMEWORK.md](FE-ONE-SHOT-FRAMEWORK.md): đầu vào → người dùng/tác vụ → thông tin → tương tác/cách trình bày → Code, trạng thái giao diện và kiểm tra bàn giao.
- [FE-INFORMATION-HIERARCHY.md](FE-INFORMATION-HIERARCHY.md): chọn, phân tầng và trình bày thông tin theo nhu cầu người dùng.
- [FFCLS-LAYOUT-SYSTEM.md](FFCLS-LAYOUT-SYSTEM.md): tổ chức frame, layout, spacing và token nhất quán.

## Cách áp dụng

1. Đọc tài liệu trong `skills/` trước khi thiết kế/code và đọc phần mới mỗi khi thư mục được bổ sung. Chọn phần phù hợp màn hình, luồng người dùng, design system, keyframe/animation và dữ liệu từ API/socket.
2. Trước khi code phần phụ thuộc, cùng BA/QC chốt kế hoạch thông tin/trình bày tại G1 theo chu trình chung; tiếp tục phần độc lập khi có UNKNOWN/blocker. Chuyển phần áp dụng thành việc có mã trong TODO/báo cáo FE; dẫn phiên bản BAData, `NEED-ID`/`INFO-ID`, điều kiện, lựa chọn vị trí/media/component, tiêu chí đạt và bằng chứng giao diện/thao tác. Dẫn chiếu quy tắc thay vì chép lặp; phối hợp BA về ý nghĩa thông tin và Data/BE về hợp đồng/dữ liệu thật. Không tạo bảng yêu cầu thứ hai tại FE hoặc thêm lần xin phép người dùng cho bước chốt nội bộ đã được giao.
3. Giữ `☐ Not done` khi chưa triển khai, chưa kiểm chứng hoặc chưa đủ cổng; chỉ ghi `☑ Done` khi có bằng chứng đạt. Không bỏ yêu cầu dự án hoặc thay dữ liệu thật bằng giả định để đánh dấu hoàn thành.
4. Nếu nguồn mâu thuẫn với đặc tả hoặc các giới hạn giao diện, báo Architect và BAData để chốt cách áp dụng và cập nhật các phần phụ thuộc.

Mỗi nguồn mới cần ghi xuất xứ, phiên bản và phạm vi áp dụng; ví dụ riêng của dự án khác chỉ dùng khi đã đối chiếu với nhu cầu hiện tại.

Tên feature, entity, số field hoặc asset có sẵn chưa chứng minh người dùng cần thông tin. Hero/KPI/chart/Top-N, bốn tầng, quota cột/tab/nút và tỉ lệ layout là gợi ý theo tác vụ; không ghi đè kế hoạch BAData hoặc loại thông tin hiếm nhưng thiết yếu/rủi ro cao. Chọn text/ảnh/slide/video/audio/công cụ tương tác với lý do, điều kiện, nguồn dữ liệu và cách truy cập phù hợp; ưu tiên dùng SSOT tokens/components/patterns khi cùng ý nghĩa/hành vi, thay đổi pattern có lý do và acceptance.

## Trong mỗi chu trình

Theo [chu trình xây dựng chung](../../../../framework/CHU-TRINH-XAY-DUNG.html), FE chọn hướng dẫn cho giao diện/tương tác, tự kiểm tra và phối hợp QC tự động hóa vào CI của Platform. Đối chiếu dữ liệu/quyền cùng Data/BE/Security và bổ sung bằng chứng giao diện sau deploy; giữ mốc 2 vòng của FE. Product Design chỉ bổ sung khi phạm vi cần thiết kế sản phẩm, có tiêu chí trải nghiệm đã chốt với BA.

## SaaS production

[Checklist SaaS](../../../plan/architect/skills/SAAS-PRODUCTION-READINESS.html) là nguồn chung bổ sung tenant/quyền, bảo mật, dữ liệu, release/vận hành và evals. Đọc phần thuộc vai trò, chọn mục áp dụng và đưa vào báo cáo có mã/nguồn/bằng chứng; không sao chép checklist thành nguồn đặc tả khác.
