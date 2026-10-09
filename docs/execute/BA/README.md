# BA — nghiệp vụ và tiêu chí nghiệm thu

Đọc [checklist BA](../../../framework/QUY-TRINH-MULTI-AGENT.html) và [skills](skills/README.html). Đặc tả BA + Data Engineers chỉ lưu tại [BAData](../../plan/BAData/README.html).

Tham chiếu skills để bổ sung nghiên cứu, phân rã tính năng, quy tắc dữ liệu, validation và tiêu chí nghiệm thu; ghi nguồn/phiên bản trong `docs/plan/BAData/roundXX.md`. Giữ `☐ Not done` đến khi có bằng chứng đạt, sau đó mới ghi `☑ Done`.

BA sở hữu [kế hoạch thông tin](skills/MAU-KE-HOACH-THONG-TIN.html#bang-ke-hoach-thong-tin) cho phần có giao diện hoặc thay đổi thông tin người dùng thấy: làm rõ vai trò/tác vụ, mở nhánh thông tin, tách mức cần thiết và độ chắc chắn, nghiên cứu phần còn thiếu rồi phối hợp FE/Data/QC chốt trình bày và acceptance trước G1. Bản điền nằm trong BAData; tại đây chỉ giữ hướng dẫn/mẫu. Thay đổi thuần kỹ thuật không ảnh hưởng tác vụ/thông tin người dùng ghi lý do không áp dụng, không tự tạo màn hình hay KPI.

Trong mỗi [chu trình xây dựng](../../../framework/CHU-TRINH-XAY-DUNG.html), BA làm rõ nhu cầu/đầu vào và xác nhận tiêu chí nghiệp vụ cùng QC từ sớm. Nghiên cứu web/repo, yêu cầu công nghệ/môi trường và nền tảng dữ liệu/API vẫn được chốt trong BAData; Architect điều phối quyết định kỹ thuật, Data/BE thiết kế và triển khai, Platform thực thi môi trường/git/build/deploy/import-export theo phân công. BA đối chiếu kết quả với bài toán, không tạo thêm nguồn đặc tả.

Phân biệt nghiệm thu tính năng với cổng release và xác minh sau deploy. Product Design chỉ áp dụng khi cần thiết kế sản phẩm; AI Evals chỉ áp dụng cho phần AI/Agent trong sản phẩm, với tiêu chí và ngưỡng được chốt tại BAData.

Thư mục này không chứa bản đặc tả thứ hai và chưa có báo cáo dự án.
