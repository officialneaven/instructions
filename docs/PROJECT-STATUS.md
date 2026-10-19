# Bảng trạng thái dự án — mẫu khởi tạo

**Dự án / tính năng / phiên bản / chu trình:** chưa khởi tạo. Architect cập nhật file này từ báo cáo có bằng chứng của 8 Agent rồi render lại HTML; dùng [chu trình xây dựng chung](../framework/CHU-TRINH-XAY-DUNG.html).

| Agent | Trạng thái | Vòng / cổng hoàn thành | Nguồn báo cáo |
|---|---|---|---|
| Architect | ☐ Not done | 0 / 5 | `docs/plan/architect/roundXX.md` |
| BA + Data Engineers | ☐ Not done | 0 / 5 | `docs/plan/BAData/roundXX.md` |
| Data | ☐ Not done | 0 / 2 | `docs/execute/DataAgent/roundXX.md` |
| BE | ☐ Not done | 0 / 2 | `docs/execute/BEAgent/roundXX.md` |
| FE | ☐ Not done | 0 / 2 | `docs/execute/FEAgent/roundXX.md` |
| QC | ☐ Not done | 0 / 10 | `docs/execute/QCAgent/roundXX.md` |
| Security | ☐ Not done | Chưa xác minh cổng của phạm vi/rủi ro | `docs/execute/SecurityAgent/roundXX.md` |
| Platform | ☐ Not done | Chưa xác minh cổng môi trường/release/vận hành | `docs/execute/PlatformAgent/roundXX.md` |

## Thông tin cần cập nhật

- Git preflight: repo/base/branch/upstream/remote, trạng thái working tree, fetch/ahead-behind và fast-forward hoặc lý do không cần pull: chưa khởi tạo.
- Plan baseline: path/version, recheck bổ sung và reviewer/findings, branch mới, plan commit/push và remote SHA đã xác minh: chưa khởi tạo.
- Cuốn chiếu: thứ tự phần việc, phần/TASK-ID triển khai duy nhất, owner, acceptance/checks, phần đã commit và phần tiếp theo: chưa khởi tạo. Không mở phần sau khi checkpoint phần trước chưa đạt [GIT-06](../framework/CHU-TRINH-XAY-DUNG.html#7-git-checkpoint-va-thuc-thi-cuon-chieu).
- Checkpoint Git: commit mỗi phần, staged/uncommitted, push/remote result, blocker và next action: chưa khởi tạo. Bảng này là mẫu dự án, không lấy commit của task sửa instruction để giả dữ liệu sản phẩm.
- Tính năng hiện tại, các mã yêu cầu, Agent phụ trách, lịch và phụ thuộc: chưa khởi tạo.
- Key/định danh và nội dung dự án cần lưu: chưa có dữ liệu; bổ sung đầy đủ và dẫn nguồn khi dự án bắt đầu.
- Công việc đã làm, TODO và bằng chứng: chưa có báo cáo thực thi.
- Lỗi mở, bên sửa và kết quả kiểm tra lại: chưa kiểm thử.
- QA/QC Automation: chưa thiết kế/chạy kiểm thử, chưa có log CI hoặc bằng chứng kiểm chứng độc lập/hồi quy; nhóm A–E và 10 vòng QC chưa thực hiện.
- `green_bug_free` của tính năng: chưa phát; không phải phê duyệt release.
- Phê duyệt release: ☐ Not done; chưa có người xác nhận, artifact, môi trường, bằng chứng staging, migration/rollback hoặc go/no-go.
- Security: ☐ Not done; chưa chốt phạm vi/rủi ro, kiểm soát và kiểm tra bắt buộc cho chu trình. Mục bắt buộc chưa chạy không được PASS; chỉ ghi `DEFERRED` cho phần được phép hoãn có lý do và kế hoạch, không hoãn toàn bộ bảo mật.
- Platform: ☐ Not done; chưa có môi trường/pipeline, log build/deploy, backup/restore, giám sát/cảnh báo hoặc bằng chứng vận hành.
- Sau triển khai: ☐ Not done; chưa có smoke/regression, kiểm tra bảo mật, dữ liệu và telemetry trên phiên bản/môi trường đích; Platform, QC và Security bổ sung bằng chứng tương ứng khi thực hiện.
- Product Design: chưa xác định có áp dụng; nếu cần, BA/FE chốt bài toán và bằng chứng trải nghiệm. AI Evals: chưa xác định có áp dụng; nếu sản phẩm dùng AI/Agent, chốt dữ liệu, metric/ngưỡng và bằng chứng đánh giá. Không tự ghi Done cho phần chưa xác định hoặc không áp dụng.
- Với SaaS: các cổng trong [SaaS readiness](plan/architect/skills/SAAS-PRODUCTION-READINESS.html) chưa có bằng chứng; không hoãn kiểm soát quyền/tenant/secret, chưa cho phép phát hành production.

`☑ Done` chỉ dùng khi đủ kết quả và bằng chứng cho phạm vi/cổng tương ứng. Security và Platform không có số vòng tối thiểu mới; mốc `5/5/2/2/2/10` của 6 vai trò gốc giữ nguyên. Chi tiết "ai triển khai, ai kiểm chứng, bằng chứng nào cho từng cổng" xem [sáu giai đoạn trong chu trình](../framework/CHU-TRINH-XAY-DUNG.html#3-sau-giai-oan-trong-moi-chu-trinh). Bảng phản ánh phiên bản/tính năng/chu trình hiện hành; chuyển chu trình hoặc tính năng phải giữ snapshot và liên kết lịch sử trong báo cáo Architect.
