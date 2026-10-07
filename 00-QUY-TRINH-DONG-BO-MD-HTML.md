# Quy trình đồng bộ .md ↔ .html — ĐỌC VÀ CẬP NHẬT LIÊN TỤC

> Quy tắc vàng: **.md là bản chuẩn (source of truth). .html là bản trình bày.** Mọi thay đổi nội dung thực hiện trên .md, sau đó render lại .html. Không sửa nội dung trực tiếp trên .html.

## Bước bắt buộc sau mỗi lần đọc/sửa .md

```text
1. ĐỌC  .md cần thay đổi
2. SỬA  nội dung trên .md
3. CHẠY  python3 scripts/sync-md-html.py <file-vừa-sửa.md>
       → file .html cùng tên được cập nhật ngay
4. KIỂM  mở .html xem lại một lượt
```

## Chế độ liên tục (khuyên dùng khi đang biên tập nhiều file)

```bash
cd ~/workspace/instruction
python3 scripts/sync-md-html.py --watch
```

Script theo dõi mọi .md trong thư mục — file nào vừa lưu là .html tương ứng tự render lại trong 2 giây. Để chạy nền khi làm việc lâu.

Script bỏ qua `-old/`, `.git/`, `scripts/`, `node_modules/` và `.venv/`; các bản lịch sử không bị render lại. Có thể truyền nhiều file Markdown trong cùng một lệnh để render riêng.

## Render toàn bộ một lần

```bash
python3 scripts/sync-md-html.py
python3 scripts/check-docs.py
```

`check-docs.py` chỉ đọc để kiểm nội dung Markdown/HTML đồng bộ, local links/anchors, README skills của 8 vai trò và checksum/mapping nguồn archive. Kiểm hiển thị bằng browser là bước riêng; lệnh này không chạy kiểm thử sản phẩm SaaS.

## Quy ước đặt tên
- Mỗi `ten-file.md` → `ten-file.html` cùng thư mục.
- File .html nào **không** sinh từ .md (ví dụ `docs/execute/QCAgent/skills/QA-LAB-TEMPLATE.html` là app tương tác viết tay) thì **không** đưa vào quy trình này — ghi chú rõ trong file.

## Checklist khi thêm tài liệu mới vào instruction/
- ☐ Not done — Đặt .md đúng thư mục (`framework/` = quy trình hiện hành; `docs/` = công việc; `skills/` trong mỗi Agent = chuẩn/checklist/mẫu tham chiếu; `-old/` = bản cũ và ví dụ ngoài phạm vi).
- ☐ Not done — Với nguồn từ dự án khác: giữ phần áp dụng chung trong skills, ghi rõ ví dụ minh họa; phần không liên quan đưa vào `-old/` và giữ lịch sử.
- ☐ Not done — Chạy sync để sinh .html và kiểm tra hiển thị/liên kết.
- ☐ Not done — Cập nhật `README.md` và mục lục skills nếu thêm tài liệu; chỉ đổi thành `☑ Done` khi có kết quả kiểm chứng.
