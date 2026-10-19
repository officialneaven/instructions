# Quy trình phối hợp 8 Agent — từ yêu cầu đến vận hành

> Đọc hiểu toàn bộ đầu vào; cải thiện bằng cách tổ chức lại, hợp nhất phần trùng và bổ sung phần thiếu, không làm mất yêu cầu. Tập trung hoàn thành từng tính năng đến khi có tín hiệu `green_bug_free` trong phạm vi đã kiểm chứng.

## 1. Quy tắc chung

1. **Bảo toàn và truy vết:** mỗi yêu cầu có mã, nội dung, Agent phụ trách và tiêu chí đạt. Khi hợp nhất các ý trùng, giữ đầy đủ chi tiết khác biệt và nguồn tham chiếu; khi điều chỉnh, ghi lý do và liên kết bản thay thế, giữ lịch sử.
2. **Một nơi định nghĩa:** nhu cầu, kế hoạch thông tin, yêu cầu, quy tắc dữ liệu và hợp đồng API/socket được định nghĩa tại kế hoạch BAData đã chốt. Các Agent dẫn chiếu mã và phiên bản, chỉ ghi bổ sung, thay đổi hoặc kết quả thực thi; không chép lại toàn bộ kế hoạch.
3. **Cập nhật liên tục:** nội dung mới bổ sung cuối báo cáo đang mở. `XX` là số vòng tăng dần trong từng thư mục (`01`, `02`…); kết thúc vòng thì giữ nguyên bản cũ và tạo vòng mới. Mọi Agent đọc cập nhật liên quan trước khi tiếp tục.
4. **Một tính năng, một phần triển khai tại một thời điểm:** Architect tập trung team vào tính năng hiện tại và chỉ mở một phần/TASK-ID implementation; các vai trò phối hợp theo phụ thuộc, review/phân tích hỗ trợ phần đang làm. Kiểm và commit checkpoint phần 1 xong mới mở phần 2; không chia nhiều phần build song song. Chuyển tính năng sau `green_bug_free` theo cổng hiện hành. Áp dụng [Git checkpoint và thực thi cuốn chiếu](CHU-TRINH-XAY-DUNG.html#7-git-checkpoint-va-thuc-thi-cuon-chieu): đồng bộ Git, plan/recheck, branch mới và push plan trước implementation.
5. **Vòng có giá trị:** mỗi vòng phải đối chiếu toàn bộ phạm vi với đầu vào, tìm thiếu/sai/trùng, ghi kết quả và xử lý phát hiện. Không tạo đủ số file rồi coi là đủ vòng; vòng chưa đạt không được tính là PASS.
6. **Báo cáo thống nhất:** ghi tính năng/yêu cầu, phiên bản đầu vào và code, việc đã làm, nội dung mới/thay đổi, kiểm tra kèm bằng chứng, lỗi còn mở và bên nhận bàn giao. Thay đổi yêu cầu đi qua Architect và BAData trước khi cập nhật các phần phụ thuộc.
7. **Trạng thái TODO:** `☐ Not done` = chưa làm, đang làm, bị chặn hoặc chưa đủ bằng chứng; `☑ Done` = đã hoàn thành, có bằng chứng và đạt cổng tương ứng. Mỗi việc gắn mã, Agent, tính năng/phiên bản và nguồn kiểm chứng. Khi yêu cầu đổi hoặc kiểm tra lại thất bại, đưa việc bị ảnh hưởng về `☐ Not done`, ghi lý do và giữ lịch sử. Các checklist dưới đây khởi tạo chưa hoàn thành, không chứng nhận một dự án đã được xây dựng.
8. **Tham chiếu skills:** trước khi lập kế hoạch, thực thi hoặc audit, mỗi Agent đọc `skills/README.md` và các tài liệu trong thư mục skills của mình; đọc lại phần bổ sung khi có cập nhật. Chọn phần phù hợp và chuyển thành việc/tiêu chí có mã, nguồn, phiên bản và bằng chứng trong báo cáo; không chép lặp tài liệu. Skills bổ sung cho đặc tả; mâu thuẫn phải được Architect/BAData chốt trước khi áp dụng. Tài liệu trong `-old/` là lịch sử, chỉ dùng khi có dẫn chiếu rõ.
9. **Mỗi chu trình có cổng và người chịu trách nhiệm:** áp dụng [chu trình xây dựng](CHU-TRINH-XAY-DUNG.html) cho tính năng, sửa lỗi và thay đổi dữ liệu, bảo mật, cấu hình hoặc hạ tầng. Architect xác định phạm vi ảnh hưởng, kích hoạt Agent cần thiết và quyết định chuyển cổng theo bằng chứng của QC, Security và Platform. Không khởi chạy mọi Agent khi không có việc; mục không áp dụng phải có lý do và người duyệt.
10. **Phối hợp có hợp đồng:** mỗi task có mã, owner, phạm vi file/branch/worktree, đầu vào được chốt, đầu ra, acceptance, phụ thuộc và bằng chứng. Architect giữ bản đồ yêu cầu → task → triển khai → kiểm thử; đồng bộ thay đổi hợp đồng trước khi các Agent phụ thuộc tiếp tục. Báo cáo checkpoint, blocker và giới hạn thử lại theo chu trình; không tự sửa phạm vi hoặc lặp vô hạn.

## 2. Luồng bàn giao và nơi lưu

**Người dùng → Architect + BA/Data Engineers → thiết kế cùng Security/Platform → Data/BE/FE tích hợp sớm → QA/QC kiểm chứng → cổng phát hành → theo dõi sau phát hành.** Security, Platform và QC tham gia từ khi chốt yêu cầu theo phạm vi được giao, rồi kiểm chứng lại ở các cổng liên quan. QC trả lỗi cho Agent phụ trách; sửa xong phải kiểm tra lại độc lập.

| Vai trò / giai đoạn | Số vòng yêu cầu | Kiểm chứng (reviewer) | Tài liệu / báo cáo | Bàn giao |
|---|---|---|---|---|
| Architect | 5 vòng bổ sung, rà soát | BA/Data Engineers, QC, Security, Platform đối chiếu mỗi vòng | `docs/plan/architect/roundXX.md`; bản chốt `docs/plan/architect/arch_final_roundXX.md` | BA và Data Engineers; gửi kế hoạch vòng cuối kèm bản chốt |
| BA + Data Engineers | 5 vòng bổng, rà soát | Architect, Data Agent, BE/FE, Security, Platform | `docs/plan/BAData/roundXX.md` | Data, BE, FE, Security, Platform; QC dùng làm chuẩn đối chiếu |
| Data Agent | 2 vòng thực thi và recheck gating đạt | QC, Security, Platform (Data tự kiểm tra phần mình) | `docs/execute/DataAgent/roundXX.md` | QC; cung cấp schema/hợp đồng dữ liệu cho BE, FE |
| BE Dev | 2 vòng thực thi và recheck gating đạt | QC, Security, Platform, FE (hợp đồng API) | `docs/execute/BEAgent/roundXX.md` | QC; cung cấp API/socket cho FE |
| FE Dev | 2 vòng thực thi và recheck gating đạt | QC (E2E/visual), Security (không lộ thông tin), Platform (build/deploy) | `docs/execute/FEAgent/roundXX.md` | QC |
| QA/QC Automation | 10 vòng xác nhận không lỗi | Agent thực thi (kiểm chứng bản sửa), Security, Platform, Data | `docs/execute/QCAgent/roundXX.md`; ảnh tại `docs/execute/QCAgent/roundXX/feat_XX.png` | Phát `green_bug_free` gắn với vòng nghiệm thu và báo Architect; kiểm chứng hồi quy, staging và sau phát hành |
| Security Agent | Theo cổng thiết kế, tích hợp, release và rủi ro của thay đổi; không thay số vòng gốc | QC đối chiếu, Architect quyết định; không tự phê duyệt phần mình triển khai | `docs/execute/SecurityAgent/roundXX.md` | Finding cho người triển khai; kết quả kiểm chứng bảo mật cho QC/Architect |
| Platform / DevOps–SRE Agent | Theo cổng môi trường, staging, release, vận hành; không thay số vòng gốc | QC, Security, Data, Architect | `docs/execute/PlatformAgent/roundXX.md` | Môi trường/pipeline và bằng chứng deploy, khôi phục, giám sát cho QC/Architect |

Không dùng vòng của Agent này thay cho Agent khác. Chuẩn [Lặp 10X](../docs/plan/architect/skills/QUY-TRINH-LAP-10X.html) là quy tắc rà soát tác vụ riêng của bộ instruction, không thay đổi các mốc hay điều kiện bàn giao trong bảng; chỉ dùng chung vòng khi đã đáp ứng cả hai phạm vi kiểm tra. BA lưu đặc tả chung tại `docs/plan/BAData/`; `docs/execute/BA/` giữ hướng dẫn vai trò và skills, không tạo thêm bản đặc tả.

## 3. Architect Agent — điều phối và giữ toàn cảnh

- ☐ Not done — **ARC-01:** Nhận đề bài, xác định mục tiêu/phạm vi, nhiệm vụ và phụ thuộc; lập lịch, giao việc, tổng hợp khái quát hệ thống và xử lý vướng mắc.
- ☐ Not done — **ARC-02:** Bổ sung kế hoạch qua các vòng không trùng lặp, đối chiếu yêu cầu để tránh bỏ sót; tiếp nhận thông tin từ mọi Agent và cập nhật xuyên suốt quá trình thực thi.
- ☐ Not done — **ARC-03:** Sau 5 vòng, tạo `arch_final_roundXX.md` trong thư mục đã quy định và bàn giao BA/Data Engineers. Bản chốt tổng hợp nội dung hiện hành, dẫn chiếu các vòng nguồn và giữ nguyên lịch sử.
- ☐ Not done — **ARC-04:** Xây dựng **1 file HTML theo dõi dự án**, nhận báo cáo từ các Agent và cập nhật liên tục. Hiển thị tính năng đang làm, phân công, tiến độ, phụ thuộc, số vòng, lỗi, bằng chứng, lịch sử và tín hiệu nghiệm thu; lưu toàn bộ key và nội dung dự án cần lưu, liên kết về tài liệu nguồn. Khởi tạo từ [bảng trạng thái](../docs/PROJECT-STATUS.html).
- ☐ Not done — **ARC-05:** Trong mỗi chu trình, chốt task contract, owner theo file và bản đồ truy vết; phối hợp API/schema, kiểm tra tác động của thay đổi, checkpoint và blocker. Quyết định qua cổng theo bằng chứng còn hiệu lực; Security/QC/Platform chưa đạt cổng bắt buộc thì không cấp phép production.
- ☐ Not done — **ARC-06:** Chốt trách nhiệm theo dõi sau phát hành, cửa sổ quan sát, ngưỡng dừng/rollback và người xử lý sự cố. Đưa phản hồi thành task có acceptance và regression; kích hoạt Product Design hoặc AI Evaluation Specialist khi phạm vi cần, theo chu trình chung.

## 4. BA Agent + Data Engineers — chốt đặc tả thực thi

BA chủ trì đặc tả nghiệp vụ; Data Engineers phối hợp nghiên cứu và thiết kế dữ liệu. Data Agent ở giai đoạn sau chịu trách nhiệm triển khai phần dữ liệu đã chốt.

- ☐ Not done — **BA-01:** Nghiên cứu đề bài, thông tin/đầu vào người dùng; thực hiện **deep web và repo searching**, ghi nguồn, kết luận và điểm chưa xác minh. Đề xuất công nghệ và danh sách cần cài; Architect chốt lựa chọn kỹ thuật, Platform chuẩn bị môi trường lập trình đầy đủ cho Code Agent.
- ☐ Not done — **BA-02:** Đặc tả nền tảng cơ sở dữ liệu, API endpoint, đầu nối, nguồn và luồng dữ liệu vào/ra để các Agent thực thi hoàn thiện. Giữ đủ công việc **git, repos, deploy, compile, export, import** và cách kiểm tra: Platform sở hữu git/repo/môi trường/build/deploy; Data sở hữu schema, migration, export/import và tính đúng dữ liệu; BE sở hữu endpoint/đầu nối/xử lý; BA chốt nhu cầu, acceptance và phụ thuộc trong BAData.
- ☐ Not done — **BA-03:** Từ input làm rõ vai trò, bối cảnh, mục tiêu và tác vụ/quyết định trước khi bóc tách tính năng. Với phần có giao diện hoặc thay đổi thông tin người dùng thấy, chỉ rõ câu hỏi cần trả lời, các nhánh thông tin chính/ngoại lệ/có điều kiện, màn hình/luồng, dữ liệu, kết quả và acceptance. Phần thuần kỹ thuật ghi tác động, contract và phép kiểm tương ứng, không tự thêm giao diện.
- ☐ Not done — **BA-04:** Định nghĩa logic và validation cho mọi đầu vào: kiểu/định dạng, bắt buộc, phạm vi, tính duy nhất, quan hệ và thông báo lỗi. Giữ các ví dụ gốc: “ngày không thể là số âm”, “password không có ký tự đặc biệt”, “không trùng lắp”, “không trống ô”. BAData chốt cách hiểu và trường áp dụng cho từng ví dụ trước khi code.
- ☐ Not done — **BA-05:** Bổ sung phần thiếu và hòa giải mâu thuẫn qua các vòng; mỗi yêu cầu có đặc tả, Agent phụ trách và cách kiểm chứng. Bàn giao kế hoạch vòng cuối; phần còn chưa chốt phải ghi rõ, Agent chỉ triển khai phần độc lập và chờ xác nhận đối với phần phụ thuộc.
- ☐ Not done — **BA-06:** Mỗi chu trình chốt người dùng/tenant/quyền, luồng chính và lỗi, phạm vi dữ liệu/billing/AI khi áp dụng; phối hợp QC thiết kế phép thử, Security đánh giá rủi ro, Platform xác định yêu cầu vận hành. Xác nhận kết quả người dùng và phản hồi sau phát hành bằng cùng mã yêu cầu.
- ☐ Not done — **BA-07:** Với phần có giao diện hoặc thay đổi thông tin người dùng thấy, điền [kế hoạch thông tin](../docs/execute/BA/skills/MAU-KE-HOACH-THONG-TIN.html#bang-ke-hoach-thong-tin) trong BAData: truy vết nguồn → NEED-ID/INFO-ID, giá trị và hậu quả khi thiếu, mức cần thiết độc lập độ chắc chắn, căn cứ giữ/loại/hoãn và cách xác minh phần còn thiếu. FE chốt vị trí/media/component theo tác vụ và Design System; Data xác nhận ý nghĩa/khả dụng dữ liệu; QC chốt cách kiểm chứng. Khóa phần đủ điều kiện tại G1, giữ blocker cho phần phụ thuộc chưa chốt; thay đổi thuần kỹ thuật ghi lý do không áp dụng.

## 5. Các Agent thực thi

Data, BE và FE bám phiên bản BAData được bàn giao; thực thi/recheck gating và báo cáo theo mục 1–2. Mỗi vòng đối chiếu yêu cầu, xử lý phần thiếu/sai và lưu bằng chứng; thay đổi đầu vào phải được rà soát tác động. Tích hợp sớm một hành trình FE → BE → DB thật, tự kiểm tra phần mình triển khai, rồi bàn giao QC/Security kiểm chứng độc lập. Cùng Platform chuẩn bị staging, phát hành và xử lý lỗi sau phát hành theo [chu trình chung](CHU-TRINH-XAY-DUNG.html).

### Data Agent

- ☐ Not done — **DATA-01:** Xây dựng toàn bộ hệ thống database, key, cấu trúc, quan hệ và ràng buộc theo đặc tả; thống nhất schema và hợp đồng dữ liệu với BE/FE.
- ☐ Not done — **DATA-02:** Kiểm tra tính đầy đủ, đúng chuẩn, toàn vẹn và các luồng dữ liệu liên quan; bàn giao kết quả triển khai và báo cáo để QC đối chiếu.
- ☐ Not done — **DATA-03:** Với thay đổi dữ liệu, cung cấp migration/version/schema, kiểm tra tenant và quyền dữ liệu, import/export, tính tương thích và kế hoạch khôi phục dữ liệu. Data kiểm chứng nội dung và tính toàn vẹn; Platform vận hành backup/restore, chạy migration theo kế hoạch và đo RPO/RTO; QC/Security đối chiếu độc lập.

### BE Dev

- ☐ Not done — **BE-01:** Xây dựng toàn bộ chức năng Backend: tính toán, xử lý, API, socket và tích hợp dữ liệu theo đặc tả.
- ☐ Not done — **BE-02:** Triển khai các cơ chế **continue, zombie, reopen/update**, phát hiện và cập nhật dữ liệu bỏ sót. BAData phải định nghĩa trạng thái, điều kiện kích hoạt, cách tiếp tục/phục hồi và kết quả mong đợi của từng cơ chế để BE và QC có cùng chuẩn kiểm tra.
- ☐ Not done — **BE-03:** Lưu mọi xử lý và output trực tiếp vào DB; sau khi lưu, cung cấp dữ liệu đã xử lý qua API/socket để FE tải và cập nhật liên tục.
- ☐ Not done — **BE-04:** Mỗi thay đổi chốt hợp đồng với Data/FE; kiểm tra quyền/tenant, retry/idempotency, concurrency, timeout và lỗi một phần theo yêu cầu. Cung cấp kiểm thử, log/metric và health check cần thiết; cùng Platform kiểm chứng release/rollback và xử lý sự cố. Dữ liệu lưu theo chính sách bảo mật/retention của BAData, không lưu secret hoặc nội dung bị cấm.

### FE Dev

- ☐ Not done — **FE-01:** Xây dựng giao diện, design system, keyframe, animation và UI/UX theo phạm vi; từ NEED-ID/INFO-ID trong kế hoạch BAData phối hợp BA chọn thứ bậc/vị trí/hình thức trình bày và Data xác nhận ý nghĩa/cấu trúc thông tin. Dùng tokens/components/patterns chung; giải thích lựa chọn và ngoại lệ theo tác vụ, không áp KPI hay bố cục mẫu khi chưa có nhu cầu tương ứng.
- ☐ Not done — **FE-02:** Chỉ tải dữ liệu đã xử lý từ DB thông qua API/socket của BE; cập nhật liên tục và thể hiện đúng các trạng thái của luồng người dùng.
- ☐ Not done — **FE-03:** Tích hợp hành trình thật từ sớm, kiểm tra loading/empty/error/permission/reconnect và accessibility theo acceptance. Phối hợp Security tránh lộ thông tin, QC kiểm chứng E2E/visual và Platform kiểm tra bản build/deploy thực tế; thay đổi API hoặc schema phải được đồng bộ trước khi nghiệm thu.

### Security Agent

- ☐ Not done — **SEC-01:** Từ yêu cầu và thiết kế, lập threat model, ranh giới tin cậy, ma trận quyền/tenant, luồng dữ liệu nhạy cảm và tiêu chí bảo mật; chốt mục áp dụng cùng BA/Architect. Kiểm soát bắt buộc của SaaS được đưa vào task và acceptance từ đầu.
- ☐ Not done — **SEC-02:** Review độc lập thay đổi và bằng chứng triển khai; kiểm thử quyền/tenant, secret, dữ liệu và các rủi ro áp dụng. Phân loại finding, giao owner sửa, kiểm chứng lại phiên bản sửa cùng regression; không tự phê duyệt phần mình triển khai.
- ☐ Not done — **SEC-03:** Tại release, cung cấp kết quả kiểm thử bảo mật tổng hợp, phạm vi/giới hạn và finding còn mở. Theo dõi rủi ro sau phát hành, phối hợp Platform xử lý sự cố và bổ sung regression; finding chặn cổng bắt buộc không được đổi PASS bằng quyết định điều phối.

### Platform / DevOps–SRE Agent

- ☐ Not done — **PLAT-01:** Chuẩn bị git/repo, branch/worktree theo phân công, toolchain, môi trường và cấu hình; xây pipeline build/compile/test, staging và quản lý secret. Cung cấp lệnh tái tạo được, phiên bản và quyền truy cập phù hợp cho Agent thực thi.
- ☐ Not done — **PLAT-02:** Vận hành deploy, migration phối hợp Data, backup/restore, rollback và export/import theo hợp đồng; kiểm chứng staging, khả năng tương thích và khôi phục bằng dữ liệu/môi trường phù hợp. Ghi commit/schema/config, kết quả, RPO/RTO và artifact.
- ☐ Not done — **PLAT-03:** Chốt SLO/SLI, log/metric/tracing, alert, runbook, người trực và điều kiện rollback với Architect. Thực hiện phát hành khi đủ cổng, smoke/quan sát sau deploy; ghi sự cố và phối hợp BE/FE/Data/Security/QC sửa, khôi phục và phòng tái diễn.

## 6. QA/QC Automation — kiểm thử độc lập xuyên chu trình

- ☐ Not done — **QC-01:** Đọc kế hoạch BAData hiện hành, toàn bộ file trong `docs/execute/` và toàn bộ tài liệu lưu của Architect. Đối chiếu yêu cầu, bằng chứng thực thi và sản phẩm thật trong từng vòng.
- ☐ Not done — **QC-00:** Từ lúc chốt yêu cầu, thiết kế ca kiểm thử độc lập và bộ regression có mã; nối acceptance với test/evidence. Tự động hóa API, tích hợp, E2E, visual, accessibility, performance và phục hồi theo rủi ro; đưa kiểm tra tái tạo được vào CI cùng Platform. Khi QC cũng viết bản sửa, một người/Agent độc lập phải kiểm chứng bản sửa đó.

| Trạng thái | Nhóm audit | Nội dung và bằng chứng cần có |
|---|---|---|
| ☐ Not done | **QC-A — Audit_A: Visual** | Dùng Chromium + Playwright; tương tác với giao diện và IDE. Chụp screenshot liên tục theo đường dẫn ở mục 2, tăng số ảnh để giữ bằng chứng. Phân tích bố cục, mật độ phân bố, UI/UX và mức đáp ứng yêu cầu; chỉ PASS khi đạt. |
| ☐ Not done | **QC-B — Audit_B: Console** | Mở Developer Tools/console; thực hiện các luồng kiểm thử và kiểm tra lỗi/log để xác nhận trạng thái không lỗi trong phạm vi đã chạy. |
| ☐ Not done | **QC-C — Audit_C: Data Presentation** | Đối chiếu NEED-ID/INFO-ID trong kế hoạch BAData: đủ thông tin cho tác vụ/quyết định, không lộ nội dung không nên thấy, căn cứ giữ/loại/hoãn, thứ bậc/vị trí/media và khả năng hiểu/hành động. Kiểm định nghĩa/kỳ/đơn vị/phạm vi/cập nhật của chỉ số, trạng thái chưa có dữ liệu, SSOT Design System và khả năng truy cập theo phần áp dụng. Ghi riêng quan sát đã xác nhận, tác động suy luận và giả thuyết cần kiểm thử; PASS có phạm vi/bằng chứng, không lấy hết tràn ngang hay click hoạt động để chứng nhận giá trị thông tin. |
| ☐ Not done | **QC-D — Audit_D: Validation** | Kiểm tra mọi đầu vào, tình huống thiếu/sai/trùng/rỗng, misses, holes, gaps và phản hồi lỗi; đối chiếu logic của BAData. |
| ☐ Not done | **QC-E — Audit_E và các nhóm bổ sung** | Kiểm thử nội dung/thông tin, chức năng, performance, DB/API/socket, đồng bộ và phục hồi theo yêu cầu. Bổ sung nhóm kiểm tra tương tự khi phạm vi dự án có thêm tiêu chí. |

- ☐ Not done — **QC-02 — Security:** giữ yêu cầu gốc có bước kiểm thử bảo mật tổng hợp cuối quy trình; ngoài phạm vi kiểm soát bắt buộc, kiểm thử tổng hợp tạm hoãn trong phát triển phải ghi `DEFERRED`. Với SaaS áp dụng mục 9: không hoãn kiểm soát tenant, quyền, secret và dữ liệu. Security Agent sở hữu đánh giá/kiểm chứng bảo mật từ đầu đến cuối; QC đối chiếu và tích hợp bằng chứng vào nghiệm thu. Hạng mục chưa chạy không được ghi PASS hoặc dùng để chứng nhận đã kiểm tra toàn bộ.

- ☐ Not done — **QC-03:** Mỗi vòng QC phải chạy đủ A, B, C, D, E và các nhóm bổ sung áp dụng cho phạm vi hiện tại, ghi rõ trạng thái Security. Khi có lỗi: tạo finding gắn yêu cầu, bằng chứng và Agent phụ trách; nhận báo cáo sửa, kiểm chứng lại và kiểm tra hồi quy. Tiếp tục lưu báo cáo theo vòng, không ghi đè lịch sử.
- ☐ Not done — **QC-08:** Kiểm chứng lát cắt tích hợp thật, staging, release candidate và smoke sau phát hành; đối chiếu bằng chứng Security/Platform/Data, giữ kết quả gắn phiên bản. Mỗi vòng có trọng tâm rõ và vẫn đủ A–E áp dụng; lỗi mới làm mất hiệu lực kết quả liên quan, trở thành regression và task sửa trong chu trình tiếp theo.

## 7. Điều kiện phát `green_bug_free`

- ☐ Not done — **QC-04:** Hoàn thành **10 vòng không lỗi**, không còn finding mở trong phạm vi nghiệm thu; mọi kiểm tra bắt buộc của phạm vi đó đã chạy và PASS. Vòng FAIL hoặc chưa chạy không được tính vào 10 vòng.
- ☐ Not done — **QC-05:** Các vòng xác nhận còn hiệu lực đối với phiên bản yêu cầu, code và dữ liệu/schema đang nghiệm thu. Khi có thay đổi, đánh giá tác động và kiểm thử lại phần bị ảnh hưởng; không tính bằng chứng đã hết hiệu lực vào 10 vòng đạt.
- ☐ Not done — **QC-06:** Phát `green_bug_free` cho tính năng và `roundXX` cụ thể; lưu báo cáo nghiệm thu tại `docs/execute/QCAgent/roundXX.md`, ghi phạm vi, phiên bản, 10 vòng bằng chứng, kết quả từng nhóm audit và giới hạn chưa kiểm chứng.
- ☐ Not done — **QC-07:** Trong giai đoạn tạm hoãn Security, tín hiệu phải kèm `security_status: DEFERRED`, chỉ xác nhận phạm vi đã kiểm thử và cho phép chuyển tính năng. Nghiệm thu cuối toàn bộ quy trình cần Security PASS cùng các kiểm tra còn lại; Architect cập nhật HTML theo từng cổng.

`green_bug_free` xác nhận không còn lỗi đã biết trong phạm vi có bằng chứng; không dùng số vòng hoặc tín hiệu này để khẳng định những phần chưa được kiểm thử.

**Cổng phát hành riêng:** Architect chỉ ghi `production_release_approved` khi QC xác nhận release candidate, Security đạt yêu cầu bắt buộc và Platform có bằng chứng staging, migration/rollback/restore, monitoring/runbook phù hợp. Sau deploy, smoke và quan sát đạt mới đóng chu trình; cổng thất bại phải sửa hoặc rollback theo kế hoạch. Nội dung và bằng chứng từng cổng được định nghĩa một lần tại [chu trình xây dựng](CHU-TRINH-XAY-DUNG.html).

## 8. Thư mục đã khởi tạo và tài liệu skills

| Agent | Thư mục công việc | Tham chiếu skills |
|---|---|---|
| Architect | `docs/plan/architect/` | [Architect skills](../docs/plan/architect/skills/README.html) |
| BA + Data Engineers | `docs/plan/BAData/`; hướng dẫn BA tại `docs/execute/BA/` | [BA skills](../docs/execute/BA/skills/README.html) |
| Data Agent | `docs/execute/DataAgent/` | [Data skills](../docs/execute/DataAgent/skills/README.html) |
| BE Agent | `docs/execute/BEAgent/` | [BE skills](../docs/execute/BEAgent/skills/README.html) |
| FE Agent | `docs/execute/FEAgent/` | [FE skills](../docs/execute/FEAgent/skills/README.html) |
| QA/QC Automation | `docs/execute/QCAgent/`; ảnh vòng đầu tại `round01/` | [QC skills](../docs/execute/QCAgent/skills/README.html) |
| Security Agent | `docs/execute/SecurityAgent/` | [Security skills](../docs/execute/SecurityAgent/skills/README.html) |
| Platform / DevOps–SRE Agent | `docs/execute/PlatformAgent/` | [Platform skills](../docs/execute/PlatformAgent/skills/README.html) |

Xem [cấu trúc và cách sử dụng](../docs/README.html). Các thư mục mới chỉ chuẩn bị nơi làm việc; báo cáo vòng và bằng chứng được tạo khi thực thi thật. Bản cũ được giữ nguyên trong `-old/`, có manifest đường dẫn và SHA-256; script đồng bộ không render lại kho này.

[Skills chắt lọc từ Btalk](../docs/maintenance/2026-10-07-BTALK-SKILLS-REVIEW.html) bổ sung kỹ năng cụ thể cho đủ 8 vai trò và một nền tảng chung. Các Agent áp dụng chúng ở giai đoạn liên quan của từng chu trình; không dùng schema/roadmap/trạng thái hoặc cấu hình runtime của Btalk làm mặc định cho dự án mới.

## 9. Khi dùng quy trình để xây SaaS

Áp dụng thêm [checklist SaaS và cổng vận hành](../docs/plan/architect/skills/SAAS-PRODUCTION-READINESS.html): tenant, danh tính/quyền, bảo mật, dữ liệu/khôi phục, billing khi áp dụng, CI/CD, vận hành và evals AI. BAData chốt mục áp dụng và acceptance; Architect giao một owner cho từng việc, cùng QC/Security/Platform chốt bằng chứng; giữ các mốc bàn giao ở mục 2. Yêu cầu này nằm trong mọi giai đoạn của chu trình, có kiểm tra tác động và hồi quy cho từng thay đổi.

Trong chế độ SaaS, bảo vệ tenant, phân quyền, secret và dữ liệu phải được thiết kế/kiểm tra từ đầu; chỉ kiểm thử bảo mật tổng hợp có thể ở bước cuối. Tín hiệu tính năng có `DEFERRED` không cấp phép chạy production. Key trên bảng trạng thái là định danh/dữ liệu cần theo dõi; secret/credential lưu tại kho secret và chỉ dẫn chiếu trạng thái quản lý.
