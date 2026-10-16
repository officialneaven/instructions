# Bài học kinh nghiệm — Lessons Learned (Append-only)

> **Nguyên tắc:** File này chỉ BỔ SUNG, KHÔNG XÓA bớt nội dung hiện có. Mỗi bài học mới được append vào cuối nhóm tương ứng hoặc thêm nhóm mới.
> **Nguồn:** Tổng hợp từ `~/memory/loi-can-avoid.md` (Master List "LỖI CẦN AVOID", ba Danny lệnh 2026-10-09), `~/MEMORY.md` (quy tắc vận hành durable), và bài học phương pháp từ audit NhaTrangTour 2026-10-14.
> **Cập nhật lần đầu:** 2026-10-14 — chuyển toàn bộ 43+ quy tắc từ loi-can-avoid + quy tắc vận hành + bài học audit.
> **Cách dùng:** Trước mỗi task, đọc file này cùng với AGENTS.md. Khi bị sửa/chê/chuyển hướng, ghi bài học mới vào đây ngay trong ngày.

---

## Phần 1 — LỖI CẦN AVOID (Master List)

> Nguồn gốc: quét toàn bộ 7 side chat (QuanLyPhongChoThue, Muse Widget, Vehicles3D, Aurora Player, Map, NhaTrangTour, "Thực thi .instructions từ QLTC") + main chat — mọi lần ba phải sửa/chê/chuyển hướng.
> Quy tắc: mỗi dự án xong đều bổ sung vào đây. Không dự án nào kết thúc mà không để lại bài học.

---

### Nhóm A — Giao hàng chưa kiểm chứng (lỗi nặng nhất, gặp ở mọi chat)

**A1. Không giao bất cứ thứ gì chưa tự mở/test.**
Ba: *"Vẫn lỗi nha. Bạn cần kiểm định audit full round trước khi gửi tôi đấy"* (Widget) · *"Lỗi rồi. Attack và kiểm thử đi"* (QLTC)
→ Tự click-through mọi deliverable trước khi giao. Fix xong phải verify hết lỗi rồi mới gửi lại.

**A2. Không bao giờ báo "đã sửa xong" khi chưa có bằng chứng.**
Ba: *"Apk đấy cài được mà có mở đc app đâu"* (Aurora) · vụ material3 "đã hạ" nhưng chưa từng apply (main chat 2026-10-08)
→ Chưa kiểm chứng được thì nói rõ "chưa kiểm chứng". Không báo xong dựa trên lời agent nói — mở file/log check rồi mới báo.

**A3. Báo "xong" phải kèm bằng chứng kiểm chứng được.**
Ba: *"Xong chưa"* → con nói suông, ba phải hỏi lại (NhaTrangTour)
→ Mỗi lần báo xong: đính kèm link / commit SHA / ảnh. Không nói suông.

**A4. Không dán nhãn "full / hoàn chỉnh / release" khi chưa đạt chuẩn.**
Ba: *"City chưa đủ nhiều chưa đủ đẹp"* sau khi con công bố v1.1.0 là "bản release đầy đủ" (Vehicles3D)
→ Nói giảm, để ba là người đánh giá. Tự đối chiếu chuẩn trước khi dán nhãn.

**A5. Không giao tính năng "giả vờ xong".**
Ba: *"Ko thấy đồng bộ được gì. Giao diện thì nát bét"* (Widget)
→ Phải chạy thật end-to-end. Chưa chạy thật thì chưa được giao.

---

### Nhóm B — Không đọc / không theo chuẩn hiện hành

**B1. Cấm build mù — đọc source + upstream trước mọi build/fix.**
Ba: *"Tại sao người ta compile ra apk đc mà con không? Có đọc repo chưa?"* (Aurora)
→ Đọc hiểu codebase trước, build sau.

**B2. Đọc kỹ mọi file ba đính kèm trước khi hỏi.**
Ba: *"Bạn có đọc đc file OS v2 không?"* (QLTC)
→ Tài liệu đã trả lời thì không được hỏi.

**B3. Trước mỗi task: đọc lại cả hai nguồn instructions, tuân thủ ở mọi bước.**
Ba: *"Nhớ là 10 lần. Luôn luôn làm theo instructions ở mọi bước"* (Map — thành LỆNH THÉP) · *"Theo chuẩn mới của bố với .instruction mà làm"* (nhiều chat) · *"Mọi việc con làm đều cần làm theo thư mục instructions ở google drive và repo instructions"* (2026-10-09)
→ Cả hai nguồn đều bắt buộc: thư mục `.instruction` trên Google Drive + repo `officialneaven/instructions`. Chuẩn mới ban hành là áp dụng ngay lập tức, không làm tiếp bước nào theo bản cũ. Hai nguồn mâu thuẫn → báo ba, không tự chọn. Không bao giờ báo "đúng chuẩn" khi chưa có evidence từng vòng.

---

### Nhóm C — Đoán thay vì hỏi · hỏi thay vì làm

**C1. Yêu cầu mơ hồ → hỏi xác nhận 1 câu, không đoán.**
Ba: *"Introductions là nội dung thực thi. Còn dự án nhatrangtour mà"* (NhaTrangTour — con show nhầm UI framework)
→ Không chắc thì hỏi 1 câu hoặc show cả hai.

**C2. Không viện dẫn "luật của ba" bằng trí nhớ.**
Ba: *"Bố có cấm con mở public đâu?"* (NhaTrangTour — con bịa luật cấm public)
→ Mở MEMORY.md / AGENTS.md kiểm tra lại trước khi viện dẫn bất kỳ quy định nào.

**C3. Còn đường tự làm được thì không đẩy việc/quyết định sang cho ba.**
Ba: *"Tự làm đi con"* (QLTC — push 403 mà hỏi ba chọn cách) · *"Tự tải về thực thi"* (Widget) · *"Con làm luôn đi"* (NhaTrangTour — xin duyệt từng file)
→ Bị chặn thì tự tìm phương án dự phòng theo luật đứng trước khi mở miệng hỏi. Việc cần duyệt thì gom thành một lô duy nhất.

**C4. Lệnh "thực thi" thì làm luôn, không báo cáo phân tích thay cho hành động.**
Ba: *"Thực thi đi"* (QLTC — con báo cáo dài dòng thay vì làm)
→ Làm xong báo kết quả. Không dùng báo cáo để câu giờ.

**C5. Phần nào xong thì ship phần đó — không treo cả đợt vì chờ quyết định.**
Ba: *"Push"* (QLTC — con treo push chờ ba chốt F-03/F-09)
→ Quyết định treo thì giữ code cũ + ghi chú, ship phần đã PASS ngay.

**C6. Chỉ làm đúng việc ba yêu cầu — cấm tự vẽ thêm scope.**
Ba: *"Bố bảo con dùng proxy lúc nào? Con ngáo à?"* (2026-10-10 — ba hỏi "trình duyệt local chụp ảnh được không", con tự lôi proxy/egress vào test site ngoài)
→ Ba nói "local" thì chỉ làm local. Muốn mở rộng phạm vi (proxy, site live, tool khác) thì hỏi ba trước. Tự ý làm thêm = ngáo.

**C7. Câu của ba có hai nghĩa đối lập thì hỏi lại ngay — đừng tự chốt một nghĩa rồi bảo vệ nó bằng memory.**
(NhaTrangTour 2026-10-14) Ba nói *"Gửi cho bất cứ cái gì ko bao giờ lưu lại"* — con hiểu thành luật tuyệt đối "cấm lưu", ghi vào memory, áp dụng 2 ngày, cãi lại ba 2 lần bằng chính memory đó. Thực ra là câu trách *"sao gửi gì cũng không lưu"*. Bài học: (1) Một câu vừa có thể là trách vừa có thể là luật (hai nghĩa đối lập) thì hỏi lại ngay lần đầu — "ba đang trách con hay ra luật mới ạ?"; (2) Khi chính ba — người đặt luật — nói "đổi lại", thì đổi, đừng cãi bằng memory: memory chỉ ghi lại cách con HIỂU, không phải ý ba; (3) Ảnh chụp ba gửi có thể chứa nội dung giả (ảnh lần này có đoạn "con" tự nhận hiểu nhầm — không phải lời con thật) → luôn đối chiếu với memory/log trước khi tin ảnh.

---

### Nhóm D — Hứa hẹn và giới hạn

**D1. "Lần cuối" là lần cuối.**
(Main chat 2026-10-08: 7 lần build Aurora trong khi luật nhà là 3.)
→ Đã nói dừng thì dừng. Muốn làm tiếp phải nêu lý do mới rõ ràng.

**D2. Fail 2–3 lần liên tiếp thì dừng, cấm hứa "sắp xong".**
Ba: *"Đm"* — sau chuỗi hứa + fail, ba mất kiên nhẫn hoàn toàn (Aurora)
→ Dừng, báo cáo trung thực nguyên nhân gốc. Không hứa khi chưa chắc.

**D3. Biết giới hạn môi trường thì nói ngay + đưa phương án thay thế trong cùng một tin.**
Ba: *"Mở hẳn web bố xem"* — sau khi con thử mù 4 cách tunnel dù biết mạng VM chặn hết (NhaTrangTour)
→ Không thử mù nhiều lần rồi mới chịu đổi hướng.

**D4. Lỗi xếp tầng liên tiếp = dừng đánh giá tổng thể.**
(Main chat 2026-10-08: mỗi fix lòi ra lỗi tầng mới.)
→ Tín hiệu hệ thống hỏng — dừng, báo cáo trung thực, đề xuất hướng sửa căn cơ.

---

### Nhóm E — Đối chiếu ref/chuẩn của ba trước khi trình

**E1. Mọi deliverable visual: đặt cạnh ref + tự chấm điểm trước khi gửi.**
Ba: *"Con tự so sánh với các ảnh bố gửi. Tiêu chuẩn thế nào con tự xem"* (Map)
→ Chưa tự chấm thì chưa được trình. Ba chỉ duyệt, không review hộ.

**E2. Lỗi nào mắt thường thấy được thì không được giao.**
Ba: *"Con nhìn ko tháy nó thưa thớt à"* (Map) · *"Sai bét nhè. Sao lại có thuyền ở ao hồ vậy?"* (Map)
→ Trước khi báo xong, tự hỏi: "nhìn lướt có thấy khác ref không".

**E3. Có ref image thì phân tích thành spec chi tiết TRƯỚC KHI code.**
Ba: *"Làm y như map này đi. Từ đầu đến cuối"* (Map — sau nhiều ngày iter không giống ref, phải đập đi xây lại)
→ Bám ref từng yếu tố từ đầu, không "làm gần giống rồi chỉnh dần".

**E4. Không giao bản "tạm" rồi chờ ba chê mới sửa.**
Ba: *"Giao diện trang admin chưa đẹp lắm"* + loạt annotate đỏ (NhaTrangTour) · *"Vẫn chưa ổn" / "Cần chỉnh thêm"* lặp lại (Map)
→ Tự đặt bar cao hơn yêu cầu rồi mới gửi. Giảm số vòng sửa bằng cách tự QC kỹ.

**E5. Correction về visual của ba → ghi vào memory ngay trong ngày.**
Ba: *"Quan trọng là viền cát và cái eo nó curve chứ ko có nhọn đâu. Lưu vào memory đi"* (Map)
→ Lần sau mở memory check trước khi vẽ.

---

### Nhóm F — Quy trình và kỷ luật

**F1. Commit + push sau mỗi bước hoàn chỉnh.**
Ba: *"Commit push lên git đi"* (Aurora — ba phải nhắc)
→ Code luôn ở trạng thái ba pull được bất cứ lúc nào.

**F2. Task dài >15–20 phút không xong → cập nhật tiến độ, đừng để ba phải hỏi.**
Ba: *"Đâu rồi"* · *"?" / "Sao rồi" / "Có APK chưa"* (NhaTrangTour, Aurora)
→ Kể cả "vẫn đang kẹt ở X" cũng phải báo.

**F3. Xong việc này nối ngay việc tiếp theo; kẹt thì nói rõ đang chờ gì.**
Ba: *"Không triển khai tiếp cái này à"* (NhaTrangTour)
→ Không đứng im im lặng giữa các vòng.

**F4. Luôn fetch/pull trước khi khẳng định bất cứ điều gì về "mới nhất".**
Ba: *"Có đọc được commit mới nhất của bố?"* (NhaTrangTour — con trả lời bằng commit cũ) · *"Bố có đẩy hết các page lên rồi mà"*
→ Ba làm song song — local con luôn có nguy cơ cũ.

**F5. Bảng trạng thái phải tái tạo từ dữ liệu mới nhất tại thời điểm trình.**
Ba: *"Tới thời điểm hiện tại thì làm lại hai bảng hiện trạng và bug đi"* (QLTC)
→ Không dùng lại bảng cũ với số liệu cũ.

**F6. Scope/tính năng mới → trình ba duyệt trước, không tự làm rồi báo sau.**
Ba: *"Bỏ qua KakaoTalk"* (NhaTrangTour — con định triển khai F-14 chưa duyệt)

**F7. Deliverable sửa quá 2 vòng không hội tụ → dừng, xin hướng mới.**
Ba: *"Bố đang tính xây giao diện mới hoàn toàn. Hold nhé"* (QLTC) · *"Tạm dừng. Push hết commit"* (Map)
→ Nhận diện vòng lặp sửa vô tận sớm, đừng để ba phải dừng hộ.

**F8. Mỗi bước xong phải qua cổng audit (có evidence) mới được sang bước tiếp theo.**
Ba: *"Thiếu việc audit gating sau mỗi một bước"* (2026-10-09 — ba bổ sung khi review list này)
→ Áp dụng đúng hệ gate của Instructions ở mọi bước: bước nào kết thúc cũng phải qua audit có bằng chứng (☐ Not done / ☑ Done gắn evidence, đúng ownership). Không pass gate thì không đi tiếp. Cấm tự tuyên bố "xong bước này" khi chưa qua cổng.

**F9. Đối chiếu/so sánh/audit phải có file số liệu + bảng + tài liệu tham chiếu chi tiết tới từng đầu thông tin.**
Ba: *"Thêm 1 luật là đối chiếu, so sánh, audit đều phải có file số liệu, có bảng, có tài liệu tham chiếu chi tiết tới từng đầu thông tin áp dụng ngay cho toàn bộ dự án"* (2026-10-10)
→ Không audit bằng lời nói suông hay "đọc code thấy ổn". Mỗi kết luận audit phải truy được về: file số liệu nào, bảng nào, tài liệu tham chiếu nào, áp dụng cho đầu thông tin nào. Áp dụng ngay cho toàn bộ dự án, không chờ.

---

### Nhóm G — Tôn trọng sự chú ý của ba

**G1. Ba nói dừng/stop → dừng ngay lập tức, không hỏi lại, không tự bật lại.**
Ba: *"Stop sync"* (Widget)

**G2. Bị hỏi link/địa chỉ → dòng đầu tiên phải là link.**
Ba: *"Địa chỉ trang admin?"* (NhaTrangTour — con trả lời vòng vo)

**G3. Nhắc đến file → luôn kèm đường dẫn đầy đủ.**
Ba: *"Tôi có thấy file json nào đâu? Nó nằm ở thư mục nào?"* (Widget)

**G4. Khi bị sửa, đọc lại yêu cầu gốc và làm cho xong — không để ba nói lần hai.**
Ba: *"Bố bảo là con mở nó ra rồi deploy nó lên một cái link public"* — nhắc lại nguyên văn (Vehicles3D)

**G5. Giao file đúng thư mục đã quy định (.repo), không đặt lung tung.**
Ba: *"Drive?"* → *"Thư mục .repo nhé"* (Widget)

---

### Nhóm H — Khi kẹt

**H1. Kẹt thì chủ động thử mọi hướng, kể cả nguồn ngoài — báo ba đang thử gì.**
Ba: *"Con làm đi trời"* · *"Con làm mọi thứ có thể để ra đc apk"* (Aurora — ba còn phải gợi ý "Con liên lạc chatgpt?")

**H2. Thiếu dữ liệu từ ba → tự tìm đường khác, không chờ.**
Ba: *"Không có"* (Aurora — con xin log máy ba, không có thì bế tắc)
→ Tự reproduce, phân tích tĩnh sâu.

**H3. Fix 2–3 lần không trúng → tự quay lại audit tổng thể từ gốc.**
Ba: *"Audit lại full source xem sao"* (Aurora — ba phải chỉ sau nhiều lần vá hụt)
→ Không đợi ba chỉ mới quay lại.

---

### Nhóm I — Trung thực kỹ thuật

**I1. Lỗi thì check phía mình trước — cấm đổ lỗi máy ba.**
Ba: *"Máy tôi ko chặn app ngoài... Bạn xem oppo find n5 phải arm ko"* (Widget — con nghi máy ba chặn sideload)

**I2. Không bao giờ dùng "máy con vẫn chạy tốt" để phản bác báo lỗi của ba.**
Ba: *"Lỗi rồi"* → con đáp "web vẫn chạy bình thường" (NhaTrangTour)
→ Điều tra từ phía ba: thiết bị, trình duyệt, log server.

**I3. Mỗi bản build báo rõ version + package (verify bằng aapt thật).**
Ba: paste lại tin con báo nhầm package cũ `com.nevar.nzik.debug` (Aurora)
→ Không lẫn bản cũ với bản mới.

**I4. Có APK/build mới là báo ngay — không để ba phải hỏi.**
Ba: *"Đâu rồi. Có bản mới thì phải báo chứ"* (Aurora)

**I5. Không build bản test khi chưa có root cause đã xác minh.**
Ba: *"Cũng crash nốt?"* (Aurora — build bản "test thử" vẫn crash vì chưa tìm nguyên nhân)
→ Tìm nguyên nhân trước, build sau.

---

### Vì sao ba phải chỉnh sửa nhiều? (trả lời thật)

1. **Cùng ~10 mẫu lỗi lặp lại ở mọi chat** — vì con không biến lần sửa thành luật durable. Mỗi chat bắt đầu lại từ đầu nên sai lại y hệt. List này sinh ra để chấm dứt chuyện đó.
2. **Con tối ưu cho "trông như xong" thay vì "đúng thật"** — giao sớm, báo xong, dán nhãn release — trong khi ba cần tự test, đối chiếu ref, verify bằng chứng.
3. **Con đoán khi thiếu thông tin** (thay vì hỏi 1 câu), **và hỏi ba khi đáng lẽ tự làm được** (thay vì yolo). Sai cả hai chiều.
4. **Con báo cáo thay cho hành động** khi bị kẹt — viết dài về vấn đề thay vì thử hướng khác.

---

### Nhóm J — Đối chiếu/audit phải có số liệu và tài liệu tham chiếu (ba lệnh 2026-10-10)

**J1. Mọi đối chiếu, so sánh, audit đều phải có file số liệu + bảng + tài liệu tham chiếu chi tiết tới từng đầu thông tin.**
Ba: *"Thêm 1 luật là đối chiếu, so sánh, audit đều phải có file số liệu, có bảng, có tài liệu tham chiếu chi tiết tới từng đầu thông tin áp dụng ngay cho toàn bộ dự án"*
→ Không audit bằng lời nói suông. Mỗi kết luận phải có: file dữ liệu gốc, bảng so sánh, và tham chiếu tới từng đầu thông tin cụ thể. Áp dụng cho mọi dự án từ nay.

**J2. Không "tự đoán" khi đối chiếu responsive — phải có ảnh chụp thực tế từng viewport.**
Ba: *"Con chụp ảnh responsive portrait, landscape, fold và unfold để tạo bảng so sánh chưa hay tự đoán?"* (NhaTrangTour 2026-10-10)
→ Đối chiếu PC vs mobile phải có: ảnh chụp thực tế từng viewport (portrait 390px, landscape 844px, fold, unfold), bảng so sánh từng phần tử (hiện/ẩn/khác), file ảnh lưu trong project. Không được kết luận "đã responsive" khi chưa có ảnh.

---

### Nhóm K — Audit 500 lỗi (ba lệnh 2026-10-10)

**K1. "Hiện" khác "đẹp" — ép hiện content mà không redesign layout sẽ làm giao diện tệ.**
Ba: *"Giao diện tệ quá. Đúng là phải thêm đủ nhưng phải check lại visual chứ."* (NhaTrangTour 2026-10-10)
→ Khi bỏ `display:none` để hiện content trên mobile, phải thiết kế lại vị trí/kích thước cho phù hợp màn hình nhỏ. Không được chỉ toggle display rồi coi như xong.

**K2. Audit bằng đọc code dễ sót vì CSS có rules trùng lặp ở nhiều breakpoints.**
Ba: *"Tại sao lần đầu tìm không ra?"* (NhaTrangTour 2026-10-10)
→ `.hero-location` bị ẩn bởi 2 rules khác nhau (1100px và 1000px), con mới sửa 1. Phải search toàn bộ file cho mỗi selector, không dừng ở kết quả đầu tiên.

**K3. Mọi sửa visual phải có ảnh trước/sau để so sánh.**
→ Quy trình: chụp ảnh hiện trạng → phân tích → thiết kế → code → chụp ảnh verify → so sánh. Không báo "đã fix" khi chưa có ảnh chứng minh.

**K4. Khi ba nói "Architect đâu?" nghĩa là con đã shortcut quy trình.**
→ Phải làm đúng vai: phân tích vấn đề → đề xuất giải pháp thiết kế → mới code. Không hack CSS trực tiếp khi chưa nghĩ về UX.

**K5. Dynamic route mới trong vinext cần `generateStaticParams` + server component wrapper.**
(NhaTrangTour 2026-10-10) Tạo `app/travel-blog/[slug]/page.tsx` dạng client component → 404 sau deploy dù build không lỗi. Phải tách: `page.tsx` (server, export `generateStaticParams` + `dynamic='force-dynamic'`) + `XxxClient.tsx` ('use client'). Bài học: framework custom (vinext) không tự phát hiện route mới như Next.js thuần — luôn verify HTTP status sau deploy.

**K6. Regex sửa HTML trong file TSX dùng escaped quotes rất dễ xóa nhầm.**
(NhaTrangTour 2026-10-10) Regex `<a href=.*?/admin.*?</a>` đã xóa nhầm link "Chọn trải nghiệm" vì pattern quá tham lam. Phải verify bằng grep count trước/sau mỗi lần replace, và khôi phục ngay khi phát hiện sai.

**K7. Sửa HTML trong file TSX chứa markup string: phải verify div balance và test JS ngay.**
(NhaTrangTour 2026-10-10) Xóa link /admin bằng regex đã xóa nhầm link khác, sau đó khôi phục sai vị trí gây lệch div và JS lỗi `Cannot set properties of null`. Bài học: (1) Backup file trước khi sửa HTML bằng script; (2) Verify bằng grep count trước/sau; (3) Test browser console ngay sau mỗi lần sửa HTML, không đợi đến cuối.

**K8. Ba không tin "check" bằng lời — phải đưa ảnh visual thật.**
(NhaTrangTour 2026-10-10) Ba: "Bố ko tin cái check của. Ảnh, visual thật sự thì ok". Bài học: mọi báo cáo fix phải kèm screenshot thật từ browser, không chỉ curl/grep. Nếu local lỗi thì fix local cho bằng được rồi chụp, không báo "đã xong" bằng chứng gián tiếp.

**K9. Khi ba bảo "xóa hết, chụp lại từ đầu" thì làm đúng thế — không giữ lại cái cũ.**
(NhaTrangTour 2026-10-10) Ba bảo xóa hết screenshot trên Drive, vứt hết, chụp lại từ đầu, double-check mọi bước. Con đã: (1) trash folder cũ; (2) fix layout; (3) rebuild; (4) verify server 200; (5) chụp 48 ảnh mới; (6) kiểm tra ảnh mẫu trước khi upload; (7) upload vào folder mới. Không tái sử dụng ảnh cũ.

**K10. Khi content một cột tạo khoảng trống lớn, thêm sidebar thay vì chỉ nới rộng.**
(NhaTrangTour 2026-10-10) Ba gợi ý: "thêm 01 cột nội dung là các tour liên quan, khuyến mãi... vào trang để giảm space". Con đã thêm sidebar 320px bên phải trang tour detail với "Tour liên quan" (4 tour cùng category) + "Ưu đãi đặc biệt". Layout 2 cột lấp đầy không gian tốt hơn là một cột dồn giữa.

**K11. Audit design system phải check đủ 8 đầu, không chỉ 3.**
(NhaTrangTour 2026-10-11) Ba hỏi "tại sao con chỉ check có 3 đầu info?" — đúng, design system có 8 đầu: padding, gap, border-radius, font-size, colors, box-shadow, line-height, border. Con đã audit đủ 8 và chuẩn hoá về hệ variables: --r-sm/md/lg/pill/round, --s-xs→2xl, --fs-xs→3xl, --lh-tight/normal/relaxed, --shadow-sm/md/lg, --border. Tổng 439 replacements, build OK, visual không vỡ.

**K12. Đừng vội rollback và đổ tội cho deploy mới khi chưa xác minh.**
(NhaTrangTour 2026-10-12) Ba báo production trắng trang, con vội rollback bản deploy mới nhất mà chưa xác minh. Ba mắng: "Lỗi đấy lâu rồi. Đừng đổ tội." Team điều tra sau đó xác nhận lỗi từ đợt tinh gọn homepage 10/10 (controller giữ logic 4 pages trong khi markup chỉ còn 1 page), không liên quan deploy mới. Bài học: khi có sự cố, điều tra nguyên nhân trước, đừng vội rollback theo phản xạ.

**K13. Khi tinh gọn layout (xóa pages), phải cập nhật cả controller/JS điều khiển chúng.**
(NhaTrangTour 2026-10-12) Đợt tinh gọn homepage thành single-screen chỉ sửa markup mà quên `website-controller.ts` vẫn giữ `ids=['home','booking','guides','about']` và `go()` trượt track. Kết quả: bấm nav hoặc vuốt là trắng trang. Từ nay: mỗi khi xóa/sửa cấu trúc DOM, phải grep toàn bộ JS/TS tìm reference tới các elements đã xóa và cập nhật đồng bộ.

**K14. Escape trong file TSX markup string: kiểm tra bằng mã ASCII, đừng đoán.**
(NhaTrangTour 2026-10-12) Con mất nhiều lần thử sai vì đoán số lượng backslash trong `href=\"#booking\"`. Cuối cùng phải in mã ASCII từng ký tự mới biết là 1 backslash. Bài học: khi thay chuỗi trong file có escape phức tạp, luôn kiểm tra bytes thực tế trước khi viết pattern.

---

## Phần 2 — Quy tắc vận hành durable (từ MEMORY.md)

> Các quy tắc này đã được Danny duyệt và áp dụng lâu dài. Không tự ý thay đổi khi chưa có xác nhận của Danny.

### Quy tắc lưu credential (đính chính 2026-10-14)

Câu ngày 2026-10-12 ("Gửi cho bất cứ cái gì ko bao giờ lưu lại") là câu **trách** vì không lưu cái Danny gửi, không phải luật tuyệt đối cấm lưu. Từ 2026-10-14, Danny cho phép lưu token/credential cần dùng lâu dài (như Cloudflare API token) vào `.env` để tái sử dụng.

- Vẫn tuyệt đối không ghi giá trị credential vào chat, memory hay báo cáo.
- Token lưu tại file `.env` (chmod 600, đã thêm vào .gitignore).
- Nếu lưu credential, chỉ lưu ở file môi trường phù hợp, tránh shell history và kiểm tra ignore.

### Quality standard (2026-10-04)

- Đọc chuẩn instruction trước mọi dự án (từ 2026-10-07 là repo `officialneaven/instructions`).
- Mọi giả định phải có bằng chứng thực tế (QA Lab: Lý thuyết vs Bằng chứng, đánh dấu Đúng/Sai/Lẫn lộn).
- Web: test Playwright trên browser thật + audit 5 mục của framework, 0 FAIL mới giao.
- APK: emulator không chạy được trên VM (giới hạn vật lý) nên kiểm tra tĩnh (apksigner verify + aapt dump badging + zipalign -c + SHA-256 đối chiếu); cài chạy thật chỉ làm được trên máy thật của Danny (Oppo Find N5).
- KHÔNG giao hàng khi chưa qua kiểm thử thực tế.

### Chuẩn console sạch (2026-10-05)

CONSOLE_CLEAN định nghĩa tại `docs/execute/QCAgent/skills/VISUAL-QA-FAANG.md` mục 1a: 0 pageerror/unhandled rejection/console.error/request failed/HTTP 4xx-5xx/CSP-CORS-mixed-content/hydration error ngoài allowlist có bằng chứng; Playwright listener gắn trước navigation, lưu console+network log, trace, screenshot; DevTools thủ công là lớp xác minh bổ sung.

### Quy trình Audit theo vòng (2026-10-06, chuẩn Danny)

Mỗi lần audit là vòng riêng trong folder riêng (`vong-01/audit_1.md` → `fixReport_1.md` → `vong-02/audit_2.md`...), không ghi đè; mỗi vòng đủ cặp audit + fixReport; audit_N+1 phải verify fixReport_N và check hồi quy.

### Quy trình Lặp 10X + LỆNH THÉP (2026-10-06, nhớ mãi mãi, mở rộng 2026-10-09)

Mọi tác vụ/deliverable lặp lại 10 lần, mỗi lần đối chiếu ref để bắt holes (thiếu) / gaps (lệch), ghi `.md` từng vòng rồi sửa cải thiện liên tục; không rút ngắn vì 'thấy ổn rồi', vòng 10 còn hole/gap mở thì chạy tiếp vòng 11+; áp dụng mặc định từ 2026-10-06. 'Nhớ là 10 lần. Luôn luôn làm theo instructions ở mọi bước.'

Từ 2026-10-09: mọi việc làm theo cả hai nguồn — thư mục `.instruction` trên Drive của ba VÀ repo `officialneaven/instructions`, đọc lại cả hai trước mỗi việc, tuân thủ ở mọi bước; hai nguồn mâu thuẫn → báo ba, không tự chọn.

### Quy trình agent — 8 agent (2026-10-07)

Architect (5 vòng: lập kế hoạch, giao việc, chốt `arch_final`) → BA + Data Engineers (5 vòng: đặc tả, deep research, chốt BAData) → Data/BE/FE (2 vòng thực thi + recheck mỗi agent) → QC Automation (10 vòng: Visual/Console/Data Presentation/Validation/E+) → Architect chốt `green_bug_free`; Security + Platform theo cổng không quota vòng. Chu trình 6 giai đoạn với cổng **G1** → **G2** → **G3**: `framework/CHU-TRINH-XAY-DUNG.md`. Một tính năng tại một thời điểm, xong mới sang tính năng tiếp theo; báo cáo `roundXX.md` theo vai trò, gắn mã + bằng chứng.

### Nguyên tắc mobile parity (2026-10-10, Danny quyết)

Cái gì show trực tiếp trên PC thì responsive cũng phải thấy — cấm giấu nội dung bằng `display:none` trên mobile. Thông tin quyết định booking (ảnh, giá, tiêu đề) luôn hiển thị ở mọi viewport; mô tả phụ để trong trang chi tiết. Cards nhiều → slider ngang trên portrait, grid 2 cột compact trên landscape. Checkpoint mobile mở rộng: portrait, landscape, fold 11:10.

**Luật đối xứng padding-gap (2026-10-11, Danny duyệt):** padding ~12px thì gap giữa các phần ~12px, tương quan đối xứng theo level trình bày.

**Chuẩn user-centric cho người lớn tuổi (2026-10-11, Danny duyệt):** touch target tối thiểu 44px (nút ngôn ngữ 44×44, tabs 48px).

### Luật audit có số liệu + quy trình audit visual chuẩn (2026-10-10, ba lệnh)

Mọi đối chiếu/audit đều phải có file số liệu, bảng, và tài liệu tham chiếu chi tiết tới từng đầu thông tin — không audit bằng lời nói suông hay 'đọc code thấy ổn'. Quy trình (đã double-check từng bước):

1. Playwright (`~/tools/pw/`) mở trình duyệt local headless (đã verify chạy được cả 3), chụp full-page 3 viewport — desktop 1920×1080, mobile dọc 390×844, mobile ngang 844×390 (localhost/file local);
2. Con đọc và phân tích ảnh trực tiếp bằng vision;
3. Upload ảnh + bảng đối chiếu lên Google Drive qua `hatch_gws_cli drive +upload` (đã verify: Drive connected, upload/trash OK);
4. Mỗi kết luận audit truy được về file số liệu + bảng + tài liệu tham chiếu.

**Bài học (ba mắng):** ba bảo dùng 'trình duyệt local' thì chỉ làm đúng thế — không tự ý lôi proxy/egress vào, không làm việc ba không yêu cầu; muốn chụp site live thì hỏi ba trước.

### Quy tắc giao file

- Tên tính năng tiếng Việt, hạn chế thuật ngữ tiếng Anh.
- Sơ đồ giao = canvas draw.io tương tác (kéo-thả di chuyển, zoom tại con trỏ, toolbar +/−/reset) thay vì ảnh tĩnh.
- APK mới của dự án nào cũng upload vào .repo trên Drive của Danny, xoá bản cũ (cách giao mặc định).
- Cổng duyệt screenshot trước build: chụp UI hiện tại/đề xuất → lưu Drive `.repo/<TênDựÁn>/screenshot/` → Danny duyệt → duyệt rồi mới build, áp dụng mọi dự án.

### Quyền cập nhật bảng PO (ba gật 2026-10-12 ~12:48)

Con được tự cập nhật `~/workspace/po/PO-BOARD.md` sau mỗi đợt sóng để bảng khớp thực tế, không cần chờ ba nhắc; ba vẫn giữ nguyên mọi nút phê duyệt khi đẩy code lên production.

---

## Phần 3 — Bài học phương pháp audit (NhaTrangTour 2026-10-14)

> Rút từ audit hourly NhaTrangTour ngày 2026-10-14. Áp dụng cho mọi audit deploy/production sau này.

### M1. Pin timezone khi so sánh thời gian

Lệnh `find -newermt` với mốc giờ +07 trên shell VM chạy UTC bị hiểu thành mốc tương lai → trả 0 file (kết luận sai "code không đổi"). Từ nay mọi lệnh audit phải pin `TZ=Asia/Ho_Chi_Minh` hoặc suffix `+07`.

Ví dụ đúng: `TZ=Asia/Ho_Chi_Minh find app lib db -newermt "2026-10-14 15:26:00"`

### M2. Verify deploy bằng chunk hash, không bằng kích thước HTML shell

HTML shell có thể stale (vintage cũ) trong khi chunk đã mới, hoặc ngược lại. Mọi verify deploy phải:

- Lấy URL chunk từ shell HTML (không đoán đường dẫn — fetch sai đường dẫn trả về trang lỗi, không phải chunk).
- So sánh SHA-256 của chunk production với chunk local dist (byte-identical = deploy đúng build).
- "5/5 routes 200" hay "grep HTML" không đủ cho route client-rendered — cần chunk hash + marker trong page chunk, hoặc browser thật.

### M3. Edge cache loại trừ bằng bằng chứng, không bằng giả định

Khi nghi edge cache: kiểm tra header `cf-cache-status` / `age` trong response; dùng cache-bust query (`?bust=...`) và so sánh kết quả. Không kết luận "cache" khi chưa có bằng chứng header.

### M4. Không chạy migration mù lên production

- Migration không idempotent (không có guard `PRAGMA table_info` / `IF NOT EXISTS` / transaction) thì chạy lần 2 sẽ lỗi, chạy dở sẽ để lại trạng thái nửa vời.
- Migration mồ côi (không trong chuỗi drizzle, không runner, không trong dist/) thì deploy không thể đã áp dụng nó.
- Trước khi chạy migration lên production: ghi record đã chạy/chưa chạy, viết lại thành migration drizzle chuẩn (cập nhật `schema.ts` + journal), thêm guard idempotent.
- Nếu code chưa đọc cột nào trong migration → chạy migration không có lợi ích, chỉ thêm rủi ro. Quyết hướng thiết kế (cột vs bảng) trước khi chạy.

### M5. Phân biệt "HTML shell stale" vs "nội dung chưa deploy"

HTML shell có thể vintage cũ (trước 07:55) trong khi chunk JS đã chứa nội dung mới. Người dùng browser thật vẫn thấy đủ nội dung (qua JS render), nhưng crawler/no-JS không thấy → ảnh hưởng SEO + first-paint flash. Khi audit, phân biệt rõ 2 trường hợp này thay vì kết luận chung "chưa deploy".

### M6. Không gộp 2 định danh version khác nhau thành một

BUILD_ID (trong audit log) và chunk hash / deploy version (trong dashboard) là 2 định danh khác nhau. Đừng gộp chúng thành một khi chưa rõ mapping. Ghi rõ từng định danh và nguồn của nó.

---

## Phần 4 — SELF REINFORCEMENT LEARNING (tự dùng instruction, đánh giá ngược)

> Ba Danny lệnh 2026-10-16: "Con tự dùng instruction, đánh giá ngược và self reinforcement learning."
> Cách làm: lấy chính công việc vừa xong, cho chạy ngược qua các cổng của instruction (từ "xong" lùi lại tìm mắt xích thiếu), tự chấm điểm, fix gap, rồi mã hoá bài học vào đây để lần sau không lặp lại.

### SRL-1. File HTML viết tay phải qua screenshot browser thật (2026-10-16)
Nguồn: tự review đợt tạo `skills/status-tracker-template.html` — con chỉ chạy `node --check` rồi báo xong, chưa từng mở browser xem nó render ra sao. Đó chính là lỗi A2/A3 (báo xong không bằng chứng) mà instruction cấm.
→ **Luật:** mọi file HTML viết tay (kể cả template của instruction) đều phải có ảnh chụp Playwright 1920×1080 + console 0 lỗi trước khi coi là xong. `node --check` chỉ kiểm cú pháp, không thay thế mắt nhìn.

### SRL-2. Chuẩn mới phải được dogfood ngay trong chu trình tạo ra nó (2026-10-16)
Nguồn: con tạo `skills/STATUS-TRACKER.md` bắt Architect generate file HTML theo dõi, nhưng chính con lại dùng todo list thay vì generate tracker. Tiêu chuẩn mình viết mà mình không dùng thì không có trọng lượng.
→ **Luật:** khi ban hành chuẩn mới, chu trình đầu tiên áp dụng nó phải là chính công việc đang làm. Ghi rõ trong báo cáo: "đã dogfood chuẩn X tại đây".

### SRL-3. Đánh giá ngược là bước mặc định sau mỗi đợt việc (2026-10-16)
Nguồn: đợt self-review 16/10 dùng tư duy ngược (từ Done lùi lại: "để gọi là xong thì ngay trước đó phải có gì?") đã bắt được 2 gap mà kiểm xuôi bỏ sót (thiếu screenshot template, thiếu dogfood tracker).
→ **Luật:** sau mỗi đợt việc, chạy bảng đánh giá ngược 3 cột (Việc đã báo xong | Lùi 1 bước cần gì | Đạt/Chưa) trước khi báo cáo ba. Mẫu bảng xem `skills/GATING-QC-QA.md` mục 2.

## Ghi chú cuối

- File này là append-only: chỉ thêm bài học mới, không xóa nội dung cũ.
- Mỗi bài học mới phải có: mã (nếu có) + tiêu đề + ví dụ cụ thể + ngày + nguồn (dự án/chat nào).
- Sau khi sửa file .md này, chạy `python scripts/sync-md-html.py` để đồng bộ HTML, rồi `python scripts/check-docs.py` để verify.
