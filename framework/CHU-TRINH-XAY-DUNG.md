# Chu trình xây dựng — 8 vai trò, 6 giai đoạn

Áp dụng cho tính năng mới, sửa lỗi, refactor và thay đổi dữ liệu, cấu hình, hạ tầng hoặc bảo mật. Mỗi chu trình có một phạm vi, phiên bản đầu vào, chủ sở hữu và bằng chứng; bao gồm Architect, BA, Data, BE, FE, QC Automation, Security và Platform. Agent tham gia phần việc liên quan; không cần chạy cả tám đồng thời.

Đây là nguồn chung về chu trình, bàn giao và cổng kiểm chứng. [Quy trình Agent](QUY-TRINH-MULTI-AGENT.html) giữ checklist vai trò và mốc vòng; [checklist SaaS](../docs/plan/architect/skills/SAAS-PRODUCTION-READINESS.html) bổ sung yêu cầu vận hành. Không sao chép chúng thành đặc tả khác.

## 1. Phạm vi và trách nhiệm

| Vai trò | Sở hữu | Phối hợp và giới hạn |
|---|---|---|
| Architect | Phạm vi, kiến trúc, phụ thuộc, phân công và quyết định cổng | Chốt lựa chọn kỹ thuật cùng các owner; quyết định release dựa trên QC, Security và Platform, không bỏ qua cổng thất bại. |
| BA + Data Engineers | Nhu cầu, kế hoạch thông tin, yêu cầu, luồng người dùng, acceptance và đặc tả BAData | BA chủ trì; FE/Data/QC review trình bày, ý nghĩa dữ liệu và kiểm chứng theo phần áp dụng. BA không sở hữu pipeline/deploy. |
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
| Git và plan baseline | Repo/base/upstream, trạng thái sync, đường dẫn/version plan, kết quả recheck bổ sung, branch mới và SHA plan đã commit/push; thứ tự phần việc và phần duy nhất đang triển khai theo mục 7 |
| Trạng thái | `☐ Not done` hoặc `☑ Done`; giai đoạn hiện tại, blocker/lý do và bước tiếp theo |
| Bằng chứng | Commit/build, schema/config/model khi áp dụng, môi trường, lệnh/test, kết quả và đường dẫn artifact đã loại bỏ secret |
| Bàn giao | Output version, finding còn mở, giới hạn kiểm chứng, receiver và kết quả nhận/từ chối |

- ☐ Not done — **CYCLE-01:** Lập hợp đồng và ma trận `REQ-ID → TASK-ID → implementation (file/commit) → TEST-ID → evidence → gate`; với phần có giao diện hoặc thay đổi thông tin người dùng thấy, nối thêm `nguồn input → NEED-ID → INFO-ID → REQ-ID` từ [kế hoạch thông tin BAData](../docs/execute/BA/skills/MAU-KE-HOACH-THONG-TIN.html#bang-ke-hoach-thong-tin). Mỗi phần áp dụng có owner và cách kiểm chứng. Architect giữ bản đồ trong báo cáo/kế hoạch hiện hành, các Agent dẫn chiếu cùng bản.
- ☐ Not done — **CYCLE-02:** QC, Security và Platform xác định kiểm tra thuộc phạm vi, rủi ro và ngưỡng trước khi triển khai. Mục không áp dụng ghi lý do, phạm vi và người xác nhận; không tự đánh dấu Done/PASS.
- ☐ Not done — **CYCLE-03:** Chỉ chuyển task sang `☑ Done` khi output và bằng chứng đạt cổng của task. Nếu đầu vào thay đổi hoặc test thất bại, đưa phần bị ảnh hưởng về `☐ Not done`, ghi lý do và giữ lịch sử.

`☐ Not done` bao gồm chưa làm, đang làm, bị chặn và thiếu bằng chứng. Blocker là metadata, không tạo thêm ký hiệu TODO. Không ghi Done chỉ vì đã viết code hoặc đủ số vòng.

## 3. Sáu giai đoạn trong mỗi chu trình

| Giai đoạn & cổng | Triển khai (owner) | Kiểm chứng (reviewer) | Bằng chứng cho phép qua cổng |
|---|---|---|---|
| **1. Yêu cầu và đánh giá tác động** | Architect/BA làm rõ vai trò/bối cảnh, mục tiêu/tác vụ, phạm vi và acceptance; BA mở các nhánh thông tin cần/có thể cần, ghi căn cứ và phần chưa xác minh; Data/BE/FE xác định ảnh hưởng. | QC lập tình huống; Security xác định threat/tenant/quyền; Platform xác định môi trường, deploy và vận hành bị tác động. | Hợp đồng có owner, phụ thuộc, rủi ro, mục áp dụng và các ngưỡng nghiệm thu (CYCLE-01); kế hoạch thông tin cho phần giao diện theo BA-07. |
| **2. Thiết kế và khóa hợp đồng — G1** | Architect chốt kiến trúc; BA chốt nhu cầu/luồng và kế hoạch thông tin; FE chốt trình bày/tương tác/SSOT; Data chốt ý nghĩa dữ liệu/schema/migration; BE/FE chốt API/socket và trạng thái UI. | BA/FE/Data/QC xác nhận phần áp dụng của kế hoạch thông tin cùng phiên bản; QC, Security, Platform review thiết kế theo phạm vi. | **G1 — Đặc tả sẵn sàng:** acceptance/test rõ, contract có phiên bản, kiểm soát bảo mật và kế hoạch phát hành/khôi phục phù hợp. Với phần có giao diện hoặc thay đổi thông tin người dùng thấy, có truy vết NEED-ID/INFO-ID, mức cần/độ chắc, căn cứ lựa chọn thông tin/media/SSOT và phép kiểm; phần thiết yếu chưa chốt chặn phần phụ thuộc. Giả thuyết có owner/cách xác minh, không tự thành yêu cầu đã xác nhận. Phần thuần kỹ thuật ghi lý do không áp dụng kế hoạch thông tin. |
| **3. Triển khai một luồng FE–BE–DB thật** | Data/BE/FE xây phần liên quan và tự kiểm tra; tích hợp một hành trình qua giao diện, API và DB nếu tính năng có cả ba lớp. | Security review thay đổi; Platform chuẩn bị pipeline/môi trường; QC chạy kiểm tra sớm và hồi quy. | Có output đúng và dữ liệu đã lưu/đọc qua hệ thống thật. Mock hỗ trợ phát triển sớm nhưng không thay bằng chứng tích hợp. Thay đổi chỉ ảnh hưởng một lớp kiểm chứng luồng bị ảnh hưởng. |
| **4. Staging và kiểm chứng độc lập — G2** | Data/BE/FE sửa finding do QC/Security/Platform trả; tự kiểm tra phần mình triển khai. | QC chạy acceptance, regression và kiểm tra lỗi; với UI đối chiếu kế hoạch thông tin trên bản render, khả năng tìm/hiểu/hành động và trạng thái dữ liệu; Security kiểm chứng kiểm soát/finding; Platform chạy pipeline, smoke, hiệu năng/phục hồi theo rủi ro; Data xác minh migration và dữ liệu. | **G2 — Tính năng/staging đạt:** các kiểm tra bắt buộc PASS, không còn finding chắn; đủ vòng hiện hành và evidence còn hiệu lực. QC ghi phạm vi kiểm chứng và phần chưa nghiên cứu với người dùng, không lấy build/click/visual đạt thay bằng chứng nhu cầu. QC phát `green_bug_free` có phạm vi. |
| **5. Phát hành — G3** | Platform chuẩn bị artifact/migration/rollback và kế hoạch; triển khai trong phạm vi người dùng đã cho phép sau khi có quyết định. | Data xác nhận migration; QC xác nhận phạm vi kiểm thử (release candidate); Security xác nhận kiểm tra bắt buộc; Architect xét go/no-go. | **G3 — Production được phép phát hành:** ba xác nhận QC/Security/Platform cùng dữ liệu cần thiết đều đạt; owner, alert, runbook, recovery sẵn dùng. |
| **6. Sau phát hành và phản hồi** | Platform chạy smoke theo bản triển khai, triển khai rollback/recovery khi vượt ngưỡng; BE/FE/Data sửa finding. | Platform theo dõi SLO/lỗi/chi phí; QC xác minh hành trình; Data kiểm dữ liệu; Security kiểm tra ảnh hưởng bảo mật; BA/Architect tiếp nhận phản hồi. | **Checkpoint sau deploy:** ghi release đã xác minh hoặc kích hoạt recovery/rollback. Lỗi mới mở finding và chu trình sửa; bổ sung regression, test bảo mật hoặc runbook liên quan. |

Security và Platform tham gia đánh giá trong **mọi chu trình**; loại kiểm tra/độ sâu tùy thay đổi và rủi ro, không đặt một số vòng mới cho hai vai trò này. Không hoãn kiểm soát tenant, quyền, secret hoặc dữ liệu đến cuối. QC Automation là vai trò xuyên suốt, không phải chỉ chạy ở giai đoạn 4.

## 4. Quy tắc cổng và bằng chứng

- ☐ Not done — **GATE-01:** Giữ mốc **Architect 5 và BAData 5 vòng bổ sung/rà soát; Data, BE, FE mỗi vai trò 2 vòng thực thi/recheck gating; QC 10 vòng xác nhận không lỗi**. Đường dẫn và điều kiện bàn giao nằm tại [mục 2 quy trình Agent](QUY-TRINH-MULTI-AGENT.html#2-luong-ban-giao-va-noi-luu); bảng giai đoạn phía trên định nghĩa owner, reviewer và bằng chứng từng cổng. Không thêm quota cho Security/Platform. Thay đổi sau nghiệm thu phải đánh giá tác động và kiểm tra lại; bằng chứng cũ chỉ tiếp tục dùng cho phần được xác nhận còn hiệu lực.
- ☐ Not done — **GATE-02:** Ghi cùng một phiên bản nghiệm thu ở mỗi cổng: commit/build, schema/config và model/prompt/tool nếu liên quan; lưu lệnh, môi trường, kết quả, artifact, finding và người kiểm chứng. Evidence của phiên bản khác không tự được dùng thay.
- ☐ Not done — **GATE-03:** Phân biệt `green_bug_free` của tính năng với `production_release_approved` tại G3. Không phát G3 khi kiểm tra bắt buộc còn thiếu, FAIL hoặc finding chặn chưa đóng; Architect không ghi đè các điều kiện này bằng quyết định chủ quan. Người triển khai không tự ký kiểm chứng độc lập; nếu QC/Security sửa code hoặc cấu hình, giao reviewer độc lập kiểm chứng bản sửa đó.
- ☐ Not done — **GATE-04:** Chốt trước cửa sổ theo dõi sau deploy, tín hiệu thành công/thất bại, ngưỡng rollback và người xử lý. Trước khi xác minh xong, không ghi công việc sau deploy Done.

Số vòng không thay độ phủ. Tình huống theo phạm vi gồm chức năng, dữ liệu, quyền/tenant, validation, visual/a11y, concurrency, retry/reconnect, lỗi một phần, hiệu năng và recovery; Security/QC/Platform ghi rõ mục nào cần chạy và vì sao. `green_bug_free` chỉ xác nhận không còn lỗi đã biết trong phạm vi có bằng chứng.

## 5. Phối hợp file và xử lý blocker

1. Architect phân công mỗi file có một writer tại một thời điểm; Agent khác gửi đề xuất cho owner. Theo mục 7, chỉ có một phần/TASK-ID đang triển khai; review/phân tích có thể hỗ trợ phần đó nhưng không mở phần implementation khác. Branch/worktree giúp cô lập file, không tự cấp phép triển khai nhiều phần đồng thời.
2. BAData giữ yêu cầu; hợp đồng schema/API dẫn chiếu phiên bản đã chốt. Các Agent báo cáo delta, kết quả và evidence. HTML trạng thái đọc nguồn/báo cáo hiện hành, không tự trở thành nguồn yêu cầu khác.
3. Khi input thiếu, test thất bại hoặc có mâu thuẫn: ghi blocker kèm tác động, bằng chứng và bên cần xử lý; chỉ tiếp tục kiểm tra/phân tích hoặc việc không bị chặn trong cùng phần hiện tại. Không mở phần implementation tiếp theo khi phần trước chưa qua checkpoint mục 7. Không suy đoán hợp đồng hoặc đánh dấu PASS để vượt cổng.
4. Sửa lỗi theo owner của lớp gây lỗi, rồi receiver kiểm chứng lại và QC chạy hồi quy. Architect điều chỉnh phạm vi/thiết kế cùng BA và owner; thay đổi làm mất hiệu lực bằng chứng phải được đánh dấu rõ.
5. Lưu quyết định bàn giao, đầu vào/đầu ra và lịch sử theo `roundXX.md` trong thư mục vai trò; Security tại `docs/execute/SecurityAgent/`, Platform tại `docs/execute/PlatformAgent/`. Báo cáo phải phân biệt đánh giá tài liệu với phép thử trên sản phẩm thật.
6. Sau mỗi bàn giao, lỗi chặn hoặc trước khi dừng/chuyển phiên làm việc, lưu **checkpoint** trong báo cáo: `cycle/task`, phiên bản đầu vào/commit/schema/config, branch/worktree, file đã sửa và chưa commit, kết quả/bằng chứng còn hiệu lực, blocker, owner, bước tiếp theo và lệnh cần chạy. Khi tiếp tục, đọc checkpoint, kiểm tra Git/đầu vào/thay đổi thực tế và xác minh lại phần bị ảnh hưởng; không khởi động lại toàn bộ hoặc dùng kết quả hết hiệu lực.
7. Chốt giới hạn thời gian/chi phí và thử lại trong task contract. Mặc định **không lặp cùng lỗi với cùng cách làm quá 2 lần**: lưu bằng chứng, đổi giả thuyết/phương án hoặc chuyển blocker cho Architect và owner phụ thuộc; tiếp tục phần độc lập. Đây là giới hạn thử lại vô ích, không rút ngắn số vòng rà soát bắt buộc hay cho phép bỏ cổng. Chỉ cần hỏi người dùng khi thiếu quyết định/đầu vào ngoài thẩm quyền đã giao.

## 6. Trường hợp áp dụng và chuyên gia bổ sung

**Thay đổi chỉ tài liệu:** vẫn có hợp đồng, owner, review QC/Security/Platform về phần liên quan, kiểm tra cấu trúc/liên kết/render/secret và artifact cuối. Ghi G3 và checkpoint sau deploy **không áp dụng** với lý do không phát hành ứng dụng; việc commit/push tài liệu không chứng nhận SaaS. Không chạy giả test FE–BE–DB, restore hoặc production để lấy dấu Done.

**Product Design Specialist:** Architect kích hoạt khi cần nghiên cứu người dùng, thiết kế tương tác phức tạp, UX/a11y chuyên sâu. BA sở hữu yêu cầu/acceptance, FE sở hữu triển khai; chuyên gia bổ sung evidence thiết kế, không tạo nguồn đặc tả trùng.

**AI Evals Specialist:** kích hoạt khi sản phẩm dùng AI hoặc thay đổi model/prompt/tool ảnh hưởng hành vi. Chốt dataset, baseline, metric/ngưỡng, rủi ro, latency/cost và fallback; phối hợp QC/Security kiểm chứng. Không bắt buộc vai trò này chỉ vì đội xây dựng dùng Agent viết code.

Các specialist tham gia đúng task và rủi ro, báo cáo vào chu trình hiện hành; không bổ sung quota vòng hoặc tự thay owner/cổng. Checklist trong tài liệu này khởi tạo `☐ Not done`, chờ dự án và bằng chứng thật.

## 7. Git checkpoint và thực thi cuốn chiếu

**Nguồn:** người dùng chốt 2026-10-19. **Phạm vi:** mọi chu trình triển khai trong repository Git, gồm sửa bộ instruction. Architect chịu trách nhiệm thứ tự/plan/checkpoint; Platform hoặc owner được giao thực thi Git; reviewer kiểm plan và kết quả theo scope. Đây là policy của dự án, không là bảo đảm phần mềm đúng chỉ vì có commit.

```text
Check Git → Fetch/so sánh → Pull fast-forward nếu remote mới hơn và an toàn
→ Plan → Recheck plan thêm 1 lượt → Tạo branch mới
→ Commit plan đã recheck → Push và xác minh remote
→ Làm phần 1 → Kiểm/recheck → Cập nhật hiện trạng → Commit checkpoint
→ Làm phần 2 → Kiểm/recheck → Cập nhật hiện trạng → Commit checkpoint → …
```

**Ngoại lệ chung:** khi không có repo/remote/quyền cần thiết hoặc chưa xác định base, ghi blocker và owner xử lý; không giả commit/push hoặc tự đổi remote. Dự án chủ động không dùng Git cần quyết định phạm vi riêng của người dùng. Nhiều Agent có thể đọc/review phần hiện tại; triển khai nhiều phần cùng lúc chỉ khi người dùng đổi yêu cầu này rõ ràng và plan được cập nhật. Các cổng chất lượng/role hiện hành vẫn áp dụng; một lượt recheck plan bổ sung không thay các vòng kiểm chứng sản phẩm. Quyền Git đã được giao thì dùng tiếp, không xin lại; nếu chưa có quyền push thì hoàn thiện plan/diff cục bộ rồi báo đúng blocker.

| Mã / cách thực thi | Tiêu chí fail hoặc chặn | Bằng chứng verify |
|---|---|---|
| **GIT-01 — Check trước sửa:** xác định repo root, branch/upstream, remote đích, `status`, staged/unstaged/untracked và tác vụ Git dở dang; fetch remote đã chỉ định rồi so sánh local/base với remote. | Repo/base/remote chưa rõ, fetch lỗi, merge/rebase còn dở hoặc chưa phân biệt thay đổi người dùng với thay đổi task. Không tự stash/reset/clean hay stage toàn repo để vượt chặn. | Repo/branch/base SHA, trạng thái working tree, fetch result và số ahead/behind; không ghi credential. |
| **GIT-02 — Đồng bộ có điều kiện:** remote đi trước và local có thể fast-forward an toàn thì dùng `git pull --ff-only <remote> <base>` hoặc thao tác fast-forward tương đương trên đúng base. `0/0` thì ghi đã mới nhất, không tạo merge vô ích. | Dirty không an toàn, local ahead/diverged hoặc remote rewrite: giữ nguyên thay đổi, reconcile/checkpoint và chốt cách xử lý trước; không tự rebase/reset hoặc kéo base vào nhánh task đang chạy như bước đồng bộ mặc định. | Trạng thái trước/sau; HEAD/base sau cập nhật; quyết định reconcile khi cần. |
| **GIT-03 — Plan và recheck:** plan lưu bền vững, chia phần nhỏ theo thứ tự, owner/file boundary/dependency, acceptance/checks, rollback/risk và trạng thái. Review lại plan thêm một lượt trước baseline commit. | Thiếu phần/điều kiện kiểm, có blocker chưa đóng hoặc không có kết quả recheck thực tế. Sửa finding rồi xác minh closure; không gọi đủ một lượt là đủ chất lượng. | Plan path/version, reviewer thực tế, findings/closure và quyết định recheck; nêu kiêm nhiệm hoặc giới hạn independence. |
| **GIT-04 — Branch mới, commit và push plan:** sau recheck, tạo branch mới từ base đã đồng bộ; kiểm staged diff rồi commit đúng plan cùng bản render cần thiết, push và thiết lập upstream. | Branch đã tồn tại/không đúng base, staged file ngoài owner, plan chưa recheck, push chưa thành công hoặc SHA remote không khớp baseline plan. Chưa cho bắt đầu implementation; không commit plan trực tiếp lên main. | Base/branch, plan commit SHA, push result và SHA đọc lại từ remote. |
| **GIT-05 — Một phần triển khai:** Architect chọn đúng một phần/TASK-ID active. Owner triển khai, phối hợp các role theo phụ thuộc và kiểm phần đó; không mở thêm implementation khác dù file không đụng nhau. | Phần trước chưa có acceptance/checks, state hoặc commit checkpoint mà đã làm phần sau; blocker bị né bằng mở việc khác. | Task order, active part, owner và checkpoints liên tiếp. |
| **GIT-06 — Xong phần nào commit phần đó:** đọc actual của checks, xử lý findings chặn và regression bị ảnh hưởng; cập nhật state rồi stage đúng owned paths, đọc staged diff và commit một kết quả có ý nghĩa. Chỉ chuyển phần sau khi commit thành công. | Check bắt buộc thiếu/FAIL, commit chỉ gồm thay đổi dở dang không đủ acceptance, diff chứa phần việc khác hoặc commit thất bại. Commit WIP nếu cần bảo toàn vẫn không mở gate phần tiếp theo. | Criterion/test/evidence của part, current state, staged diff và commit SHA; checkpoint sau ghi SHA vừa tạo, không sửa commit để nhúng hash của chính nó. |
| **GIT-07 — Push checkpoint và xác minh:** ghi policy push trong task contract; mặc định push từng checkpoint khi quyền/remote đã có, rồi xác minh remote chứa commit. Nếu push là điều kiện chuyển phần thì phải hoàn tất trước phần tiếp theo. | Auth/network/non-fast-forward/protected-branch/CI bắt buộc chặn: giữ commit local, ghi blocker/remote result, reconcile rồi thử lại theo quyền. Không force-push hoặc viết lại lịch sử remote để vượt lỗi. | Local/remote SHA hoặc quan hệ ancestor đã kiểm, push receipt; lỗi và owner xử lý khi chưa lên remote. |
| **GIT-08 — Resume và đổi plan:** đọc checkpoint, kiểm lại Git và phần đang làm, đối chiếu evidence/version trước khi tiếp tục. Thay scope/thứ tự/acceptance/base phải review tác động, recheck phần plan đổi, commit/push baseline mới trước implementation phụ thuộc. | Tin trạng thái cũ mà không đối chiếu; dùng proof cũ cho artifact đã đổi; plan/local/remote khác nhau chưa reconcile. | Plan version/commit, trạng thái thực tế, evidence còn hiệu lực, phần tiếp theo và quyết định thay đổi. |

**Checkpoint tối thiểu:** repo, remote đích, branch/upstream, base SHA, HEAD và remote SHA đã xác minh; plan path/version, recheck result, plan baseline commit; phần hiện tại/đã đóng/tiếp theo và owner; files/staged/uncommitted; checks/evidence/findings; commit từng phần, push status, blocker và next action. Dùng nguồn trạng thái hiện hành, không dựng bảng Git riêng mâu thuẫn với tracker.

Commit/push là bằng chứng lưu và đồng bộ source. Chúng không thay acceptance, `green_bug_free`, merge vào main, quyền deploy hoặc kiểm chứng sau phát hành; các cổng ở mục 3–4 vẫn tách biệt.
