# Cấu trúc công việc của các Agent

Các thư mục đã được tạo cho 8 vai trò cốt lõi. Checklist trách nhiệm nằm trong [quy trình chung](../framework/QUY-TRINH-MULTI-AGENT.html); mọi lần build/thay đổi dùng [chu trình xây dựng](../framework/CHU-TRINH-XAY-DUNG.html). Ghi trạng thái, phiên bản và bằng chứng thực tế vào báo cáo của tính năng.

```text
docs/
├── PROJECT-STATUS.md / .html          # Architect tổng hợp trạng thái
├── DANH-GIA-ONE-SHOT-2026-10-16.md / .html  # tự đánh giá one-shot readiness (2026-10-16)
├── CHINH-SACH-NGOAI-LE.md / .html    # exception policy: bản ghi ngoại lệ có owner/expiry (C14, 2026-10-16)
├── plan/
│   ├── architect/
│   │   ├── skills/                    # nền tảng chung, điều phối/review, SaaS, Lặp 10X
│   │   └── roundXX.md, arch_final_roundXX.md  # tạo khi thực thi
│   └── BAData/
│       └── roundXX.md                 # một nguồn đặc tả chung
├── execute/
│   ├── BA/skills/                     # nguồn nghiệp vụ; không nhân bản BAData
│   ├── DataAgent/skills/
│   ├── BEAgent/skills/
│   ├── FEAgent/skills/                # chuẩn UI/UX và layout
│   ├── QCAgent/
│   │   ├── skills/                    # QA/QC Automation, audit và mẫu
│   │   └── round01/                   # nơi lưu ảnh vòng đầu
│   ├── SecurityAgent/skills/          # bảo mật theo phạm vi/rủi ro mỗi chu trình
│   └── PlatformAgent/skills/          # môi trường, CI/CD và vận hành
└── maintenance/                      # log cập nhật bộ instruction
```

## Cách dùng

- Đọc README tại thư mục vai trò và trong skills trước mỗi tác vụ; kiểm kê tất cả tài liệu mới, chọn phần phù hợp và ghi nguồn/phiên bản trong báo cáo.
- Bộ [skills chắt lọc từ Btalk](maintenance/2026-10-07-BTALK-SKILLS-REVIEW.html) đã có tài liệu riêng cho đủ 8 vai trò, đọc cùng nền tảng kỹ thuật chung; YAML gốc được lưu trong archive để truy vết, không tự chạy làm cấu hình Agent.
- Chuyển hướng dẫn áp dụng thành TODO có mã, yêu cầu, Agent, tiêu chí đạt và bằng chứng. Dùng `☐ Not done` / `☑ Done` theo quy trình chung; việc `DEFERRED` vẫn chưa hoàn thành.
- Tạo báo cáo `round01.md`, `round02.md`… khi đã bắt đầu vòng thật; không tạo file giả để đủ số vòng. Khi kết thúc vòng, giữ bản cũ và tạo vòng mới.
- QC tạo các thư mục `round02/`, `round03/`… khi cần; giữ ảnh theo `feat_XX.png`, tăng số ảnh trong từng vòng.
- BA và Data Engineers cùng chốt `plan/BAData/roundXX.md`. `execute/BA/` chỉ chứa hướng dẫn vai trò và nguồn tham chiếu, không có bản đặc tả thứ hai.
- BA sở hữu nghiệp vụ/tiêu chí nghiệm thu; Architect điều phối kỹ thuật. Data chốt schema/migration/tính đúng đắn; Platform phụ trách môi trường, git, build, deploy, backup/restore và vận hành; các bên phối hợp theo phụ thuộc.
- QC tham gia từ thiết kế kiểm thử, phối hợp dev/Platform tự động hóa vào CI, kiểm chứng độc lập/hồi quy và thu bằng chứng sau deploy. Security xác minh kiểm soát bắt buộc trong mỗi chu trình theo phạm vi/rủi ro; không đợi đến cuối mới tham gia.
- Giữ mốc Architect/BA/Data/BE/FE/QC là `5/5/2/2/2/10`; Security/Platform có cổng và bằng chứng theo đặc tả, không có số vòng tối thiểu bổ sung. Nhóm audit A–E và 10 vòng QC giữ nguyên.
- Product Design và AI Evals là phần có điều kiện trong chu trình chung, không phải hai vai trò cốt lõi bắt buộc cho mọi dự án. Ghi rõ điều kiện/phạm vi áp dụng trước khi thực thi.
- [Bảng trạng thái](PROJECT-STATUS.html) là nơi Architect tổng hợp báo cáo và dẫn về bằng chứng gốc; cập nhật Markdown rồi chạy script đồng bộ HTML.
- Phân biệt nghiệm thu tính năng `green_bug_free`, phê duyệt release và xác minh sau triển khai; mỗi cổng giữ phiên bản, phạm vi, người xác nhận và bằng chứng riêng.

Báo cáo vòng, feature ID và key của một dự án cụ thể hiện chưa được khởi tạo. Các README và tài liệu skills là hướng dẫn sẵn dùng.
