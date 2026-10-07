# Quy trình phối hợp 6 Agent — từ yêu cầu đến nghiệm thu

> Đọc hiểu toàn bộ đầu vào; cải thiện bằng cách tổ chức lại, hợp nhất phần trùng và bổ sung phần thiếu, không làm mất yêu cầu. Tập trung hoàn thành từng tính năng đến khi có tín hiệu `green_bug_free` trong phạm vi đã kiểm chứng.

## 1. Quy tắc chung

1. **Bảo toàn và truy vết:** mỗi yêu cầu có mã, nội dung, Agent phụ trách và tiêu chí đạt. Khi hợp nhất các ý trùng, giữ đầy đủ chi tiết khác biệt và nguồn tham chiếu; khi điều chỉnh, ghi lý do và liên kết bản thay thế, giữ lịch sử.
2. **Một nơi định nghĩa:** yêu cầu, quy tắc dữ liệu và hợp đồng API/socket được định nghĩa tại kế hoạch BAData đã chốt. Các Agent dẫn chiếu mã và phiên bản, chỉ ghi bổ sung, thay đổi hoặc kết quả thực thi; không chép lại toàn bộ kế hoạch.
3. **Cập nhật liên tục:** nội dung mới bổ sung cuối báo cáo đang mở. `XX` là số vòng tăng dần trong từng thư mục (`01`, `02`…); kết thúc vòng thì giữ nguyên bản cũ và tạo vòng mới. Mọi Agent đọc cập nhật liên quan trước khi tiếp tục.
4. **Một tính năng tại một thời điểm:** Architect dồn toàn bộ nhân lực vào cùng một tính năng; các Agent phối hợp hoặc làm song song theo phụ thuộc. Chuyển sang tính năng tiếp theo sau tín hiệu `green_bug_free`.
5. **Vòng có giá trị:** mỗi vòng phải đối chiếu toàn bộ phạm vi với đầu vào, tìm thiếu/sai/trùng, ghi kết quả và xử lý phát hiện. Không tạo đủ số file rồi coi là đủ vòng; vòng chưa đạt không được tính là PASS.
6. **Báo cáo thống nhất:** ghi tính năng/yêu cầu, phiên bản đầu vào và code, việc đã làm, nội dung mới/thay đổi, kiểm tra kèm bằng chứng, lỗi còn mở và bên nhận bàn giao. Thay đổi yêu cầu đi qua Architect và BAData trước khi cập nhật các phần phụ thuộc.
7. **Trạng thái TODO:** `☐ Not done` = chưa làm, đang làm, bị chặn hoặc chưa đủ bằng chứng; `☑ Done` = đã hoàn thành, có bằng chứng và đạt cổng tương ứng. Mỗi việc gắn mã, Agent, tính năng/phiên bản và nguồn kiểm chứng. Khi yêu cầu đổi hoặc kiểm tra lại thất bại, đưa việc bị ảnh hưởng về `☐ Not done`, ghi lý do và giữ lịch sử. Các checklist dưới đây khởi tạo chưa hoàn thành, không chứng nhận một dự án đã được xây dựng.
8. **Tham chiếu skills:** trước khi lập kế hoạch, thực thi hoặc audit, mỗi Agent đọc `skills/README.md` và các tài liệu trong thư mục skills của mình; đọc lại phần bổ sung khi có cập nhật. Chọn phần phù hợp và chuyển thành việc/tiêu chí có mã, nguồn, phiên bản và bằng chứng trong báo cáo; không chép lặp tài liệu. Skills bổ sung cho đặc tả; mâu thuẫn phải được Architect/BAData chốt trước khi áp dụng. Tài liệu trong `-old/` là lịch sử, chỉ dùng khi có dẫn chiếu rõ.

## 2. Luồng bàn giao và nơi lưu

**Người dùng → Architect → BA + Data Engineers → Data / BE / FE → QC → Architect chốt trạng thái.** QC trả lỗi cho Agent phụ trách; sửa xong phải kiểm tra lại.

| Vai trò / giai đoạn | Số vòng yêu cầu | Tài liệu / báo cáo | Bàn giao |
|---|---|---|---|
| Architect | 5 vòng bổ sung, rà soát | `docs/plan/architect/roundXX.md`; bản chốt `docs/plan/architect/arch_final_roundXX.md` | BA và Data Engineers; gửi kế hoạch vòng cuối kèm bản chốt |
| BA + Data Engineers | 5 vòng bổ sung, rà soát | `docs/plan/BAData/roundXX.md` | Data, BE, FE; QC dùng làm chuẩn đối chiếu |
| Data Agent | 2 vòng thực thi và recheck gating đạt | `docs/execute/DataAgent/roundXX.md` | QC; cung cấp schema/hợp đồng dữ liệu cho BE, FE |
| BE Dev | 2 vòng thực thi và recheck gating đạt | `docs/execute/BEAgent/roundXX.md` | QC; cung cấp API/socket cho FE |
| FE Dev | 2 vòng thực thi và recheck gating đạt | `docs/execute/FEAgent/roundXX.md` | QC |
| QC Agent | 10 vòng xác nhận không lỗi | `docs/execute/QCAgent/roundXX.md`; ảnh tại `docs/execute/QCAgent/roundXX/feat_XX.png` | Phát `green_bug_free` gắn với vòng nghiệm thu và báo Architect |

Không dùng vòng của Agent này thay cho Agent khác. Chuẩn [Lặp 10X](../docs/plan/architect/skills/QUY-TRINH-LAP-10X.html) là quy tắc rà soát tác vụ riêng của bộ instruction, không thay đổi các mốc hay điều kiện bàn giao trong bảng; chỉ dùng chung vòng khi đã đáp ứng cả hai phạm vi kiểm tra. BA lưu đặc tả chung tại `docs/plan/BAData/`; `docs/execute/BA/` giữ hướng dẫn vai trò và skills, không tạo thêm bản đặc tả.

## 3. Architect Agent — điều phối và giữ toàn cảnh

- ☐ Not done — **ARC-01:** Nhận đề bài, xác định mục tiêu/phạm vi, nhiệm vụ và phụ thuộc; lập lịch, giao việc, tổng hợp khái quát hệ thống và xử lý vướng mắc.
- ☐ Not done — **ARC-02:** Bổ sung kế hoạch qua các vòng không trùng lặp, đối chiếu yêu cầu để tránh bỏ sót; tiếp nhận thông tin từ mọi Agent và cập nhật xuyên suốt quá trình thực thi.
- ☐ Not done — **ARC-03:** Sau 5 vòng, tạo `arch_final_roundXX.md` trong thư mục đã quy định và bàn giao BA/Data Engineers. Bản chốt tổng hợp nội dung hiện hành, dẫn chiếu các vòng nguồn và giữ nguyên lịch sử.
- ☐ Not done — **ARC-04:** Xây dựng **1 file HTML theo dõi dự án**, nhận báo cáo từ các Agent và cập nhật liên tục. Hiển thị tính năng đang làm, phân công, tiến độ, phụ thuộc, số vòng, lỗi, bằng chứng, lịch sử và tín hiệu nghiệm thu; lưu toàn bộ key và nội dung dự án cần lưu, liên kết về tài liệu nguồn. Khởi tạo từ [bảng trạng thái](../docs/PROJECT-STATUS.html).

## 4. BA Agent + Data Engineers — chốt đặc tả thực thi

BA chủ trì đặc tả nghiệp vụ; Data Engineers phối hợp nghiên cứu và thiết kế dữ liệu. Data Agent ở giai đoạn sau chịu trách nhiệm triển khai phần dữ liệu đã chốt.

- ☐ Not done — **BA-01:** Nghiên cứu đề bài, thông tin/đầu vào người dùng; thực hiện **deep web và repo searching**, ghi nguồn, kết luận và điểm chưa xác minh. Chọn công nghệ, danh sách cần cài và môi trường lập trình đầy đủ cho Code Agent.
- ☐ Not done — **BA-02:** Xây dựng nền tảng cơ sở dữ liệu, API endpoint, đầu nối, nguồn và luồng dữ liệu vào/ra để các Agent thực thi hoàn thiện. Chuẩn bị và thực hiện **git, repos, deploy, compile, export, import**, kèm cách kiểm tra.
- ☐ Not done — **BA-03:** Bóc tách tính năng từ tổng quan đến chi tiết. Một tính năng phải gắn với thông tin người dùng xem được hoặc thao tác được; chỉ rõ màn hình/luồng, dữ liệu, kết quả mong đợi và tiêu chí nghiệm thu.
- ☐ Not done — **BA-04:** Định nghĩa logic và validation cho mọi đầu vào: kiểu/định dạng, bắt buộc, phạm vi, tính duy nhất, quan hệ và thông báo lỗi. Giữ các ví dụ gốc: “ngày không thể là số âm”, “password không có ký tự đặc biệt”, “không trùng lắp”, “không trống ô”. BAData chốt cách hiểu và trường áp dụng cho từng ví dụ trước khi code.
- ☐ Not done — **BA-05:** Bổ sung phần thiếu và hòa giải mâu thuẫn qua các vòng; mỗi yêu cầu có đặc tả, Agent phụ trách và cách kiểm chứng. Bàn giao kế hoạch vòng cuối; phần còn chưa chốt phải ghi rõ, Agent chỉ triển khai phần độc lập và chờ xác nhận đối với phần phụ thuộc.

## 5. Các Agent thực thi

Data, BE và FE bám phiên bản BAData được bàn giao; thực thi/recheck gating và báo cáo theo mục 1–2. Mỗi vòng đối chiếu yêu cầu, xử lý phần thiếu/sai và lưu bằng chứng; thay đổi đầu vào phải được rà soát tác động.

### Data Agent

- ☐ Not done — **DATA-01:** Xây dựng toàn bộ hệ thống database, key, cấu trúc, quan hệ và ràng buộc theo đặc tả; thống nhất schema và hợp đồng dữ liệu với BE/FE.
- ☐ Not done — **DATA-02:** Kiểm tra tính đầy đủ, đúng chuẩn, toàn vẹn và các luồng dữ liệu liên quan; bàn giao kết quả triển khai và báo cáo để QC đối chiếu.

### BE Dev

- ☐ Not done — **BE-01:** Xây dựng toàn bộ chức năng Backend: tính toán, xử lý, API, socket và tích hợp dữ liệu theo đặc tả.
- ☐ Not done — **BE-02:** Triển khai các cơ chế **continue, zombie, reopen/update**, phát hiện và cập nhật dữ liệu bỏ sót. BAData phải định nghĩa trạng thái, điều kiện kích hoạt, cách tiếp tục/phục hồi và kết quả mong đợi của từng cơ chế để BE và QC có cùng chuẩn kiểm tra.
- ☐ Not done — **BE-03:** Lưu mọi xử lý và output trực tiếp vào DB; sau khi lưu, cung cấp dữ liệu đã xử lý qua API/socket để FE tải và cập nhật liên tục.

### FE Dev

- ☐ Not done — **FE-01:** Xây dựng toàn bộ giao diện, design system, keyframe, animation và UI/UX; phối hợp BA về bài toán trình bày và Data Agent về ý nghĩa/cấu trúc thông tin.
- ☐ Not done — **FE-02:** Chỉ tải dữ liệu đã xử lý từ DB thông qua API/socket của BE; cập nhật liên tục và thể hiện đúng các trạng thái của luồng người dùng.

## 6. QC Agent — audit liên tục và kiểm tra lại

- ☐ Not done — **QC-01:** Đọc kế hoạch BAData hiện hành, toàn bộ file trong `docs/execute/` và toàn bộ tài liệu lưu của Architect. Đối chiếu yêu cầu, bằng chứng thực thi và sản phẩm thật trong từng vòng.

| Trạng thái | Nhóm audit | Nội dung và bằng chứng cần có |
|---|---|---|
| ☐ Not done | **QC-A — Audit_A: Visual** | Dùng Chromium + Playwright; tương tác với giao diện và IDE. Chụp screenshot liên tục theo đường dẫn ở mục 2, tăng số ảnh để giữ bằng chứng. Phân tích bố cục, mật độ phân bố, UI/UX và mức đáp ứng yêu cầu; chỉ PASS khi đạt. |
| ☐ Not done | **QC-B — Audit_B: Console** | Mở Developer Tools/console; thực hiện các luồng kiểm thử và kiểm tra lỗi/log để xác nhận trạng thái không lỗi trong phạm vi đã chạy. |
| ☐ Not done | **QC-C — Audit_C: Data Presentation** | Kiểm tra thông tin nội bộ hoặc người dùng không cần/không nên thấy trên giao diện; thứ bậc chính/phụ; phân loại, nhóm, khả năng so sánh và cách trình bày nhất quán của các nội dung cùng loại. |
| ☐ Not done | **QC-D — Audit_D: Validation** | Kiểm tra mọi đầu vào, tình huống thiếu/sai/trùng/rỗng, misses, holes, gaps và phản hồi lỗi; đối chiếu logic của BAData. |
| ☐ Not done | **QC-E — Audit_E và các nhóm bổ sung** | Kiểm thử nội dung/thông tin, chức năng, performance, DB/API/socket, đồng bộ và phục hồi theo yêu cầu. Bổ sung nhóm kiểm tra tương tự khi phạm vi dự án có thêm tiêu chí. |

- ☐ Not done — **QC-02 — Security:** là bước kiểm thử cuối của quy trình phát triển. Tạm thời bỏ qua kiểm thử Security trong giai đoạn phát triển theo bản gốc, ghi trạng thái `DEFERRED`. Khi đến bước cuối, thực hiện kiểm thử Security và lưu kết quả; hạng mục chưa chạy không được ghi PASS hoặc dùng để chứng nhận đã kiểm tra toàn bộ. Với SaaS áp dụng mục 9: không hoãn kiểm soát tenant, quyền, secret và dữ liệu; chỉ lần kiểm thử tổng hợp có thể ở bước cuối.

- ☐ Not done — **QC-03:** Mỗi vòng QC phải chạy đủ A, B, C, D, E và các nhóm bổ sung áp dụng cho phạm vi hiện tại, ghi rõ trạng thái Security. Khi có lỗi: tạo finding gắn yêu cầu, bằng chứng và Agent phụ trách; nhận báo cáo sửa, kiểm chứng lại và kiểm tra hồi quy. Tiếp tục lưu báo cáo theo vòng, không ghi đè lịch sử.

## 7. Điều kiện phát `green_bug_free`

- ☐ Not done — **QC-04:** Hoàn thành **10 vòng không lỗi**, không còn finding mở trong phạm vi nghiệm thu; mọi kiểm tra bắt buộc của phạm vi đó đã chạy và PASS. Vòng FAIL hoặc chưa chạy không được tính vào 10 vòng.
- ☐ Not done — **QC-05:** Các vòng xác nhận còn hiệu lực đối với phiên bản yêu cầu, code và dữ liệu/schema đang nghiệm thu. Khi có thay đổi, đánh giá tác động và kiểm thử lại phần bị ảnh hưởng; không tính bằng chứng đã hết hiệu lực vào 10 vòng đạt.
- ☐ Not done — **QC-06:** Phát `green_bug_free` cho tính năng và `roundXX` cụ thể; lưu báo cáo nghiệm thu tại `docs/execute/QCAgent/roundXX.md`, ghi phạm vi, phiên bản, 10 vòng bằng chứng, kết quả từng nhóm audit và giới hạn chưa kiểm chứng.
- ☐ Not done — **QC-07:** Trong giai đoạn tạm hoãn Security, tín hiệu phải kèm `security_status: DEFERRED`, chỉ xác nhận phạm vi đã kiểm thử và cho phép chuyển tính năng. Nghiệm thu cuối toàn bộ quy trình cần Security PASS cùng các kiểm tra còn lại; Architect cập nhật HTML theo từng cổng.

`green_bug_free` xác nhận không còn lỗi đã biết trong phạm vi có bằng chứng; không dùng số vòng hoặc tín hiệu này để khẳng định những phần chưa được kiểm thử.

## 8. Thư mục đã khởi tạo và tài liệu skills

| Agent | Thư mục công việc | Tham chiếu skills |
|---|---|---|
| Architect | `docs/plan/architect/` | [Architect skills](../docs/plan/architect/skills/README.html) |
| BA + Data Engineers | `docs/plan/BAData/`; hướng dẫn BA tại `docs/execute/BA/` | [BA skills](../docs/execute/BA/skills/README.html) |
| Data Agent | `docs/execute/DataAgent/` | [Data skills](../docs/execute/DataAgent/skills/README.html) |
| BE Agent | `docs/execute/BEAgent/` | [BE skills](../docs/execute/BEAgent/skills/README.html) |
| FE Agent | `docs/execute/FEAgent/` | [FE skills](../docs/execute/FEAgent/skills/README.html) |
| QC Agent | `docs/execute/QCAgent/`; ảnh vòng đầu tại `round01/` | [QC skills](../docs/execute/QCAgent/skills/README.html) |

Xem [cấu trúc và cách sử dụng](../docs/README.html). Các thư mục mới chỉ chuẩn bị nơi làm việc; báo cáo vòng và bằng chứng được tạo khi thực thi thật. Bản cũ được giữ nguyên trong `-old/`, có manifest đường dẫn và SHA-256; script đồng bộ không render lại kho này.

## 9. Khi dùng quy trình để xây SaaS

Áp dụng thêm [checklist SaaS và cổng vận hành](../docs/plan/architect/skills/SAAS-PRODUCTION-READINESS.html): tenant, danh tính/quyền, bảo mật, dữ liệu/khôi phục, billing khi áp dụng, CI/CD, vận hành và evals AI. BAData chốt mục áp dụng, owner và bằng chứng; giữ các mốc bàn giao ở mục 2.

Trong chế độ SaaS, bảo vệ tenant, phân quyền, secret và dữ liệu phải được thiết kế/kiểm tra từ đầu; chỉ kiểm thử bảo mật tổng hợp có thể ở bước cuối. Tín hiệu tính năng có `DEFERRED` không cấp phép chạy production. Key trên bảng trạng thái là định danh/dữ liệu cần theo dõi; secret/credential lưu tại kho secret và chỉ dẫn chiếu trạng thái quản lý.
