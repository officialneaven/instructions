# Kỹ năng FE — giao diện khớp contract và trạng thái

Nguồn: `standards.frontend` trong [fe-dev.yaml](../../../../-old/references/Btalk-skills-2026-10-07/fe-dev.yaml), visual checks của [vision.yaml](../../../../-old/references/Btalk-skills-2026-10-07/vision.yaml). Đọc [nền tảng chung](../../../plan/architect/skills/ENGINEERING-BASELINE.html); giữ các skills thiết kế hiện có cho bố cục/thứ bậc thông tin.

- ☐ Not done — **BT-FE-01:** Dùng contract BE/BAData và một lớp API/client chuẩn; chốt tên/kiểu/đơn vị trường, auth/tenant, lỗi và reconnect. Giữ dữ liệu từ BE đã xử lý/lưu DB, không gọi nguồn ngoài hoặc truy cập DB để lách hợp đồng. **FE chỉ đọc để hiển thị** — cấm tính toán nghiệp vụ ở FE, mọi tính toán thuộc về BE ([BT-BE-05](../../BEAgent/skills/KY-NANG-BACKEND-CONTRACT.html)).
- ☐ Not done — **BT-FE-02:** Nếu dùng React: component thuần, hooks đúng quy tắc, không mutate props, key ổn định, effect/subscription cleanup và trạng thái null rõ. Chỉ memoize/lazy load/chia bundle khi có nhu cầu hoặc phép đo; không buộc mọi stack dùng React/function component.
- ☐ Not done — **BT-FE-03:** Dùng semantic HTML, nhãn/tên truy cập, keyboard/focus và CSS tokens theo design system; kiểm mobile/tablet/desktop. Thể hiện loading/empty/error/permission/reconnect, tránh trạng thái mâu thuẫn và escape/sanitize theo ngữ cảnh nội dung.
- ☐ Not done — **BT-FE-04:** Chạy lint/type/build phù hợp rồi kiểm hành trình thật với BE; cung cấp trang/trạng thái thay đổi và screenshot baseline nếu có cho QC. Loại debug log không cần ở production, vẫn giữ báo lỗi có cấu trúc và đã redact. Build PASS không tự xác nhận visual/a11y.

**Bằng chứng bàn giao:** contract version, commit/build, hành trình, trang/trạng thái và ảnh tham chiếu. Không có baseline/wireframe thì lập căn cứ acceptance cùng BA, không tự bỏ audit visual. Giữ 2 vòng FE; QC xác minh độc lập bằng [kỹ năng tích hợp/visual](../../QCAgent/skills/KY-NANG-KIEM-THU-TICH-HOP-VISUAL.html).
