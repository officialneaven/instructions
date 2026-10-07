# Bảng trạng thái dự án — mẫu khởi tạo

**Dự án / tính năng / phiên bản:** chưa khởi tạo. Architect cập nhật file này từ báo cáo có bằng chứng của các Agent rồi render lại HTML.

| Agent | Trạng thái | Vòng hoàn thành | Nguồn báo cáo |
|---|---|---|---|
| Architect | ☐ Not done | 0 / 5 | `docs/plan/architect/roundXX.md` |
| BA + Data Engineers | ☐ Not done | 0 / 5 | `docs/plan/BAData/roundXX.md` |
| Data | ☐ Not done | 0 / 2 | `docs/execute/DataAgent/roundXX.md` |
| BE | ☐ Not done | 0 / 2 | `docs/execute/BEAgent/roundXX.md` |
| FE | ☐ Not done | 0 / 2 | `docs/execute/FEAgent/roundXX.md` |
| QC | ☐ Not done | 0 / 10 | `docs/execute/QCAgent/roundXX.md` |

## Thông tin cần cập nhật

- Tính năng hiện tại, các mã yêu cầu, Agent phụ trách, lịch và phụ thuộc: chưa khởi tạo.
- Key/định danh và nội dung dự án cần lưu: chưa có dữ liệu; bổ sung đầy đủ và dẫn nguồn khi dự án bắt đầu.
- Công việc đã làm, TODO và bằng chứng: chưa có báo cáo thực thi.
- Lỗi mở, bên sửa và kết quả kiểm tra lại: chưa kiểm thử.
- `green_bug_free`: chưa phát.
- Security: chưa kiểm thử; ghi `DEFERRED` trong giai đoạn được tạm hoãn, chỉ PASS sau bước kiểm thử cuối.
- Với SaaS: các cổng trong [SaaS readiness](plan/architect/skills/SAAS-PRODUCTION-READINESS.html) chưa có bằng chứng; không hoãn kiểm soát quyền/tenant/secret, chưa cho phép phát hành production.

`☑ Done` chỉ dùng khi đủ kết quả và bằng chứng cho phạm vi tương ứng. Bảng này phản ánh một phiên bản/tính năng hiện hành; chuyển tính năng phải giữ snapshot và liên kết lịch sử trong báo cáo Architect.
