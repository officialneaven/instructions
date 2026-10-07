# SaaS — khoảng thiếu và cổng sẵn sàng vận hành

**Đánh giá ngày 2026-10-07 (Asia/Saigon):** bộ instruction đã có phân công, đặc tả chung, TODO, bàn giao và kiểm chứng theo vòng. Đây là mức **thiết kế quy trình**; chưa có sản phẩm, tenant, pipeline hay kiểm thử vận hành để kết luận “rất gần SaaS production”. Bảng trạng thái vẫn 0 vòng, các yêu cầu dưới đây chưa có bằng chứng thực thi.

Checklist này là phần đánh giá/bổ sung kỹ thuật của bộ instruction, dùng khi dự án là SaaS. Không phải tiêu chuẩn nội bộ hoặc chứng nhận của OpenAI/Anthropic; không gán phần trăm hoàn thiện khi chưa có rubric và sản phẩm để đo.

## 1. Đối chiếu với OpenAI và Anthropic

OpenAI khuyến nghị quản lý secret, tách staging/production và chuẩn bị khả năng chịu tải khi đưa ứng dụng dùng API vào production. Đây là các yêu cầu cần chuyển thành cấu hình và kiểm thử thực tế. [OpenAI Production best practices](https://developers.openai.com/api/docs/guides/production-best-practices).

Về Agent/AI, OpenAI nhấn mạnh bộ dữ liệu đại diện, tiêu chí đo và đánh giá liên tục; Anthropic kết hợp eval tự động với giám sát production, phản hồi người dùng và review của con người. Vì vậy, các mốc 5/2/10 của bộ này là chính sách làm việc, cần đi cùng độ phủ và bằng chứng; không tự trở thành thước đo chất lượng. [OpenAI Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices), [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents).

Claude Opus 5.5 là model cho công việc coding bằng Agent và tri thức kéo dài, đã được xác minh tại tài liệu chính thức. Việc chọn model này không phải bằng chứng rằng một SaaS đã đáp ứng các cổng dưới đây. [Claude Opus 5.5](https://platform.claude.com/docs/en/models/opus-5-5/overview).

## 2. Checklist còn cần thực hiện

`☐ Not done` là chưa có bằng chứng đạt. Chỉ đổi `☑ Done` cho tính năng/phiên bản cụ thể khi có kết quả kiểm chứng; mục không áp dụng phải được BA/Architect ghi rõ lý do và phạm vi, không tự đổi thành Done.

| TODO | Owner điều phối; triển khai / kiểm chứng | Đặc tả và bằng chứng tối thiểu |
|---|---|---|
| ☐ Not done — **SAAS-01: sản phẩm và trải nghiệm** | BA; FE / QC, Product Design khi cần | Chốt người dùng, tổ chức/tenant, luồng chính, onboarding, trạng thái loading/empty/error, thiết bị và khả năng truy cập áp dụng; có tiêu chí nghiệm thu và kiểm thử hành trình thật. |
| ☐ Not done — **SAAS-02: tenant isolation** | Architect; Data, BE, FE, Platform / Security, QC | Chốt mô hình tenant; phân tách ở DB, API, socket, cache, file và background job. Kiểm thử tài khoản tenant A đọc/sửa/xóa dữ liệu tenant B bị từ chối; kết quả vẫn đúng sau reconnect/retry. |
| ☐ Not done — **SAAS-03: danh tính và quyền** | BA; BE, FE, Data / Security, QC | Định nghĩa đăng nhập, mời thành viên, đổi quyền, reset/revoke session, vô hiệu hóa/xóa tài khoản theo phạm vi. Kiểm quyền tại server cho tài nguyên/hành động; có ma trận vai trò và kiểm thử quyền bị thu hồi. |
| ☐ Not done — **SAAS-04: bảo mật từ thiết kế** | Security; BE, Data, FE, Platform / reviewer Security độc lập, QC | Threat model; quản lý secret, đầu vào/đầu ra, session, dependency và quyền tool. Kiểm tra phù hợp từng thay đổi; ghi finding, mức ảnh hưởng và cách xác minh sửa. Không đưa secret vào repo, HTML trạng thái hoặc log. |
| ☐ Not done — **SAAS-05: dữ liệu và phục hồi** | Data; BE, Platform / QC, Security | Schema/constraint/transaction và concurrency; migration có phương án phục hồi/tương thích; backup và restore drill. Data sở hữu migration logic/tính đúng dữ liệu, Platform vận hành backup/restore. Chốt RPO/RTO rồi đo bằng lần phục hồi thật, kiểm tra dữ liệu và tenant sau phục hồi. |
| ☐ Not done — **SAAS-06: hợp đồng và lỗi tích hợp** | BE; Data, FE, Platform / QC, Security | API/socket có phiên bản và lỗi; timeout, retry/backoff, idempotency, duplicate/out-of-order event, queue/dead-letter và reconnect khi áp dụng. Kiểm thử lỗi một phần và các cơ chế continue/zombie/reopen bằng trạng thái cụ thể. |
| ☐ Not done — **SAAS-07: billing và entitlement** | BA; BE, Data, FE / Security, QC | Nếu thu phí: gói/trial/quota, gia hạn/hủy/thất bại/hoàn tiền theo sản phẩm; đồng bộ quyền sử dụng. Xác minh webhook, chống xử lý lặp và đối soát; kiểm thử với môi trường thử của nhà cung cấp trước khi chạy thật. |
| ☐ Not done — **SAAS-08: CI/CD và release** | Platform; BE, FE, Data / QC, Security; Architect chốt go/no-go | Repo/branch/review, build/lint/type/test phù hợp stack, tách môi trường/cấu hình/secret, staging và smoke test; kế hoạch migration/deploy/rollback, owner go/no-go. Có bản build, commit và log pipeline tái tạo được. |
| ☐ Not done — **SAAS-09: hiệu năng và vận hành** | Platform; BE, Data, FE / QC, Security | Chốt SLO cùng Architect, tải/concurrency, độ trễ, lỗi, quota và chi phí theo sản phẩm. Có load/soak/failure test, logs/metrics/traces, alert, runbook và người xử lý sự cố; kiểm tra cảnh báo và đường phục hồi. |
| ☐ Not done — **SAAS-10: vòng đời dữ liệu** | BA; Data, BE, Platform / Security, QC | Phân loại dữ liệu/PII/secret; chốt quyền truy cập, retention, export/delete, audit và redaction theo thị trường/hợp đồng. Lưu kết quả xử lý cần thiết vào DB theo chính sách đã chốt; không đồng nhất “lưu mọi output” với lưu vô hạn dữ liệu nhạy cảm. |
| ☐ Not done — **SAAS-11: evals cho AI/Agent** | Architect; BA, BE, AI Evals khi áp dụng / QC, Security; Platform đo vận hành | Nếu dùng AI trong sản phẩm: dữ liệu đại diện và tình huống biên, chuẩn kết quả/metric, baseline theo model/prompt/tool, hallucination, prompt injection, quyền tool, latency/cost và fallback/escalation. Đánh giá lại khi thay đổi; lưu trace và review con người khi cần. Với Agent xây code, kết quả vẫn phải qua kiểm thử sản phẩm. |

Tenant isolation là một yêu cầu riêng của SaaS, cần kiểm chứng bên ngoài đăng nhập đơn thuần. [AWS SaaS Lens — Tenant Isolation](https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/tenant-isolation.html). Các kiểm tra bảo mật cần chọn mức và yêu cầu áp dụng theo rủi ro sản phẩm; dùng chuẩn xác minh cụ thể thay cho chỉ nhãn “Security PASS”. [OWASP ASVS](https://owasp.org/projects/asvs).

## 3. Làm rõ Security và key khi áp dụng SaaS

Quy trình gốc giữ cách tạm hoãn Security trong giai đoạn phát triển, kiểm thử ở bước cuối và công bố `DEFERRED`. **Đối với SaaS, phần này cần mở rộng:** kiểm soát danh tính, phân quyền, tenant isolation, secret và bảo vệ dữ liệu được thiết kế/kiểm tra ngay từ đầu. Có thể để lần kiểm thử xâm nhập tổng hợp ở cổng cuối; không hoãn toàn bộ bảo mật đến sau khi tính năng hoàn thành.

Tín hiệu `green_bug_free` của một phạm vi tính năng không tự cho phép chạy production. Release SaaS không được PASS khi những kiểm tra bảo mật bắt buộc chưa chạy hoặc còn finding chặn. “Toàn bộ key” trên bảng trạng thái là key định danh/dữ liệu cần theo dõi; credential/secret phải nằm trong kho secret, bảng chỉ dẫn chiếu vị trí/trạng thái quản lý.

## 4. Ba cổng cần có bằng chứng

Các cổng dùng cùng định nghĩa tại [chu trình xây dựng](../../../../framework/CHU-TRINH-XAY-DUNG.html); checklist này bổ sung bằng chứng đặc thù SaaS:

1. **G1 — Đặc tả sẵn sàng:** BAData và Architect chốt mọi SAAS-ID áp dụng, owner, test và ngưỡng; Security/Platform/QC review thiết kế. Phần chưa chốt không được dùng làm nền cho triển khai phụ thuộc.
2. **G2 — Tính năng/staging đạt:** giữ các mốc 5/5/2/2/2/10, có kiểm thử chức năng, quyền/tenant và hồi quy; bằng chứng còn hiệu lực cho commit/schema/cấu hình đang xét.
3. **G3 — Production được phép phát hành:** các mục áp dụng đã có bằng chứng đạt; Security bắt buộc PASS, QC xác nhận release candidate, Platform có staging smoke/load đạt ngưỡng, migration và restore/rollback có bằng chứng, monitoring/alert/runbook sẵn dùng. Architect chốt go/no-go và ghi phần không áp dụng có lý do; không vượt kiểm tra bắt buộc thiếu hoặc FAIL.

Sau phát hành, Platform chạy smoke/theo dõi trong cửa sổ đã chốt; QC, Data và Security xác minh phần liên quan. Chỉ đóng chu trình khi checkpoint đạt; finding mới kích hoạt sửa/rollback theo ngưỡng, trở thành regression và cập nhật runbook.

Mỗi cổng ghi commit, phiên bản schema/cấu hình/model khi áp dụng, lệnh/môi trường kiểm thử, kết quả, artifact, findings và người xác nhận. Chuỗi kiểm tra phải đổi góc nhìn và bổ sung tình huống thực tế; lặp cùng một kiểm tra 10 lần không chứng minh độ phủ.

## 5. Áp dụng vào từng Agent

Architect điều phối các SAAS-ID và giao một owner cho mỗi task; BAData chuyển chúng thành đặc tả. Data/BE/FE triển khai phần liên quan; Security review/kiểm chứng bảo mật, Platform sở hữu môi trường và vận hành, QC Automation thiết kế test từ đầu rồi đối chiếu bằng chứng độc lập. Dùng file này làm nguồn chung xuyên từng chu trình, không chép thành tám checklist độc lập dễ lệch phiên bản.

Việc bổ sung file này hoàn thiện lớp yêu cầu production của **tài liệu**. Trạng thái triển khai vẫn `☐ Not done` cho đến khi có dự án và bằng chứng thật; chưa có căn cứ so sánh sản phẩm với chất lượng hoặc quy trình nội bộ OpenAI/Anthropic.
