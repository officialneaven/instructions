# Rà soát Btalk skills và tích hợp vào 8 Agent

**Nguồn:** `D:\Work\RnD\Btalk\skills`, đọc 10 file YAML ngày 2026-10-07. Người dùng yêu cầu kiểm tra và bổ sung phần hữu ích thành skills từng Agent. Bản gốc ở ổ D được giữ nguyên; bản tham chiếu nguyên byte tại `-old/references/Btalk-skills-2026-10-07/`, có [manifest SHA-256 và mapping](../../-old/btalk-skills-manifest.json).

## Nội dung hữu ích đã áp dụng

| Nguồn | Vai trò nhận | Phần chuyển thành kỹ năng |
|---|---|---|
| `pm.yaml`, `reviewer.yaml`, `import_roov12b.yaml` | Architect | Onboarding, hợp đồng giao việc, checkpoint, routing theo finding, review kiến trúc và quyết định có bằng chứng. |
| `ba.yaml`, BA standards trong `qc.yaml` | BA | Goal/Constraints/Output/Failure, task nguyên tử, đường dẫn/owner, reuse/dependency/risk, acceptance và API contract. |
| Dữ liệu trong `ba.yaml`, `be-dev.yaml`, `qc.yaml` | Data | Dictionary/kiểu/đơn vị, schema/constraint/index, migration, tính toàn vẹn và dữ liệu xuyên DB→API→FE. Nguồn không có Data Agent riêng. |
| `be-dev.yaml`, `integration.yaml` | BE | Contract, async/cleanup/log, truy vấn tham số, timeout/rate/idempotency, xử lý→lưu→phục vụ và runtime verification. |
| `fe-dev.yaml`, `vision.yaml` | FE | Component/state/API client, React khi áp dụng, semantic/a11y, responsive và bàn giao visual. |
| `qc.yaml`, `integration.yaml`, `vision.yaml` | QC Automation | Integration fail fast, contract/runtime/console/network, responsive visual, regression và evidence độc lập. |
| Security standards trong `qc.yaml`, `be-dev.yaml`, `fe-dev.yaml` | Security | Secret, injection/queries, input-to-command, resource/CORS; mở rộng bằng tenant/auth/data của SaaS hiện hành. |
| `deliver.yaml`, `integration.yaml`, `pm.yaml` | Platform | Build/start/health, artifact/release/migration/rollback, checkpoint, retention và xác minh sau deploy. |

Có **8 tài liệu kỹ năng theo vai trò** và [1 nền tảng kỹ thuật chung](../plan/architect/skills/ENGINEERING-BASELINE.html). README skills của từng Agent dẫn đúng tài liệu. PM/Reviewer gắn vào Architect; Integration/Vision vào QC phối hợp Platform; Deliver vào Platform. Giữ 8 vai trò cốt lõi, không tạo thêm vai trò chỉ vì tên mode khác.

## Những phần cần chỉnh khi tái sử dụng

| Phát hiện trong nguồn | Cách xử lý ở bản hiện hành |
|---|---|
| Có schema/ports/package/hằng số trading, roadmap và trạng thái DONE/FULL PASS riêng Btalk. | Giữ nguyên trong archive để truy vết; chỉ rút nguyên tắc chung. Không đưa trạng thái hoặc kết quả Btalk sang dự án mới. |
| Import tham chiếu CHECK-01–08, ARCH-01–06, DEPLOY-01–06; Vision nhắc VIS-05 nhưng file chỉ định nghĩa VIS-01–04. | Viết phép kiểm cụ thể trong skills mới, yêu cầu lệnh/expected/actual/evidence. Không tuyên bố các mã thiếu định nghĩa đã được thực hiện. |
| YAML khai báo 8–80 workers, autoscaling, cân bằng tải, signature và artifact memory/TTL. | Đây là cấu hình/ý tưởng, không có runtime kèm thư mục để chứng minh cơ chế hoạt động. Chỉ áp dụng khi có triển khai và phép thử. |
| Auto-approve toàn bộ, wildcard command, fileRegex rộng; dựa vào prose để giữ ranh giới vai trò. | Task/file ownership và quyền tool thực tế theo chu trình/ủy quyền. Không tự bật quyền từ tài liệu nguồn. |
| Skip nhiều stage theo số dòng; retry/timeouts có ngưỡng khác nhau và tự hỏi người dùng khi gặp lỗi lặp. | Chọn độ sâu theo tác động/rủi ro, giữ cổng bắt buộc và 5/5/2/2/2/10. Dùng retry/checkpoint chung; Architect xử lý trong thẩm quyền trước. |
| Fallback source review/build khi không kiểm được browser; QC “trusts Vision output”. | Ghi giới hạn/Not done cho phép thử chưa chạy; build/source/ảnh không thay bằng chứng hành vi và đối chiếu độc lập đúng phiên bản. |
| Lệnh/tool names, cấu trúc Roo, React/Python/cloud và quy tắc như UPSERT/memoization mang tính cụ thể. | Chọn theo stack/capability/semantics thực tế, không coi là quy tắc chung bắt buộc cho mọi SaaS. |

## Gắn vào chu trình

1. **Yêu cầu/thiết kế:** Architect/BA đọc phần điều phối/contract; Data/BE/FE khóa hợp đồng; Security và Platform review; QC lập test từ acceptance.
2. **Tích hợp/staging:** các Agent dùng kỹ năng triển khai đúng lớp; QC kiểm runtime/visual/hồi quy độc lập, Security kiểm chứng finding và Platform chạy pipeline.
3. **Release/sau deploy:** Platform áp dụng release/operations; Data xác minh dữ liệu; QC/Security kiểm phần liên quan; Architect chốt cổng và checkpoint bằng nguồn chung.

Chi tiết cổng, ownership, checkpoint và retry nằm một lần trong [chu trình xây dựng](../../framework/CHU-TRINH-XAY-DUNG.html). Skills bổ sung phép thực hiện/kiểm chứng, không thay đặc tả BAData hay tự trở thành package SKILL.md có thể cài vào Codex/Claude.

**Trạng thái:** đã đọc và chuyển phần dùng chung thành tài liệu tham chiếu. Các checklist SaaS và kỹ năng thực thi vẫn `☐ Not done` cho đến khi có dự án/phiên bản và bằng chứng thật. Kết quả kiểm tài liệu ghi trong [log 10X](2026-10-07-CHU-TRINH-8-AGENT-LAP-10X.html).
