# Kho tài liệu cũ — giữ nguyên lịch sử

Bản trước cập nhật được chuyển vào kho này ngày **2026-10-07 (Asia/Saigon)**. Các tệp nguồn lưu nguyên byte; không sửa hoặc render lại. Các bản đang dùng trong skills là bản tham chiếu hiện hành, được cập nhật đường dẫn và render riêng.

- `archive-manifest.json`: đường dẫn gốc, đường dẫn lưu trữ, hành động move/snapshot và SHA-256 của 49 tệp gốc.
- `active-reference-map.json`: 13 nguồn được dùng lại trong skills và vị trí hiện hành.
- `README.md` / `README.html`: mục lục cũ; giữ cây `framework/`, `audits/`, `templates/`, `vi-du/` để đọc lịch sử.
- `framework/QUY-TRINH-MULTI-AGENT.*`: snapshot quy trình trước khi thêm trạng thái và cấu trúc Agent.
- `framework/QUY-TRINH-MULTI-AGENT-LAP-10X.*`: log biên tập cũ.
- `framework/UNIVERSAL-BUILD-OS.*` và `vi-du/`: workflow rộng/nguồn ví dụ của bộ trước; không phải instruction mặc định của quy trình Agent hiện hành.
- `scripts/.qa-multi-agent/`: ảnh QA tài liệu của lần biên tập trước.
- `references/Btalk-skills-2026-10-07/`: bản sao nguyên byte của 10 YAML người dùng cung cấp từ `D:\Work\RnD\Btalk\skills`; nguồn ngoài repository được giữ nguyên, không move hoặc sửa.
- `btalk-skills-manifest.json`: SHA-256, đường dẫn nguồn/archive và mapping tới skills đã chắt lọc cho 8 vai trò. Xem [đánh giá áp dụng](../docs/maintenance/2026-10-07-BTALK-SKILLS-REVIEW.html); YAML gốc không phải cấu hình chạy mặc định.

Các đường dẫn ghi trong nội dung lịch sử mô tả vị trí trước khi sắp xếp. Dùng manifest để truy vết; không tự lấy nội dung cũ thay cho đặc tả hoặc skills hiện hành. Script đồng bộ hiện hành tự bỏ qua `-old/` để giữ checksum.

Quay lại [instruction hiện hành](../README.html).
