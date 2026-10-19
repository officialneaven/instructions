# Instructions — Quy trình phối hợp 8 Agent

Bộ instruction hiện hành cho Architect, BA, Data, BE, FE, QC, Security và Platform. Mỗi chu trình xây dựng có phân tích, triển khai, QA/QC Automation, kiểm tra bảo mật và chuẩn bị vận hành theo phạm vi/rủi ro; kết quả được chốt bằng bằng chứng và cổng tương ứng.

## Bắt đầu

Trình tự Git bắt buộc trước implementation: **Check/fetch → pull fast-forward nếu cần → plan → recheck thêm một lượt → branch mới → commit/push plan → làm từng phần, kiểm và commit xong mới chuyển phần sau.** Phạm vi, ngoại lệ, fail và bằng chứng nằm tại [Git checkpoint và thực thi cuốn chiếu](framework/CHU-TRINH-XAY-DUNG.html#7-git-checkpoint-va-thuc-thi-cuon-chieu).

1. Đọc [quy trình phối hợp và checklist từng Agent](framework/QUY-TRINH-MULTI-AGENT.html) — [bản Markdown](framework/QUY-TRINH-MULTI-AGENT.md), rồi dùng [chu trình xây dựng chung](framework/CHU-TRINH-XAY-DUNG.html) cho mọi lần build/thay đổi.
2. Đọc [cấu trúc công việc](docs/README.html) và `skills/README.md` của vai trò được giao; dùng phần phù hợp để bổ sung kế hoạch, thực thi hoặc audit.
3. Architect điều phối kỹ thuật, khởi tạo tính năng và phiên bản trong [bảng trạng thái dự án](docs/PROJECT-STATUS.html); BA chủ trì nghiệp vụ/nghiệm thu, Data và các Agent chuyên môn phối hợp chốt đặc tả tại `docs/plan/BAData/`.
4. Cập nhật báo cáo `roundXX.md` theo quy trình; đồng bộ Markdown sang HTML sau khi sửa. Các checklist khởi tạo không phải báo cáo đã hoàn thành.
5. QC thiết kế kiểm thử từ đặc tả và phối hợp Platform đưa kiểm tra tự động vào CI; dev tự kiểm tra, QC kiểm chứng độc lập/hồi quy, Security xác minh phần bắt buộc theo phạm vi/rủi ro trong từng chu trình.
6. Với SaaS, đọc [khoảng thiếu và cổng sẵn sàng vận hành](docs/plan/architect/skills/SAAS-PRODUCTION-READINESS.html); chốt các mục áp dụng trong BAData trước khi triển khai phụ thuộc. Product Design chỉ áp dụng khi phạm vi cần thiết kế sản phẩm; AI Evals chỉ áp dụng khi sản phẩm có AI/Agent hoặc thay đổi liên quan.
7. `green_bug_free` của tính năng và phê duyệt release là các cổng riêng. Khi phát hành, Platform, QC và Security lưu bằng chứng sau triển khai theo chu trình chung.
8. Đã bổ sung skills từ [10 YAML Btalk đã rà soát](docs/maintenance/2026-10-07-BTALK-SKILLS-REVIEW.html): một nền tảng chung và kỹ năng riêng cho 8 vai trò; nguồn nguyên bản có checksum trong `-old/`.
9. [Gating chất lượng theo vai trò](skills/README.html): tiêu chuẩn tối thiểu mỗi role phải đạt mới qua cổng — Architect chấm điểm từng role, QC/QA tư duy xuôi–ngược, mọi thành viên áp dụng chuẩn 5W+3Q cho mọi đầu việc.

## Tài liệu theo vai trò

| Agent | Nơi lưu công việc | Tài liệu bổ sung |
|---|---|---|
| Architect | `docs/plan/architect/` | [Skills và Lặp 10X](docs/plan/architect/skills/README.html) |
| BA + Data Engineers | `docs/plan/BAData/`; hướng dẫn BA tại `docs/execute/BA/` | [BA skills](docs/execute/BA/skills/README.html) |
| Data | `docs/execute/DataAgent/` | [Data skills](docs/execute/DataAgent/skills/README.html) |
| BE | `docs/execute/BEAgent/` | [BE skills](docs/execute/BEAgent/skills/README.html) |
| FE | `docs/execute/FEAgent/` | [FE skills](docs/execute/FEAgent/skills/README.html) |
| QC | `docs/execute/QCAgent/` | [QC skills](docs/execute/QCAgent/skills/README.html) |
| Security | `docs/execute/SecurityAgent/` | [Security skills](docs/execute/SecurityAgent/skills/README.html) |
| Platform | `docs/execute/PlatformAgent/` | [Platform skills](docs/execute/PlatformAgent/skills/README.html) |

## Trạng thái và lưu lịch sử

- **☐ Not done:** chưa làm, đang làm, bị chặn, tạm hoãn hoặc chưa đủ bằng chứng/cổng.
- **☑ Done:** đã hoàn thành và được kiểm chứng; gắn tính năng, phiên bản, vòng và bằng chứng.
- Yêu cầu/bằng chứng thay đổi: rà soát tác động và đưa việc không còn đạt về `☐ Not done`, giữ lý do và lịch sử.
- Đặc tả chung chỉ có một nguồn tại BAData; skills dùng làm tham chiếu, không tạo thêm bản yêu cầu cạnh tranh.
- Mọi tác vụ deliverable áp dụng [Lặp 10X](docs/plan/architect/skills/QUY-TRINH-LAP-10X.html). Giữ các mốc Architect/BA/Data/BE/FE/QC là `5/5/2/2/2/10`; Security và Platform theo cổng của phạm vi được chốt, không đặt thêm số vòng tối thiểu.
- [Kho bản cũ](-old/ARCHIVE.md) lưu nguyên bản và checksum; các bản tham chiếu còn áp dụng được đặt trong skills với đường dẫn hiện hành. Không dùng kho cũ làm chuẩn mặc định.

## Đồng bộ HTML

Markdown là bản chuẩn; HTML là bản trình bày. [Quy trình đồng bộ](00-QUY-TRINH-DONG-BO-MD-HTML.html) áp dụng cho tài liệu hiện hành; script tự bỏ qua `-old/`.

```powershell
python -m pip install -r requirements.txt
python scripts/sync-md-html.py
python scripts/check-docs.py
```

Có thể render riêng nhiều file bằng `python scripts/sync-md-html.py <file1.md> <file2.md>`, hoặc theo dõi bằng `python scripts/sync-md-html.py --watch`. Lệnh `check-docs.py` chỉ đọc, kiểm nội dung render, links/anchors, 8 skills và SHA-256 kho gốc. `QA-LAB-TEMPLATE.html` trong QC skills là ứng dụng viết tay, không sinh từ Markdown.

Các Agent tự động bắt đầu tại [AGENTS.md](AGENTS.md); [CLAUDE.md](CLAUDE.md) dẫn về cùng nguồn. Lệnh build/test và quyền vận hành của SaaS phải được chốt riêng cho dự án thật trong task contract/checkpoint.

## Repository

[officialneaven/instructions](https://github.com/officialneaven/instructions) chứa toàn bộ instruction hiện hành, skills, mẫu công việc và kho lịch sử. Đây là bộ tài liệu/quy trình; chưa có sản phẩm phần mềm cụ thể được xây dựng hoặc chứng nhận `green_bug_free`.
