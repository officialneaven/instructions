# LAP-10X — Biên tập quy trình phối hợp 6 Agent

- **Ref:** toàn bộ ảnh do người dùng gửi; yêu cầu bảo toàn nội dung, tránh trùng, đầy đủ và súc tích; quy tắc đồng bộ MD/HTML và Lặp 10X của thư mục instruction.
- **Ngày:** 2026-10-07, Asia/Saigon.
- **Deliverable:** [Quy trình phối hợp 6 Agent](QUY-TRINH-MULTI-AGENT.html).
- **Phạm vi xác minh:** chất lượng tài liệu, không phải thực thi dự án phần mềm trong quy trình.
- **Bổ sung khi biên tập:** mã yêu cầu, nơi chốt đặc tả, phiên bản/bằng chứng, cách giữ ảnh và trạng thái Security là các làm rõ tổ chức; không giả định ảnh gốc đã nêu đầy đủ các chi tiết này.

## Vòng 1 — Kiểm kê yêu cầu gốc

- **Làm:** đọc ảnh và kiểm kê trách nhiệm của 6 Agent, nhận checklist độc lập.
- **Hole/gap:** các quy tắc lưu báo cáo và bàn giao lặp ở nhiều vai trò; mốc vòng và tên file nằm rải rác.
- **Sửa:** gom quy tắc chung, lập bảng luồng/số vòng/đường dẫn; giữ đủ 5/5/2/2/2/10.
- **Còn lại:** làm rõ nguồn đặc tả và phân vai BA/Data ở vòng 2.

## Vòng 2 — Đặc tả và phân vai

- **Làm:** đối chiếu luồng Architect → BA/Data → thực thi → QC với ảnh.
- **Hole/gap:** BA & Data Engineers và Data Agent chưa rõ trách nhiệm; thiếu nơi chốt đặc tả chung.
- **Sửa:** BA chủ trì nghiệp vụ, Data Engineers phối hợp thiết kế, Data Agent triển khai; BAData giữ yêu cầu/hợp đồng hiện hành và phiên bản.
- **Còn lại:** rà soát cách lưu lịch sử ở vòng 3.

## Vòng 3 — Lưu trữ và lịch sử

- **Làm:** kiểm tra mọi đường dẫn, tăng số vòng, append nội dung và bản chốt Architect.
- **Hole/gap:** tên bản cuối Architect chưa có thư mục; ảnh lặp tên có thể mất lịch sử; kế hoạch chốt dễ chép lặp vào báo cáo.
- **Sửa:** đặt bản chốt trong thư mục Architect; số ảnh tăng dần; giữ vòng cũ và dùng dẫn chiếu trong báo cáo.
- **Còn lại:** kiểm tra tính đầy đủ các chi tiết kỹ thuật ở vòng 4.

## Vòng 4 — Bảo toàn chi tiết kỹ thuật

- **Làm:** đối chiếu research, git/repos/deploy/compile/export/import, API/DB/socket, keyframe/animation và validation với ảnh.
- **Hole/gap:** continue/zombie/reopen chưa có hành vi kiểm thử; ví dụ ngày/mật khẩu chưa rõ cách áp dụng.
- **Sửa:** giữ nguyên thuật ngữ/ví dụ; yêu cầu BAData chốt trạng thái, điều kiện, kết quả và trường áp dụng; bảo toàn trách nhiệm xây dựng nền tảng của BA/Data Engineers, mọi xử lý/output vào DB của BE và chỉ tải dữ liệu đã xử lý của FE.
- **Còn lại:** hòa giải Security và green_bug_free ở vòng 5.

## Vòng 5 — Phạm vi nghiệm thu

- **Làm:** đối chiếu yêu cầu tạm hoãn Security, kiểm thử cuối, các nhóm audit và 10 vòng không lỗi.
- **Hole/gap:** có thể hiểu green_bug_free đã bao gồm Security dù chưa kiểm tra; có thể cộng vòng PASS của các phiên bản khác nhau.
- **Sửa:** ghi DEFERRED trong phát triển; bước cuối kiểm tra Security; tín hiệu gắn phạm vi/phiên bản và 10 vòng không lỗi có bằng chứng còn hiệu lực.
- **Còn lại:** rà soát tính súc tích ở vòng 6.

## Vòng 6 — Rút gọn phần lặp

- **Làm:** đọc lại toàn văn, kiểm tra những ý đã có ở bảng và quy tắc chung.
- **Hole/gap:** trách nhiệm Architect nhắc lại tập trung nguồn lực; số vòng lặp trong phần thực thi; một số câu dài.
- **Sửa:** gộp xử lý vướng mắc vào nhiệm vụ điều phối, bỏ câu lặp, dẫn chiếu bảng vòng và báo cáo, rút gọn câu.
- **Còn lại:** kiểm tra độc lập và các trường hợp biên ở vòng 7–9.

## Vòng 7 — Review độc lập

- **Làm:** hai Agent đọc bản nháp và đối chiếu lại ảnh/luồng; nhận findings, không coi đây là kiểm thử phần mềm.
- **Hole/gap:** wording giảm nghĩa BA/BE/FE/nguồn lực; thiếu so sánh nội dung cùng loại; QC đầu vào bị thu hẹp; quy tắc reset 10 vòng mới quá cứng; chưa rõ chuyển tính năng khi Security DEFERRED.
- **Sửa:** giữ toàn bộ nhân lực và toàn bộ file QC; giữ ví dụ validation trong ngoặc kép; bổ sung so sánh; đổi reset máy móc thành đánh giá tác động và kiểm lại bằng chứng mất hiệu lực; chốt cổng tính năng và cổng cuối riêng.
- **Còn lại:** kiểm bản HTML và liên kết ở vòng 8; thử phá điều kiện nghiệm thu ở vòng 9.

## Vòng 8 — Đồng bộ và kiểm tra hiển thị

- **Làm:** render MD → HTML bằng script hiện có; mở bản HTML bằng Playwright/Edge headless, xem ảnh đầu tài liệu, bảng audit và bảng bàn giao.
- **Hole/gap:** đường dẫn dài làm bảng tràn màn hình hẹp; lệnh script nhiều đối số chỉ render đối số đầu; Chromium mặc định của MCP không có tại đường dẫn cấu hình.
- **Sửa:** thêm wrapper cuộn ngang cho bảng và xuống dòng code trong ô vào script đồng bộ; gọi `sync_once` với danh sách file; dùng Edge có sẵn để kiểm tra, không cài trình duyệt mới.
- **Bằng chứng:** viewport 1440 có contentWidth 1440; viewport 390 có contentWidth 390, bảng cuộn riêng rộng 640. Các ảnh QA nằm trong `scripts/.qa-multi-agent/`.
- **Còn lại:** kiểm điều kiện nghiệm thu và chốt đồng bộ ở vòng 9–10.

## Vòng 9 — Thử các cách nghiệm thu sai

- **Làm:** đọc lại toàn bộ bản sửa cuối, thử các trường hợp tạo đủ file nhưng không kiểm tra, vòng FAIL vẫn được tính, cộng bằng chứng đã hết hiệu lực, tuyên bố Security PASS khi chưa chạy, triển khai phần phụ thuộc chưa chốt.
- **Hole/gap:** không phát hiện đường cho phép các trường hợp trên; hai câu Audit_A/C còn có thể giảm nghĩa tương tác IDE và thông tin người dùng không nên thấy.
- **Sửa:** bỏ điều kiện “khi cần” ở tương tác IDE; ghi rõ thông tin người dùng không cần/không nên thấy. Giữ 10 vòng có bằng chứng còn hiệu lực và phân biệt cổng tính năng với nghiệm thu cuối.
- **Còn lại:** render lại đúng bản cuối, xác nhận liên kết và log đủ 10 vòng ở vòng 10.

## Vòng 10 — Chốt tài liệu

- **Làm:** đối chiếu bản cuối với checklist gốc, kiểm tra cả MD và HTML; nhận xác nhận bảo toàn từ reviewer độc lập; kiểm tra liên kết các file vừa tạo/cập nhật.
- **Hole/gap:** kiểm tra cuối phát hiện nav của README ở thư mục gốc dùng sai đường dẫn tương đối, thời gian render chưa ghi theo Asia/Saigon.
- **Sửa:** tính nav theo vị trí file và render timestamp theo UTC+7; render lại tài liệu, mục lục và log. Những sửa script chỉ phục vụ trình bày/đồng bộ, không thay đổi yêu cầu quy trình.
- **Bằng chứng:** 26/26 chi tiết trọng yếu có trong MD và HTML; mốc 5/5/2/2/2/10 giữ nguyên; không có dòng dài trùng nguyên văn hoặc ký tự thay thế UTF-8 trong bản chính; 0 liên kết hỏng ở cả 3 HTML; reviewer không còn finding bảo toàn nội dung.
- **Còn lại:** 0 hole/gap mở trong phạm vi biên tập và trình bày tài liệu.

## Chốt

- [x] 0 hole mở trong phạm vi tài liệu.
- [x] 0 gap mở trong phạm vi tài liệu.
- [x] Đủ 10 vòng có ghi nhận.
- **Kết luận:** hoàn thành biên tập; bàn giao MD, HTML và log. Không phát `green_bug_free` cho một sản phẩm phần mềm, không tuyên bố đã thực thi các Agent, database, UI hay kiểm thử Security của một dự án.
