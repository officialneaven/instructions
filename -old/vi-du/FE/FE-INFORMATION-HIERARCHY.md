# BÀI TOÁN TRÌNH BÀY THÔNG TIN — Quyết định Layout như thế nào

> **Bài toán gốc:** Người dùng có 100 thông tin muốn biết. Màn hình chỉ chứa được 12.
> Đâu là 12 thông tin đó? Layout phải phục vụ **câu hỏi của người dùng** — không phục vụ cấu trúc dữ liệu.

**Nguyên tắc dẫn dắt:** *Càng dùng càng hiểu, càng hiểu càng nhanh, càng ít thao tác.*

---

# PHẦN 1 — NGUYÊN TẮC GỐC

## 1.1 Layout là một lời đoán về thứ tự ưu tiên

| Sai lầm phổ biến | Đúng |
|---|---|
| Đưa hết field vào table vì "đã có sẵn trong DB" | Chỉ đưa field trả lời được câu hỏi #1–#5 |
| 12 KPI card vì "mỗi cái đều quan trọng" | 4 KPI + 1 Hero, phần còn lại vào drill-down |
| Detail modal dồn 30 field | Chia 4 tab, mỗi tab 6–8 field |
| Mọi thứ cùng một cấp | Phân 4 tầng rõ ràng |

## 1.2 Bốn tầng thông tin — mọi màn hình đều phải có đủ 4 tầng

```text
TẦNG 0 — HERO      1 số, chiếm nổi bật     trả lời "tình hình chung là gì?"
TẦNG 1 — KPI       3–4 số, so sánh được    trả lời "có khoẻ không, đang xấu đi không?"
TẦNG 2 — DANH SÁCH  nhiều dòng              trả lời "cụ thể cái gì đang xảy ra?"
TẦNG 3 — CHI TIẾT  1 đối tượng, đầy đủ     trả lời "tại sao, lịch sử ra sao?"
```

> **Luật:** Không tầng nào được nhảy lên tầng trên.
> Thông tin quá nhỏ để ở tổng quan **luôn** phải xuống tầng 3.

## 1.3 Ba câu hỏi phân loại thông tin

Mỗi thông tin phải trả lời được 3 câu:

1. **Ai cần biết?** → Không ai → không hiển thị
2. **Bao lâu cần biết?** → Hôm nay / tuần này / khi có việc → quyết định tầng
3. **Cần chính xác bao nhiêu?** → "có/không" hay "con số" → quyết định dạng

```text
Cần trong 1 giây + dạng số       → TẦNG 0/1 (Hero / KPI)
Cần trong 1 lần cuộn mắt         → TẦNG 2 (List, 1 dòng)
Cần khi điều tra                  → TẦNG 3 (Detail, tab)
Cần khi kế toán cuối năm         → Export, không hiển thị
```

---

# PHẦN 2 — CÔNG THỨC CHẤM ĐIỂM QUAN TRỌNG

## 2.1 Thang điểm cho mỗi thông tin (0–10)

| Tiêu chí | 0 đ | 1 đ | 2 đ |
|---|---|---|---|
| **Tần suất hỏi** | 1 lần/năm | 1 lần/tuần | 1 lần/ngày |
| **Hậu quả khi thiếu** | không sao | tiện, mất công | mất tiền / vi phạm |
| **Khả năng hành động** | không dùng để làm gì | để tìm thêm | để ra quyết định |
| **Số vai trò hỏi** | 1 vai trò | 2 vai trò | mọi vai trò |
| **Số người cần** | 1 người | 1 nhóm | toàn công ty |

## 2.2 Ngưỡng xếp tầng

| Điểm | Đặt ở đâu | Ví dụ |
|---|---|---|
| **9–10** | TẦNG 0 — Hero, đúng 1 số | "Số dư tài khoản", "NV đang làm việc" |
| **7–8** | TẦNG 1 — KPI card, **tối đa 4** | "Đi muộn hôm nay", "Doanh thu tháng" |
| **5–6** | TẦNG 2 — cột của list | "Phòng ban", "Ngày nhập kho" |
| **3–4** | TẦNG 3 — tab trong detail modal | "Số BHXH", "Lịch sử sửa chữa" |
| **0–2** | Không hiển thị, chỉ export | "Ghi chú nội bộ 2023" |

## 2.3 Quy tắc giới hạn cứng (bắt buộc)

```text
Hero card              : đúng 1
KPI card trên 1 trang  : tối đa 4
Cột trong list view    : tối đa 8, 4 cột đầu là 4 điểm cao nhất
Tab trong detail modal : tối đa 4
Field trong 1 tab      : tối đa 8
Action button trên 1 card : tối đa 3 (chính + 2 phụ)
```

> Vượt ngưỡng = người dùng phải **đọc**, không phải **nhìn**. Đọc = mất mục tiêu.


---

# PHẦN 3 — MÔ HÌNH NHẬN THỨC THEO THỜI GIAN

> **Định nghĩa:** Một màn hình không tốt nếu người dùng **không biết mình đang ở đâu**.
> Mọi thiết kế phải trả lời được câu hỏi duy nhất trong **5 giây đầu**.

## 3.1 Bốn mốc thời gian

| Mốc | Người dùng đang làm gì | Mục tiêu UI | Hỏng ở đây thì sao |
|---|---|---|---|
| **0–5s** | "Tôi đang ở đâu, có gì đáng lo?" | **Định vị + 4 số quan trọng nhất** | Rời khỏi app |
| **5–30s** | "Cái tôi cần nằm ở đâu?" | **Lọc / tìm / danh sách** | Bấm mù |
| **30s–5p** | "Tại sao vậy?" | **Chi tiết + lịch sử** | Hỏi lại đồng nghiệp |
| **> 5p** | "Tôi muốn sửa gì?" | **Form chỉnh sửa + quyền** | Bỏ cuộc |

## 3.2 5 giây đầu — 4 câu hỏi bắt buộc

Khi vào bất kỳ màn hình nào, người dùng **tự động** hỏi 4 câu.
**UI phải trả lời được cả 4 mà không cần click.**

```text
C1. Tôi đang ở đâu?        → Breadcrumb + tiêu đề + filter đang active
C2. Có bao nhiêu?           → 1 con số HERO
C3. Có gì đang sai?        → 1 KPI bất thường, TÔ ĐẬM, KHÁC MÀU
C4. Tôi phải làm gì?       → 1 nút hành động chính, nổi bật
```

> **Nếu không trả lời được cả 4 trong 5s → màn hình đó đã hỏng.**

```css
/* Bố cục chuẩn cho 5 giây đầu — đọc từ trên xuống */
.screen { display:flex; flex-direction:column; gap:var(--gap-3); }
.screen__where  { /* C1 — breadcrumb, tiêu đề, filter active */ }
.screen__howmany{ /* C2 — HERO số lớn nhất màn hình */ }
.screen__wrong  { /* C3 — KPI cảnh báo, viền trái đậm */ }
.screen__do     { /* C4 — 1 CTA duy nhất */ }
```

**Kiểm tra nhanh — màn hình có đạt không:**
- Có số lớn nhất nằm ở vị trí tự nhiên (trên-trái-trung)?
- Có đúng 1 thứ báo đỏ/vàng không? Nếu có 3 thứ đỏ = không có thứ ưu tiên.
- Có thấy ngay nút hành động chính không?
- Breadcrumb có cho biết đang ở đâu không?

## 3.3 30 giây — "cái tôi cần nằm ở đâu"

Sau 5s, người dùng đã biết tổng quan và muốn **tìm 1 thứ cụ thể**.

| Loại tìm kiếm | Cơ chế bắt buộc | Vị trí |
|---|---|---|
| **Theo tên / mã** | Ô tìm kiếm toàn mục | Toolbar, autofocus |
| **Theo trạng thái** | Chip filter (tối đa 4 chip) | Toolbar, dưới tiêu đề |
| **Theo nhóm** | Select hoặc tab | Toolbar, cạnh filter |
| **Theo thời gian** | Date range picker | Toolbar, cuối hàng |
| **Theo vị trí trong cây** | Breadcrumb + nút "lên 1 cấp" | Đầu màn hình |

> **Luật tìm kiếm:** Tìm theo tên + filter phải hoạt động **cùng lúc** (AND),
> và kết quả cập nhật **tức thì** (≤ 100ms), không cần bấm nút "Tìm".

**Thứ tự ưu tiên khi có quá nhiều bộ lọc:**

```text
1. Tìm nhanh (tên/mã)        ← luôn đầu tiên, luôn autofocus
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

> **Luật:** Không bao giờ nhét 30 field vào 1 modal.
> Modal = 4 tab × ≤ 8 field. Vượt 30 field → phải có trang riêng.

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

> **Mỗi lần người dùng phải bấm mà không nhận được thêm thông tin là một lỗi thiết kế.**

| Tình huống | Click tối đa | Cách đạt |
|---|---:|---|
| Xem tổng quan | **0** | Mở app đã thấy Hero + 4 KPI |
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
KHÔNG BAO GIỜ > 3 lần cho 1 kết quả mong muốn
```

## 4.3 Những cách cắt giảm click bắt buộc

| Thay vì | Hãy làm |
|---|---|
| Bấm "Xem thêm" để mở chi tiết | Click vào **chính dòng đó** |
| Menu "Sửa" trong dropdown | Nút Edit **trực tiếp** trên card |
| Bấm "Duyệt" rồi "Xác nhận" | 1 nút, có Undo nếu sai |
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

> **Ctrl+K / Cmd+K:** bắt buộc có.
> Đây là công cụ giảm click mạnh nhất trong mọi sản phẩm chuyên nghiệp.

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
1. Không click nào là vô nghĩa     — mỗi click phải đổi được trạng thái
2. Không phải nhớ nào              — UI nhớ hộ lựa chọn gần nhất
3. Không mất dữ liệu nào           — Undo có sẵn ở mọi hành động phá huỷ
4. Không chờ nào                   — kết quả ≤ 100ms, có skeleton ngay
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

## 5.2 Bảng điều hướng chéo — mọi con trỏ phải bấm được

Không có dữ liệu "mồ côi".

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

- **Tối đa 3 nhảy** từ Dashboard đến chi tiết một sự kiện.
- Nếu cần 4+ nhảy → thiếu một màn hình trung gian → phải bổ sung.
- Dữ liệu ở tầng 2 phải đủ để ra quyết định gần như chính xác.

## 5.4 Chọn dạng trình bày theo câu hỏi #1

| Câu hỏi #1 của màn hình | Dạng layout | Tại sao |
|---|---|---|
| "Tình hình chung thế nào?" | **Dashboard**: Hero + 4 KPI + chart + list | Nhìn tổng thể trong 3s |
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

> Luôn có cả 2 chế độ Grid và List, nhớ lựa chọn của người dùng.
> Mặc định: Grid khi ≤ 12 dòng, List khi > 12 dòng.

## 5.6 Thứ tự ưu tiên 4 cột đầu của list

```text
Cột 1  ĐỊNH DANH      Avatar + Tên / Mã     ← luôn luôn, không bao giờ đổi
Cột 2  THUỘC TÍNH A   Nhóm / Phòng ban      ← để gom nhóm
Cột 3  THUỘC TÍNH B   Chức vụ / Loại        ← để phân biệt trong nhóm
Cột 4  TRẠNG THÁI     Ngày / Tình trạng    ← để quyết định hành động
──────────────────────────────────────────────────────────────
Cột 5+ Chỉ khi cần    Ẩn mặc định, mở bằng toggle cột
```

> **Luật:** 4 cột đầu phải đủ để **quyết định hành động mà không cần mở chi tiết**.
> Cột 5+ chỉ để "xem cho đủ", không phải để ra quyết định.

## 5.7 Phân bổ không gian (% chiều cao)

| Vùng | Dashboard | List page | Detail |
|---|---:|---:|---:|
| Hero / tiêu đề | 5% | 8% | 5% |
| KPI | 20% | 10% | 5% |
| Filter / toolbar | 5% | 8% | — |
| Nội dung chính | 45% | 62% | 80% |
| Action / footer | 5% | 4% | 5% |
| Lọc / side phụ | 20% | 8% | 5% |

**Luật:** Không vùng nào > 60%.
Vùng lớn nhất là nơi người dùng đến để **làm việc**.

## 5.8 Số cột theo số dòng

| Số dòng | Dạng | Cột tối đa | Lý do |
|---|---|---|---|
| 1–5 | Card lớn / Form | 4 | Hiển thị đầy đủ |
| 6–20 | Grid card | 4 field/card | Vẫn nhìn nổi |
| 21–100 | **List/Table** | 8 | Chuyển sang so sánh dọc |
| 101–1000 | Table + phân trang | 8 + filter mạnh | Bắt buộc server-side |
| 1000+ | Table + **virtual scroll** | 6 | Render hết sẽ treo |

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

```text
NGUỒN LỰC = Nhân lực + Tài chính + Kho bãi + Tài sản + Doanh thu

Mỗi nhóm → băm ra đúng 4 câu hỏi:
  1. Tổng bao nhiêu?
  2. Bao nhiêu đang vận hành / bình thường?
  3. Bao nhiêu đang có vấn đề?
  4. Vấn đề ở đâu, ai phụ trách?

→ 4 câu = 4 KPI. Không hơn.
→ Câu hỏi thứ 5 trở đi → xuống tầng chi tiết.
```

## 6.2 Bảng phân tầng 5 nhóm

| Nhóm | HERO (1) | KPI (≤4) | LIST (4 cột) | DETAIL (4 tab) |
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

> **"Có bao nhiêu tổ / bộ phận" KHÔNG đặt ở Dashboard.**
> Đó là câu hỏi tầng 2 → nằm ở trang Nhân sự, dạng grouped list theo phòng ban.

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

# PHẦN 7 — BỘ 50 CÂU HỎI CHO MỖI MÀN HÌNH

> **Cách dùng:** Trả lời 50 câu → layout tự suy ra.
> Đếm số câu thuộc mỗi nhóm để biết màn hình cần bao nhiêu phần.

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

> **Ra layout:** 1 Hero (Q6–9) · 4 KPI (Q14–17) · 3 chart (Q19, 24, 37) ·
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
26. Cột nào quan trọng nhất? 27. Tên + avatar — bắt buộc.
28. Phòng ban — cần. 29. Chức vụ — cần. 30. Thâm niên — cần.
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

## 8.1 Checklist 5 giây (làm trước, mỗi màn hình)

- [ ] C1 — Có breadcrumb + tiêu đề + filter đang active?
- [ ] C2 — Có đúng 1 con số lớn nhất, nằm ở vị trí tự nhiên?
- [ ] C3 — Có **đúng 1** thứ báo đỏ/vàng? (nếu 3 thứ = không có ưu tiên)
- [ ] C4 — Có thấy ngay 1 nút hành động chính?
- [ ] Không có scroll ngang ở viewport desktop
- [ ] Không có layout shift sau khi dữ liệu về

## 8.2 Checklist 30 giây

- [ ] Ô tìm kiếm có autofocus?
- [ ] Lọc tức thì khi gõ (≤ 100ms), không cần bấm Enter?
- [ ] Chip filter ≤ 4, đếm được số lượng ngay trên chip?
- [ ] Filter được ghi nhớ giữa các phiên?
- [ ] Có Ctrl+K tìm toàn cục?
- [ ] Có hiển thị "không có kết quả" kèm gợi ý bỏ bớt filter?

## 8.3 Checklist chi tiết

- [ ] Click 1 lần mở được chi tiết 1 đối tượng?
- [ ] Modal ≤ 4 tab, mỗi tab ≤ 8 field?
- [ ] Field > 30 dòng → có trang riêng?
- [ ] Chip / badge có tooltip khi bị truncate?
- [ ] Cột 1 của list luôn là định danh (avatar + tên/mã)?
- [ ] Cột 5+ mặc định ẩn, mở bằng toggle cột?

## 8.4 Checklist thao tác tối thiểu

- [ ] Xem tổng quan = 0 click?
- [ ] Tìm 1 mục cụ thể = 1 click?
- [ ] Sửa 1 thứ = ≤ 2 click?
- [ ] Hành động hàng loạt = ≤ 2 click?
- [ ] Mọi hành động phá huỷ đều có Undo?
- [ ] Không có click nào "chết" (bấm xong không đổi gì)?
- [ ] Mọi thao tác hủy giữ nguyên dữ liệu đang nhập?

## 8.5 Checklist "càng dùng càng hiểu"

- [ ] Lần dùng đầu: empty state có hướng dẫn + 1 nút hành động?
- [ ] Có gợi ý dựa trên dữ liệu đã có?
- [ ] Vị trí nút không đổi giữa các phiên?
- [ ] Áp dụng lựa chọn gần nhất?
- [ ] Người dùng thành thạo có bật được phím tắt?

## 8.6 Công thức tự chấm nhanh

```text
Điểm = (Số câu 0–2đ ở tầng 0/1 sai vị trí) × 10
     + (Số câu bị thiếu khỏi UI)            × 5
     + (Số click thừa so với chuẩn)         × 3
     + (Số tầng thừa trong điều hướng)      × 3
     + (Số vi phạm giới hạn cứng ở Phần 2.3) × 2

Điểm = 0 → xuất sắc
Điểm ≤ 20 → tốt
Điểm 21–50 → cần sửa
Điểm > 50 → thiết kế lại màn hình
```

## 8.7 Áp dụng ngược lại vào code hiện có

Khi cải thiện UI đang tồn tại, làm theo thứ tự:

```text
1. Đếm số KPI card đang có.        > 4  → gộp / đẩy xuống drill-down
2. Đếm số cột của bảng chính.      > 8  → ẩn cột 5+ vào toggle
3. Đếm số field trong modal detail. > 8  → tách thành tab
4. Đếm số màn hình để tới 1 dữ liệu. > 3 → bỏ 1 tầng trung gian
5. Kiểm tra: có thao tác nào cần > 3 click? → rút xuống
6. Kiểm tra: có dữ liệu nào không bấm được? → thêm đường dẫn chéo
```

---

# TÓM TẮT — 10 QUY TẮC ĐỂ NHỚ

```text
1.  Layout = lời đoán về thứ tự ưu tiên, không phải về cấu trúc dữ liệu
2.  Mọi màn hình đều có đủ 4 tầng: Hero · KPI · List · Detail
3.  Trong 5s phải trả lời được: Ở đâu · Bao nhiêu · Có gì sai · Làm gì tiếp
4.  Giới hạn cứng: 1 Hero · 4 KPI · 8 cột · 4 tab · 8 field · 3 nút
5.  Thông tin nhỏ → luôn xuống tầng 3, không được ở tổng quan
6.  Grid khi có hình ảnh · List khi nhiều thuộc tính · Detail khi đã chọn 1
7.  4 cột đầu phải đủ để ra quyết định, không cần mở chi tiết
8.  Không quá 3 nhảy từ Dashboard đến 1 dữ liệu cụ thể
9.  0 click để xem tổng quan · 1 click để xem chi tiết · 2 click để sửa
10. UI tự thích nghi với người dùng, không bắt người dùng thích nghi với UI
```

