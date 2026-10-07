# Chu trình xây dựng — 8 vai trò, 6 giai đoạn

Áp dụng cho tính năng mới, sửa lỗi, refactor và thay đổi dữ liệu, cấu hình, hạ tầng hoặc bảo mật. Mỗi chu trình có một phạm vi, phiên bản đầu vào, chủ sở hữu và bằng chứng; bao gồm Architect, BA, Data, BE, FE, QC Automation, Security và Platform. Agent tham gia phần việc liên quan; không cần chạy cả tám đồng thời.

Đây là nguồn chung về chu trình, bàn giao và cổng kiểm chứng. [Quy trình Agent](QUY-TRINH-MULTI-AGENT.html) giữ checklist vai trò và mốc vòng; [checklist SaaS](../docs/plan/architect/skills/SAAS-PRODUCTION-READINESS.html) bổ sung yêu cầu vận hành. Không sao chép chúng thành đặc tả khác.

## 1. Phạm vi và trách nhiệm

| Vai trò | Sở hữu | Phối hợp và giới hạn |
|---|---|---|
| Architect | Phạm vi, kiến trúc, phụ thuộc, phân công và quyết định cổng | Chốt lựa chọn kỹ thuật cùng các owner; quyết định release dựa trên QC, Security và Platform, không bỏ qua cổng thất bại. |
| BA + Data Engineers | Yêu cầu, luồng người dùng, acceptance và đặc tả BAData | Data Engineers hỗ trợ thiết kế dữ liệu; BA không sở hữu pipeline/deploy. |
| Data Agent | Schema, ràng buộc, tính đúng dữ liệu, migration và kiểm chứng dữ liệu | Platform thực hiện quy trình phát hành/khôi phục; Data xác nhận dữ liệu và tenant đúng sau mỗi thao tác. |
| BE Agent | Nghiệp vụ server, API/socket, tích hợp và kiểm thử phần triển khai | Đối chiếu quyền với Security, hợp đồng với Data/FE và vận hành với Platform. |
| FE Agent | Giao diện, tương tác, design system và kiểm thử phần triển khai | BA chốt ý nghĩa/luồng; FE dùng hợp đồng BE, không truy cập DB trực tiếp. |
| QC Automation | Thiết kế kiểm thử độc lập, regression, API/E2E, visual và nghiệm thu | Agent thực thi tự kiểm tra phần mình; QC kiểm chứng lại, không thay Security hay Platform ký bằng chứng chuyên môn. |
| Security Agent | Threat model, review bảo mật độc lập, kiểm chứng kiểm soát và finding | Có mặt từ yêu cầu đến sau phát hành; owner triển khai sửa lỗi, Security xác minh bản sửa. |
| Platform Agent | Môi trường, CI/CD, phát hành, monitoring, backup/restore và runbook | Không thay Data chốt tính đúng migration/dữ liệu; chịu trách nhiệm vận hành và đường rollback. |

## 2. Hợp đồng công việc và truy vết

Architect mở mã chu trình `CYCLE-ID`; BAData chốt `REQ-ID`, mỗi Agent tạo `TASK-ID` liên kết về yêu cầu. Dùng hợp đồng tối thiểu dưới đây trong báo cáo hiện hành; chỉ dẫn chiếu các nguồn đã có, không chép lại toàn bộ nội dung.

| Trường | Nội dung bắt buộc |
|---|---|
| Định danh và phạm vi | `cycle_id`, `task_id`, `requirement_ids`, loại thay đổi, phần trong/ngoài phạm vi |
| Phụ trách | Owner triển khai, reviewer/Agent kiểm chứng, người nhận bàn giao |
| Đầu vào và phụ thuộc | Phiên bản BAData/kiến trúc, contract API/schema, task cần hoàn thành trước |
| Kết quả và acceptance | Artifact cần tạo, tình huống đạt/thất bại, ngưỡng và cổng áp dụng |
| Quyền sửa | File/thư mục phụ trách, branch/worktree, file dùng chung và người tích hợp |
| Trạng thái | `☐ Not done` hoặc `☑ Done`; giai đoạn hiện tại, blocker/lý do và bước tiếp theo |
| Bằng chứng | Commit/build, schema/config/model khi áp dụng, môi trường, lệnh/test, kết quả và đường dẫn artifact đã loại bỏ secret |
| Bàn giao | Output version, finding còn mở, giới hạn kiểm chứng, receiver và kết quả nhận/từ chối |

- ☐ Not done — **CYCLE-01:** Lập hợp đồng và ma trận `REQ-ID → TASK-ID → TEST-ID → evidence → gate`; mỗi yêu cầu áp dụng có owner và cách kiểm chứng.
- ☐ Not done — **CYCLE-02:** QC, Security và Platform xác định kiểm tra thuộc phạm vi, rủi ro và ngưỡng trước khi triển khai. Mục không áp dụng ghi lý do, phạm vi và người xác nhận; không tự đánh dấu Done/PASS.
- ☐ Not done — **CYCLE-03:** Chỉ chuyển task sang `☑ Done` khi output và bằng chứng đạt cổng của task. Nếu đầu vào thay đổi hoặc test thất bại, đưa phần bị ảnh hưởng về `☐ Not done`, ghi lý do và giữ lịch sử.

`☐ Not done` bao gồm chưa làm, đang làm, bị chặn và thiếu bằng chứng. Blocker là metadata, không tạo thêm ký hiệu TODO. Không ghi Done chỉ vì đã viết code hoặc đủ số vòng.

## 3. Sáu giai đoạn trong mỗi chu trình

| Giai đoạn & cổng | Triển khai (owner) | Kiểm chứng (reviewer) | Bằng chứng cho phép qua cổng |
|---|---|---|---|
| **1. Yêu cầu và đánh giá tác động** | Architect/BA chốt mục tiêu, phạm vi và acceptance; Data/BE/FE xác định ảnh hưởng. | QC lập tình huống; Security xác định threat/tenant/quyền; Platform xác định môi trường, deploy và vận hành bị tác động. | Hợp đồng có owner, phụ thuộc, rủi ro, mục áp dụng và các ngưỡng nghiệm thu (CYCLE-01). |
| **2. Thiết kế và khóa hợp đồng — G1** | Architect chốt kiến trúc; BA chốt luồng; Data chốt schema/migration; BE/FE chốt API/socket và trạng thái UI. | QC, Security, Platform review thiết kế trước khi khóa. | **G1 — Đặc tả sẵn sàng:** acceptance/test rõ, contract có phiên bản, kiểm soát bảo mật từ đầu, kế hoạch phát hành/khôi phục phù hợp. Chưa chốt phần phụ thuộc thì chưa triển khai phần đó. |
| **3. Triển khai một luồng FE–BE–DB thật** | Data/BE/FE xây phần liên quan và tự kiểm tra; tích hợp một hành trình qua giao diện, API và DB nếu tính năng có cả ba lớp. | Security review thay đổi; Platform chuẩn bị pipeline/môi trường; QC chạy kiểm tra sớm và hồi quy. | Có output đúng và dữ liệu đã lưu/đọc qua hệ thống thật. Mock hỗ trợ phát triển sớm nhưng không thay bằng chứng tích hợp. Thay đổi chỉ ảnh hưởng một lớp kiểm chứng luồng bị ảnh hưởng. |
| **4. Staging và kiểm chứng độc lập — G2** | Data/BE/FE sửa finding do QC/Security/Platform trả; tự kiểm tra phần mình triển khai. | QC chạy acceptance, regression và kiểm tra lỗi; Security kiểm chứng kiểm soát/finding; Platform chạy pipeline, smoke, hiệu năng/phục hồi theo rủi ro; Data xác minh migration và dữ liệu. | **G2 — Tính năng/staging đạt:** các kiểm tra bắt buộc PASS, không còn finding chắn; đủ vòng hiện hành và evidence còn hiệu lực. QC phát `green_bug_free` có phạm vi. |
| **5. Phát hành — G3** | Platform chuẩn bị artifact/migration/rollback và kế hoạch; triển khai trong phạm vi người dùng đã cho phép sau khi có quyết định. | Data xác nhận migration; QC xác nhận phạm vi kiểm thử (release candidate); Security xác nhận kiểm tra bắt buộc; Architect xét go/no-go. | **G3 — Production được phép phát hành:** ba xác nhận QC/Security/Platform cùng dữ liệu cần thiết đều đạt; owner, alert, runbook, recovery sẵn dùng. |
| **6. Sau phát hành và phản hồi** | Platform chạy smoke theo bản triển khai, triển khai rollback/recovery khi vượt ngưỡng; BE/FE/Data sửa finding. | Platform theo dõi SLO/lỗi/chi phí; QC xác minh hành trình; Data kiểm dữ liệu; Security kiểm tra ảnh hưởng bảo mật; BA/Architect tiếp nhận phản hồi. | **Checkpoint sau deploy:** ghi release đã xác minh hoặc kích hoạt recovery/rollback. Lỗi mới mở finding và chu trình sửa; bổ sung regression, test bảo mật hoặc runbook liên quan. |

Security và Platform tham gia đánh giá trong **mọi chu trình**; loại kiểm tra/độ sâu tùy thay đổi và rủi ro, không đặt một số vòng mới cho hai vai trò này. Không hoãn kiểm soát tenant, quyền, secret hoặc dữ liệu đến cuối. QC Automation là vai trò xuyên suốt, không phải chỉ chạy ở giai đoạn 4.

## 4. Quy tắc cổng và bằng chứng

- ☐ Not done — **GATE-01:** Giữ mốc **Architect 5; BAData 5; Data 2; BE 2; FE 2; QC 10 vòng đạt** theo quy trình hiện hành. Vòng phải có kết quả và góc kiểm tra; không thêm quota cho Security/Platform. Thay đổi sau nghiệm thu phải đánh giá tác động và kiểm tra lại; bằng chứng cũ chỉ tiếp tục dùng cho phần được xác nhận còn hiệu lực.

  Mốc số vòng giữ nguyên không giảm: **5 vòng** của Architect và BA + Data Engineers là các vòng **bổ sung và rà soát** đối chiếu yêu cầu, hoàn thiện đặc tả/kiến trúc trước khi khóa; **2 vòng** của Data, BE, FE là vòng **thực thi và recheck gating** (triển khai xong kiểm tra lại theo hợp đồng); **10 vòng** của QC là vòng **xác nhận không lỗi** độc lập. Security và Platform theo cổng G1/G2/G3/checkpoint sau deploy, không có số vòng tối thiểu. Bảng định nghĩa ai triển khai, ai kiểm chứng và bằng chứng nào cho phép qua từng cổng:

  | Vai trò (mốc vòng) | Cổng ứng | Triển khai (owner) | Kiểm chứng (reviewer) | Bằng chứng cho phép qua cổng |
  |---|---|---|---|---|
  | Architect (5 vòng bổ sung, rà soát) | G1 → G3 | Lập kế hoạch, chốt task contract, phân công, quyết định cổng | BA/Data Engineers, QC, Security, Platform đối chiếu mỗi vòng | `arch_final_roundXX.md` + bản đồ yêu cầu → task → evidence → gate; cổng chưa đạt không ghi `production_release_approved`. |
  | BA + Data Engineers (5 vòng bổ sung, rà soát) | G1 | Nghiên cứu, bóc tách tính năng, chốt acceptance và validation | Architect, Data Agent, BE/FE, Security, Platform | `docs/plan/BAData/roundXX.md`; đặc tả, acceptance, phụ thuộc và tiêu chí đã chốt, có phiên bản. |
  | Data Agent (2 vòng thực thi và recheck gating) | G3, checkpoint sau deploy | Schema, ràng buộc, migration, import/export, tính đúng dữ liệu | QC, Security, Platform (Data tự kiểm tra phần mình) | Migration/schema đã chạy, dữ liệu/tenant đúng sau thao tác, RPO/RTO đo được. |
  | BE Dev (2 vòng thực thi và recheck gating) | G2, G3 | API/socket, continue/zombie/reopen, retry/idempotency, log/metric, health check | QC, Security, Platform, FE (hợp đồng API) | API/socket đã lưu/xử lý qua DB thật; kiểm tra quyền/tenant, timeout, lỗi một phần PASS. |
  | FE Dev (2 vòng thực thi và recheck gating) | G2, G3 | Giao diện, loading/empty/error/permission/reconnect, accessibility | QC (E2E/visual), Security (không lộ thông tin), Platform (build/deploy) | Hành trình FE→BE→DB thật; thay đổi API/schema đã đồng bộ trước nghiệm thu. |
  | QC Automation (10 vòng xác nhận không lỗi) | G2, G3, checkpoint | Thiết kế ca kiểm thử, regression, tự động hóa A–E | Agent thực thi (kiểm chứng bản sửa), Security, Platform, Data | 10 vòng không lỗi, audit A–E PASS, `green_bug_free` có phạm vi, release candidate đã xác nhận. |
  | Security Agent (theo cổng, không số vòng) | G1, G2, G3, checkpoint | Threat model, review, kiểm tra quyền/tenant/secret/dữ liệu | QC đối chiếu, Architect quyết định; không tự phê duyệt phần mình triển khai | Kiểm tra bắt buộc đã chạy và đạt trên phiên bản nghiệm thu; không còn finding chắn; không được PASS khi chưa chạy. |
  | Platform Agent (theo cổng, không số vòng) | G1, G2, G3, checkpoint | Môi trường, CI/CD, deploy, migration, backup/restore, monitoring, runbook | QC, Security, Data, Architect | Staging/migration/rollback/restore, monitoring/runbook phù hợp; smoke và quan sát sau deploy đạt. |
- ☐ Not done — **GATE-02:** Ghi cùng một phiên bản nghiệm thu ở mỗi cổng: commit/build, schema/config và model/prompt/tool nếu liên quan; lưu lệnh, môi trường, kết quả, artifact, finding và người kiểm chứng. Evidence của phiên bản khác không tự được dùng thay.
- ☐ Not done — **GATE-03:** Phân biệt `green_bug_free` của tính năng với quyết định release production. Không phát G3 khi kiểm tra bắt buộc còn thiếu, FAIL hoặc finding chặn chưa đóng; Architect không ghi đè các điều kiện này bằng quyết định chủ quan.
- ☐ Not done — **GATE-04:** Chốt trước cửa sổ theo dõi sau deploy, tín hiệu thành công/thất bại, ngưỡng rollback và người xử lý. Trước khi xác minh xong, không ghi công việc sau deploy Done.

Số vòng không thay độ phủ. Tình huống theo phạm vi gồm chức năng, dữ liệu, quyền/tenant, validation, visual/a11y, concurrency, retry/reconnect, lỗi một phần, hiệu năng và recovery; Security/QC/Platform ghi rõ mục nào cần chạy và vì sao. `green_bug_free` chỉ xác nhận không còn lỗi đã biết trong phạm vi có bằng chứng.

## 5. Phối hợp file và xử lý blocker

1. Architect phân công mỗi file có một writer tại một thời điểm; Agent khác gửi đề xuất cho owner. Sử dụng branch/worktree riêng khi song song; người tích hợp chốt thay đổi và kiểm tra lại phần tích hợp.
2. BAData giữ yêu cầu; hợp đồng schema/API dẫn chiếu phiên bản đã chốt. Các Agent báo cáo delta, kết quả và evidence. HTML trạng thái đọc nguồn/báo cáo hiện hành, không tự trở thành nguồn yêu cầu khác.
3. Khi input thiếu, test thất bại hoặc có mâu thuẫn: ghi blocker kèm tác động, bằng chứng và bên cần xử lý; tiếp tục việc độc lập. Không suy đoán hợp đồng hoặc đánh dấu PASS để vượt cổng.
4. Sửa lỗi theo owner của lớp gây lỗi, rồi receiver kiểm chứng lại và QC chạy hồi quy. Architect điều chỉnh phạm vi/thiết kế cùng BA và owner; thay đổi làm mất hiệu lực bằng chứng phải được đánh dấu rõ.
5. Lưu quyết định bàn giao, đầu vào/đầu ra và lịch sử theo `roundXX.md` trong thư mục vai trò; Security tại `docs/execute/SecurityAgent/`, Platform tại `docs/execute/PlatformAgent/`. Báo cáo phải phân biệt đánh giá tài liệu với phép thử trên sản phẩm thật.

## 6. Trường hợp áp dụng và chuyên gia bổ sung

**Thay đổi chỉ tài liệu:** vẫn có hợp đồng, owner, review QC/Security/Platform về phần liên quan, kiểm tra cấu trúc/liên kết/render/secret và artifact cuối. Ghi G3 và checkpoint sau deploy **không áp dụng** với lý do không phát hành ứng dụng; việc commit/push tài liệu không chứng nhận SaaS. Không chạy giả test FE–BE–DB, restore hoặc production để lấy dấu Done.

**Product Design Specialist:** Architect kích hoạt khi cần nghiên cứu người dùng, thiết kế tương tác phức tạp, UX/a11y chuyên sâu. BA sở hữu yêu cầu/acceptance, FE sở hữu triển khai; chuyên gia bổ sung evidence thiết kế, không tạo nguồn đặc tả trùng.

**AI Evals Specialist:** kích hoạt khi sản phẩm dùng AI hoặc thay đổi model/prompt/tool ảnh hưởng hành vi. Chốt dataset, baseline, metric/ngưỡng, rủi ro, latency/cost và fallback; phối hợp QC/Security kiểm chứng. Không bắt buộc vai trò này chỉ vì đội xây dựng dùng Agent viết code.

Các specialist tham gia đúng task và rủi ro, báo cáo vào chu trình hiện hành; không bổ sung quota vòng hoặc tự thay owner/cổng. Checklist trong tài liệu này khởi tạo `☐ Not done`, chờ dự án và bằng chứng thật.
