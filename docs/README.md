# Cấu trúc công việc của các Agent

Các thư mục đã được tạo để Agent bắt đầu công việc thật. Checklist trách nhiệm nằm trong [quy trình chung](../framework/QUY-TRINH-MULTI-AGENT.html); ghi trạng thái, phiên bản và bằng chứng thực tế vào báo cáo của tính năng.

```text
docs/
├── PROJECT-STATUS.md / .html          # Architect tổng hợp trạng thái
├── plan/
│   ├── architect/
│   │   ├── skills/                    # Lặp 10X và mẫu log
│   │   └── roundXX.md, arch_final_roundXX.md  # tạo khi thực thi
│   └── BAData/
│       └── roundXX.md                 # một nguồn đặc tả chung
├── execute/
│   ├── BA/skills/                     # nguồn nghiệp vụ; không nhân bản BAData
│   ├── DataAgent/skills/
│   ├── BEAgent/skills/
│   ├── FEAgent/skills/                # chuẩn UI/UX và layout
│   └── QCAgent/
│       ├── skills/                    # chuẩn audit, checklist và mẫu
│       └── round01/                   # nơi lưu ảnh vòng đầu
└── maintenance/                      # log cập nhật bộ instruction
```

## Cách dùng

- Đọc README tại thư mục vai trò và trong skills trước mỗi tác vụ; kiểm kê tất cả tài liệu mới, chọn phần phù hợp và ghi nguồn/phiên bản trong báo cáo.
- Chuyển hướng dẫn áp dụng thành TODO có mã, yêu cầu, Agent, tiêu chí đạt và bằng chứng. Dùng `☐ Not done` / `☑ Done` theo quy trình chung; việc `DEFERRED` vẫn chưa hoàn thành.
- Tạo báo cáo `round01.md`, `round02.md`… khi đã bắt đầu vòng thật; không tạo file giả để đủ số vòng. Khi kết thúc vòng, giữ bản cũ và tạo vòng mới.
- QC tạo các thư mục `round02/`, `round03/`… khi cần; giữ ảnh theo `feat_XX.png`, tăng số ảnh trong từng vòng.
- BA và Data Engineers cùng chốt `plan/BAData/roundXX.md`. `execute/BA/` chỉ chứa hướng dẫn vai trò và nguồn tham chiếu, không có bản đặc tả thứ hai.
- [Bảng trạng thái](PROJECT-STATUS.html) là nơi Architect tổng hợp báo cáo và dẫn về bằng chứng gốc; cập nhật Markdown rồi chạy script đồng bộ HTML.

Báo cáo vòng, feature ID và key của một dự án cụ thể hiện chưa được khởi tạo. Các README và tài liệu skills là hướng dẫn sẵn dùng.
