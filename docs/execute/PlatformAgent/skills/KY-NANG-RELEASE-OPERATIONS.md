# Kỹ năng Platform — build, release và vận hành có bằng chứng

Nguồn: [deliver.yaml](../../../../-old/references/Btalk-skills-2026-10-07/deliver.yaml), [integration.yaml](../../../../-old/references/Btalk-skills-2026-10-07/integration.yaml), phần execution/checkpoint/artifact của [pm.yaml](../../../../-old/references/Btalk-skills-2026-10-07/pm.yaml). Đọc [nền tảng chung](../../../plan/architect/skills/ENGINEERING-BASELINE.html). Deliver/Integration chuyển vào Platform phối hợp QC; không mặc định dùng cloud hay cấu trúc container của Btalk.

- ☐ Not done — **BT-PLAT-01:** Ghi toolchain/dependency version, lệnh build/lint/type/test/start/health thật, môi trường và artifact; pipeline tái tạo được, config/secret tách đúng phạm vi. Xác minh capability/tool hiện có trước khi dùng; không giả tool MCP hoặc lệnh YAML chạy được.
- ☐ Not done — **BT-PLAT-02:** Kiểm startup/process supervision/graceful shutdown, proxy/routing, stream/SSE buffering, timeout/reconnect và health theo stack thực tế. QC kiểm hành trình người dùng; endpoint health trả 200 không đủ chứng minh ứng dụng hoạt động đúng.
- ☐ Not done — **BT-PLAT-03:** Release có artifact/version, notes, migration của Data, kế hoạch deploy/rollback/restore và go/no-go đúng cổng. Tag/push/deploy theo thẩm quyền đã giao; không tạo bước xin lại xác nhận khi hành động đã được cho phép. Sau deploy kiểm bản artifact, smoke, dữ liệu, telemetry/alert và ngưỡng recovery.
- ☐ Not done — **BT-PLAT-04:** Evidence dùng kho bền vững phù hợp, gắn commit/env/time và chính sách retention; giữ finding mở và nguồn cần tái hiện. Memory store/TTL 180 phút hay xóa sau 7/90 ngày trong nguồn không mặc định áp dụng. Checkpoint, retry budget và artifact archive theo [chu trình](../../../../framework/CHU-TRINH-XAY-DUNG.html).
- ☐ Not done — **BT-PLAT-05:** Đo backup/restore/rollback và RPO/RTO cùng Data, load/failure/SLO theo [SaaS readiness](../../../plan/architect/skills/SAAS-PRODUCTION-READINESS.html). Worker limit/autoscaling/signal signature trong YAML chỉ được dùng khi có runtime triển khai và phép thử, không phải cơ chế tự xuất hiện từ cấu hình.

**Bằng chứng bàn giao:** build/pipeline logs, artifact, release/migration plan, smoke/restore/rollback/monitoring results và checkpoint. Nguồn nhắc DEPLOY-01–06 nhưng chưa có định nghĩa chi tiết; các task thực tế phải có lệnh và acceptance riêng.

## Git trước implementation và commit theo phần

Platform hoặc owner Git thực thi [GIT-01–08](../../../../framework/CHU-TRINH-XAY-DUNG.html#7-git-checkpoint-va-thuc-thi-cuon-chieu): kiểm repo/working tree/upstream → fetch/so sánh → fast-forward đúng base khi an toàn → nhận plan đã recheck → branch mới → commit/push baseline và xác minh remote. Không tự stage thay đổi người dùng, stash/reset/clean/rebase khi dirty/diverged, hoặc force-push để xử lý lỗi.

Sau mỗi phần được kiểm chứng, kiểm staged diff đúng owner, commit checkpoint và push theo contract; ghi local/remote SHA cùng kết quả xác minh. Push lỗi giữ commit cục bộ và blocker, không báo đã lên remote hoặc mở phần tiếp theo khi push là điều kiện chuyển phần. Architect giữ WIP implementation = 1 và quyết định task tiếp theo theo gate/evidence; Git checkpoint không cấp quyền merge main hoặc production release.
