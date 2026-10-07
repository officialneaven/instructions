# LAP-10X — Checklist, thư mục, skills và GitHub

- **Ngày:** 2026-10-07, Asia/Saigon.
- **Ref:** yêu cầu người dùng thêm `☐ Not done` / `☑ Done` cho từng Agent, tạo đủ thư mục và skills, archive bản cũ vào `-old`, đẩy toàn bộ lên `officialneaven/instructions`; giữ đầy đủ quy trình đã biên tập từ ảnh.
- **Phạm vi:** chỉnh lý và xuất bản bộ instruction; không thực thi sản phẩm hay cấp tín hiệu `green_bug_free` cho dự án.

## Vòng 1 — Kiểm kê và phạm vi

- **Làm:** đọc quy trình hiện hành, mục lục, script sync và cây tài liệu; nhận review độc lập về cấu trúc và BA/BAData.
- **Hole/gap:** chưa có thư mục công việc/skills hoặc trạng thái TODO; nguồn cũ nằm rải rác, có workflow và ví dụ ngoài phạm vi mới.
- **Sửa:** chọn kiến trúc 6 Agent; giữ BAData làm nguồn chung, BA có hướng dẫn/skills trong execute; phân loại nguồn tham chiếu để đưa vào skills.
- **Còn lại:** archive nguyên bản và tạo cấu trúc ở vòng 2–3.

## Vòng 2 — Archive và bảo toàn

- **Làm:** move hoặc snapshot 49 tệp gốc vào `-old/`, giữ cây lịch sử; tạo manifest đường dẫn/hành động/SHA-256.
- **Hole/gap:** chỉ move sẽ làm mất vị trí bản trước của main/README và làm khó truy vết.
- **Sửa:** lưu snapshot main, guide đồng bộ và script; giữ README cũ, bộ nguồn và ảnh QA cũ; kiểm checksum 49/49 khớp.
- **Còn lại:** tạo bản skills hiện hành từ nguồn phù hợp, giữ archive bất biến.

## Vòng 3 — Thư mục công việc

- **Làm:** tạo 21 thư mục cấu trúc gồm plan, execute, 6 skills, QC round01, maintenance và archive.
- **Hole/gap:** cần phân biệt BA với BAData và thư mục chuẩn bị với báo cáo đã thực thi.
- **Sửa:** các thư mục có README; BAData chỉ giữ đặc tả chung; QC round01 ghi rõ chưa chạy vòng; chưa tạo báo cáo hoặc bằng chứng giả.
- **Còn lại:** trạng thái và các tài liệu skills ở vòng 4–5.

## Vòng 4 — Checklist từng Agent

- **Làm:** giữ toàn bộ nội dung trách nhiệm, thêm mã TODO và `☐ Not done` cho Architect/BA/Data/BE/FE/QC.
- **Hole/gap:** có thể nhầm đã viết tài liệu với đã hoàn thành dự án hoặc đổi Done khi chưa đạt cổng.
- **Sửa:** định nghĩa `☑ Done` cần bằng chứng/phạm vi/phiên bản/cổng; việc bị chặn, hoãn hoặc hết hiệu lực giữ/đổi về Not done. Bảng trạng thái khởi tạo toàn bộ 0 vòng, chưa phát green.
- **Còn lại:** rà soát độc lập nội dung và các links sau khi sync.

## Vòng 5 — Skills và tham chiếu

- **Làm:** Agent hỗ trợ viết 6 README skills; khởi tạo 13 nguồn hiện hành từ archive và ghi source map.
- **Hole/gap:** nguồn cũ dùng đường dẫn templates/framework; BE/Data chưa có tài liệu chuyên biệt, không được giả là có.
- **Sửa:** cập nhật đường dẫn ở bản active, thống nhất mark checklist trong mẫu; hướng dẫn đọc/chọn/bổ sung task/ghi nguồn và xử lý mâu thuẫn. BE/Data chỉ liệt kê nhóm nguồn cần bổ sung.
- **Còn lại:** đồng bộ, kiểm tra bảo toàn và xuất bản ở vòng 6–10.

## Vòng 6 — Đồng bộ và đường dẫn

- **Làm:** render toàn bộ tài liệu hiện hành; kiểm local links và anchors; đối chiếu archive sau khi render.
- **Hole/gap:** script cũ chỉ nhận một file và sẽ đi vào kho archive; đường dẫn cũ chưa theo cấu trúc mới.
- **Sửa:** hỗ trợ nhiều đối số, bỏ qua `-old/.git/scripts/node_modules/.venv`; cập nhật source map và các đường dẫn mẫu ở bản active.
- **Bằng chứng:** toàn bộ tài liệu hiện hành có HTML tương ứng; archive 49/49 checksum khớp; không có báo cáo vòng dự án giả.
- **Còn lại:** review độc lập, HTML thực tế và readiness theo câu hỏi bổ sung.

## Vòng 7 — Review bảo toàn độc lập

- **Làm:** reviewer đọc main, README/cấu trúc/status, các guide và log; tự kiểm manifest/source map và HTML.
- **Hole/gap:** không có finding còn mở về bảo toàn/cấu trúc; BA/BAData và checklist canonical đã rõ.
- **Sửa:** giữ một checklist nhiệm vụ trong quy trình; guide từng Agent dẫn về đó, không sao chép bảng trạng thái riêng.
- **Bằng chứng:** 49/49 SHA-256; 13 source-map paths tồn tại; 95 links/anchors trước khi thêm SaaS không lỗi; đủ mốc 5/5/2/2/2/10.
- **Còn lại:** kiểm hiển thị và đánh giá production SaaS.

## Vòng 8 — Kiểm tra HTML thực tế

- **Làm:** dùng Playwright với Edge có sẵn ở viewport 390/768/1440; xem ảnh checklist Agent và bảng trạng thái.
- **Hole/gap:** locator QA đầu tiên dùng selector ID bắt đầu bằng số không hợp lệ; không phải lỗi HTML.
- **Sửa:** dùng selector thuộc tính ID; chạy lại sau khi thêm readiness.
- **Bằng chứng:** 15 lần kiểm 5 trang × 3 viewport, 0 lỗi runtime/tràn ngang; 34 HTML hiện hành, 105 local links/anchors, 0 lỗi. Bảng rộng cuộn riêng; glyph ☐/☑ hiển thị đúng.
- **Còn lại:** chốt các cổng SaaS và kiểm tra bản sửa cuối.

## Vòng 9 — Khoảng thiếu SaaS và phản biện

- **Làm:** đối chiếu nguồn official OpenAI/Anthropic và AWS/OWASP; nhận review độc lập của checklist SaaS.
- **Hole/gap:** tenant/quyền/security sớm, dữ liệu/phục hồi, billing, release, vận hành và evals chưa thành cổng cụ thể; câu QC guide có thể khiến SaaS hoãn toàn bộ bảo mật.
- **Sửa:** thêm một nguồn SaaS readiness chung với 11 TODO/3 cổng; 6 skills dẫn nguồn này. Giữ nội dung gốc nhưng ghi rõ SaaS không hoãn tenant/quyền/secret/dữ liệu; model hoặc số vòng không chứng nhận production.
- **Bằng chứng:** Claude Opus 5.5 được xác minh tại trang model chính thức; checklist vẫn Not done và không gán %/chuẩn nội bộ hãng; reviewer chỉ ra câu QC, đã sửa và dẫn nguồn SaaS.
- **Còn lại:** kiểm staged files và xuất bản GitHub.

## Vòng 10 — Chốt và chuẩn bị xuất bản

- **Làm:** đọc lại phạm vi đầy đủ, kiểm cấu trúc/links/checksum; chuẩn bị repository `officialneaven/instructions`, nhánh `main`.
- **Hole/gap:** repository chưa có refs từ `git ls-remote`; cần giữ nguyên byte archive khi Git chuẩn hóa dòng.
- **Sửa:** khởi tạo repo local, dùng push thông thường; `.gitattributes` tắt chuyển đổi text trong `-old/`, `.gitignore` bỏ cache/QA tạm. Không lưu credential vào tài liệu.
- **Bằng chứng staging:** 126 tệp được stage; 49/49 bản gốc khớp SHA-256 cả trong Git index; kiểm whitespace của tài liệu hiện hành PASS. Cache và ảnh QA tạm không được stage; ảnh QA lịch sử vẫn trong archive.
- **Xuất bản:** commit đầu `5a68ea53ba58d28379dd3c22f9f4600b54fd5c75` đã push lên `refs/heads/main`; `git ls-remote` xác nhận remote cùng SHA. Bản ghi này được cập nhật và đồng bộ trong commit tiếp theo.
- **Còn lại:** 0 hole/gap mở trong phạm vi cập nhật/xuất bản tài liệu; trạng thái SaaS chưa thực thi được giữ rõ.

## Trạng thái bàn giao tài liệu

- ☑ Done — Checklist 6 Agent và định nghĩa trạng thái có bằng chứng.
- ☑ Done — Thư mục công việc/skills, guide và nguồn tham chiếu hiện hành.
- ☑ Done — Kho cũ có manifest/checksum và không bị render lại.
- ☑ Done — Đánh giá SaaS, TODO/cổng production và nguồn official.
- ☑ Done — Xác nhận bộ tài liệu đầy đủ đã lên GitHub `officialneaven/instructions`, nhánh `main`.

Những mục Done này là kết quả cập nhật bộ instruction. Các checklist dự án/SaaS vẫn Not done, chưa có sản phẩm hoặc `green_bug_free` đã thực thi.
