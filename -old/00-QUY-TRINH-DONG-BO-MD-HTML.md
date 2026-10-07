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

## Render toàn bộ một lần

```bash
python3 scripts/sync-md-html.py
```

## Quy ước đặt tên
- Mỗi `ten-file.md` → `ten-file.html` cùng thư mục.
- File .html nào **không** sinh từ .md (ví dụ `templates/QA-LAB-TEMPLATE.html` là app tương tác viết tay) thì **không** đưa vào quy trình này — ghi chú rõ trong file.

## Checklist khi thêm tài liệu mới vào instruction/
- [ ] Đặt .md đúng thư mục (`framework/` = chuẩn chung, `templates/` = mẫu tái dùng, `audits/` = checklist, `vi-du/` = ví dụ dự án cụ thể)
- [ ] Nếu tài liệu gốc từ một dự án cụ thể (như HR29): tách phần chuẩn chung giữ lại, phần riêng của dự án chuyển vào `vi-du/` hoặc ghi rõ là ví dụ minh họa
- [ ] Chạy sync để sinh .html
- [ ] Cập nhật `README.md` (mục lục) nếu thêm file mới
