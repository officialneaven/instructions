# LAP-10X — chu trình 8 Agent và skills Btalk

**Ngày:** 2026-10-07, Asia/Saigon. **Ref:** người dùng chấp nhận bổ sung Security, Platform và nâng QC thành QA/QC Automation trong mỗi chu trình; kiểm tra `D:\Work\RnD\Btalk\skills` để bổ sung skills; giữ nội dung, tránh trùng, đẩy GitHub đã được cho phép.

**Phạm vi:** bộ instruction và kiểm chứng tài liệu. Chưa triển khai/kiểm thử sản phẩm SaaS; không cấp `green_bug_free` hoặc phê duyệt production cho dự án giả định.

## Vòng 1 — Kiểm kê và nguồn

- **Làm:** đọc quy trình, mục lục, status, readiness và các guides; xác nhận baseline GitHub `9544c6c`.
- **Gap:** chỉ có 6 vai trò và readiness chưa có owner Security/Platform; chu trình chưa rõ sau phát hành.
- **Sửa:** giao việc theo file cho hai Agent biên tập và một reviewer đọc độc lập; chốt 8 vai trò, giữ QC làm QA/QC Automation.
- **Còn:** viết chu trình/role guides và kiểm bảo toàn.

## Vòng 2 — Bảo toàn yêu cầu

- **Làm:** đối chiếu baseline và danh sách kiểm của reviewer.
- **Gap:** thay vai trò có thể mất số vòng hoặc các việc BA từng gánh.
- **Sửa:** giữ 5/5/2/2/2/10, đường dẫn round/final/ảnh, HTML status, deep web/repo search, validation gốc, continue/zombie/reopen-update, DB→API/socket→FE, A–E và Security cuối/DEFERRED có phạm vi. Chuyển git/build/deploy sang Platform, schema/import/export sang Data, endpoint sang BE, BA giữ acceptance.
- **Còn:** kiểm vai trò mới xuyên giai đoạn và cùng một nguồn yêu cầu.

## Vòng 3 — Owner và thư mục

- **Làm:** thêm SecurityAgent/PlatformAgent cùng skills; sửa hướng dẫn 8 vai trò, root/docs README và dashboard.
- **Gap:** có thể coi hồ sơ được tạo là đã thực thi hoặc quota mới thay vòng cũ.
- **Sửa:** dashboard toàn bộ Not done; vai trò mới theo cổng/rủi ro, không thêm quota; phân biệt Data correctness/Platform operation, dev self-test/reviewer độc lập.
- **Còn:** kiểm contract, gating và các link mới.

## Vòng 4 — Chu trình và cổng

- **Làm:** định nghĩa 6 giai đoạn yêu cầu → thiết kế → luồng tích hợp thật → staging → release → sau deploy; mỗi giai đoạn có owner/reviewer/evidence.
- **Gap:** bảng cổng theo vai trò lặp lại nội dung ownership; thông tin readiness vẫn thiếu hai owner mới.
- **Sửa:** hợp nhất định nghĩa lifecycle thành một nguồn; readiness giữ đủ 11 nhóm và gắn 8 vai trò. Phân biệt G1/G2/G3, feature green và release; cổng bắt buộc thiếu/FAIL không được vượt.
- **Còn:** bổ sung checkpoint/retry và traceability rõ hơn.

## Vòng 5 — Hợp đồng và tiếp tục công việc

- **Làm:** rà soát task ID/input/output/acceptance, API/schema và file ownership.
- **Gap:** chưa có trường checkpoint để resume, giới hạn thử lại và mapping tới triển khai cụ thể.
- **Sửa:** thêm REQ→TASK→file/commit→TEST→evidence→gate; checkpoint lưu Git/file chưa commit/blocker/bước tiếp; hai lần cùng lỗi/cùng cách làm thì đổi phương án hoặc chuyển owner. Giữ số vòng bắt buộc. AGENTS/CLAUDE dẫn cùng nguồn.
- **Còn:** bổ sung kỹ năng từ nguồn Btalk theo yêu cầu tiếp theo.

## Vòng 6 — Rà soát Btalk

- **Làm:** đọc 10 YAML, tách nguyên tắc dùng chung khỏi codebase/roadmap/tooling Btalk.
- **Gap:** mã CHECK/ARCH/DEPLOY/VIS nhắc nhưng thiếu định nghĩa; autoscaling/signature chỉ khai báo; fallback build thiếu bằng chứng visual, broad auto-approve và skip stage không phù hợp nguồn hiện hành.
- **Sửa:** tạo 8 kỹ năng theo vai trò + 1 nền tảng chung, ghi source/giới hạn. Gắn PM/Reviewer vào Architect, Integration/Vision vào QC+Platform, Deliver vào Platform. Chi tiết trong [review Btalk](2026-10-07-BTALK-SKILLS-REVIEW.html).
- **Còn:** bảo toàn nguồn, kiểm đồng bộ và hiển thị.

## Vòng 7 — Archive và mapping

- **Làm:** sao chép 10 YAML nguyên byte vào archive, giữ nguyên file ổ D và ghi manifest/mapping.
- **Gap:** README BE/Data/Security/Platform nói chưa có tài liệu nền; audit guide cũ dùng folder/điều kiện dừng khác canonical.
- **Sửa:** cập nhật 8 skills indexes và nguồn chung; làm rõ audit template là artifact, canonical roundXX và 10 vòng vẫn áp dụng. Checker kiểm thêm checksum và adaptation mapping, không đổi manifest 49 nguồn ban đầu.
- **Bằng chứng:** 10/10 source ngoài repo không đổi SHA-256.
- **Còn:** kiểm tự động, visual và chốt publication.

## Vòng 8 — Kiểm đồng bộ và tình huống lỗi

- **Làm:** chạy checker và compile hai script; thử bản sạch, HTML lỗi thời, CSS lỗi thời, link hỏng, archive bị sửa và bản đã phục hồi trong fixture tạm.
- **Gap:** lần copy fixture đầu bỏ nhầm ảnh QA lịch sử vì dùng ignore chung; checker phát hiện 5 archive thiếu. Checker ban đầu chỉ so body, chưa bắt CSS lỗi thời.
- **Sửa:** giữ đầy đủ archive trong fixture, chỉ bỏ QA tạm của scripts; thêm so CSS hiện hành. Không sửa nguồn/archive thật để thử lỗi.
- **Bằng chứng:** 52 cặp Markdown/HTML, 240 local links, 8 skills, 59 checksum, 13 mapping nguồn cũ và 25 mapping kỹ năng Btalk, 0 lỗi. Cả 6 tình huống fixture trả đúng kết quả mong đợi; compile PASS. Kết quả chi tiết lưu local tại `scripts/.qa-cycle-skills/checker-results.json`.
- **Còn:** kiểm hiển thị toàn bộ và chốt bản trên GitHub.

## Vòng 9 — Hiển thị và đối chiếu cuối

- **Làm:** dùng Playwright + Edge headless kiểm HTML tại 390/768/1440px; xem ảnh chu trình desktop và kỹ năng QC mobile, rà soát source/quota/status/owner.
- **Gap:** đường dẫn trong skill QC tràn 1px; chuỗi Entity không ngắt trong mẫu BA cũ tràn ngang mobile.
- **Sửa:** renderer cho code và từ dài xuống dòng, giữ bảng cuộn trong khung; render lại toàn bộ hiện hành, không render archive. Đồng bộ readiness đủ 8 owner và bỏ bảng cổng lặp trong chu trình.
- **Bằng chứng:** 52 trang × 3 viewport = 156 lượt, 0 lỗi runtime/console và 0 tràn ngang; glyph ☐/☑, nội dung và bảng hiển thị đọc được. Evidence QA local tại `scripts/.qa-cycle-skills/visual-results.json` và ảnh cùng thư mục, không stage cache/QA tạm.
- **Còn:** kiểm Git index và xác nhận remote commit cuối.

## Vòng 10 — Xuất bản và bàn giao

- **Bản nền:** commit `77bfbd8` đã được merge lên remote `main` tại `685398d`; đọc GitHub refs và fast-forward local main, giữ các thay đổi được xuất bản.
- **Làm:** đối chiếu lần cuối toàn bộ phạm vi và chuẩn bị commit bổ sung readiness/checkpoint/skills Btalk.
- **Gap:** publication và các byte trong Git index phải được xác nhận riêng sau staging/push; kiểm tài liệu không tự chứng minh repo remote đã cập nhật.
- **Bằng chứng staging:** 94 tệp; 59/59 SHA-256 archive khớp cả trong Git index, 10/10 nguồn ổ D không đổi; whitespace hiện hành PASS, không stage cache/QA tạm.
- **Xuất bản:** commit nội dung `f84740f887aef996b0e7f3dce8be1afe17a620f2` đã push lên `main`; `git ls-remote origin refs/heads/main` xác nhận cùng SHA. Working tree sạch và checker PASS sau push. Bản ghi xác nhận này được đồng bộ/push trong commit tiếp theo.
- **Còn:** 0 hole/gap mở trong phạm vi tài liệu; cổng production sản phẩm không áp dụng.

## Trạng thái bàn giao

- ☑ Done — Chu trình 8 Agent, 6 giai đoạn, owner/reviewer/evidence; giữ đủ yêu cầu và số vòng gốc.
- ☑ Done — Task contract, traceability, file ownership, checkpoint/resume và retry có giới hạn.
- ☑ Done — 8 kỹ năng theo vai trò + 1 nền tảng chung, có nguồn và giới hạn áp dụng.
- ☑ Done — Bảo toàn 49 nguồn gốc và 10 YAML Btalk; tài liệu/render/links và visual đạt trong phạm vi đã kiểm.
- ☑ Done — Xác nhận commit bổ sung trên GitHub `main`, có SHA remote trùng bản nội dung.

Các trạng thái Done này chỉ nghiệm thu bộ tài liệu. TODO triển khai/kiểm thử SaaS vẫn Not done; release application và checkpoint production không áp dụng trong tác vụ này.
