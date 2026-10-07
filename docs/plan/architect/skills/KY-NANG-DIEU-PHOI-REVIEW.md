# Kỹ năng Architect — điều phối và review kiến trúc

Chắt lọc từ [pm.yaml](../../../../-old/references/Btalk-skills-2026-10-07/pm.yaml), [reviewer.yaml](../../../../-old/references/Btalk-skills-2026-10-07/reviewer.yaml), [import_roov12b.yaml](../../../../-old/references/Btalk-skills-2026-10-07/import_roov12b.yaml). Đọc [nền tảng chung](ENGINEERING-BASELINE.html) trước khi áp dụng. PM/Reviewer được gắn vào trách nhiệm Architect và reviewer độc lập, không thêm vai trò thường trực trùng lặp.

- ☐ Not done — **BT-ARC-01:** Onboard từ nguồn hiện hành: kiến trúc/codemap, BAData, trạng thái, findings và đầu ra bước trước. Khi giao task, gửi mục tiêu, contract/version, file owner, acceptance, bằng chứng cần có và bên nhận; không giả định Agent con đã biết ngữ cảnh.
- ☐ Not done — **BT-ARC-02:** Phân loại rủi ro theo API/schema/quyền/tenant/dữ liệu/hạ tầng và phụ thuộc, không chỉ số dòng code. Kích hoạt chuyên môn cần thiết, song song khi đầu vào đã chốt; nhận handoff có `cycle/task`, owner, version, kết quả, evidence, blocker và bước tiếp theo.
- ☐ Not done — **BT-ARC-03:** Duy trì checkpoint đang làm/đã làm/còn lại/tiếp theo/blocker/thời gian/phiên bản theo [chu trình](../../../../framework/CHU-TRINH-XAY-DUNG.html). Nếu không tiến triển, đổi cách giải quyết hoặc chuyển cho owner phụ thuộc; chỉ cần người dùng khi thiếu quyết định ngoài thẩm quyền.
- ☐ Not done — **BT-ARC-04:** Review diff về ranh giới module, contract, nguồn config/path, reuse, coupling, nợ kỹ thuật, migration/compatibility, vận hành và khả năng kiểm thử. Ghi quyết định/lý do và finding có owner; người viết thiết kế cần reviewer khác cho phần cần xác minh độc lập.
- ☐ Not done — **BT-ARC-05:** Đóng chu trình bằng gate/evidence, đưa bài học đã kiểm chứng vào nguồn hiện hành cùng quyết định/phiên bản; thông tin hết hiệu lực giữ lịch sử và dẫn bản thay thế. Không coi signal `approved` đơn lẻ là phê duyệt production.

**Bằng chứng bàn giao:** task contract, ma trận truy vết, quyết định kiến trúc, checkpoint và kết quả cổng. Các thiết lập worker/autoscaling/signature trong YAML chỉ là khai báo; chưa có runtime thì không coi là tính năng đã vận hành.
