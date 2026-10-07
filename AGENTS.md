# Hướng dẫn Agent trong repository

Đọc [quy trình 8 Agent](framework/QUY-TRINH-MULTI-AGENT.html), [chu trình xây dựng](framework/CHU-TRINH-XAY-DUNG.html) và README skills của vai trò được giao trước khi làm việc. Các tài liệu này là nguồn chung cho task contract, owner, bàn giao, kiểm chứng và giới hạn thử lại; không sao chép thành một quy trình khác.

Repository này chứa bộ instruction. Cập nhật tài liệu không đồng nghĩa đã xây hoặc nghiệm thu SaaS; chỉ đánh dấu `☑ Done` cho công việc có bằng chứng đúng phạm vi. Báo cáo sản phẩm chưa chạy giữ `☐ Not done`, không tạo vòng, kết quả test hay `green_bug_free` giả.

- Markdown là nguồn chuẩn; sửa `.md`, rồi chạy `python scripts/sync-md-html.py` để đồng bộ HTML. App HTML viết tay được ghi rõ trong hướng dẫn đồng bộ.
- Chạy `python scripts/check-docs.py`: kiểm bản render, liên kết/anchor, cấu trúc skills và SHA-256 archive; mở HTML đã thay đổi để kiểm hiển thị.
- Giữ bản gốc trong `-old/` nguyên byte; không render hoặc chỉnh nguồn lịch sử. Phiên bản tài liệu hiện hành được lưu trong Git; chỉ archive nguồn hết hiệu lực có dẫn chiếu rõ.
- Chốt file owner và phiên bản đầu vào trước khi sửa song song. Agent triển khai cung cấp bằng chứng; QC/Security hoặc reviewer độc lập kiểm chứng. Tài liệu chung do owner tích hợp, không để nhiều Agent ghi đè nhau.
- Kiểm tra trạng thái Git trước khi stage; giữ thay đổi của người dùng. Push theo chỉ định đã được người dùng cho phép và xác nhận commit trên remote, không lưu credential trong repo.

Khi áp dụng instruction vào một dự án phần mềm, Architect phải ghi lệnh build/test/migration/deploy thật và giới hạn quyền trong task contract/checkpoint của dự án đó; không suy diễn lệnh hay hạ tầng từ repository tài liệu này.
