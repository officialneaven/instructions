# LAP-10X — Kế hoạch thông tin do BA chủ trì

- **Yêu cầu/ref:** người dùng yêu cầu áp dụng bảng BA từ input → nhu cầu/tác vụ → nhánh thông tin cần/có thể cần → kế hoạch giao diện; đối chiếu AGENTS, chu trình xây dựng, contract BA, hướng dẫn authoring `skill-creator` và quy trình đồng bộ Markdown/HTML.
- **Ngày:** 2026-10-09, Asia/Saigon.
- **Hợp đồng:** `CYCLE-BA-INFO-20261009` / `TASK-BA-INFO-01`; cập nhật instruction, không chỉnh sản phẩm NhatrangTour. BA giữ mẫu; đặc tả dự án được điền ở BAData. Root tích hợp nguồn chung, `ux_context` sửa BA, `ux_framework` sửa FE, `instruction_review` review độc lập chỉ đọc.
- **File owner:** root giữ README gốc, framework, BAData README, BA README và QC; agent BA giữ mẫu/contract/README skills BA; agent FE giữ hai framework/README skills FE. HTML là bản sinh từ Markdown của cùng owner. Không sửa archive, không commit/push hay phát hành ứng dụng.
- **Acceptance:** kế hoạch thông tin truy vết nguồn/NEED-ID/INFO-ID; tách mức cần thiết và độ chắc chắn; BA sở hữu, FE/Data/QC xác nhận phần liên quan tại G1; xử lý phần thiếu theo phụ thuộc; lựa chọn media/SSOT/kiểm chứng theo tác vụ; caller cũ không bỏ bước hay áp quota cho mọi màn. Render/liên kết/checksum đạt và kiểm HTML trực quan.
- **Giới hạn:** chỉ kiểm chứng tài liệu và cách áp dụng hướng dẫn; G3/smoke production không áp dụng vì không phát hành ứng dụng. Không tạo dữ liệu nghiên cứu người dùng, kết quả sản phẩm hoặc tín hiệu `green_bug_free`.

## Vòng 1 — Đối chiếu instruction hiện hành

- **Làm/bằng chứng:** đọc AGENTS, framework, contract/mẫu BA và hai nguồn FE; Git ban đầu sạch. Chạy `python scripts/check-docs.py`: 52 cặp Markdown/HTML, 240 liên kết, 8 skills entries, 59 archive hashes; PASS 0 lỗi.
- **Holes/gaps:** chưa có bảng truy vết nhu cầu/thông tin bắt buộc tại G1; mẫu One-Shot đi thẳng feature → entity/component; FE quy không rõ thành non-goal và dùng quota bố cục toàn cục.
- **Xử lý:** chốt ref/phạm vi và file owner. BA/FE xử lý caller trong vòng 4–6; root nối bảng vào chu trình ở vòng 3.
- **Còn lại:** canonical mẫu BA và tích hợp nguồn chung; hẹn vòng 3–6.

## Vòng 2 — Thiết kế hợp đồng và phạm vi áp dụng

- **Làm:** phân công BA/FE độc lập, yêu cầu reviewer rà soát callers. Chọn mẫu tại `docs/execute/BA/skills/MAU-KE-HOACH-THONG-TIN.md`, bản điền nằm trong đặc tả/vòng BAData hiện hành.
- **Holes/gaps:** bảng quá nhiều cột sẽ khó đọc; áp cho mọi thay đổi sẽ kéo migration-only vào thiết kế UI; gửi user duyệt mặc định có thể hỏi lại khi đã được giao quyền.
- **Xử lý:** nối các bảng bằng NEED-ID/INFO-ID; chỉ áp phần có UI hoặc thay đổi thông tin người dùng thấy; xác nhận giữa các owner theo thẩm quyền sẵn có, không tạo cổng hỏi user mặc định.
- **Còn lại:** kiểm mẫu BA và caller FE sau triển khai; hẹn vòng 4–6.

## Vòng 3 — Tích hợp quy trình chung

- **Làm:** bổ sung BA-07, làm rõ BA-03 và FE-01, mở rộng QC-C; nối kế hoạch vào README/BAData, truy vết CYCLE-01 và G1/G2; QC có BT-QC-06 dẫn cùng mẫu.
- **Holes/gaps:** QC trước đó có thể PASS Data Presentation từ visual/click; G1 chưa yêu cầu lý do thông tin/media; nguồn chung chưa ghi phần thuần kỹ thuật không áp dụng.
- **Sửa:** bắt review theo tác vụ và NEED-ID/INFO-ID, phân biệt quan sát/suy luận/giả thuyết, giữ kiểm chứng dữ liệu/SSOT/a11y; phần thiết yếu chưa chốt chỉ chặn phần phụ thuộc.
- **Còn lại:** render sau khi mẫu/caller hoàn thành, review độc lập và kiểm trực quan; hẹn vòng 4–10.

## Vòng 4 — Kiểm mẫu BA và ngữ nghĩa truy vết

- **Làm:** root đọc toàn bộ mẫu BA, One-Shot và diff contract; review ba bảng A/B/C, mức cần/độ chắc, quy tắc dữ liệu/KPI và ví dụ giả định. Render các nguồn root/BA đã sửa.
- **Gaps:** BT-BA-01 còn mô tả mọi đầu ra phải nhìn thấy/thao tác được, dễ kéo index/migration thuần kỹ thuật vào UI; BT-BA-05 chưa ghi rõ thay đổi thông tin người dùng thấy khi UI không đổi.
- **Sửa:** kết quả BA có thể là nghiệp vụ/kỹ thuật kiểm chứng được, UI chỉ khi có; đồng nhất scope và lý do không áp dụng với BA-07/G1. HTML contract được render lại.
- **Còn lại:** caller FE đang hoàn thiện; hẹn vòng 6.

## Vòng 5 — Forward-test độc lập trên yêu cầu giả lập

- **Làm/bằng chứng:** agent mới `ba_forward_test`, không nhận lịch sử kết luận/sửa, đọc instruction và áp dụng hai yêu cầu: dashboard điều hành với bookings/assignments/quotes nhưng thiếu payment/analytics/quy tắc đủ nguồn lực; thêm index không đổi API/UI. Reviewer `instruction_review` kiểm thêm trang dịch vụ khách hàng.
- **Kết quả:** dashboard tạo INFO-ID có căn cứ/mức cần riêng; hoãn cảnh báo phụ thuộc quy tắc, không suy doanh thu/analytics hoặc lấy 24 giờ từ ví dụ làm requirement; đề xuất bảng lịch theo tác vụ và phép kiểm dự kiến. Index ghi bảng UI không áp dụng, giữ migration/hiệu năng/tính tương đương và quyền đã giao. Trang dịch vụ xét câu hỏi chọn dịch vụ, media/fallback và SSOT thay vì tự thêm KPI.
- **Holes/gaps trong phạm vi:** chưa có finding chặn mới. Deep web bắt buộc và quota vòng là quy định có sẵn, ngoài phạm vi thay đổi bảng BA; không sửa chúng hoặc coi thử tình huống là kiểm thử sản phẩm/nghiên cứu người dùng.
- **Còn lại:** kiểm toàn đường gọi FE và HTML cuối; hẹn vòng 6–10.

## Vòng 6 — Đồng nhất caller FE

- **Làm:** đọc diff, README và phần đầu/cuối/checklist/phụ lục của hai framework FE; rà các câu quota, component bắt buộc, uncertainty và thứ tự UI/UX.
- **Gaps:** caller cũ có thể ép mọi màn vào bốn tầng, chọn component từ entity, không rõ thành non-goal, body không scroll hoặc modal chung; công thức điểm còn có thể phạt thông tin hiếm nhưng thiết yếu.
- **Sửa:** FE dẫn NEED-ID/INFO-ID và BAData; quota/điểm/tỉ lệ thành gợi ý theo tác vụ; giữ thông tin hiếm/rủi ro cao; chọn scroll/modal theo loại màn; dùng SSOT và accessibility. Công thức cuối xét sai thời điểm/ngữ cảnh đã kiểm chứng. One-Shot lên phiên bản 1.1.
- **Còn lại:** kiểm render và review cuối; hẹn vòng 7–10.

## Vòng 7 — Mở HTML và kiểm hiển thị

- **Làm/bằng chứng:** mở các HTML đã sửa bằng Codex IAB tại localhost, viewport thực tế 1280×720. Kiểm DOM các trang BA/root/QC/FE, screenshot bảng BA, bảng G1 và FE mở đầu: không tràn ngang toàn trang; các bảng có wrapper scroll; không có ID trùng sau sửa.
- **Gaps:** raw anchor mẫu BA trùng slug tiêu đề do Markdown tự sinh; nguồn FE One-Shot đã có BOM ở HEAD làm title/heading hiện ký tự `#`.
- **Sửa:** bỏ anchor thừa, giữ slug chuẩn mà các link đang dùng; bỏ BOM của file FE đã chỉnh và render lại. Kiểm lại title/heading đúng `FE ONE-SHOT FRAMEWORK`, không tràn ngang. Đây là kiểm HTML tài liệu, không phải visual QA sản phẩm.
- **Giới hạn công cụ:** plugin Playwright không khởi động vì Chrome tại path cấu hình không có; dùng IAB hiện có để hoàn tất kiểm hiển thị, không cài trình duyệt.
- **Còn lại:** chốt review độc lập và kiểm toàn repo; hẹn vòng 8–10.

## Vòng 8 — Review độc lập sau tích hợp

- **Làm/bằng chứng:** `instruction_review` đọc bản cuối BA/root/FE và kiểm đường gọi README → BAData/BA → G1 → FE → QC; trace ba tình huống dashboard, trang dịch vụ và migration-only.
- **Kết quả:** không còn finding chặn trong phần thay đổi. Scope/ownership/uncertainty/thẩm quyền đồng nhất; dữ liệu thiếu không thành 0, không tự thêm KPI/media hoặc lần duyệt user; contract/SSOT/a11y giữ theo phần áp dụng.
- **Giới hạn:** review tài liệu và tình huống giả lập, không kiểm sản phẩm hoặc nghiên cứu người dùng.
- **Còn lại:** đối chiếu trường hợp phá và kiểm tài liệu cuối; hẹn vòng 9–10.

## Vòng 9 — Đối chiếu trường hợp phá

- **Làm:** rà nguồn cho thông tin rất cần nhưng độ chắc thấp, cảnh báo hiếm/rủi ro cao, sửa UI nhỏ, thay đổi dữ liệu làm đổi ý nghĩa hiển thị, và đầu vào thiếu chỉ ở một nhánh.
- **Kết quả:** hai trục không nhập làm một; phần thiếu có owner/phương pháp và không tự bị loại; điểm/quota không loại thông tin thiết yếu; thay đổi nhỏ dùng delta của kế hoạch còn hiệu lực; thay đổi thông tin người dùng thấy vẫn áp bảng dù không thêm màn; blocker chỉ chặn phụ thuộc. Giả thuyết giữ để khảo sát không tự cho phép triển khai; thử nghiệm trong thẩm quyền phải ghi giả định/cách đánh giá.
- **Rà caller:** không còn các quy tắc cũ `không rõ = non-goal`, mọi màn đủ bốn tầng, component bắt buộc theo entity, bốn câu ép bốn KPI hoặc gửi người yêu cầu duyệt mặc định trong các nguồn BA/FE/framework đã sửa.
- **Còn lại:** kiểm tài liệu cuối và bàn giao; hẹn vòng 10.

## Vòng 10 — Chốt kiểm chứng tài liệu

- **Làm/bằng chứng:** đã chạy checker sau tích hợp: 54 cặp Markdown/HTML, 259 liên kết local, 8 skills entries, 59 archive hashes, 13 original mappings, 25 adaptation mappings; PASS 0 lỗi. Diff whitespace sạch; archive không có diff. Sau cập nhật log/phiên bản cuối, render lại và kiểm đồng bộ lần cuối trước bàn giao.
- **Holes/gaps còn mở trong phạm vi:** không có; deep web/quota vòng có sẵn nằm ngoài phạm vi bảng BA được ghi rõ ở vòng 5.
- **Artifact:** [mẫu BA chuẩn](../execute/BA/skills/MAU-KE-HOACH-THONG-TIN.html#bang-ke-hoach-thong-tin), [G1/G2 và truy vết](../../framework/CHU-TRINH-XAY-DUNG.html), các caller BA/FE/QC đã dẫn cùng nguồn.

## Chốt và checkpoint

- ☑ Done — Mẫu kế hoạch thông tin BA, tích hợp G1/BAData/FE/QC và review trong phạm vi cập nhật instruction.
- ☑ Done — Render/liên kết/checksum và kiểm hiển thị HTML của tài liệu; kết quả không chứng nhận chất lượng hay readiness của sản phẩm.
- **Git:** thay đổi local chưa commit/push; không sửa archive hoặc sản phẩm NhatrangTour. Không phát hành ứng dụng, G3/smoke production không áp dụng.
- **Bàn giao:** BA dùng mẫu để điền kế hoạch trong đặc tả/vòng BAData của dự án; FE/Data/QC xác nhận phần liên quan và tiếp tục theo cùng phiên bản/cổng.
