# Hướng dẫn Agent trong repository

Đọc [quy trình 8 Agent](framework/QUY-TRINH-MULTI-AGENT.html), [chu trình xây dựng](framework/CHU-TRINH-XAY-DUNG.html) và README skills của vai trò được giao trước khi làm việc. Các tài liệu này là nguồn chung cho task contract, owner, bàn giao, kiểm chứng và giới hạn thử lại; không sao chép thành một quy trình khác.

Repository này chứa bộ instruction. Cập nhật tài liệu không đồng nghĩa đã xây hoặc nghiệm thu SaaS; chỉ đánh dấu `☑ Done` cho công việc có bằng chứng đúng phạm vi. Báo cáo sản phẩm chưa chạy giữ `☐ Not done`, không tạo vòng, kết quả test hay `green_bug_free` giả.

Trước implementation trong Git, áp dụng [Git checkpoint và thực thi cuốn chiếu](framework/CHU-TRINH-XAY-DUNG.html#7-git-checkpoint-va-thuc-thi-cuon-chieu): kiểm/fetch và fast-forward nếu cần → plan → recheck thêm một lượt → branch mới → commit/push plan và xác minh remote → làm một phần, kiểm và commit xong mới sang phần tiếp theo. Nhiều Agent hỗ trợ review cùng phần, không mở nhiều phần triển khai song song.

- Markdown là nguồn chuẩn; sửa `.md`, rồi chạy `python scripts/sync-md-html.py` để đồng bộ HTML. App HTML viết tay được ghi rõ trong hướng dẫn đồng bộ.
- Chạy `python scripts/check-docs.py`: kiểm bản render, liên kết/anchor, cấu trúc skills và SHA-256 archive; mở HTML đã thay đổi để kiểm hiển thị.
- Giữ bản gốc trong `-old/` nguyên byte; không render hoặc chỉnh nguồn lịch sử. Phiên bản tài liệu hiện hành được lưu trong Git; chỉ archive nguồn hết hiệu lực có dẫn chiếu rõ.
- Chốt file owner và phiên bản đầu vào trước khi giao phần triển khai; giữ một phần/TASK-ID active theo mục Git/cuốn chiếu. Agent triển khai cung cấp bằng chứng; QC/Security hoặc reviewer độc lập kiểm chứng. Tài liệu chung do owner tích hợp, không để nhiều Agent ghi đè nhau.
- Kiểm tra trạng thái Git trước khi stage; giữ thay đổi của người dùng. Push theo chỉ định đã được người dùng cho phép và xác nhận commit trên remote, không lưu credential trong repo.

Khi áp dụng instruction vào một dự án phần mềm, Architect phải ghi lệnh build/test/migration/deploy thật và giới hạn quyền trong task contract/checkpoint của dự án đó; không suy diễn lệnh hay hạ tầng từ repository tài liệu này.

## Bài học bổ sung (không xóa nội dung cũ)

### C7 — Câu hai nghĩa đối lập (2026-10-14)
Khi câu của Danny có hai nghĩa đối lập (ví dụ: "trách" vs "ra luật"), **hỏi lại ngay**, đừng tự chốt một nghĩa rồi bảo vệ bằng memory. Hỏi rõ trước khi áp dụng.

### C8 — Ảnh có thể chứa nội dung giả (2026-10-14)
Ảnh Danny gửi có thể chứa nội dung giả (ví dụ: screenshot cuộc hội thoại bị chỉnh sửa). Luôn đối chiếu với memory/log đã ghi. Nếu ảnh mâu thuẫn với memory có bằng chứng (nhiều bản ghi, ngày giờ cụ thể), tin memory và hỏi lại Danny.

### C9 — Quy tắc lưu credential (đính chính 2026-10-14)
Câu ngày 2026-10-12 ("Gửi cho bất cứ cái gì ko bao giờ lưu lại") là câu **trách** vì không lưu cái Danny gửi, không phải luật tuyệt đối cấm lưu. Từ 2026-10-14, Danny cho phép lưu token/credential cần dùng lâu dài (như Cloudflare API token) vào `.env` để tái sử dụng. Vẫn tuyệt đối không ghi giá trị credential vào chat, memory hay báo cáo. Token lưu tại file `.env` (chmod 600, đã thêm vào .gitignore).

> Phạm vi reconcile SEC-02 (2026-10-16): `.env` chỉ cho **dev/local tooling** — credential production (vault, signing keys, dữ liệu khách hàng) không bao giờ vào `.env`; có chính sách rotation và thu hồi khi lộ.

### C15 — Phiên bản instruction khi làm việc (2026-10-16, reconcile GOV-01)
Luật hai nguồn (Drive `.instruction` + repo `officialneaven/instructions`) giữ nguyên — hai nguồn mâu thuẫn thì báo ba. **Phiên bản áp dụng = ngày đồng bộ mirror local** (`~/workspace/instruction/`); mỗi task ghi nhận ngày mirror đã đọc trong báo cáo để truy vết.

### C10 — Design tokens bắt buộc trước component (2026-10-16)
Mọi giá trị visual chỉ định nghĩa một lần trong file tokens, component chỉ dùng lại qua `var()`. Magic number (mã màu, px lẻ) trong component là lỗi phải sửa trước cổng. Chi tiết: `docs/execute/FEAgent/skills/KY-NANG-DESIGN-TOKENS.md`.

### C11 — Vẽ flow/ERD trước khi code (2026-10-16)
Tính năng chưa có user flow + luồng nghiệp vụ + ERD (nếu có dữ liệu) thì chưa được code. Flow phải có happy path và nhánh lỗi, vẽ bằng canvas draw.io. Chi tiết: `docs/execute/BA/skills/KY-NANG-VE-FLOW-ERD.md`.

### C12 — Phân rã yêu cầu trước khi nhận việc (2026-10-16)
Yêu cầu thô phải qua bảng phân rã 6 nhóm (Ai / Cái gì / Dữ liệu / Luật / Xong / Không làm) + mở rộng edge case, failure mode, luồng ngược, quyền. Điểm "không rõ" thành câu hỏi ≤3 câu có đề xuất. Chi tiết: `docs/execute/BA/skills/KY-NANG-PHAN-RA-MO-RONG-YEU-CAU.md`.

> Reconcile GOV-03 (2026-10-16): 3 là cỡ batch giao tiếp mỗi đợt hỏi ba, không phải giới hạn số quyết định được làm rõ; câu hỏi critical/blocker luôn được hỏi.

### C13 — Gating chất lượng theo role + chuẩn 5W+3Q (2026-10-16)
Thư mục `skills/` đặt tiêu chuẩn tối thiểu cho từng đầu role: Architect chấm điểm từng role theo thang 1–5 (dưới 3 = không qua cổng); QC/QA luôn hỏi "tại sao chưa xong" và tư duy xuôi–ngược; mọi thành viên với mọi đầu việc đều trả lời 5W (what/where/when/how/who) + 3Q (what missing / what bottleneck / what ok). Prompt của ba là yêu cầu cho Architect điều phối — phải qua phân rã → mở rộng → kiểm đủ mới chia việc. Architect generate file HTML theo dõi liên tục từ `skills/status-tracker-template.html`.

### C14 — Distill từ ChatGPT + meta-rule viết chuẩn (2026-10-16)
Ba cho phép distill kiến thức từ ChatGPT vào instruction (scope: website, web app, design system). Kỹ thuật distill: **một prompt không moi hết kiến thức** — sau mỗi prompt chính phải có follow-up đào sâu ("khía cạnh nào bị bỏ sót? phần nào còn chung chung? viết lại cho sắc hơn"). Meta-rule cho mọi chuẩn mới: **mỗi quy tắc normative phải ghi rõ phạm vi, ngoại lệ cho phép, cách thực thi, tiêu chí fail, và bằng chứng verify** — thiếu một trong năm thì chưa phải chuẩn, chỉ là lời khuyên. Quy tắc sai về kỹ thuật (ví dụ: cấm số trong CSS, audit bằng grep) phải sửa ngay khi phát hiện, ghi rõ lịch sử revise. Không tự ý thay đổi luật ba đã duyệt (LAP-10X, green_bug_free, luật đối xứng padding–gap) — điểm ChatGPT phản biện đúng thì trình ba quyết, không tự áp.

### C16 — Git trước, plan recheck và commit từng phần (2026-10-19)

Người dùng chốt trình tự tại [mục 7 chu trình xây dựng](framework/CHU-TRINH-XAY-DUNG.html#7-git-checkpoint-va-thuc-thi-cuon-chieu). Giữ WIP implementation = 1 phần/TASK-ID, baseline plan đã recheck phải lên branch mới/remote trước khi triển khai. Dirty/diverged, push lỗi hoặc gate thiếu thì lưu checkpoint và xử lý đúng nguyên nhân; không force-push, xóa thay đổi người dùng hoặc mở phần khác để vượt chặn. Chỉ dẫn chiếu GIT-01–08, không tạo quy trình Git cạnh tranh trong từng role. Commit/push không đồng nghĩa merge main hay deploy.
