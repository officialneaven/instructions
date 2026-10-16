# BÀI TOÁN TRÌNH BÀY THÔNG TIN — Quyết định Layout như thế nào

> **Bài toán gốc:** Người dùng có 100 thông tin muốn biết. Màn hình chỉ chứa được 12.
> Đâu là 12 thông tin đó? Layout phải phục vụ **câu hỏi của người dùng** — không phục vụ cấu trúc dữ liệu.

**Nguyên tắc dẫn dắt:** *Càng dùng càng hiểu, càng hiểu càng nhanh, càng ít thao tác.*

**Áp dụng từ nhu cầu:** Dùng [kế hoạch thông tin lấy người dùng làm trung tâm](../../BA/skills/MAU-KE-HOACH-THONG-TIN.html), điền trong `docs/plan/BAData/roundXX.md`. Mỗi lựa chọn FE phải dẫn `NEED-ID`/`INFO-ID`, tác vụ, điều kiện và acceptance của cùng phiên bản BAData. Chốt ai cần biết/làm gì trước khi chọn thông tin, vị trí, media hoặc component; không suy nhu cầu chỉ từ field có sẵn.

**Phạm vi các mẫu:** Bốn tầng, số Hero/KPI/cột/tab, tỉ lệ, mốc thời gian và số click dưới đây là gợi ý cho các màn hình nghiệp vụ trong ví dụ. Chọn phần phù hợp, có thể thay bằng layout/giới hạn khác với lý do và acceptance; không dùng quota hoặc điểm để ghi đè thông tin bắt buộc/điều kiện thiết yếu đã chốt tại BAData. Trang nội dung/dịch vụ, form hoặc queue không phải thêm dashboard. Quyền, hợp đồng dữ liệu, nội dung truy cập được và accessibility vẫn phải đạt yêu cầu áp dụng.

---

# PHẦN 1 — NGUYÊN TẮC GỐC

## 1.1 Layout là một lời đoán về thứ tự ưu tiên

| Sai lầm phổ biến | Đúng |
|---|---|
| Đưa hết field vào table vì "đã có sẵn trong DB" | Chỉ đưa field trả lời được câu hỏi #1–#5 |
| 12 KPI card vì "mỗi cái đều quan trọng" | Ưu tiên chỉ số phục vụ câu hỏi/tác vụ; chi tiết có đường truy cập phù hợp |
| Detail modal dồn 30 field | Chia 4 tab, mỗi tab 6–8 field |
| Mọi thứ cùng một cấp | Phân cấp theo nhu cầu và quyết định, không ép số tầng |

## 1.2 Bốn tầng thông tin — mẫu có thể chọn cho dashboard nghiệp vụ

Chọn tầng thực sự phục vụ tác vụ; một màn hình có thể chỉ cần nội dung, danh sách, form hoặc chi tiết. Số lượng dưới đây là gợi ý để thử với dữ liệu thật, không phải thông tin chắc chắn cần có.

```text
TẦNG 0 — HERO      1 số, chiếm nổi bật     trả lời "tình hình chung là gì?"
TẦNG 1 — KPI       3–4 số, so sánh được    trả lời "có khoẻ không, đang xấu đi không?"
TẦNG 2 — DANH SÁCH  nhiều dòng              trả lời "cụ thể cái gì đang xảy ra?"
TẦNG 3 — CHI TIẾT  1 đối tượng, đầy đủ     trả lời "tại sao, lịch sử ra sao?"
```

> Đặt thông tin ở thời điểm và vị trí người dùng cần. Thông tin hiếm nhưng thiết yếu/rủi ro cao có thể cần xuất hiện ngay trước hành động; không tự đẩy xuống chi tiết chỉ vì ngắn, ít người hỏi hoặc điểm thấp.

## 1.3 Ba câu hỏi phân loại thông tin

Mỗi thông tin phải trả lời được 3 câu:

1. **Ai cần biết, để làm gì?** → Chưa rõ nhu cầu → `UNKNOWN`, owner và cách xác minh; chỉ bỏ khi có quyết định phạm vi đã chốt
2. **Bao lâu cần biết?** → Hôm nay / tuần này / khi có việc → quyết định tầng
3. **Cần chính xác bao nhiêu?** → "có/không" hay "con số" → quyết định dạng

```text
Cần trong 1 giây + dạng số       → TẦNG 0/1 (Hero / KPI)
Cần trong 1 lần cuộn mắt         → TẦNG 2 (List, 1 dòng)
Cần khi điều tra                  → TẦNG 3 (Detail, tab)
Cần khi kế toán cuối năm         → báo cáo/export/giao diện theo tác vụ đã chốt, không tự loại khỏi UI
```

---

# LUẬT NHÀ — QUY TẮC SỐ 5 KHI TRÌNH BÀY THÔNG TIN (ba chốt 2026-10-16)

> Trang chính / trang khái quát (home...) không phải nơi đổ toàn bộ dữ liệu. Áp dụng **quy tắc số 5** ở hai chiều — số lượng item và số field mỗi item. Muốn xem thêm → popup hoặc trang chi tiết, không nhồi vào trang khái quát. Xem thêm [BT-PG-06](KY-NANG-PAGE-CONTRACT.html) (trang rút gọn + "Xem thêm").

**Chiều 1 — mỗi khối trên trang khái quát: tối đa 5 item mới nhất.**
Ví dụ: home có khối "Người dùng mới" → chỉ hiện 5 người dùng mới nhất. Muốn xem thêm → nút "Xem thêm" mở popup hoặc trang danh sách đầy đủ.

**Chiều 2 — mỗi item: tối đa 5 thông tin khái quát nhất.**
Ví dụ trang danh sách người dùng (mỗi record gọi tạm là A): mỗi A chỉ hiện 5 thông tin khái quát nhất — ảnh, tên + tuổi, contacts, ID (nếu là nhân viên; khách hàng thì không), nút CRUD (chỉnh sửa nhanh, **không phải** chi tiết). Muốn xem thêm → click vào A → mở **trang hồ sơ chi tiết** của người dùng đó (đây mới là nơi hiển thị đầy đủ).

**Người dùng chỉ là ví dụ — áp dụng cho mọi loại đối tượng khác** (tour, đơn hàng, bài viết, sản phẩm...): trang khái quát = tối đa 5 item mới nhất × tối đa 5 field khái quát nhất mỗi item; chi tiết đầy đủ luôn nằm ở popup/trang riêng.

**Ngoại lệ (reconcile FE-05, 2026-10-16):** thông tin **an toàn / hành động đang chờ / trạng thái khẩn** luôn được ưu tiên hiển thị, được vượt 5 khi cần — 5 là heuristic mặc định, không phải trần cứng cho thông tin sống còn.

---

# PHẦN 2 — CÔNG THỨC CHẤM ĐIỂM QUAN TRỌNG

## 2.1 Thang điểm cho mỗi thông tin (0–10)

Điểm chỉ hỗ trợ ưu tiên trình bày các thông tin đã nhận diện, không quyết định một mình tính cần thiết. Thông tin bắt buộc, điều kiện quyết định, quyền hoặc rủi ro cao vẫn phải có đúng thời điểm dù hiếm dùng; số người/vai trò ít không làm nhu cầu cá nhân kém giá trị. Phân loại bắt buộc/có điều kiện/có thể hữu ích, mức chắc chắn và lý do giữ/bỏ nằm tại kế hoạch BAData.

| Tiêu chí | 0 đ | 1 đ | 2 đ |
|---|---|---|---|
| **Tần suất hỏi** | 1 lần/năm | 1 lần/tuần | 1 lần/ngày |
| **Hậu quả khi thiếu** | không sao | tiện, mất công | mất tiền / vi phạm |
| **Khả năng hành động** | không dùng để làm gì | để tìm thêm | để ra quyết định |
| **Thời hạn tác vụ** | không có hạn | có hạn nhưng linh hoạt | cần xử lý trong thời hạn ngắn |
| **Khó lấy lại trong ngữ cảnh** | có sẵn cùng ngữ cảnh | phải tra cứu thêm | khó khôi phục hoặc dễ hiểu sai khi thiếu |

## 2.2 Ngưỡng tham khảo để thử cách xếp tầng

| Điểm | Đặt ở đâu | Ví dụ |
|---|---|---|
| **9–10** | TẦNG 0 — thông tin tổng quan nổi bật nếu tác vụ cần | "Số dư tài khoản", "NV đang làm việc" |
| **7–8** | TẦNG 1 — KPI card nếu chỉ số giúp nhận biết/quyết định | "Đi muộn hôm nay", "Doanh thu tháng" |
| **5–6** | TẦNG 2 — cột của list | "Phòng ban", "Ngày nhập kho" |
| **3–4** | TẦNG 3 — tab trong detail modal | "Số BHXH", "Lịch sử sửa chữa" |
| **0–2** | Cân nhắc chi tiết/export hoặc bỏ theo quyết định BAData; không áp dụng để loại thông tin thiết yếu | "Ghi chú nội bộ 2023" |

## 2.3 Giới hạn thử ban đầu cho mẫu màn hình nghiệp vụ

```text
Hero card              : 0–1 nếu cần tổng quan bằng một số
KPI card trên 1 trang  : thử tối đa 4 chỉ số phục vụ tác vụ
Cột trong list view    : thử tối đa 8; cột ưu tiên theo quyết định/tác vụ
Tab trong detail modal : thử tối đa 4 nhóm phù hợp
Field trong 1 tab      : thử tối đa 8, không chia nhóm liên quan chỉ để đạt quota
Action button trên 1 card : thử 1 chính + 2 phụ nếu thực sự có hành động
```

> Vượt mốc là tín hiệu xem lại mật độ và tác vụ, không tự là FAIL. Nội dung cần đọc sâu có thể là mục tiêu; kiểm chứng khả năng tìm/hiểu/hành động và ghi lý do, acceptance khi chọn giới hạn khác.


---

# PHẦN 3 — MÔ HÌNH NHẬN THỨC THEO THỜI GIAN

> **Định nghĩa:** Một màn hình không tốt nếu người dùng **không biết mình đang ở đâu**.
> Mốc **5 giây** là giả thuyết kiểm thử định hướng nhanh cho mẫu dashboard; chọn thời gian/tình huống phù hợp tác vụ trong BAData, không coi là ngưỡng chung đã được kiểm chứng.

## 3.1 Bốn mốc thời gian

| Mốc | Người dùng đang làm gì | Mục tiêu UI | Hỏng ở đây thì sao |
|---|---|---|---|
| **0–5s** | "Tôi đang ở đâu, có gì đáng lo?" | **Định vị + 4 số quan trọng nhất** | Rời khỏi app |
| **5–30s** | "Cái tôi cần nằm ở đâu?" | **Lọc / tìm / danh sách** | Bấm mù |
| **30s–5p** | "Tại sao vậy?" | **Chi tiết + lịch sử** | Hỏi lại đồng nghiệp |
| **> 5p** | "Tôi muốn sửa gì?" | **Form chỉnh sửa + quyền** | Bỏ cuộc |

## 3.2 Định hướng nhanh — 4 câu hỏi ứng viên cho dashboard

Với dashboard nghiệp vụ, cân nhắc bốn câu dưới đây theo vai trò/tác vụ. Chỉ yêu cầu câu phù hợp và không ép thông tin tổng quan/cảnh báo/CTA vào trang không cần chúng.

```text
C1. Tôi đang ở đâu?        → Breadcrumb + tiêu đề + filter đang active
C2. Có bao nhiêu?           → 1 con số HERO
C3. Có gì đang sai?        → cảnh báo ưu tiên, có nhãn/mức độ, không chỉ dùng màu
C4. Tôi phải làm gì?       → 1 nút hành động chính, nổi bật
```

> Đối chiếu câu hỏi áp dụng và mục tiêu thời gian đã chốt; không kết luận màn hình hỏng chỉ vì thiếu Hero/KPI hoặc một trong bốn khối mẫu.

```css
/* Bố cục chuẩn cho 5 giây đầu — đọc từ trên xuống */
.screen { display:flex; flex-direction:column; gap:var(--gap-3); }
.screen__where  { /* C1 — breadcrumb, tiêu đề, filter active */ }
.screen__howmany{ /* C2 — HERO số lớn nhất màn hình */ }
.screen__wrong  { /* C3 — KPI cảnh báo, viền trái đậm */ }
.screen__do     { /* C4 — 1 CTA duy nhất */ }
```

**Kiểm tra nhanh — màn hình có đạt không:**
- Nếu tác vụ cần một số tổng quan: có đọc đúng ý nghĩa/kỳ đo và tìm nhanh được không?
- Nếu có cảnh báo: ưu tiên/mức độ và việc cần xử lý có rõ không? Không giấu cảnh báo thiết yếu chỉ để còn một màu nổi bật.
- Nếu có hành động chính: có thấy đúng lúc cần không?
- Breadcrumb có cho biết đang ở đâu không?

## 3.3 30 giây — "cái tôi cần nằm ở đâu"

Sau 5s, người dùng đã biết tổng quan và muốn **tìm 1 thứ cụ thể**.

| Loại tìm kiếm | Cơ chế có thể phù hợp | Vị trí gợi ý |
|---|---|---|
| **Theo tên / mã** | Ô tìm kiếm toàn mục | Toolbar; autofocus khi tác vụ cần, không giành focus ngoài ý muốn |
| **Theo trạng thái** | Chip filter (tối đa 4 chip) | Toolbar, dưới tiêu đề |
| **Theo nhóm** | Select hoặc tab | Toolbar, cạnh filter |
| **Theo thời gian** | Date range picker | Toolbar, cuối hàng |
| **Theo vị trí trong cây** | Breadcrumb + nút "lên 1 cấp" | Đầu màn hình |

> Chốt quan hệ tìm kiếm/filter theo tác vụ và hợp đồng dữ liệu; với mẫu này, tên + filter kết hợp AND. Ngưỡng phản hồi và cách kích hoạt (khi gõ hoặc submit) phải được đo/chốt theo dữ liệu, độ trễ và chi phí; không tự hứa ≤100ms với API thật chưa kiểm chứng.

**Thứ tự ưu tiên khi có quá nhiều bộ lọc:**

```text
1. Tìm nhanh (tên/mã)        ← nếu là tác vụ chính; focus theo ngữ cảnh
2. Chip trạng thái (≤4)      ← đếm được, chọn nhanh bằng 1 click
3. Select nhóm               ← dài hơn chip, ít dùng hơn
4. Khoảng thời gian           ← ít dùng nhất, đẩy vào "Bộ lọc nâng cao"
5. Bộ lọc nâng cao (drawer)  ← 3+ điều kiện mới mở
```

## 3.4 30s–5 phút — "tại sao vậy"

Người dùng đã lọc được 3–10 kết quả và giờ muốn **hiểu chuyện gì đã xảy ra**.

| Độ dài chi tiết | Nơi hiển thị | Ví dụ |
|---|---|---|
| **Ngắn (1–3 dòng)** | Tooltip / popover khi hover | Ngày nhập kho |
| **Vừa (4–8 dòng)** | Popover khi click | Tóm tắt 1 nhân viên |
| **Dài (9–30 dòng)** | **Modal giữa trang** | Hồ sơ đầy đủ |
| **Rất dài (30+ dòng)** | **Trang riêng** | Lịch sử bảo trì tài sản |

> Cân nhắc độ dài, nhóm nội dung liên quan và hành động: mẫu modal ngắn thử khoảng 4 tab × 8 field; chi tiết dài/chia sẻ URL có thể cần trang riêng. Không dùng số field đơn thuần để chia tab hoặc quyết định modal; kiểm chứng khả năng tìm/hiểu và accessibility.

## 3.5 > 5 phút — "tôi muốn sửa"

```text
Bước 1  Bấm Edit trên đúng object đang xem   (không bắt "Tìm rồi Sửa")
Bước 2  Form mở ĐÚNG TRONG modal đó          (không điều hướng sang trang khác)
Bước 3  Chỉ sửa được field được phép          (field khác = disabled + tooltip lý do)
Bước 4  Save | Cancel ở chân modal, cố định   (luôn nhìn thấy)
Bước 5  Xác nhận bằng toast + Undo             (không mất dữ liệu vô lý)
```

> **Nguyên tắc số 1:** Sửa tại chỗ. Không bao giờ bắt người dùng nhớ ở đâu để sửa.


---

# PHẦN 4 — TRIỆT TIÊU THAO TÁC

## 4.1 Nguyên tắc "thao tác tối thiểu"

> Xem lại thao tác không phục vụ tác vụ; các bước xác nhận, quyền hoặc tránh sai sót có thể cần thiết dù không cung cấp thêm thông tin.

| Tình huống trong ví dụ | Mục tiêu click để thử | Cách có thể đạt |
|---|---:|---|
| Xem tổng quan | **0** | Mở view đã thấy thông tin ưu tiên khi tác vụ cần |
| Tìm 1 nhân viên theo tên | **1** | Gõ vào ô search đã autofocus |
| Lọc "đi muộn hôm nay" | **1** | Bấm chip filter |
| Xem hồ sơ 1 nhân viên | **1** | Bấm dòng trong list |
| Sửa lương nhân viên | **2** | Bấm dòng → bấm Edit → gõ → Save |
| Duyệt 1 đơn | **1** | Bấm Duyệt ngay trên card |
| Duyệt 20 đơn | **2** | Chọn tất cả → Duyệt hàng loạt |
| Tạo mới 1 bản ghi | **2** | Bấn "+" → điền → Save |

## 4.2 Cấu hình chuẩn cho mỗi màn hình

```text
BẤM 0 lần : đọc được tổng quan
BẤM 1 lần : đọc được chi tiết 1 đối tượng
BẤM 2 lần : sửa xong 1 thay đổi đơn lẻ
BẤM 3 lần : thao tác hàng loạt / cấu hình
Nếu > 3 lần: xem lại thao tác thừa; giữ các bước thiết yếu/quyền/xác nhận theo tác vụ
```

## 4.3 Những cách cắt giảm click để cân nhắc theo tác vụ

| Thay vì | Hãy làm |
|---|---|
| Bấm "Xem thêm" để mở chi tiết | Click vào **chính dòng đó** |
| Menu "Sửa" trong dropdown | Nút Edit **trực tiếp** trên card |
| Bấm "Duyệt" rồi "Xác nhận" | Cân nhắc 1 bước khi rủi ro cho phép, có recovery phù hợp; giữ xác nhận cần thiết |
| Tab "Chi tiết" riêng biệt | Modal mở **tại chỗ** |
| Gõ tìm rồi bấm Enter | Lọc **tức thì** khi gõ |
| Chọn từng dòng để xoá | Chọn tất cả + xoá hàng loạt |
| Quay lại Dashboard để lọc | Filter **dính sẵn** theo điều hướng |
| Bấm "×" đóng modal rồi mới thấy kết quả | **Ung chống** (Optimistic update) + Toast |

## 4.4 Điều hướng bằng trí nhớ, không bằng click

```text
Nếu người dùng phải nhớ 5 nơi để tìm 1 thứ → thiết kế sai.

Sửa bằng:
  1. Đặt thứ đó ở đường đi tự nhiên (breadcrumb)
  2. Ghi nhớ lựa chọn gần nhất (last used filter)
  3. Offer lựa chọn phổ biến ngay tại màn hình đó
  4. Search toàn cục (Ctrl+K) — 1 phím tìm mọi thứ
```

> **Ctrl+K / Cmd+K:** cân nhắc khi tìm toàn cục là nhu cầu đã chốt, có đường thao tác không dùng phím tắt. Không bắt thêm tìm kiếm toàn cục cho trang không cần.

## 4.5 Người dùng càng dùng càng hiểu

```text
LẦN 1     : chưa biết sản phẩm → cần HƯỚNG DẪN
             → Empty state có nút "Tạo cái đầu tiên" + giải thích 1 câu
             → Không để trống trơn

LẦN 2–3   : đang hình thành thói quen → cần PHẾ DUYỆT nhanh
             → Gợi ý từ dữ liệu đã có ("3 mục chưa có người phụ trách")
             → Giữ nguyên vị trí nút để tạo thói quen

LẦN 4+    : thành thạo → cần TỐC ĐỘ và MẬT ĐỘ
             → Bỏ hướng dẫn
             → Áp dụng filter đã dùng gần nhất
             → Hiện nhiều dữ liệu hơn trong cùng không gian
             → Bật phím tắt
```

> **Luật:** UI phải **tự thích nghi** theo mức độ thành thạo,
> chứ không bắt người dùng thích nghi với UI.

## 4.6 Bốn nguyên tắc vàng

```text
1. Thao tác phục vụ tác vụ         — giữ bước xác nhận/quyền cần thiết
2. Không phải nhớ nào              — UI nhớ hộ lựa chọn gần nhất
3. Không mất dữ liệu vô lý         — xác nhận/recovery theo rủi ro đã chốt, không giả định mọi thao tác Undo được
4. Phản hồi rõ khi chờ             — đo/chốt ngưỡng và trạng thái loading theo hợp đồng
```


---

# PHẦN 5 — CÂY PHÂN RÃ & MA TRẬN LAYOUT

## 5.1 Cây phân rã — tổng quan → chi tiết

Mỗi lần đi sâu 1 bước = **thu hẹp danh sách + đổi câu hỏi**.

```text
Toàn công ty
  └─ Đơn vị / Phòng ban          ← "bộ phận nào có vấn đề?"
      └─ Team                    ← "team nào thiếu người?"
          └─ Cá nhân               ← "người này thế nào?"
              └─ Hồ sơ / Lịch sử   ← "tại sao, chuyện gì đã xảy ra?"
```

**Mỗi bước giữ đúng 3 yếu tố:** tiêu chí lọc · danh sách thu hẹp · hành động riêng.

## 5.2 Bảng điều hướng chéo — có đường tới thông tin liên quan khi tác vụ cần

Đích và quyền điều hướng phải có trong kế hoạch; không bắt dữ liệu chỉ đọc thành clickable khi không có tác vụ/đích phù hợp.

| Từ đâu | Bấm vào | Đến đâu |
|---|---|---|
| KPI "12 NV đi muộn" | số 12 | Danh sách 12 người đã lọc sẵn |
| Chip nhân viên trên Dashboard | avatar/tên | Hồ sơ nhân viên |
| Cột "Team" trong list | tên team | Danh sách thành viên team đó |
| Cột "Phòng ban" | tên phòng | Dashboard lọc theo phòng đó |
| Ô ngày trong lịch | ô đó | Panel chi tiết ngày đó |
| Chart cột | cột đó | Danh sách chi tiết trong ngày |
| Badge "chờ duyệt" | số lượng | Queue duyệt đã lọc |

## 5.3 Chi phí của 1 lần nhảy

Mỗi lần nhảy tốn **1 click + 1 lần tải + 1 lần thoát**. Vì vậy:

- **Thử mục tiêu 3 nhảy** từ Dashboard đến chi tiết một sự kiện trong ví dụ.
- Nếu cần 4+ nhảy → xem lại đường đi theo tác vụ; không tự thêm/bỏ màn hình để đạt số nhảy.
- Dữ liệu ở tầng 2 phải đủ để ra quyết định gần như chính xác.

## 5.4 Chọn dạng trình bày theo câu hỏi #1

| Câu hỏi #1 của màn hình | Dạng layout | Tại sao |
|---|---|---|
| "Tình hình chung thế nào?" | **Dashboard**: chỉ số/chart/list phù hợp câu hỏi | Nhận biết tổng quan; không mặc định phải có Hero hoặc đủ 4 KPI |
| "Có bao nhiêu cái, cái nào?" | **List/Table** + filter | So sánh hàng loạt |
| "Cái này chi tiết ra sao?" | **Detail page** hoặc **Modal** | Một đối tượng, đọc sâu |
| "Nhóm nào có vấn đề?" | **Grouped list / Kanban** | So sánh trong nhóm |
| "Khi nào xảy ra?" | **Calendar / Timeline** | Trục thời gian là chính |
| "Phân bổ ra sao?" | **Chart + bảng cạnh nhau** | Vừa tỷ lệ vừa con số |
| "Điều gì cần tôi làm?" | **Queue / Approval list** | Hành động là mục tiêu |

## 5.5 Grid ↔ List ↔ Detail

```text
GRID   đối tượng có HÌNH ẢNH (avatar, ảnh) → nhận diện bằng MẮT
LIST   đối tượng có NHIỀU THUỘC TÍNH    → so sánh bằng CHỮ
DETAIL đã chọn 1 đối tượng              → đọc 15–30 field
```

> Chỉ thêm chuyển Grid/List khi hai chế độ phục vụ nhu cầu khác nhau đã chốt; ghi nhớ lựa chọn khi phù hợp. Số dòng là một yếu tố cùng tác vụ nhận diện/so sánh, không tự quyết định chế độ mặc định.

## 5.6 Ví dụ ưu tiên cột của list

```text
Cột 1  ĐỊNH DANH      Tên / Mã             ← giúp xác định đúng đối tượng; avatar chỉ khi có giá trị
Cột 2  THUỘC TÍNH A   Nhóm / Phòng ban      ← để gom nhóm
Cột 3  THUỘC TÍNH B   Chức vụ / Loại        ← để phân biệt trong nhóm
Cột 4  TRẠNG THÁI     Ngày / Tình trạng    ← để quyết định hành động
──────────────────────────────────────────────────────────────
Cột tiếp theo        theo nhu cầu/quyền; cân nhắc toggle cho nội dung phụ
```

> Các cột ưu tiên phải hỗ trợ nhận diện và tác vụ chính. Nếu quyết định cần thông tin khác hoặc đọc chi tiết, cung cấp đúng thời điểm; không ẩn thông tin thiết yếu chỉ vì nằm sau cột thứ tư.

## 5.7 Phân bổ không gian (% chiều cao)

| Vùng | Dashboard | List page | Detail |
|---|---:|---:|---:|
| Hero / tiêu đề | 5% | 8% | 5% |
| KPI | 20% | 10% | 5% |
| Filter / toolbar | 5% | 8% | — |
| Nội dung chính | 45% | 62% | 80% |
| Action / footer | 5% | 4% | 5% |
| Lọc / side phụ | 20% | 8% | 5% |

**Gợi ý:** Dành không gian cho nơi người dùng làm việc; các phần trăm minh họa không là quota. Chi tiết/nội dung chính có thể chiếm phần lớn màn hình nếu tác vụ cần.

## 5.8 Số cột theo số dòng

| Số dòng trong ví dụ | Dạng có thể phù hợp | Mật độ tham khảo | Lý do để kiểm chứng |
|---|---|---|---|
| 1–5 | Card lớn / Form | 4 | Hiển thị đầy đủ |
| 6–20 | Grid card | 4 field/card | Vẫn nhìn nổi |
| 21–100 | **List/Table** | 8 | Chuyển sang so sánh dọc |
| 101–1000 | Table + phân trang | 8 + filter mạnh | Chọn server-side theo contract và chi phí/độ trễ thật |
| 1000+ | Table + **virtual scroll** | 6 | Đo hiệu năng và khả năng tìm/truy cập trước khi chọn |

## 5.9 Xử lý khi danh sách quá dài

| Số dòng | Cơ chế | Ưu điểm | Nhược điểm |
|---|---|---|---|
| ≤ 100 | Render tất cả, scroll trang | Đơn giản, tìm bằng ⌘F | — |
| 100–1000 | **Phân trang** (50/trang) | Nhẹ, URL chia sẻ được | Nhiều lần bấm |
| 1000+ | **Cuộn vô hạn** | Mượt, không mất vị trí | Không nhảy tới giữa trang |
| 1000+ + cần truy cập nhanh | **Virtual scroll** | Rất nhanh | Không Ctrl+F được |

> Chọn theo câu hỏi: người dùng cần **duyệt** hay cần **tìm 1 mục giữa hàng nghìn**?


---

# PHẦN 6 — VÍ DỤ: "QUẢN LÝ NGUỒN LỰC CÔNG TY"

## 6.1 Quy tắc băm nhỏ chung

Đây là bộ câu hỏi ứng viên cho ví dụ quản lý nguồn lực; xác minh với vai trò/tác vụ hiện tại. Không mặc định cả năm nhóm hoặc bốn KPI đều cần có.

```text
NGUỒN LỰC = Nhân lực + Tài chính + Kho bãi + Tài sản + Doanh thu

Mỗi nhóm → cân nhắc các câu hỏi:
  1. Tổng bao nhiêu?
  2. Bao nhiêu đang vận hành / bình thường?
  3. Bao nhiêu đang có vấn đề?
  4. Vấn đề ở đâu, ai phụ trách?

→ Một câu có thể cần KPI, danh sách, chart hoặc text theo tác vụ.
→ Câu hỏi khác vẫn có thể thiết yếu; xếp vị trí theo kế hoạch, không theo thứ tự đếm.
```

## 6.2 Bảng phân tầng 5 nhóm

| Nhóm trong ví dụ | Tổng quan gợi ý | KPI ứng viên | List ứng viên | Nhóm chi tiết ứng viên |
|---|---|---|---|---|
| **Nhân lực** | NV đang làm việc | Nghỉ phép · Công tác · Đi muộn · Thiếu chuyên viên | Tên · Phòng ban · Chức vụ · Thâm niên | Hồ sơ · Công việc · Lịch · Lương |
| **Tài chính** | Quỹ còn lại tháng | Thu · Chi · % hạn mức · Dự kiến cuối tháng | Khoản mục · Số tiền · Ngày · Loại | Phiếu chi · Lịch sử duyệt |
| **Kho bãi** | Sức chứa đang dùng | Tồn kho · Tồn thấp · Hết hạn · Nhập chờ | Mã hàng · Tồn · Vị trí · Hạn dùng | Nhập/xuất · Đơn vị tính |
| **Tài sản** | Tổng giá trị tài sản | Đang dùng · Bảo trì · Hỏng · Trống | Biển số · Loại · Người dùng · Tình trạng | Xe · Lịch sử dùng · Bảo trì · Chi phí |
| **Doanh thu** | Doanh thu tháng | Hôm nay · Tuần · Năm · vs kế hoạch | KH · Giá trị · Ngày · NV | Đơn hàng · Lịch sử |

## 6.3 Ví dụ chi tiết — TÀI SẢN (xe cộ)

```text
0–5s    HERO  : "Tổng tài sản: 124 xe"
         KPI   : Đang vận hành 96 (77%) · Bảo trì 12 · Hỏng 5 · Không người dùng 11
                 └ "Hỏng 5" viền đỏ = thứ cần xử lý hôm nay
5–30s   LIST  : Biển số · Loại xe · Người đang dùng · Tình trạng
                 └ Click 1 dòng → mở modal
30s–5p  DETAIL: [Thông tin xe] [Lịch sử sử dụng] [Lịch sử bảo trì] [Chi phí]
>5p     EDIT  : Nút "Sửa" ngay trong modal, mở form tại chỗ
```

> "Không người dùng" là câu hỏi tầng 2 → chỉ cần biết ở mức danh sách, không cần mở chi tiết.

## 6.4 Ví dụ chi tiết — NHÂN LỰC

```text
0–5s    HERO  : "87 / 92 nhân viên đang làm việc"
         KPI   : Nghỉ phép 12 · Công tác 8 · Đi muộn 5 · Thiếu chuyên viên 3
5–30s   LIST  : Họ tên · Phòng ban · Chức vụ · Thâm niên
30s–5p  DETAIL: [Hồ sơ] [Công việc] [Lịch công tác] [Lương & HĐ]
```

> Trong ví dụ này, số tổ/bộ phận đặt ở trang Nhân sự để đọc nhóm. Nếu vai trò khác cần con số đó để quyết định tại Dashboard, chốt lại vị trí trong kế hoạch BAData.

## 6.5 Ví dụ chi tiết — LỊCH

```text
0–5s    HERO  : "Hôm nay: 87 làm việc · 12 nghỉ · 8 công tác · 5 muộn"
         KPI   : 4 nhóm trạng thái, tô đậm nhóm đang bất thường
5–30s   CAL   : Grid 7 cột, chip người bên trong ô ngày
30s–5p  PANEL : Click 1 ô ngày → panel phải hiện danh sách chi tiết ngày đó
>5p     EDIT  : Tạo đơn / duyệt đơn ngay trong panel
```

## 6.6 Cây phân rã cho 5 tính năng

```text
DASHBOARD ──── click KPI "đi muộn 5"
                └─► DANH SÁCH NV (đã lọc sẵn status=late)
                      └─ click 1 dòng ──► HỒ SƠ NV (4 tab)
                                            └─ click "Lịch công tác" ──► LỊCH
                                                                  └─ click ngày ──► CHI TIẾT NGÀY
= 4 nhảy  ⚠️ VƯỢT NGƯỠNG 3
```

**Cách sửa đúng:** bỏ bước "Danh sách NV" — click thẳng vào chip nhân viên trên Dashboard.

```text
DASHBOARD ── click chip "Nguyễn Văn A · đi muộn"
              └─► HỒ SƠ NV (4 tab)
                    └─ click "Lịch công tác" ──► LỊCH
                                          └─ click ngày ──► CHI TIẾT NGÀY
= 3 nhảy  ✅ ĐẠT
```

> **Bài học:** Khi 1 tầng chỉ có 1–5 phần tử, **bỏ hẳn tầng đó**, nhảy thẳng.


---

# PHẦN 7 — NGÂN HÀNG CÂU HỎI THAM KHẢO THEO MÀN HÌNH

> **Cách dùng:** Chọn câu phù hợp, bổ sung câu còn thiếu và dẫn `NEED-ID`/`INFO-ID` trong kế hoạch BAData. Đây là ví dụ nghiệp vụ, không phải danh sách người dùng hiện tại chắc chắn cần; số câu không tự suy ra số KPI/chart/phần giao diện.

## 7.1 DASHBOARD — 50 câu

**A — Định hướng (5)**
1. Tôi đang xét nguồn lực nào? 2. Hôm nay là ngày mấy? 3. Đang lọc khoảng nào?
4. Ai đang xem? 5. Dữ liệu cập nhật lúc nào?

**B — Nhận biết tổng quan (10)**
6. Tổng nhân sự? 7. Hôm nay bao nhiêu người làm việc?
8. Quỹ lương tháng này? 9. Doanh thu hôm nay / tháng?
10. Tổng tài sản? 11. Bao nhiêu xe đang vận hành?
12. Kho dùng bao nhiêu %? 13. Có vấn đề gì không?

**C — Phân rã nguồn lực (12)**
14. Nhân lực: nghỉ bao nhiêu? 15. Công tác bao nhiêu? 16. Đi muộn bao nhiêu?
17. Tài chính: thu chi thế nào? 18. Còn bao nhiêu hạn mức?
19. Kho: mã nào tồn thấp? 20. Mã nào hết hạn? 21. Kho nào đầy?
22. Tài sản: bao nhiêu đang bảo trì? 23. Có xe nào hỏng?
24. Doanh thu: đạt kế hoạch chưa? 25. So với tháng trước?

**D — Cảnh báo (10)**
26. Có ai đi muộn? 27. Có thiếu chuyên viên?
28. Kho nào quá tải? 29. HĐ sắp hết hạn?
30. Tài sản hết bảo hành? 31. Doanh thu giảm?
32. Có đơn chờ duyệt? 33. Chi phí bất thường?

**E — Điều hướng (8)**
34. → chi tiết nhân sự? 35. → chi tiết tài sản?
36. → chi tiết kho? 37. → chi tiết tài chính?
38. Lọc theo phòng ban? 39. Lọc theo team?
40. Đổi khoảng thời gian? 41. Xuất báo cáo?

**F — Hành động (3)**
42. Duyệt đơn ngay? 43. Gán người phụ trách? 44. Đặt cảnh báo?

**G — Cấu hình (2)**
45. Tùy biến cột? 46. Chọn nhóm nguồn lực quan tâm?

> **Ví dụ layout khi nhu cầu tương ứng đã chốt:** 1 Hero (Q6–9) · 4 KPI (Q14–17) · 3 chart (Q19, 24, 37) ·
> 1 list cảnh báo (Q26–33) · filter (Q2, 38–40) · 1 CTA (Q42).
> **Click:** xem cảnh báo = 1 · xử lý 1 cái = 2.

## 7.2 QUẢN LÝ NHÂN VIÊN — 50 câu

**A — Định hướng (5)**
1. Xét phòng ban nào? 2. Lọc trạng thái nào?
3. Đang tìm theo tiêu chí gì? 4. Đã sắp xếp chưa? 5. Có quyền sửa?

**B — Nhận biết (12)**
6. Có bao nhiêu NV? 7. Đang làm việc? 8. Nghỉ phép? 9. Công tác?
10. Bao nhiêu phòng ban? 11. Bao nhiêu team?
12. Tỉ lệ PM/NV? 13. Thâm niên trung bình?
14. HĐ sắp hết hạn? 15. NV mới?

**C — Tìm kiếm (10)**
16. Theo tên? 17. Theo mã? 18. Theo email?
19. Theo số ĐT? 20. Theo chức vụ?
21. Lọc phòng ban? 22. Lọc team?
23. Lọc hợp đồng? 24. Lọc khoảng lương?
25. Lọc ngày vào làm?

**D — Cột hiển thị (8)**
26. Cột nào quan trọng nhất? 27. Định danh nào đủ nhận diện; avatar có giá trị gì?
28. Phòng ban phục vụ tác vụ nào? 29. Có cần chức vụ? 30. Có cần thâm niên?
31. Số ĐT — có khi cần. 32. Lương — chỉ khi có quyền.
33. Email — xuống detail.

**E — Chi tiết (8)**
34. Xem hồ sơ? 35. Xem lịch công tác? 36. Xem lịch sử lương?
37. Xem kỹ năng? 38. Xem hợp đồng? 39. Xem tài sản được cấp?
40. Xem nhật ký? 41. Xem báo cáo cá nhân?

**F — Hành động (4)**
42. Thêm NV? 43. Sửa thông tin? 44. Xóa / vô hiệu hoá? 45. Xuất danh sách?

**G — Tổ chức (3)**
46. Tạo phòng ban? 47. Tạo team? 48. Gán người quản lý?

> **Ra layout:** List/Table + toolbar filter (Q16–25) · 4 cột chính (Q27–30) ·
> Modal 4 tab (Q34–41) · nút Edit trực tiếp (Q43).
> **Click:** tìm 1 NV = 1 · xem hồ sơ = 1 · sửa = 2.


## 7.3 QUẢN LÝ TÀI SẢN — 50 câu

**A — Định hướng (5)**
1. Xét loại tài sản nào? 2. Lọc tình trạng?
3. Lọc theo người dùng? 4. Lọc theo vị trí? 5. Có quyền sửa?

**B — Nhận biết (12)**
6. Tổng bao nhiêu tài sản? 7. Tổng giá trị?
8. Đang vận hành? 9. Đang bảo trì? 10. Hỏng cần xử lý?
11. Không người dùng? 12. Sắp hết bảo hành?
13. TB tuổi tài sản? 14. Chi phí bảo trì tháng?
15. Bao nhiêu loại? 16. Loại nào nhiều nhất?

**C — Tìm kiếm (10)**
17. Theo biển số? 18. Theo serial? 19. Theo tên?
20. Lọc loại? 21. Lọc tình trạng? 22. Lọc phòng ban?
23. Lọc năm SX? 24. Lọc hãng? 25. Lọc người giữ?
26. Lọc bảo hành còn/hết?

**D — Cột hiển thị (8)**
27. Mã/biển số — định danh. 28. Loại tài sản.
29. Người đang dùng. 30. Tình trạng.
31. Ngày nhập. 32. Ngày bảo trì gần nhất.
33. Ngày hết bảo hành — xuống detail. 34. Giá trị — theo quyền.

**E — Chi tiết (8)**
35. Xem thông số kỹ thuật? 36. Lịch sử sử dụng?
37. Lịch sử bảo trì? 38. Chi phí theo năm?
39. Hồ sơ bảo hành? 40. Lịch sử bàn giao?
41. Phiếu thanh toán? 42. Tài liệu đính kèm?

**F — Hành động (4)**
43. Thêm tài sản? 44. Bàn giao cho NV?
45. Đưa vào bảo trì? 46. Xuất danh sách?

**G — Tổ chức (2)**
47. Quản lý nhóm tài sản? 48. Lịch bảo trì định kỳ?

> **Ra layout:** Grid/List tùy số lượng · 4 cột chính (Q27–30) ·
> Modal 4 tab (Q35–38) · 3 nút hành động (Q44–45).
> **Click:** tìm 1 tài sản = 1 · xem lịch sử = 1 · bàn giao = 2.

## 7.4 LỊCH — 50 câu

**A — Định hướng (5)**
1. Đang xem ngày nào? 2. Tháng nào?
3. Lọc theo NV? 4. Lọc theo loại việc? 5. Tuần hay ngày?

**B — Nhận biết (12)**
6. Hôm nay bao nhiêu người? 7. Ai đang làm việc?
8. Ai nghỉ phép? 9. Ai công tác? 10. Ai đi muộn?
11. Bao nhiêu cuộc họp? 12. Sự kiện quan trọng?
13. Tuần này có gì? 14. Tháng này có gì?
15. Ai làm quá giờ? 16. Có lịch trùng?

**C — Tìm kiếm (10)**
17. Theo người? 18. Theo phòng ban? 19. Theo loại?
20. Theo trạng thái duyệt? 21. Theo khoảng ngày?
22. Theo địa điểm? 23. Theo ghi chú?

**D — Cột hiển thị (8)**
24. Ngày giờ. 25. Người. 26. Loại việc. 27. Trạng thái.
28. Địa điểm. 29. Ghi chú ngắn. 30. Thời lượng. 31. Nhắc nhở.

**E — Chi tiết (8)**
32. Chi tiết ngày? 33. Lịch của 1 người? 34. Lịch tuần?
35. Lịch tháng? 36. So sánh 2 người?
37. Export lịch? 38. Đồng bộ lịch?
39. Lịch sử thay đổi? 40. Ai đã đề xuất?

**F — Hành động (5)**
41. Tạo đơn nghỉ? 42. Tạo đơn công tác?
43. Duyệt đơn? 44. Sửa lịch? 45. Xóa?

**G — Cấu hình (3)**
46. Ngày nghỉ lễ? 47. Giờ làm việc? 48. Cảnh báo trước giờ?

> **Ra layout:** Calendar grid 7 cột là chính + panel phải chi tiết ngày ·
> chip người bên trong ô ngày (Q24–27) · click ô → panel (Q32).
> **Click:** xem chi tiết 1 ngày = 1 · duyệt 1 đơn = 1.

## 7.5 CÀI ĐẶT — 50 câu

**A — Định hướng (5)**
1. Đang sửa nhóm cấu hình nào? 2. Có thay đổi chưa lưu?
3. Thay đổi có áp dụng ngay? 4. Ai quản lý? 5. Có nháp gì?

**B — Nhận biết (12)**
6. Đang dùng theme nào? 7. Mật độ hiển thị?
8. Có bật thông báo? 9. Có tự đồng bộ?
10. Bao nhiêu ca làm việc? 11. Bao nhiêu ngày nghỉ lễ?
12. Có quy tắc trừ phạt nào? 13. Ai được duyệt?
14. Có phân quyền theo phòng ban? 15. Lịch sử thay đổi?

**C — Tìm kiếm (6)**
16. Tìm 1 setting? 17. Có setting nào bị ẩn?
18. Reset về mặc định? 19. So sánh 2 phiên bản?

**D — Nhóm cấu hình (8)**
20. Lịch làm việc 21. Chấm công 22. Tùy biến UI
23. Màu sắc 24. Phân quyền 25. Thông báo
26. Sao lưu 27. Tích hợp

**E — Chi tiết (8)**
28. Sửa 1 ca làm việc? 29. Thêm ca mới?
30. Thêm ngày nghỉ lễ? 31. Sửa quy tắc trừ phạt?
32. Đổi màu chủ đề? 33. Bật/tắt menu?
34. Gán quyền? 35. Sao lưu dữ liệu?

**F — Hành động (6)**
36. Lưu 37. Huỷ 38. Áp dụng ngay
39. Export cấu hình 40. Import cấu hình 41. Reset

**G — Xác thực (5)**
42. Mật khẩu cũ? 43. Xác nhận email?
44. 2FA? 45. Cảnh báo khi đổi nhạy cảm? 46. Ai được đổi?

> **Ra layout:** 3 cột — menu cấu hình | nội dung form | preview tác động ·
> Save/Cancel cố định chân trang · tab ≤ 7 nhóm (Q20–27).
> **Click:** đổi 1 setting và lưu = 2.


---

# PHẦN 8 — CHECKLIST ĐO LƯỜNG

Trước khi áp dụng checklist, dẫn ba bảng nhu cầu/thông tin/cách trình bày trong [kế hoạch BA](../../BA/skills/MAU-KE-HOACH-THONG-TIN.html) tại BAData. Mỗi mục áp dụng có `NEED-ID`/`INFO-ID`, tình huống, acceptance và evidence; mục không phù hợp ghi lý do/phạm vi. Không nghiệm thu bằng cách đếm đủ khối mẫu.

- ☐ Not done - Thông tin bắt buộc/có điều kiện có đúng thời điểm và hiểu được trước quyết định/hành động liên quan
- ☐ Not done - Thông tin hữu ích/UNKNOWN có mức chắc chắn, owner và cách kiểm chứng; không bị tự nâng thành nhu cầu chắc chắn hoặc loại thành non-goal
- ☐ Not done - Vị trí/media/component và số chỉ số/chart/Top-N có lý do theo tác vụ, dữ liệu thật và component/pattern/token SSOT

## 8.1 Checklist định hướng nhanh (mốc 5 giây khi đã chốt cho dashboard)

- ☐ Not done - C1 — Người dùng xác định được ngữ cảnh; tiêu đề/breadcrumb/filter phù hợp màn hình?
- ☐ Not done - C2 — Nếu cần số tổng quan: tìm và đọc đúng ý nghĩa/kỳ đo trong ngưỡng đã chốt?
- ☐ Not done - C3 — Nếu có cảnh báo: ưu tiên/mức độ và việc cần xử lý rõ, không giấu cảnh báo thiết yếu hoặc chỉ dùng màu?
- ☐ Not done - C4 — Nếu có hành động chính: tìm được đúng lúc cần?
- ☐ Not done - Không có scroll ngang ở viewport desktop
- ☐ Not done - Không có layout shift sau khi dữ liệu về

## 8.2 Checklist 30 giây

- ☐ Not done - Khi cần search: dễ tìm, focus theo ngữ cảnh, không giành focus ngoài ý muốn?
- ☐ Not done - Search/filter phản hồi đúng quan hệ, cơ chế kích hoạt và ngưỡng đã chốt/đo với dữ liệu thật?
- ☐ Not done - Bộ lọc ưu tiên đủ cho tác vụ, số lượng/cách nhóm phù hợp; count đúng nếu hiển thị?
- ☐ Not done - Filter được ghi nhớ giữa các phiên?
- ☐ Not done - Nếu cần tìm toàn cục: có đường truy cập bàn phím và đường thao tác thông thường?
- ☐ Not done - Có hiển thị "không có kết quả" kèm gợi ý bỏ bớt filter?

## 8.3 Checklist chi tiết

- ☐ Not done - Click 1 lần mở được chi tiết 1 đối tượng?
- ☐ Not done - Đích modal/panel/trang và nhóm nội dung phù hợp đọc/tra cứu/hành động; không chia chỉ để đạt quota?
- ☐ Not done - Chi tiết dài hoặc cần URL chia sẻ truy cập được theo kế hoạch?
- ☐ Not done - Chip / badge có tooltip khi bị truncate?
- ☐ Not done - Có định danh đủ nhận diện đúng đối tượng; avatar chỉ khi hỗ trợ tác vụ?
- ☐ Not done - Cột thiết yếu có thể xem trước quyết định; toggle chỉ dùng cho nội dung phù hợp?

## 8.4 Checklist thao tác tối thiểu

- ☐ Not done - Xem tổng quan đủ thông tin mà không phải đi ghép từ nhiều nơi, khi tác vụ cần?
- ☐ Not done - Tìm 1 mục cụ thể đạt tình huống/thời gian đã chốt?
- ☐ Not done - Sửa 1 thứ không có thao tác thừa; giữ bước quyền/xác nhận cần thiết?
- ☐ Not done - Hành động hàng loạt đúng phạm vi/quyền và phản hồi đã chốt?
- ☐ Not done - Hành động phá huỷ có xác nhận/recovery theo rủi ro; không giả định Undo luôn khả thi?
- ☐ Not done - Không có click nào "chết" (bấm xong không đổi gì)?
- ☐ Not done - Mọi thao tác hủy giữ nguyên dữ liệu đang nhập?

## 8.5 Checklist "càng dùng càng hiểu"

- ☐ Not done - Lần dùng đầu: empty state có hướng dẫn + 1 nút hành động?
- ☐ Not done - Có gợi ý dựa trên dữ liệu đã có?
- ☐ Not done - Vị trí nút không đổi giữa các phiên?
- ☐ Not done - Áp dụng lựa chọn gần nhất?
- ☐ Not done - Người dùng thành thạo có bật được phím tắt?

## 8.6 Công thức tự chấm nhanh

Chỉ dùng để gợi ý nơi cần điều tra sau khi đã chốt các câu hỏi áp dụng. Không cộng lỗi vì thiếu một câu trong ngân hàng tham khảo hoặc vượt quota mẫu; thang điểm không thay nghiệm thu tác vụ và không chứng nhận UX tốt khi chưa có evidence.

```text
Điểm = (Số thông tin sai thời điểm/ngữ cảnh đã kiểm chứng) × 10
     + (Số thông tin thiếu so với kế hoạch) × 5
     + (Số thao tác thừa so với tác vụ)     × 3
     + (Số tầng thừa trong điều hướng)      × 3
     + (Số vấn đề mật độ đã kiểm chứng)     × 2

Điểm cao → xem lại evidence và ưu tiên finding theo tác động/rủi ro
PASS/FAIL → theo acceptance BAData, không theo ngưỡng điểm mẫu
```

## 8.7 Áp dụng ngược lại vào code hiện có

Khi cải thiện UI đang tồn tại, làm theo thứ tự:

```text
1. Đối chiếu NEED-ID/INFO-ID và tác vụ/điều kiện của phiên bản BAData hiện hành.
2. Kiểm tra thông tin thiếu/thừa hoặc sai thời điểm; giữ thông tin thiết yếu dù ít dùng.
3. Đánh giá KPI/chart/Top-N/cột/field theo khả năng hiểu/so sánh/hành động, không chỉ đếm.
4. Chọn media/component/nhóm/đích chi tiết theo tác vụ; reuse SSOT đúng ý nghĩa/hành vi.
5. Kiểm chứng đường đi và thao tác thừa; giữ bước quyền/xác nhận cần thiết.
6. Ghi finding, thay đổi, acceptance và evidence; không PASS khi chỉ đủ số khối mẫu.
```

---

# TÓM TẮT — 10 QUY TẮC ĐỂ NHỚ

```text
1.  Layout = lời đoán về thứ tự ưu tiên, không phải về cấu trúc dữ liệu
2.  Chọn tầng theo NEED-ID/INFO-ID; không ép Hero · KPI · List · Detail vào mọi màn
3.  Định hướng và tìm/hiểu/hành động đạt tình huống, ngưỡng đã chốt theo tác vụ
4.  Số Hero/KPI/cột/tab/field/nút là gợi ý thử, không ghi đè kế hoạch BAData
5.  Thông tin hiếm nhưng thiết yếu/rủi ro cao vẫn phải có đúng thời điểm
6.  Grid khi có hình ảnh · List khi nhiều thuộc tính · Detail khi đã chọn 1
7.  Ưu tiên cột theo nhận diện và quyết định; không tự ẩn nội dung thiết yếu sau cột 4
8.  Điều hướng tới thông tin liên quan khi tác vụ cần, không tự thêm/bỏ tầng theo quota
9.  Giảm thao tác thừa, giữ quyền/xác nhận/recovery cần thiết; kiểm chứng hành trình thật
10. UNKNOWN/giả thuyết có owner và cách xác minh; UI bám nhu cầu/dữ liệu đã chốt
```
