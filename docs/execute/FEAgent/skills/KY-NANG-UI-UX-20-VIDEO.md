# KY-NANG-UI-UX — Bộ rules UI/UX chắt từ kho học UI/UX

> **☐ Not done — DRAFT, CHƯA PHẢI CHUẨN.** File này là bản nháp tổng hợp từ mẻ học đầu tiên (17 bài Memorisedly, 06/11/2026). Chưa qua LAP-10X, chưa qua QC độc lập, chưa sync HTML, chưa chạy check-docs — **không áp bắt buộc cho dự án nào cho tới khi hoàn thiện và được duyệt**. Quy trình hoàn thiện: LAP-10X + QC độc lập + sync HTML + check-docs rồi mới push repo instructions.
>
> Nguồn: 17 bài học trong `~/workspace/ui-ux-statshub/memorisedly/` (mẻ 1, 06/11/2026) + 22 nguyên tắc trong `~/workspace/ui-ux-statshub/uxpeak/HOC-UXPEAK.md` (05/11/2026 — trong đó 7 nguyên tắc số 2, 3, 4, 5, 6, 7, 21 có nguồn là video Ep 3 của kênh Maisha Farzana Taki, KHÔNG phải uxpeak — đính chính 06/11/2026) + mẻ 2 (06/11/2026): 7 bài uxpeak thật + 4 bài Maisha Farzana Taki (Ep 2, 8, 9, 14 — xem `~/workspace/ui-ux-statshub/maisha/seen.json`), rules R-UIUX-17 → R-UIUX-31. Mỗi rule ghi rõ nguồn bài học để đối chiếu. Mức xác minh từng bài ghi trong file bài học và `seen.json`: uxpeak thật 7 bài (3 mở trực tiếp trang video, 4 xác minh một phần vì trang trả 429); Maisha 4 bài đã mở trực tiếp + 6 khung chuẩn chỉ xác minh được tiêu đề. + evondevKit v0.6.0 (06/11/2026): 2 bài học trong `~/workspace/ui-ux-statshub/evondev/` (phương pháp + chống AI Slop), rules R-UIUX-37 → R-UIUX-42. + David Mraz (06/11/2026): 7 video UI trong `~/workspace/ui-ux-statshub/david-mraz/` (Bento Grid, 12 layouts, Grid Concepts, iOS Gestures, Modal Animations, Clamp Playground, Skeleton Loading), rules R-UIUX-43 → R-UIUX-49. + Lucian UX/UI Prompt (06/11/2026): 4 bài học trong `~/workspace/ui-ux-statshub/lucian/` (kho prompt + Buttons + Inputs & Search + Menus & Tabs), rules R-UIUX-69 → R-UIUX-72. + Charles Liu (07/11/2026): 1 reel "Day 3 of Removing AI Slop" trong `~/workspace/ui-ux-statshub/charles-liu/`, rule R-UIUX-73. + Charles Liu (08/11/2026): 2 reel "Day 2 of Removing AI Slop" (màn OTP) + "Day 4 of Removing AI Slop" (màn đăng nhập Window Seat) trong `~/workspace/ui-ux-statshub/charles-liu/`, rules R-UIUX-86 → R-UIUX-87. Tính đến 13/11/2026: 141 bài học, 105 video, 114 rules (R-UIUX-01→116, trừ R-UIUX-19/20 đã gỡ).
>
> Meta-rule C14 (repo instructions): mỗi rule normative phải có đủ 5 mục — **phạm vi, ngoại lệ cho phép, cách thực thi, tiêu chí fail, bằng chứng verify**. Rule nào thiếu 1 trong 5 thì chưa phải chuẩn, chỉ là lời khuyên.
>
> Lưu ý: rule Hero Metric (1 số anh hùng / màn hình) KHÔNG lặp lại ở đây — đã có trong `FE-INFORMATION-HIERARCHY.md` (4 tầng Hero/KPI/List/Detail); xem bài học `memorisedly/HOC-MEMORISELY-HERO-METRIC.md` để đối chiếu.

## Cách dùng file này

- FE Agent đọc file này cùng `FE-INFORMATION-HIERARCHY.md`, `KY-NANG-DESIGN-TOKENS.md`, `FFCLS-LAYOUT-SYSTEM.md` trước khi thiết kế/code.
- Mỗi rule có mã `R-UIUX-NN` — dẫn chiếu mã rule trong TODO/báo cáo FE thay vì chép lặp nội dung.
- Rule nào mâu thuẫn với đặc tả dự án hoặc luật nhà đã chốt (ví dụ luật design fade/shade/shadow/glow 30/10, quy tắc số 5, BT-*) thì báo Architect/BA để chốt, không tự chọn một bên.

---

## R-UIUX-01 — Bo góc lồng nhau: Outer = Inner + Padding

- **Nguồn:** `memorisedly/HOC-MEMORISELY-CORNER-RADIUS.md` (video #2, C5 chính, phụ C4/C3).
- **Phạm vi:** Mọi component lồng nhau có bo góc: card chứa chip, modal chứa panel, input chứa icon, khung HUD chứa panel con. Áp cho cả clone StatsHub và viewer.
- **Ngoại lệ cho phép:** Lớp ngoài bo = 0 (góc vuông) thì lớp trong tự do; lớp trong là hình tròn (avatar, dot) thì không áp công thức này; bo góc trang trí cố ý lệch (hiệu ứng nghệ thuật) phải ghi rõ lý do trong code review.
- **Cách thực thi:** Đặt token radius theo tầng trong registry: `--radius-inner` và `--radius-outer = --radius-inner + --space-padding`. Component chỉ dùng token, không ghi số px lẻ. Ví dụ: padding 12px + inner 8px → outer 20px.
- **Tiêu chí fail:** Hai lớp lồng nhau có bo góc lệch nhau mà không theo công thức (nhìn thấy viền trong "lòi" khỏi viền ngoài, hoặc khoảng cách viền trong–ngoài không đều các phía).
- **Bằng chứng verify:** Screenshot zoom 200% tại góc lồng nhau + grep registry token (không còn số radius ghi cứng trong component).

## R-UIUX-02 — Props component phải khớp props code

- **Nguồn:** `memorisedly/HOC-MEMORISELY-COMPONENTS-CODE.md` (video #3, C5 chính, phụ C1/C9).
- **Phạm vi:** Mọi component dùng chung giữa thiết kế và code: variant, tone, size, state. Áp cho design system của mọi dự án.
- **Ngoại lệ cho phép:** Props chỉ phục vụ demo/prototype (không ship) được ghi rõ `demo-only`; props thử nghiệm A/B có thời hạn ghi rõ ngày hết hạn.
- **Cách thực thi:** Liệt kê props của component trong contract (variant/tone/size/state) trước khi vẽ; code implement đúng bộ props đó, không thêm prop "tiện tay". Theme (sáng/tối, brand) đặt ở tầng app, không nhét vào từng component.
- **Tiêu chí fail:** Component trong code có prop mà thiết kế không có (hoặc ngược lại); engineer phải hỏi lại designer về prop khi handoff; cùng một trạng thái mà 2 component thể hiện khác nhau.
- **Bằng chứng verify:** Bảng đối chiếu props thiết kế ↔ props code (1 bảng / component) + handoff không có câu hỏi về props.

## R-UIUX-03 — Motion vào màn hình: scale + slide-in, stagger bằng delay

- **Nguồn:** `memorisedly/HOC-MEMORISELY-FRAMER-PORTFOLIO.md` (video #4, C7 chính, phụ C5/C1).
- **Phạm vi:** Element xuất hiện lần đầu: card, section, portfolio item, kết quả filter mới. Áp cho cả clone và viewer (event mới xuất hiện trong timeline).
- **Ngoại lệ cho phép:** Màn hình cần đọc ngay (bảng số liệu khẩn, cảnh báo) thì không stagger — hiện ngay, không animation vào; người dùng bật `prefers-reduced-motion` thì tắt toàn bộ motion vào.
- **Cách thực thi:** Vào bằng scale nhẹ (từ ~0.96 → 1) + slide-in theo hướng đọc (dưới lên hoặc trái sang), duration 150–250ms, ease-out; nhiều element thì stagger bằng delay tăng dần (mỗi element +40–60ms), không để tất cả vào cùng lúc. Copy cùng 1 setting animation cho mọi element cùng loại.
- **Tiêu chí fail:** Element xuất hiện đột ngột (nhảy hình) hoặc stagger quá chậm (tổng thời gian vào > 600ms, người dùng phải chờ); các element cùng loại vào bằng motion khác nhau.
- **Bằng chứng verify:** Video quay màn hình chuyển tab/filter (đo tổng thời gian vào ≤ 600ms) + kiểm tra `prefers-reduced-motion` tắt được motion.

## R-UIUX-04 — Design token 2 tầng: primitive → semantic, 1 nguồn sự thật

- **Nguồn:** `memorisedly/HOC-MEMORISELY-DESIGN-TOKENS.md` (video #5, C5 chính, phụ C3/C4).
- **Phạm vi:** Mọi giá trị visual: màu, spacing, radius, font. Áp cho mọi dự án (đã có trong `KY-NANG-DESIGN-TOKENS.md` — rule này bổ sung cách đặt tên và tầng, không thay thế file đó).
- **Ngoại lệ cho phép:** Giá trị dùng đúng 1 lần trong toàn dự án (ví dụ màu logo đối tác) được ghi rõ lý do và không đưa vào token; giá trị thử nghiệm trong vòng lặp chưa chốt được ghi `PROVISIONAL` + ngày hết hạn.
- **Cách thực thi:** Tầng primitive đặt tên theo giá trị (`--green-500`); tầng semantic đặt tên theo vai trò (`--color-accent`, `--color-danger`); component chỉ dùng token semantic qua `var()`. Đổi 1 token semantic thì cả UI đổi theo, không sửa từng component.
- **Tiêu chí fail:** Còn mã màu/px lẻ ghi cứng trong component (magic number); đổi 1 màu mà phải sửa nhiều file; 2 component cùng vai trò dùng 2 giá trị khác nhau.
- **Bằng chứng verify:** Grep/AST lint 0 magic number trong component + đổi 1 token semantic và chụp before/after cả UI đổi theo.

## R-UIUX-05 — Asset chủ thể phải nền trong suốt trước khi vào giao diện

- **Nguồn:** `memorisedly/HOC-MEMORISELY-REMOVE-BG.md` (video #7, C5 chính, phụ C1/C3).
- **Phạm vi:** Ảnh chủ thể đặt lên nền UI: avatar, logo đội, icon minh hoạ, hình cầu thủ. Áp cho cả clone và viewer.
- **Ngoại lệ cho phép:** Ảnh nền toàn màn hình (hero background, ảnh sân) được giữ nền nguyên; ảnh trong khung riêng có viền + nền riêng (card ảnh) không cần xoá nền.
- **Cách thực thi:** Xoá nền ảnh chủ thể bằng công cụ có sẵn (Figma hoặc công cụ xoá nền) trước khi đưa vào asset; asset lưu dạng PNG nền trong suốt; kiểm tra asset trên cả nền sáng và nền tối.
- **Tiêu chí fail:** Ảnh chủ thể còn viền nền trắng/xám lộ trên nền UI; cùng 1 asset mà nền sáng thì ổn, nền tối thì lộ khối nền.
- **Bằng chứng verify:** Screenshot asset trên cả 2 nền sáng/tối, zoom viền chủ thể không còn khối nền.

## R-UIUX-06 — Trạng thái loading phải kể chuyện, không để spinner trơ

- **Nguồn:** `memorisedly/HOC-MEMORISELY-GLOWING-LOADING.md` (video #8, C9 chính, phụ C7/C3).
- **Phạm vi:** Mọi trạng thái chờ: tải trận, tải bảng, tải ảnh. Áp cho cả clone và viewer (đặc biệt màn hình chờ trận và khoảnh khắc bàn thắng).
- **Ngoại lệ cho phép:** Chờ dưới 300ms thì không cần loading state (hiện thẳng kết quả); lỗi tải thì hiện error state, không hiện loading mãi.
- **Cách thực thi:** Loading có hình dạng kể chuyện của sản phẩm (glow lan ra, skeleton theo đúng layout sắp hiện, progress thật theo % đã tải); bàn thắng trong viewer: glow lan từ vị trí ghi bàn + tỉ số count-up. Không dùng spinner tròn chung chung. Có timeout: quá 10s chưa xong thì hiện trạng thái + nút thử lại.
- **Tiêu chí fail:** Màn hình chờ là spinner trơ không nói lên đang tải cái gì; skeleton không khớp layout thật (nhảy hình khi tải xong); loading quá 10s không có phản hồi.
- **Bằng chứng verify:** Video quay luồng tải (skeleton khớp layout, glow/count-up đúng khoảnh khắc) + test timeout 10s hiện nút thử lại.

## R-UIUX-07 — Lưới card responsive: 1 component, bề rộng co giãn, gap cố định

- **Nguồn:** `memorisedly/HOC-MEMORISELY-CARD-GRIDS.md` (video #9, C4 chính, phụ C10/C5).
- **Phạm vi:** Mọi danh sách dạng lưới card: danh sách cầu thủ, đội, trận, bài blog. Áp cho cả desktop và mobile.
- **Ngoại lệ cho phép:** Lưới có card "nổi bật" gấp đôi bề rộng (hero card) thì ghi rõ trong layout — vẫn giữ gap cố định, chỉ đổi số cột card đó chiếm.
- **Cách thực thi:** 1 component card duy nhất; bề rộng card co giãn theo container (fill/auto-fill + minmax), số cột tự đổi theo bề rộng màn hình; gap giữa các card cố định ở mọi breakpoint; card không được tràn màn hình mobile — mobile xếp dọc hoặc slider ngang.
- **Tiêu chí fail:** Card tràn màn hình mobile; gap đổi lung tung theo breakpoint; 2 card cùng loại mà bề rộng khác nhau không lý do; phải viết CSS riêng cho từng breakpoint.
- **Bằng chứng verify:** Screenshot lưới ở 3 bề rộng (390px, 844px, 1440px): số cột đổi, gap không đổi, không tràn.

## R-UIUX-08 — Light/dark: token semantic 2 giá trị, contrast ≥4.5:1 cả 2 chế độ

- **Nguồn:** `memorisedly/HOC-MEMORISELY-LIGHT-DARK.md` (video #10, C3 chính, phụ C5/C11).
- **Phạm vi:** Mọi màn hình có 2 chế độ sáng/tối. Áp cho cả clone và viewer.
- **Ngoại lệ cho phép:** Ảnh/logo có màu cố định của đối tác (không đổi theo theme) được giữ nguyên; chữ trang trí cực lớn (display) được phép contrast 3:1 theo WCAG cho chữ lớn.
- **Cách thực thi:** Mỗi token semantic có 2 giá trị (Light/Dark); chuyển theme = đổi bộ giá trị token, không vẽ lại màn hình; đo contrast chữ/nền ở cả 2 chế độ, chữ thường ≥4.5:1, chữ lớn ≥3:1.
- **Tiêu chí fail:** Đổi theme mà có element "quên đổi" (nền đổi, chữ không đổi hoặc ngược lại); contrast dưới 4.5:1 ở 1 trong 2 chế độ; phải sửa từng component khi đổi theme.
- **Bằng chứng verify:** Screenshot cùng màn hình ở 2 theme + bảng đo contrast từng cặp chữ/nền ở cả 2 chế độ.

## R-UIUX-09 — Không gian/depth: 3–5 lớp sâu, focus ở tầm nhìn trung tâm

- **Nguồn:** `memorisedly/HOC-MEMORISELY-SPATIAL-UI.md` (video #11, C1 chính, phụ C7/C11).
- **Phạm vi:** Giao diện có chiều sâu: viewer 3D, modal trên nền, panel nổi trên sân. Áp mạnh nhất cho viewer bóng đá.
- **Ngoại lệ cho phép:** Màn hình phẳng 2D thuần (bảng số liệu) không cần lớp sâu — chỉ cần phân tầng bằng màu/spacing; hiệu ứng 3D trang trí bị cấm (xem R-UIUX-15).
- **Cách thực thi:** Chia giao diện thành 3–5 lớp sâu rõ ràng (nền → nội dung → HUD → panel chi tiết → thông báo); thông tin quan trọng nhất đặt ở tầm nhìn trung tâm, trong tầm mắt không cần quay đầu/cuộn; nút tương tác đủ lớn (≥44px trên mobile, ≥60 points trên spatial); lớp nào càng trước càng rõ, càng sau càng mờ.
- **Tiêu chí fail:** Thông tin quan trọng nằm ngoài tầm nhìn trung tâm (phải cuộn/quay đầu mới thấy); quá 5 lớp sâu gây rối; panel nổi che mất nội dung chính.
- **Bằng chứng verify:** Screenshot màn hình với các lớp được đánh số 1–5 + đo vị trí element quan trọng nằm trong vùng trung tâm.

## R-UIUX-10 — Element mở rộng: morph giữa 2 trạng thái, không nhảy hình

- **Nguồn:** `memorisedly/HOC-MEMORISELY-DYNAMIC-ISLAND.md` (video #12, C7 chính, phụ C5/C9).
- **Phạm vi:** Element có 2 trạng thái thu gọn/mở rộng: phase pill, score pill, panel chi tiết, live activity. Áp cho cả clone và viewer.
- **Ngoại lệ cho phép:** Mở rộng sang trang mới hoàn toàn (không phải cùng element) thì dùng chuyển trang, không morph; `prefers-reduced-motion` thì đổi trạng thái tức thì, không animation.
- **Cách thực thi:** Cùng 1 element morph giữa collapsed và expanded (giữ nguyên vị trí neo, đổi kích thước/nội dung bằng animation 200–300ms ease-in-out, có bounce nhẹ ở cuối); trạng thái mở rộng hiện thêm thông tin, không đổi vị trí element khác trên màn hình.
- **Tiêu chí fail:** Mở rộng làm element nhảy vị trí đột ngột; mở rộng đẩy các element khác xô lệch; 2 trạng thái trông như 2 element khác nhau.
- **Bằng chứng verify:** Video quay thu gọn ↔ mở rộng (element neo đúng vị trí, không nhảy) + kiểm tra reduced-motion.

## R-UIUX-11 — Carousel: ảo giác perspective + slide 300ms + dot indicator

- **Nguồn:** `memorisedly/HOC-MEMORISELY-CURVED-CAROUSEL.md` (video #13, C1) + `memorisedly/HOC-MEMORISELY-ANIMATING-CAROUSEL.md` (video #14, C7).
- **Phạm vi:** Mọi carousel/slider ngang: danh sách trận, cầu thủ, ảnh. Áp cho cả clone và viewer (timeline event).
- **Ngoại lệ cho phép:** Danh sách ngắn (≤3 item, hiện hết 1 màn hình) thì không cần carousel — hiện thẳng dạng lưới; carousel tự chạy (autoplay) phải có nút dừng và dừng khi người dùng chạm vào.
- **Cách thực thi:** Hiệu ứng cong/perspective bằng overflow + ellipse (item giữa to/rõ nhất, 2 bên nhỏ/mờ dần); chuyển slide 300ms ease-in-out, đúng hướng vuốt/bấm (trái/phải); dot indicator hiện vị trí hiện tại; hỗ trợ cả bấm và kéo (on-click/on-drag).
- **Tiêu chí fail:** Chuyển slide không có dot indicator (người dùng không biết đang ở đâu); slide chuyển ngược hướng vuốt; carousel cong nhưng item 2 bên vẫn rõ như item giữa (mất ảo giác chiều sâu).
- **Bằng chứng verify:** Video quay vuốt/bấm chuyển slide (đúng hướng, 300ms, dot đổi theo) + screenshot item giữa nổi bật hơn 2 bên.

## R-UIUX-12 — Cộng tác ngay trong canvas: voice memo ≤30s, story map, agenda

- **Nguồn:** `memorisedly/HOC-MEMORISELY-FIGJAM-WIDGETS.md` (video #15, C6 chính, phụ C5/C9). Lưu ý: chỉ Voice Memo xác minh được là widget thật (clip ≤30s, hiện avatar người đã nghe); Storymapper và FigJenda chỉ có tên trong catalogue, chưa xác minh mô tả độc lập — rule này ghi theo tên + nguyên tắc cộng tác, cần sửa lại nếu xem được video gốc.
- **Phạm vi:** Luồng cộng tác/phản hồi trong sản phẩm: ghi chú, bình luận, map câu chuyện người dùng.
- **Ngoại lệ cho phép:** Phản hồi cần văn bản dài (báo cáo lỗi chi tiết) thì dùng form chữ, không ép voice memo.
- **Cách thực thi:** Voice memo tối đa 30s, hiện avatar người đã nghe; story map xếp theo hành trình người dùng (trước/trong/sau), không xếp theo ý kiến rời rạc; buổi cộng tác có agenda (FigJenda) — mục nào, bao lâu, ai nói.
- **Tiêu chí fail:** Voice memo không giới hạn độ dài (người nghe bỏ giữa chừng); story map là đống ý kiến không theo hành trình; buổi cộng tác không có agenda, lan man.
- **Bằng chứng verify:** 1 buổi cộng tác mẫu có voice memo ≤30s + story map theo hành trình + agenda có giờ.

## R-UIUX-13 — Copy/paste: paste to replace / over selection / here

- **Nguồn:** `memorisedly/HOC-MEMORISELY-COPY-PASTE.md` (video #16, C5 chính, phụ C1/C6). Lưu ý: bộ 3 tính năng paste đã xác minh qua Help Center Figma; chưa xác minh video có nêu đúng 3 món này hay thay 1 món bằng Copy/Paste properties — cần sửa lại nếu xem được video gốc.
- **Phạm vi:** Mọi thao tác sao chép trong công cụ làm việc: copy component, style, layout.
- **Ngoại lệ cho phép:** Paste nội dung không cùng loại (ví dụ paste chữ vào khung hình) thì báo rõ "không paste được ở đây" + gợi ý đúng chỗ.
- **Cách thực thi:** Cung cấp đủ 3 cách paste: paste to replace (thay đúng chỗ đã chọn), paste over selection (dán đè lên lựa chọn), paste here (dán đúng vị trí con trỏ); sau khi paste, element mới được chọn ngay để sửa tiếp.
- **Tiêu chí fail:** Chỉ có 1 cách paste chung chung (người dùng phải kéo thả lại sau khi paste); paste xong element mới không được chọn (người dùng phải tìm lại).
- **Bằng chứng verify:** Thao tác mẫu 3 cách paste, mỗi cách đúng vị trí, element mới được chọn ngay.

## R-UIUX-14 — Phản hồi lựa chọn tức thì (~150ms), trạng thái chọn nhìn là biết

- **Nguồn:** `memorisedly/HOC-MEMORISELY-RADIO-BUTTONS.md` (video #17, C7 chính, phụ C8/C5).
- **Phạm vi:** Mọi lựa chọn 1-trong-nhiều: radio group, chip filter, tab, bộ chọn đội/cầu thủ. Áp cho cả clone (chip filter, "My team") và viewer (bộ chọn HUD, phase).
- **Ngoại lệ cho phép:** Lựa chọn cần xác nhận lại (xoá dữ liệu, đổi đội giữa trận) thì hiện confirm sau khi chọn, không đổi trạng thái ngay.
- **Cách thực thi:** Khi chọn: chấm tròn/điểm nhấn xuất hiện ngay + transition 150ms ease-out (không quá 250ms); trạng thái đã chọn khác rõ trạng thái chưa chọn (đậm hơn + có dấu hiệu riêng, không chỉ đổi màu nhẹ); dùng đúng token motion đã có (`--motion-duration-fast`, `--motion-ease-out`).
- **Tiêu chí fail:** Bấm chọn mà 0 phản hồi hình ảnh trong 150ms; trạng thái chọn/chưa chọn chỉ khác nhau bằng màu nhạt khó phân biệt; chip/filter không có transition nào.
- **Bằng chứng verify:** Video quay bấm chọn (phản hồi trong 150ms) + screenshot trạng thái chọn vs chưa chọn đặt cạnh nhau, phân biệt được ngay.

## R-UIUX-15 — Asset 3D trang trí: tối đa 1/màn hình, cấm trong màn dữ liệu

- **Nguồn:** `memorisedly/HOC-MEMORISELY-3D-LIBRARIES.md` (video #18, C5 chính, phụ C1/C12).
- **Phạm vi:** Hình 3D trang trí (Drawkit, Fall Guys, Nikuu và tương tự) trong mọi màn hình.
- **Ngoại lệ cho phép:** Sản phẩm 3D là nội dung chính (viewer 3D trận bóng, configurator 3D) — lúc đó 3D là nội dung thật, không tính là "trang trí"; empty state được dùng 1 hình 3D duy nhất kèm câu hướng dẫn + nút hành động.
- **Cách thực thi:** Mỗi màn hình tối đa 1 hình 3D trang trí, đặt ở vị trí không che dữ liệu; màn hình dữ liệu (bảng, biểu đồ, tỉ số) cấm hình 3D trang trí; hình 3D phải có nguồn/giấy phép rõ ràng, ghi chú trong asset.
- **Tiêu chí fail:** Màn hình có 2+ hình 3D trang trí; hình 3D che dữ liệu hoặc làm người dùng tưởng đó là nội dung; hình 3D không rõ nguồn/giấy phép.
- **Bằng chứng verify:** Screenshot từng màn hình đếm số hình 3D trang trí (≤1) + danh sách asset kèm nguồn/giấy phép.

## R-UIUX-16 — Wireframe trước: cấu trúc xám chốt trước khi tô điểm; tái dùng component

- **Nguồn:** `memorisedly/HOC-MEMORISELY-WIREFRAME-LANDING.md` (video #22, C1 chính, phụ C6/C5).
- **Phạm vi:** Làm trang/màn mới từ đầu, hoặc làm lại cấu trúc trang cũ (đổi thứ tự section).
- **Ngoại lệ cho phép:** Chỉ sửa 1 chi tiết nhỏ trong section đã chốt cấu trúc (đổi chữ nút, đổi ảnh) thì sửa thẳng, không vẽ lại wireframe cả trang; trang chỉ có đúng 1 section thì làm thẳng luôn.
- **Cách thực thi:** Vẽ wireframe xám trước (khối xám + chữ giữ chỗ), chốt thứ tự section với người quyết định khi còn là khối xám; component đã làm xong (carousel, slider, nhãn 3D) đặt nguyên vào trang thật, chỉ đổi nội dung; tô điểm theo lớp: spacing → typography → màu → ảnh → motion, lớp trước xong mới sang lớp sau.
- **Tiêu chí fail:** Không có wireframe xám trước khi tô điểm; đổi thứ tự section khi đã tô điểm xong (tốn gấp nhiều lần); component đã có mà vẽ lại trong trang thật.
- **Bằng chứng verify:** File wireframe xám của trang/màn + biên bản chốt thứ tự section + đối chiếu component tái dùng (không vẽ lại).

## R-UIUX-17 — Handoff designer → developer phải kèm spec + lý do

- **Nguồn:** `maisha/HOC-MAISHA-EP02-DESIGNER-LAM-GI.md` (Ep 2, kênh Maisha Farzana Taki — đính chính 06/11/2026: KHÔNG phải uxpeak; C6 chính, phụ C5/C9). Mức xác minh: đã mở trực tiếp trang video.
- **Phạm vi:** Mọi lần giao thiết kế cho developer (clone, viewer, mọi dự án): kích thước, spacing, states, timing, responsive.
- **Ngoại lệ cho phép:** Sửa 1 chi tiết nhỏ trong section đã chốt (đổi chữ nút, đổi ảnh) thì ghi 1 dòng lý do là đủ, không cần spec đầy đủ.
- **Cách thực thi:** Mỗi thay đổi visual kèm comment 1 dòng trong code (lý do + bài học nguồn); handoff chính thức có bảng spec (kích thước/spacing/state/timing) + lý do của từng quyết định quan trọng.
- **Tiêu chí fail:** Developer phải hỏi lại designer về kích thước/state/lý do; hoặc thay đổi visual trong code không có comment lý do.
- **Bằng chứng verify:** Handoff không có câu hỏi ngược từ developer + grep comment lý do tại vị trí thay đổi.

## R-UIUX-18/19/20 — ĐÃ GỠ (06/11/2026)

Các rule này (nguồn Ep 4/5/6) đã gỡ vì 3 video nguồn chỉ xác minh được tiêu đề, chưa mở được video gốc — nội dung là khung chuẩn tham khảo, không đủ căn cứ làm rule chuẩn. Số rule giữ nguyên để không xáo trộn dẫn chiếu. Học lại 3 video khi có URL gốc rồi tạo lại rule.

## R-UIUX-21 — IA trước khi vẽ nav — inventory → nhóm → nhãn → hierarchy, kiểm chứng bằng tree test

- **Nguồn:** `maisha/HOC-MAISHA-EP08-INFORMATION-ARCHITECTURE.md` (Ep 8, kênh Maisha Farzana Taki — đính chính 06/11/2026: KHÔNG phải uxpeak; C6 chính, phụ C1/C5). Mức xác minh: đã mở trực tiếp trang video.
- **Phạm vi:** Mọi site/app có từ ~10 trang trở lên hoặc nhiều loại nội dung khác nhau, trước khi vẽ navigation/menu/breadcrumb. Áp cho cả clone StatsHub và viewer (cây HUD 2 tầng).
- **Ngoại lệ cho phép:** Sản phẩm chỉ 1–2 màn hình thì bỏ qua sitemap, chỉ cần flow; nội dung live/feed đổi liên tục thì IA là thứ tự ưu tiên hiển thị, không phải cây thư mục tĩnh; nhóm theo A–Z chỉ khi người dùng đã biết chính xác tên thứ cần tìm.
- **Cách thực thi:** (1) Liệt kê content inventory toàn bộ trang/nội dung; (2) nhóm bằng card sorting (open để khám phá tên gọi, closed để kiểm chứng); (3) đặt nhãn bằng từ người dùng dùng, không dùng từ nội bộ; (4) xếp hierarchy: mục chính ≤ 5–7, mục ít dùng xuống footer/"More"; (5) mỗi nội dung có ít nhất 2 đường tới (menu + search/breadcrumb/footer); (6) kiểm chứng bằng tree test trước khi code.
- **Tiêu chí fail:** Vẽ menu khi chưa có inventory; nhãn mơ hồ ("Khác", "Tổng hợp") mà không nói được bấm vào thấy gì; trang chi tiết sâu không có breadcrumb; nội dung chỉ tới được bằng 1 đường duy nhất; tree test tỉ lệ tìm đúng < 4/5 nhiệm vụ.
- **Bằng chứng verify:** Bảng content inventory + kết quả card sorting (tên nhóm người dùng đặt) + kết quả tree test (5 nhiệm vụ × 5 người, tỉ lệ tìm đúng + số chạm trung bình) + screenshot breadcrumb trên trang chi tiết.

## R-UIUX-22 — Vẽ user flow trước khi vẽ màn hình — 1 task = 1 flow, happy path ≤ 5 bước, nhánh lỗi nào cũng có lối ra

- **Nguồn:** `maisha/HOC-MAISHA-EP09-USER-FLOWS.md` (Ep 9, kênh Maisha Farzana Taki — đính chính 06/11/2026: KHÔNG phải uxpeak; C6 chính, phụ C8/C9). Mức xác minh: đã mở trực tiếp trang video.
- **Phạm vi:** Mọi task có từ 3 bước trở lên, có rẽ nhánh, hoặc có lỗi có thể xảy ra (đăng ký, đặt lại mật khẩu, mua hàng, lọc + lưu, đổi ảnh). Áp cho cả clone và viewer (flow mở trận, flow nhảy khoảnh khắc).
- **Ngoại lệ cho phép:** Task 1 bước không nhánh (bật/tắt chế độ tối) thì không vẽ flow; flow bắt buộc nhiều bước vì luật/bảo mật thì không cắt bước mà hiện tiến trình (bước x/5) + lưu tạm dữ liệu đã nhập; flow đã đo là tốt (tỉ lệ hoàn thành cao) thì không vẽ lại.
- **Cách thực thi:** Vẽ flow bằng 3 khối action → decision → outcome trước khi vẽ màn hình (cụ thể hoá C11 của repo instructions cho FE); đếm bước happy path, trên 5 bước thì cắt/gộp bước thừa (chuẩn video: 9 → 5); mỗi decision vẽ đủ 2 đầu ra đúng/sai; lỗi báo rõ sai ở đâu + giữ dữ liệu đã nhập; mọi outcome kể cả lỗi/404/trống đều có ít nhất 1 nút hành động tiếp theo; đo tỉ lệ rớt từng bước, sửa bước rớt nhiều nhất trước.
- **Tiêu chí fail:** Vẽ màn hình khi chưa có flow; happy path > 5 bước mà không ghi lý do; nhánh lỗi không có màn hình tương ứng; màn hình lỗi/trống/404 không có nút đi tiếp; nút bấm chỉ hiện toast mà không dẫn tới kết quả (dead end); lỗi bắt nhập lại từ đầu.
- **Bằng chứng verify:** File flow của task (đủ 3 khối, đủ nhánh lỗi) + bảng đếm bước happy path + bảng tỉ lệ rớt từng bước + screenshot màn hình lỗi có nút hành động + kiểm tra thủ công: bấm mọi chip/nút trông-như-lối-tắt đều tới kết quả thật.

## R-UIUX-23 — Thang chữ token hóa — tối đa 5 bậc, số khác label bằng ≥2 tín hiệu

- **Nguồn:** Nguyên tắc số 3 (Squint test + 3–4 cỡ chữ) từ video Ep 3 'The 7 Principles of Good UI Design' — kênh **Maisha Farzana Taki** (đính chính 06/11/2026: KHÔNG phải uxpeak; nội dung lấy từ inventory paraphrase ngày 05/11/2026 trong `uxpeak/HOC-UXPEAK.md` §3 #15, trang video chưa mở trực tiếp — sửa luôn câu 'đã mở trực tiếp Ep 3' ghi sai trước đó), formalize thành rule đo được. File `maisha/HOC-MAISHA-EP12-TYPOGRAPHY.md` chỉ là khung chuẩn tham khảo (video Ep 12 chưa mở được) — không dùng làm nguồn của rule này.
- **Phạm vi:** Mọi màn hình có chữ, đặc biệt màn hình số liệu dày (bảng, event log, HUD viewer).
- **Ngoại lệ cho phép:** Chữ display/trang trí cực lớn được contrast 3:1; mobile thu Display/H1 xuống 1 bậc, body/small giữ nguyên (body < 14px trên mobile là fail).
- **Cách thực thi:** Token `--fs-display/h1/h2/body/small` đặt tên theo vai trò; số quan trọng = mono/tabular-nums + 600–700 + cỡ lớn hơn label 1 bậc; weight toàn màn hình ≤ 3 mức; line-height body 1.5–1.6, tiêu đề 1.1–1.2.
- **Tiêu chí fail:** > 5 cỡ chữ/màn hình; số và label cùng cỡ + cùng weight + cùng màu; còn `font-size:[0-9]+px` ghi cứng trong component.
- **Bằng chứng verify:** Grep 0 font-size px lẻ + squint test (nheo mắt thấy số anh hùng/tỉ số trước) + bảng đo line-height từng vai trò.
- **Ghi chú:** Formalize nguyên tắc số 3 (nguồn Maisha Ep 3) thành rule đo được; không trùng R-UIUX-04 (token chung chung) hay R-UIUX-08 (contrast).

## R-UIUX-24 — Spacing 3 tầng trên thang 8-point + 1 mép căn/section

- **Nguồn:** Nguyên tắc số 6 (Spacing 8-point + proximity) từ video Ep 3 'The 7 Principles of Good UI Design' — kênh **Maisha Farzana Taki** (đính chính 06/11/2026: KHÔNG phải uxpeak; nội dung lấy từ inventory paraphrase ngày 05/11/2026 trong `uxpeak/HOC-UXPEAK.md` §3 #15, trang video chưa mở trực tiếp), formalize thành rule đo được. File `maisha/HOC-MAISHA-EP13-SPACING-LAYOUT.md` chỉ là khung chuẩn tham khảo (video Ep 13 chưa mở được) — không dùng làm nguồn của rule này.
- **Phạm vi:** Mọi màn hình, đặc biệt màn hình dữ liệu dày và màn hình vừa thêm tính năng.
- **Ngoại lệ cho phép:** 4px cho chỉnh mịn; luật nhà padding–gap đối xứng được ưu tiên khi mâu thuẫn thang 8 (ghi rõ lý do); layout trang trí cố ý phá lưới phải ghi rõ là cố ý.
- **Cách thực thi:** Thang 4/8/12/16/24/32/48/64px; 3 tầng phân biệt rõ (trong component 4–8px < giữa element liên quan 8–16px < giữa nhóm 24–32px < giữa section 48–64px); spacing đặt bằng `gap` của flex/grid, không rải `margin` lên element con; mỗi section 1 mép căn chính.
- **Tiêu chí fail:** > 6 giá trị spacing/màn hình; giá trị ngoài thang không lý do; mép lệch 2–3px ("near-miss"); 2 tầng spacing bằng nhau khiến grouping mất tác dụng.
- **Bằng chứng verify:** Grep spacing ngoài thang = 0 + đo 3 tầng bằng thước/dẫn + test đọc nhầm hàng (5 người đọc bảng, 0 người gán nhầm).
- **Ghi chú:** Formalize nguyên tắc số 6 (nguồn Maisha Ep 3); không trùng R-UIUX-07 (chỉ nói lưới card).

## R-UIUX-25 — 1 focal point/màn hình + test 5 giây; gom nhóm bằng Gestalt

- **Nguồn:** `maisha/HOC-MAISHA-EP14-HIERARCHY-GESTALT.md` (Ep 14, kênh Maisha Farzana Taki — đính chính 06/11/2026: KHÔNG phải uxpeak; C1 chính, phụ C4/C3). Mức xác minh: đã mở trực tiếp trang video.
- **Phạm vi:** Mọi màn hình; bắt buộc cho landing page, trang chủ, màn hình chính viewer.
- **Ngoại lệ cho phép:** Màn hình so sánh thì focal point là cặp so sánh; dashboard thì focal point là 1 hero metric.
- **Cách thực thi:** Focal point thắng bằng size + contrast (to nhất + tương phản cao nhất); gom nhóm bằng proximity + similarity (cùng loại = cùng font/weight/cỡ) + common region (vùng/nền chung); đặt thông tin quan trọng lên đường quét F (trang nhiều chữ) hoặc Z (landing, CTA ở điểm dừng dưới phải).
- **Tiêu chí fail:** Không chỉ ra được 1 focal point bằng tên; 2 element cùng to/đậm nhất; test 5 giây trả lời sai 1 trong 3 câu (trang gì / bấm đâu / nhớ gì).
- **Bằng chứng verify:** Video/ảnh test 5 giây với người chưa xem màn hình + danh sách 5 thứ mắt thấy đầu tiên trùng ≥ 4/5 với thứ tự mong muốn.
- **Ghi chú:** Phần mới so với nguyên tắc cũ 2/3/6 là Gestalt similarity + common region, mẫu quét F/Z, test 5 giây và quy tắc 1 focal point. Không lặp rule Hero Metric (đã có trong `FE-INFORMATION-HIERARCHY.md`).

## R-UIUX-26 — Lấp "khoảng cách tưởng tượng" trước điểm quyết định mua

- **Nguồn:** `uxpeak/HOC-UXPEAK-ECOMMERCE-CONVERSION.md` (Ecommerce 3.5x, C12 chính, phụ C5/C1). Mức xác minh: đã mở trực tiếp trang video.
- **Phạm vi:** Mọi trang sản phẩm / màn hình người dùng phải "tin rồi mới bấm" (mua, đăng ký gói, đặt).
- **Ngoại lệ cho phép:** Sản phẩm chỉ 1–2 biến thể thì dropdown chấp nhận được; hàng pre-order/chưa sản xuất thì ghi rõ "ảnh minh họa", không dùng ảnh studio giả làm ảnh thật.
- **Cách thực thi:** Ảnh dùng thật ngoài ảnh studio; review/badge/rating chỉ hiện khi thật + cụ thể + cập nhật; biến thể hiện hết bằng swatch/chip (phản hồi chọn ≤ 150ms, trạng thái chọn rõ); giá/bundle/subscription + reassurance (đổi/trả, giao hàng, thanh toán) đặt ngay cạnh nút mua; bundle tiết kiệm bao nhiêu tính hộ, hiện số cuối.
- **Tiêu chí fail:** Biến thể giấu trong dropdown khi có > 2 lựa chọn; review chung chung không chi tiết; reassurance chỉ có ở footer; bất kỳ proof/urgency/scarcity bịa nào (fail ngay dù conversion tăng).
- **Bằng chứng verify:** Checklist từng điểm trên trang sản phẩm + A/B test riêng đo conversion (con số 2%→7% trong video là kết quả so sánh của video, không phải cam kết).
- **Ghi chú:** Mới so với nguyên tắc 13 (giảm effort) và 22 (không bịa proof) ở chỗ "khoảng cách tưởng tượng" + reassurance đúng điểm quyết định.

## R-UIUX-27 — Xoay đổi mặt nội dung: 1 vật thể, nhiều state, mỗi state 1 mặt thông tin

- **Nguồn:** `uxpeak/HOC-UXPEAK-3D-ROTATING.md` (#16, C7 chính, phụ C1/C5). Mức xác minh: xác minh một phần (trang video trả 429 khi mở; nội dung dựa trên tóm tắt queue + tài liệu Figma Help Center, đã ghi rõ "chưa xác minh" trong file bài học).
- **Phạm vi:** Vật thể trung tâm có nhiều mặt nội dung (sản phẩm, cầu thủ, thẻ bài, mô hình 3D) trên mọi màn hình; áp cho clone (thẻ cầu thủ) và viewer (thẻ cầu thủ focus).
- **Ngoại lệ cho phép:** Hero marketing thuần trang trí được xoay không đổi thông tin nhưng phải có affordance và không che nội dung chính; `prefers-reduced-motion` thì đổi state tức thì.
- **Cách thực thi:** Cùng 1 element, đổi state bằng transform 200–300ms ease-in-out, giữ nguyên vị trí/kích thước khung/tên định danh; mỗi state trả lời 1 câu khác nhau (ghi ra được); có dấu hiệu xoay được (một phần mặt kế ló ra / mũi tên / dot); state cuối nối về state đầu.
- **Tiêu chí fail:** Xoay mà không đổi thông tin (trang trí thuần trong màn dữ liệu); chuyển state nhảy hình hoặc đổi vị trí/khung; không có dấu hiệu nào báo là xoay được; kẹt ở state cuối.
- **Bằng chứng verify:** Video quay xoay hết 1 vòng (mỗi state thông tin khác nhau, không nhảy khung) + test 5 giây: người mới nhìn là biết xoay được và xoay để xem gì + kiểm tra reduced-motion.

## R-UIUX-28 — Carousel tròn khép kín: item active đồng bộ toàn bộ ngữ cảnh

- **Nguồn:** `uxpeak/HOC-UXPEAK-3D-CAROUSEL.md` (#17, C7 chính, phụ C1/C6). Mức xác minh: đã mở trực tiếp trang video.
- **Phạm vi:** Carousel duyệt tập hợp 4–8 item có nội dung riêng (sản phẩm, cầu thủ nổi bật, key moments); áp cho clone (Top 5 cầu thủ) và viewer (key moments, chọn cầu thủ focus). Bổ sung R-UIUX-11 (không lặp timing 300ms/dot).
- **Ngoại lệ cho phép:** ≤ 3 item thì hiện lưới thẳng, không carousel; > 8 item thì dùng lưới + filter; autoplay chỉ cho showcase marketing, phải có nút dừng và dừng khi chạm.
- **Cách thực thi:** Xếp vòng tròn (đế tròn + selector), item active ở giữa to/rõ nhất, 2 bên nhỏ/mờ dần; mỗi item có frame active riêng — đổi item active thì tên + mô tả + nền + selector đổi theo cùng lúc; chuyển 2 chiều đúng hướng, item cuối nối về item đầu.
- **Tiêu chí fail:** Đổi item mà ngữ cảnh (tên/nền/selector) lệch nhau; hết vòng bị cụt phải quay tay; chuyển ngược hướng bấm; item 2 bên rõ như item giữa (mất chiều sâu).
- **Bằng chứng verify:** Video quay bấm tiến hết 1 vòng rồi lùi hết 1 vòng (mọi item đều lên giữa, không kẹt, đúng hướng) + screenshot nheo mắt vẫn nhận ra item active.

## R-UIUX-29 — Asset AI vào UI: chọn bằng taste qua mood reference + 3 điểm kiểm

- **Nguồn:** `uxpeak/HOC-UXPEAK-AI-MIDJOURNEY.md` (#18, C5 chính, phụ C1/C12). Mức xác minh: đã mở trực tiếp trang video.
- **Phạm vi:** Mọi ảnh AI đưa vào giao diện (hero, category, cover, empty state); áp cho clone và viewer.
- **Ngoại lệ cho phép:** Empty state được 1 hình AI duy nhất kèm hướng dẫn + CTA (đã có trong R-UIUX-15); ảnh nền toàn màn hình giữ nền nguyên (đã có trong R-UIUX-05).
- **Cách thực thi:** Chọn 2–3 ảnh mood reference trước khi sinh; prompt ghi đủ tỉ lệ + phong cách + chủ thể; chỉ giữ bản đạt 3 điểm kiểm — (a) phong cách khớp mood reference, (b) ánh sáng/màu khớp token màn hình, (c) crop đúng khung không cắt chủ thể; tối đa 1 phong cách ảnh/màn hình; ảnh minh hoạ AI ghi nhãn nguồn (trong clone dummy: "Ảnh minh hoạ (AI — dữ liệu mẫu)").
- **Tiêu chí fail:** Ảnh AI lạc phong cách với màn hình; ảnh AI giả làm ảnh sản phẩm/avatar người thật/bằng chứng; dùng bản trượt 1 trong 3 điểm kiểm vì "tạm được"; 1 màn hình có 2+ phong cách ảnh.
- **Bằng chứng verify:** File mood reference + bảng chấm 3 điểm/bản AI (có ít nhất 1 bản bị loại kèm lý do) + screenshot từng màn hình đếm phong cách ảnh (≤ 1) + kiểm tra nhãn AI.

## R-UIUX-30 — Scroll đúng chủ: mỗi trục cuộn chỉ có 1 chủ, báo còn nội dung

- **Nguồn:** `uxpeak/HOC-UXPEAK-SCROLL-FIGMA.md` (#19, C10 chính, phụ C6/C4). Mức xác minh: xác minh một phần (trang video trả 429 khi mở; nội dung dựa trên tóm tắt queue + tài liệu Figma Help Center, đã ghi rõ "chưa xác minh" trong file bài học).
- **Phạm vi:** Mọi vùng cuộn trên mobile và desktop (dãy chip ngang, danh sách dọc, bảng rộng, panel event); áp cho clone và viewer.
- **Ngoại lệ cho phép:** Cuộn 2 chiều cùng lúc chỉ cho bản đồ/ảnh phóng to; bảng rộng trên mobile được cuộn ngang trong `.table-wrap`.
- **Cách thực thi:** Chia trang thành vùng cố định (header/nav/control bar) + vùng cuộn; mỗi vùng đúng 1 trục (ngang hoặc dọc); container cuộn có giới hạn rõ + nội dung tràn khỏi khung; luôn lộ một phần item tiếp theo ở mép; cuối vùng cuộn hiện trạng thái rõ ("Đã hết — N mục" hoặc empty state có gợi ý); item trong vùng cuộn cùng 1 component, gap cố định.
- **Tiêu chí fail:** Toàn trang cuộn chung làm mất nav; vùng cần cuộn ngang không cuộn được; cuối danh sách cắt cụt im lặng; scroll lồng scroll; vuốt ngang trên chip làm cả trang trượt theo (hoặc ngược lại).
- **Bằng chứng verify:** Sơ đồ vùng cố định/vùng cuộn từng trang + video test trên điện thoại thật (Find N5): vuốt ngang trong vùng chip chỉ chip cuộn, vuốt dọc ngoài chip chỉ trang cuộn + screenshot cuối danh sách có trạng thái "Đã hết".
- **Ghi chú:** Trùng ý với luật nhà BT-PG-06 (Scroll ownership) nhưng trong file skill này chưa có rule scroll nào — đây là bản UI/UX của luật đó; đối chiếu BT-PG-06 trước khi chốt thành chuẩn.

## R-UIUX-31 — Nav bar bằng variants: 1 component set, tab active khác bằng ≥2 dấu hiệu, chỉ báo morph theo

- **Nguồn:** `uxpeak/HOC-UXPEAK-ANIMATED-NAVBAR.md` (#20, C6 chính, phụ C10/C7). Mức xác minh: xác minh một phần (trang video trả 429 khi mở; nội dung dựa trên tóm tắt queue + tài liệu Figma Help Center, đã ghi rõ "chưa xác minh" trong file bài học).
- **Phạm vi:** Mọi nav bar/tab bar/control bar có nhiều destination (mobile bottom nav, desktop top nav, control bar viewer, bộ chọn phase); áp cho clone và viewer. Bổ sung nguyên tắc uxpeak 17 + R-UIUX-14 (không lặp 3–5 tab, ≥44px, 150ms).
- **Ngoại lệ cho phép:** Lựa chọn cần xác nhận lại (xoá dữ liệu, đổi đội giữa trận) thì hiện confirm sau khi chọn (đã có trong R-UIUX-14); `prefers-reduced-motion` thì đổi variant tức thì, không animation.
- **Cách thực thi:** 1 component set, 1 variant cho mỗi tab active (đúng 1 tab active/variant); tab active khác tab inactive bằng ≥ 2 dấu hiệu (màu + icon outline→filled + label đậm/chỉ báo chấm/vạch/pill); chuyển tab nối bằng Smart Animate để chỉ báo trượt/morph từ tab cũ sang tab mới 150–250ms; nav cố định đáy, nội dung chừa padding dưới bằng chiều cao nav + safe area.
- **Tiêu chí fail:** Tab active chỉ khác bằng màu nhạt; thiếu variant cho 1 tab (bấm tab đó không đổi gì); chuyển tab nhảy màn hình, chỉ báo không trượt theo; nội dung cuối trang bị nav che.
- **Bằng chứng verify:** Bảng variants (đủ variant cho mọi tab) + screenshot trạng thái active vs inactive đặt cạnh nhau, phân biệt được trong 1 giây + video quay bấm từng tab cả 2 hướng (chỉ báo morph đúng hướng, đúng màn hình).

## R-UIUX-32 — Vẽ journey map trước khi vẽ flow/màn hình

- **Nguồn:** `maisha/HOC-MAISHA-EP07-USER-JOURNEY-MAPS.md` (Ep 7, C6 chính, phụ C9/C1). Mức xác minh: một phần (tiêu đề + URL đã xác minh; trang video trả lỗi khi mở lại; phương pháp đối chiếu tài liệu Figma/Salesforce/BuiltIn, đã ghi rõ "chưa xác minh" trong file bài học).
- **Phạm vi:** Mọi task nhiều bước/nhiều kênh (tìm + so sánh, đăng ký, mua, theo dõi trận); áp cho clone và viewer. Bổ sung R-UIUX-21 (IA) và R-UIUX-22 (flow) — map trước, flow sau.
- **Ngoại lệ cho phép:** Task 1 bước không cần map; map as-is phải vẽ từ research/test thật, không vẽ từ cảm giác.
- **Cách thực thi:** 1 persona (Ep 6) + 1 mục tiêu = 1 map; mỗi phase đủ 5 hàng (hành động, touchpoint, suy nghĩ + cảm xúc, pain point, cơ hội); vẽ map hiện trạng (as-is) trước, map mong muốn (to-be) sau; pain point nào cũng có chủ sửa + màn hình sửa + cách đo; validate map với 2–3 user thật; cập nhật map sau mỗi vòng test (ghi ngày cập nhật trên map).
- **Tiêu chí fail:** Map "cho mọi người" (không ghi persona + mục tiêu); phase thiếu hàng cảm xúc; pain point không có chủ sửa; map vẽ từ đoán; map cũ quá 1 vòng test.
- **Bằng chứng verify:** File map (đủ 5 hàng/phase, ghi ngày cập nhật) + biên bản validate 2–3 user + danh sách pain point kèm chủ sửa và cách đo.

## R-UIUX-33 — Thang fidelity 3 bậc: wireframe → mockup → prototype, không nhảy bậc

- **Nguồn:** `maisha/HOC-MAISHA-EP10-WIREFRAMES-MOCKUPS-PROTOTYPES.md` (Ep 10, C5 chính, phụ C1/C9). Mức xác minh: một phần (tiêu đề + URL đã xác minh; trang video trả lỗi khi mở lại; định nghĩa đối chiếu Earthware/Fishtank/Arunnukula, đã ghi rõ "chưa xác minh" trong file bài học).
- **Phạm vi:** Mọi màn hình/tính năng mới (clone thêm route, viewer thêm màn hình). Mở rộng R-UIUX-16 (wireframe xám trước) thành thang đầy đủ.
- **Ngoại lệ cho phép:** Sửa nhỏ (1 label, 1 màu) không cần đủ 3 bậc — sửa trực tiếp ở mức đang có, ghi lý do miễn.
- **Cách thực thi:** Wireframe xám (khung + thứ tự + chức năng, không màu/ảnh/font thật, làm trong giờ, vứt nhanh) → mockup (màu/chữ/ảnh thật, tĩnh, chốt look & feel + contrast) → prototype (bấm được qua happy path + ≥1 nhánh lỗi, test flow); mỗi bậc chốt xong mới lên bậc sau; tên file/task ghi đúng mức + trạng thái chốt/DRAFT.
- **Tiêu chí fail:** Tô màu khi chưa chốt wireframe; gọi mockup là prototype; prototype không bấm được; test nhầm mức (góp ý màu khi cần góp ý cấu trúc).
- **Bằng chứng verify:** 3 artifact theo thứ tự cho 1 màn hình mới + biên bản test prototype (user bấm được happy path + 1 nhánh lỗi) + danh sách file ghi đúng mức.

## R-UIUX-34 — Palette 3 tầng + thang shade 50–900; không bao giờ chỉ dùng màu

- **Nguồn:** `maisha/HOC-MAISHA-EP11-COLOR-THEORY.md` (Ep 11, C3 chính, phụ C11/C5). Mức xác minh: đã mở trực tiếp trang video (mô tả + chapters đầy đủ).
- **Phạm vi:** Mọi màu trên mọi màn hình (clone + viewer). Bổ sung R-UIUX-04 (token 2 tầng) và R-UIUX-08 (contrast) — không lặp 4.5:1 và 60-30-10.
- **Ngoại lệ cho phép:** Dark mode dùng palette riêng (shade đảo lại, kiểm contrast lại từng cặp); màn hình chỉ có 1 màu nhấn được miễn harmony phức tạp (vẫn phải có đủ 3 tầng).
- **Cách thực thi:** Chọn primary từ 3 từ tính cách (mini challenge) → harmony cho accent (complementary/analogous/triadic/monochromatic) → palette 3 tầng (primary/secondary-accent/neutral) theo 60-30-10 diện tích → mỗi màu có thang shade 50–900 (nền shade nhạt, chữ shade đậm cùng họ) → màu ngữ nghĩa cố định (error/success/warning/info, 1 màu mỗi loại, toàn sản phẩm) → mọi trạng thái có ≥2 dấu hiệu (màu + icon/chữ/hình dạng); đo mọi cặp chữ/nền bằng checker (thường ≥4.5:1, lớn/UI ≥3:1).
- **Tiêu chí fail:** Màu không có vai trò (không phân biệt được primary/accent/neutral); hex ghi cứng ngoài token; trạng thái chỉ khác bằng màu; cặp chữ/nền <4.5:1 (thường) hoặc <3:1 (lớn/UI); dark mode đảo ngược palette sáng không kiểm lại.
- **Bằng chứng verify:** Bảng palette 3 tầng + thang shade 50–900/màu + bảng contrast từng cặp (có số đo từ checker) + screenshot trạng thái đặt cạnh nhau, phân biệt được khi bỏ màu (xem ở chế độ grayscale).

## R-UIUX-35 — Mobile-first + cùng nội dung mọi viewport (reflow, không cuộn ngang)

- **Nguồn:** `maisha/HOC-MAISHA-EP15-RESPONSIVE-ACCESSIBILITY.md` (Ep 15, C10 + C11 chính, phụ C4). Mức xác minh: một phần (tiêu đề + URL + 10:16 + ≈01/11/2026 đã xác minh; chapters/ví dụ chưa xác minh; phương pháp đối chiếu MDN/W3C/Dandi, đã ghi rõ "chưa xác minh" trong file bài học).
- **Phạm vi:** Mọi màn hình (clone + viewer), bắt buộc màn hình chính + màn hình quyết định. Bổ sung nguyên tắc 17 + R-UIUX-30 (scroll) + R-UIUX-31 (nav) — không lặp 3–5 tab, ≥44px, scroll 1 chủ.
- **Ngoại lệ cho phép:** Pattern khác nhau theo thiết bị được (bottom nav mobile vs top nav desktop) nhưng nội dung + hành động tương đương; m.site riêng chỉ khi reflow 1 codebase đắt hơn hẳn (gần như không bao giờ).
- **Cách thực thi:** Thiết kế từ 320–390px trước (1 cột, nội dung chính trước) rồi mở rộng; 1 codebase, breakpoint theo nội dung (chỗ nào layout vỡ thì đặt ở đó, ghi lý do trong comment); grid co giãn 1→2→nhiều cột; thông tin quyết định + CTA có ở mọi viewport (rút gọn thì đưa vào trang chi tiết/popup, không display:none); tap ≥44px; zoom chữ 200% ở 320px không cuộn ngang, không mất nội dung.
- **Tiêu chí fail:** "Bóp" desktop xuống mobile; thông tin quyết định biến mất trên mobile (vd: CTA ẩn ở ≤480px); cuộn ngang ở 320px; zoom 200% làm mất nội dung/vỡ nút; breakpoint copy của người khác không có lý do.
- **Bằng chứng verify:** Screenshot 320/390/768/1024/1440 cùng 1 màn hình + bảng so sánh nội dung quyết định có mặt ở mọi viewport + video test zoom 200% ở 320px + đo tap target thật (≥44px).

## R-UIUX-36 — Tiếp cận cơ bản: focus thấy được, tôn trọng reduced-motion, chữ phóng to không vỡ

- **Nguồn:** `maisha/HOC-MAISHA-EP15-RESPONSIVE-ACCESSIBILITY.md` (Ep 15, C10 + C11 chính, phụ C4). Mức xác minh: một phần (như R-UIUX-35).
- **Phạm vi:** Mọi màn hình (clone + viewer). Bổ sung R-UIUX-08 (contrast), R-UIUX-14 (phản hồi lựa chọn), R-UIUX-34 (không chỉ dùng màu).
- **Ngoại lệ cho phép:** Motion trang trí được phép khi đã có bản tĩnh tương đương; focus có thể dùng viền/bóng thay outline mặc định nhưng phải thấy rõ.
- **Cách thực thi:** Focus-visible rõ trên mọi element tương tác (outline/viền/bóng 2px, không tắt outline mà không có chỉ báo thay thế); tôn trọng prefers-reduced-motion (tắt animation/transition, trạng thái vẫn đổi đúng); chữ phóng to 200% không vỡ layout (WCAG 1.4.4 + 1.4.10); không bắt xoay máy (1.3.4); trạng thái không chỉ bằng màu (đã có R-UIUX-34); test bằng bàn phím (Tab/Shift+Tab qua toàn trang) + bật reduced-motion.
- **Tiêu chí fail:** outline:none không có chỉ báo thay thế; animation chạy bất chấp prefers-reduced-motion; zoom 200% vỡ layout; bắt xoay máy mới dùng được; focus nhảy lung tung/không thấy.
- **Bằng chứng verify:** Video Tab qua toàn trang (focus thấy rõ từng bước) + video bật reduced-motion (trạng thái vẫn đổi đúng) + screenshot zoom 200% ở 320px + checklist WCAG 1.3.4/1.4.4/1.4.10.

## R-UIUX-37 — Audit 3 tầng là cổng chặn trước khi dựng

- **Nguồn:** `evondev/HOC-EVONDEVKIT-METHOD.md` (C1 chính, phụ C6/C5). Mức xác minh: đã đọc trực tiếp SKILL.md đầy đủ + references của evondevKit v0.6.0 (xem file bài học).
- **Phạm vi:** Mọi lần dựng/sửa UI (clone, viewer, mọi dự án): stack, component đã có, phong cách — trước khi mở file layout hay viết dòng code đầu tiên.
- **Ngoại lệ cho phép:** Sửa 1 chi tiết nhỏ đã chốt (đổi chữ nút, đổi màu 1 chỗ) thì audit rút gọn (chỉ tầng 2: component đó đã có chưa) nhưng vẫn phải có dòng Audit 1 dòng; dự án mới chưa có code thì tầng 2/3 báo rỗng, không bỏ qua.
- **Cách thực thi:** (1) Tầng 1 stack: package.json / thư viện (Tailwind/shadcn/biểu đồ/bảng); (2) Tầng 2: thứ sắp dựng đã có component chưa — có thì dùng của họ, không dựng thêm; (3) Tầng 3 phong cách: đếm file có tín hiệu glass/gradient/nổi/màu (bỏ qua dialog/dropdown/toast). Báo 1 dòng `Audit: ...` trước khi đi tiếp. Chưa chạy xong audit thì chưa được mở file layout.
- **Tiêu chí fail:** Dựng component đã có sẵn trong dự án (2 kiểu avatar/button); áp bộ công cụ của mình lên dự án (Tailwind vào dự án CSS thuần) mà không báo; không có dòng Audit.
- **Bằng chứng verify:** Dòng Audit trong báo cáo/biên bản + grep chứng minh component dùng là của dự án (không có file component trùng tên mới).

## R-UIUX-38 — DESIGN.md ghi quyết định UI đã chốt

- **Nguồn:** `evondev/HOC-EVONDEVKIT-METHOD.md` (C1 chính, phụ C6/C5). Mức xác minh: như R-UIUX-37.
- **Phạm vi:** Mọi dự án có từ 2 màn trở lên hoặc làm theo vòng (clone, viewer).
- **Ngoại lệ cho phép:** Dự án 1 màn duy nhất, không vòng lặp thì DESIGN.md tối thiểu 5 dòng (bộ mặt + màu nhấn + font) vẫn phải có; quyết định chưa chốt (đang thử) ghi rõ "thử, chưa chốt".
- **Cách thực thi:** File DESIGN.md ở gốc dự án, ghi: bộ mặt (tên + 3 trục), màu nhấn, bố cục, điều người dùng dặn; phiên làm việc mới đọc DESIGN.md trước (tầng 0, trước audit); chốt quyết định mới thì ghi vào đó ngay trong lượt.
- **Tiêu chí fail:** Màn sau khác bộ mặt/màu nhấn/bố cục với màn trước mà không có dòng nào trong DESIGN.md giải thích; 2 màn cùng vai dùng 2 giá trị khác nhau.
- **Bằng chứng verify:** File DESIGN.md tồn tại ở gốc dự án + đối chiếu 2 màn liên tiếp (cùng bộ mặt/màu nhấn).

## R-UIUX-39 — Bộ mặt dashboard: 1 trong 10 bộ, chọn theo người dùng, chỉ tự khuyên 4 bộ đã kiểm

- **Nguồn:** `evondev/HOC-EVONDEVKIT-METHOD.md` (C1 chính, phụ C6/C5; luật P13). Mức xác minh: đã đọc trực tiếp mục P13 đầy đủ trong styles.md.
- **Phạm vi:** Màn trong app web (dashboard, danh sách, bảng, form, cài đặt); không áp cho viewer 3D hay app mobile (theo mobile.md — chưa xác minh).
- **Ngoại lệ cho phép:** Dự án có phong cách riêng / có ảnh tham chiếu / đề nêu kiểu / chế độ giữ brand thì không dùng bảng này (P1); người dùng tự chọn bộ còn cờ ⚑ thì làm theo, báo 1 dòng.
- **Cách thực thi:** Đọc người dùng ở U1 (làm việc gì, mở app khi nào), chọn 1 trong 10 bộ (Clean, Dark Sidebar, Soft, Midnight, Inset, Paper, Float, Rail, Topbar, Editorial); chỉ tự khuyên 4 bộ đã kiểm (Clean, Dark Sidebar, Soft biến thể `classic`, Midnight); 6 bộ còn cờ ⚑ (Inset, Paper, Float, Rail, Topbar, Editorial) chỉ khi người dùng tự chọn/xin/gửi ảnh; ghi tên bộ + 3 trục vào DESIGN.md + 1 dòng comment trên khối font của file token; màu nhấn chọn riêng theo ngành.
- **Tiêu chí fail:** Mặc nhiên Clean cho mọi dự án; 3 dashboard khác ngành ra cùng 1 mặt; tự khuyên bộ còn cờ ⚑ mà người dùng không xin; trộn font/khung của 2 bộ thành bộ thứ 11.
- **Bằng chứng verify:** Dòng bộ mặt trong DESIGN.md + screenshot 2 dự án khác ngành (khác mặt thấy rõ) + kiểm tra trần số mục (Rail ≤8 icon/≤7 có nhãn, Topbar ≤6 mục, không nhóm lồng).

## R-UIUX-40 — Ngân sách màu: 95% trung tính / 5% điểm nhấn, đúng 1 màu nhấn, bóng chỉ cho lớp nổi

- **Nguồn:** `evondev/HOC-EVONDEVKIT-ANTI-SLOP.md` (C5 chính, phụ C3/C9). Mức xác minh: đã đọc trực tiếp rules-color.md (M1–M34).
- **Phạm vi:** Mọi màn hình trong app (clone, viewer — xem ngoại lệ glow của viewer).
- **Ngoại lệ cho phép:** Dự án đã tô màu theo cách riêng thì theo dự án, chỉ giữ luật về nghĩa và đọc được (đỏ cho lỗi, 1 bảng trạng thái, màu không đứng một mình, contrast 4.5:1); viewer giữ glow theo luật design nhà (fade/shade/shadow/glow bắt buộc, ba chốt 30/10) — ghi rõ là ngoại lệ theo luật nhà, không phải mặc định.
- **Cách thực thi:** Nền trang xám nhạt, card trắng (M1); 95% trung tính / 5% điểm nhấn (M2) — nổi bằng 1 điểm màu nhỏ (icon trong ô vuông nhạt 28px), không tô cả khối; đúng 1 màu nhấn cho cả app (M3), màu thứ hai phải xin phép; tách khối bằng đường tóc 1px + bo góc, không bằng bóng (M13); bóng CHỈ cho lớp nổi — modal, dropdown, popover (M15); không gradient trang trí (M12); mọi màu qua token đặt tên theo vai trò (M24).
- **Tiêu chí fail:** >1 màu nhấn không có lý do; 5 màu nền cho 5 loại khối ("rainbow UI"); card trong trang có bóng; gradient trang trí; màu ghi cứng ngoài token.
- **Bằng chứng verify:** Screenshot màn hình (đếm màu nền: ≤2 + trung tính) + grep 0 mã màu ngoài token + kiểm tra card không có box-shadow (chỉ dropdown/modal/toast có).

## R-UIUX-41 — Nút mặc định là viền; nút nền nhấn cần 1 câu lý do; mục chọn = nền xám + ≥2 dấu hiệu

- **Nguồn:** `evondev/HOC-EVONDEVKIT-ANTI-SLOP.md` (C5 chính, phụ C3/C9). Mức xác minh: đã đọc trực tiếp rules-state.md (I1–I32) + components/button.md và card.md đầy đủ.
- **Phạm vi:** Mọi nút và nav trong app (clone, viewer — nút viewer chưa xác minh cách đặt tên, xem file bài học).
- **Ngoại lệ cho phép:** Nút gửi form / nút trong modal chỉ có chữ (không icon); nút mở danh sách lựa chọn là ô Select (không hover, chỉ cursor-pointer); I13 (không vẽ vòng focus) KHÔNG áp — luật nhà/a11y thắng (R-UIUX-36, BT-PA-03): focus phải thấy được.
- **Cách thực thi:** Nút mới mặc định là viền (outline); 4 dạng, hết: outline / primary / secondary (nền xám, không viền) / ghost; primary chỉ cho hành động chính DUY NHẤT của một khu, thật cần nổi, và phải nói 1 câu lý do (I2); trong 1 nhóm lựa chọn chỉ 1 nút được là nút chính (I3); icon trái chỉ khi glyph gọi đúng tên hành động; mục nav/sidebar đang chọn tô nền xám, không tô màu nhấn (I15) + khác tab inactive bằng ≥2 dấu hiệu (R-UIUX-31).
- **Tiêu chí fail:** Nút mới mặc định là nền nhấn; 2+ nút nền nhấn trong 1 khu; nút nền nhấn không có câu lý do; tab active chỉ khác bằng màu; nút mở select có hover như nút thường.
- **Bằng chứng verify:** Bảng variant nút (4 dạng, đúng 1 primary/khu + câu lý do) + screenshot active vs inactive (phân biệt trong 1 giây bằng ≥2 dấu hiệu) + grep: không còn nút nền nhấn không lý do.

## R-UIUX-42 — Probe --stress + cổng 3: mở trang thật, đo 6 khổ + sweep, bơm dữ liệu xấu, tối đa 3 vòng sửa

- **Nguồn:** `evondev/HOC-EVONDEVKIT-ANTI-SLOP.md` (C5 chính, phụ C3/C9). Mức xác minh: đã đọc trực tiếp checklist.md Cổng 3 đầy đủ + S8 trong SKILL.md.
- **Phạm vi:** Sau mỗi lần dựng/sửa UI (clone, viewer, mọi dự án có trang chạy được).
- **Ngoại lệ cho phép:** Không mở được trang thật (không có dev server/trình duyệt) thì lúc giao nói 1 dòng lý do, không im lặng coi như đã rà; màn không có bảng/danh sách/card/ô số liệu thì bỏ bước --stress.
- **Cách thực thi:** Chạy probe ở 375, 768, 1024, 1280, 1440, 1920px + sweep 1440→375 mỗi bước 20px; đo cuộn ngang, lỗi console, tương phản, chữ cắt <10 ký tự, lệch cao 1–4px, chỗ bấm <32px ở màn cảm ứng; thêm --stress cho màn có bảng/danh sách/card: bơm tên dài ~60 ký tự + số 9–10 chữ số, đo ở 375 và 1280; sửa bằng cắt chữ có tooltip, min-w-0, tabular-nums, rút gọn số — không sửa bằng cách làm dữ liệu mẫu ngắn lại; sửa rồi chạy lại tới khi "Việc phải đối chiếu" trống, tối đa 3 vòng; mở từng ảnh chụp ra xem theo 12 phép thử N1–N12.
- **Tiêu chí fail:** Trả lời cổng 3 bằng cách đọc lại code thay vì mở trang thật; trang cuộn ngang ở 375px; còn mã lỗi P sau 3 vòng mà không ghi lý do; sửa bằng cách rút ngắn dữ liệu mẫu.
- **Bằng chứng verify:** Báo cáo probe (mục "Việc phải đối chiếu" trống) + ảnh chụp 6 khổ đã mở bằng mắt + dữ liệu xấu đã bơm (tên 60 ký tự, số 9–10 chữ số) trong ảnh chụp.



## R-UIUX-43 — Bento grid: 1 grid, named areas, 4 breakpoint (480/768/1024)

- **Nguồn:** `david-mraz/HOC-DAVID-MRAZ-BENTO-GRID.md` (C1 chính, phụ C4/C10). Mức xác minh: Threads post_url lookup + 5 ảnh chụp reel Facebook do ba gửi (2 breakpoint ≥768px/≥1024px).
- **Phạm vi:** Mọi màn hình là tập hợp các khối (dashboard, HUD, trang tổng quan, màn hình chính viewer).
- **Ngoại lệ cho phép:** Nội dung là 1 luồng đọc dài (bài viết, blog) thì dùng Single Column, không dùng bento.
- **Cách thực thi:** 1 grid duy nhất, đặt tên vùng bằng `grid-template-areas`; mỗi breakpoint chỉ đổi `grid-template-columns` + areas: Mobile 1 cột (<480px), Tablet 2 cột (480–768px), Laptop 3 cột (768–1024px), Desktop 4 cột (≥1024px); hero chiếm vùng lớn nhất (2 cột × 2 hàng ở ≥768px).
- **Tiêu chí fail:** Grid dùng `repeat(n, 1fr)` trần không tên vùng; thiếu breakpoint 768px hoặc 1024px; hero không phải vùng lớn nhất; mobile khối quan trọng không lên hàng đầu.
- **Bằng chứng verify:** Screenshot 4 breakpoint (480/768/1024/1440) + grep: có `grid-template-areas` trong CSS layout, không còn grid không tên.

## R-UIUX-44 — Chọn layout theo 1 trong 12 pattern có tên, theo mục đích nội dung

- **Nguồn:** `david-mraz/HOC-DAVID-MRAZ-12-LAYOUTS.md` (C1 chính, phụ C6). Mức xác minh: IG reel + ảnh chụp reel Facebook do ba gửi (12 kiểu + trường hợp dùng ghi đúng từ ảnh).
- **Phạm vi:** Mọi màn hình mới hoặc vẽ lại (clone, viewer, mọi dự án).
- **Ngoại lệ cho phép:** Lai 2 pattern (ví dụ Holy Grail + Grid) khi ghi rõ pattern chính + pattern phụ trong plan; màn hình thử nghiệm chưa chốt thì ghi rõ "chưa gọi tên pattern" thay vì im lặng.
- **Cách thực thi:** Trước khi vẽ, gọi tên 1 trong 12 pattern (Single Column, Two Column, Grid Layout, F-Pattern, Z-Pattern, Split Screen, Magazine, Asymmetrical, Holy Grail, Masonry, Hero Landing, Full-Screen) theo mục đích nội dung; ghi tên pattern vào plan/file; mobile thường gập về Single Column.
- **Tiêu chí fail:** Màn hình không có tên pattern ghi trong plan; pattern không khớp mục đích (trang so sánh làm Single Column, trang đọc dài làm Grid); 1 màn trộn 2 pattern chính ngang hàng.
- **Bằng chứng verify:** Bảng gán pattern cho từng route/màn hình trong plan + screenshot đối chiếu pattern đã chọn.

## R-UIUX-45 — Bắt đầu layout grid từ template có tên (Holy grail/Sidebar/Dashboard/Magazine/Hero)

- **Nguồn:** `david-mraz/HOC-DAVID-MRAZ-GRID-CONCEPTS.md` (C1 chính, phụ C4). Mức xác minh: IG reel + ảnh chụp reel Facebook do ba gửi (code layout.css tab Dashboard ghi đúng từ ảnh).
- **Phạm vi:** Mọi layout grid (clone, viewer, mọi dự án).
- **Ngoại lệ cho phép:** Layout 1 cột đơn giản không cần template; tỉ lệ cột (ví dụ main 3fr, nav/aside 1fr) đổi theo nội dung thật, không cứng 1fr 3fr 1fr.
- **Cách thực thi:** Chọn template có tên trước (Holy grail/Sidebar/Dashboard/Magazine/Hero); mọi vùng có tên trong `grid-template-areas`; gap/columns/rows dùng token, không ghi số px lẻ trong component; chỉnh bằng slider/token, code cập nhật theo.
- **Tiêu chí fail:** Grid không có tên template trong plan; vùng không có tên trong areas; gap/columns/rows ghi số px lẻ ngoài token.
- **Bằng chứng verify:** Template + areas ghi trong plan + grep: gap/columns/rows dùng token, không còn số px lẻ trong component grid.

## R-UIUX-46 — Mobile: 9 gesture iOS, mỗi gesture 1 ý nghĩa, luôn có nút thay thế

- **Nguồn:** `david-mraz/HOC-DAVID-MRAZ-IOS-GESTURES.md` (C10 chính, phụ C7). Mức xác minh: Threads + ảnh chụp reel Facebook do ba gửi (9 gesture ghi đúng từ ảnh).
- **Phạm vi:** Mọi tương tác trên màn hình cảm ứng (viewer mobile, clone mobile, mọi dự án mobile).
- **Ngoại lệ cho phép:** Màn hình chỉ dùng trên desktop (không cảm ứng) thì không bắt buộc gesture; gesture trang trí (không làm việc quan trọng) thì không cần nút thay thế nhưng phải ghi rõ là trang trí.
- **Cách thực thi:** Gán mỗi thao tác 1 gesture đúng nghĩa: Tap = chọn; Double tap = phóng to/thích; Touch and hold = menu ngữ cảnh; Swipe = chuyển trang/timeline; Drag = kéo thả; Pinch = zoom; Pull to refresh = cập nhật dữ liệu; Edge swipe = quay lại; Swipe to dismiss = đóng popup. Mỗi gesture có phản hồi nhìn thấy ngay; touch target ≥44px (luật nhà).
- **Tiêu chí fail:** Gesture là cách DUY NHẤT làm việc quan trọng (không có nút thay thế); 2 việc khác nhau cho cùng 1 gesture trên cùng 1 vùng; touch target <44px; gesture không có phản hồi.
- **Bằng chứng verify:** Bảng gán gesture cho từng thao tác mobile + test tay trên máy thật (mỗi gesture làm đúng việc, có phản hồi, có nút thay thế).

## R-UIUX-47 — Modal: 1 shell thống nhất, entrance theo ý nghĩa, exit ngắn hơn entrance

- **Nguồn:** `david-mraz/HOC-DAVID-MRAZ-MODAL-ANIMATIONS.md` (C7 chính, phụ C5). Mức xác minh: IG reel (8 kiểu entrance + shell modal, pure CSS).
- **Phạm vi:** Mọi modal/popup/sheet (clone, viewer, mọi dự án).
- **Ngoại lệ cho phép:** Modal hệ thống của trình duyệt/OS (alert/confirm gốc) không áp; modal trang trí thử nghiệm thì ghi rõ là thử nghiệm, không đưa vào luồng chính.
- **Cách thực thi:** 1 shell modal duy nhất (title + nội dung + 2 nút hành động); chọn entrance theo ý nghĩa trong 8 kiểu (Fade In trung tính, Slide Up cho sheet, Scale từ trigger cho popover, Blur cho tập trung; không dùng Flip/Swing/Rotate cho modal xác nhận/xóa); entrance pure CSS; exit ngắn hơn entrance; tôn trọng reduced-motion.
- **Tiêu chí fail:** 2 modal khác shell nhau không lý do; entrance không khớp ý nghĩa (modal xác nhận dùng Flip/Swing); exit dài bằng hoặc dài hơn entrance; reduced-motion không tắt entrance.
- **Bằng chứng verify:** Screenshot/video mở-đóng từng modal (entrance đúng kiểu, exit nhanh hơn) + grep: 1 shell modal duy nhất trong code.

## R-UIUX-48 — Chữ + kích thước fluid bằng clamp(min, preferred, max)

- **Nguồn:** `david-mraz/HOC-DAVID-MRAZ-CLAMP-PLAYGROUND.md` (C2 chính, phụ C4). Mức xác minh: IG reel (slider 695→1300px+, 6 ứng dụng clamp, Clamp Anatomy).
- **Phạm vi:** Chữ lớn, số liệu chính, card width, corner radius, media height, fluid columns (clone, viewer, mọi dự án).
- **Ngoại lệ cho phép:** Chữ nhỏ (≤14px) giữ ghi cứng theo token; layout cấu trúc vẫn dùng breakpoint, không dùng clamp thay breakpoint.
- **Cách thực thi:** Dùng `clamp(min, preferred, max)`: min = floor không được nhỏ hơn (≥12px chữ thường), preferred = theo viewport (vw), max = trần; min/max lấy từ token chữ; 1 dòng thay cho 3 breakpoint.
- **Tiêu chí fail:** Chữ lớn/số liệu chính ghi cứng theo breakpoint (nhảy cỡ khi xoay máy); clamp không có min hoặc max; min <12px cho chữ thường; chữ to vô hạn trên màn rộng (không có max).
- **Bằng chứng verify:** Screenshot ở 390px / 844px / 1440px (chữ co giãn mượt, không nhảy cỡ, không tràn) + grep: chữ lớn dùng clamp với min/max = token.

## R-UIUX-49 — Skeleton loading phải mirror layout thật, chọn pattern theo nội dung

- **Nguồn:** `david-mraz/HOC-DAVID-MRAZ-SKELETON-LOADING.md` (C9 chính, phụ C7). Mức xác minh: IG reel (9 pattern skeleton, lưới 3×3).
- **Phạm vi:** Mọi trạng thái loading lần đầu/khi chưa có dữ liệu (clone, viewer, mọi dự án).
- **Ngoại lệ cho phép:** Đã có dữ liệu cũ thì giữ + refresh ngầm thay vì skeleton lại; màn tải <300ms thì không cần skeleton (tránh nhấp nháy).
- **Cách thực thi:** Skeleton mirror đúng layout thật (số khối/hàng/cỡ khớp nội dung sẽ về); chọn pattern theo nội dung trong 9 kiểu (Shimmer text, Gradient media, Staggered list, Typewriter chữ, Layered card, Elastic khối co giãn, Pulse số liệu, Cascade lưới, Outline khung viền); tôn trọng reduced-motion (tắt shimmer).
- **Tiêu chí fail:** Dùng 1 skeleton/shimmer chung cho mọi loại nội dung; skeleton và nội dung thật khác kích thước (layout shift khi nội dung về); skeleton lại khi đã có dữ liệu cũ.
- **Bằng chứng verify:** Screenshot lúc loading vs lúc có dữ liệu (cùng kích thước, không nhảy layout) + bảng pattern theo từng loại trang.

## R-UIUX-50 — Layout Holy Grail: 1 grid, 6 vùng có tên, main lớn nhất, mobile xếp dọc theo thứ tự đọc

- **Nguồn:** `david-mraz/HOC-DAVID-MRAZ-HOLY-GRAIL.md` (C1 chính, phụ C10/C4). Mức xác minh: IG reel (6 vùng + 3 breakpoint + dark-mode toggle ghi đúng từ trích xuất; chuỗi grid-template-areas chính xác chưa xác minh).
- **Phạm vi:** Mọi layout app/dashboard có nav + nội dung + sidebar + footer (clone, viewer, mọi dự án).
- **Ngoại lệ cho phép:** Trang chỉ có nội dung + header/footer (không sidebar) thì không cần đủ 6 vùng; thứ tự xếp dọc ở mobile đổi theo mức độ quan trọng thật của từng vùng, không cứng header → nav → main → sidebar → footer.
- **Cách thực thi:** 1 grid duy nhất, đặt tên 6 vùng bằng `grid-template-areas` (header / nav / sidebar trái / main / sidebar phải / footer); mỗi breakpoint chỉ đổi chuỗi areas + số cột (mobile 1 cột, tablet 2 cột, desktop 3 cột); main luôn là vùng lớn nhất, 2 sidebar là vùng phụ xếp sau main ở mobile; dark mode đổi bằng token (1 toggle đổi toàn bộ bảng màu, không vẽ lại từng vùng).
- **Tiêu chí fail:** Vùng không có tên trong areas; main không phải vùng lớn nhất; mobile xếp sidebar trước main; dark mode vẽ lại từng vùng thay vì đổi token.
- **Bằng chứng verify:** Sơ đồ areas + chuỗi areas từng breakpoint trong plan + screenshot mobile/tablet/desktop (thứ tự dọc đúng, main lớn nhất, dark mode đổi 1 lần).

## R-UIUX-51 — List & Detail: 2 pane cạnh nhau, bấm dòng nào detail đổi ngay tại chỗ, mobile 1 pane tại 1 thời điểm

- **Nguồn:** `david-mraz/HOC-DAVID-MRAZ-LIST-DETAIL-PANES.md` (C1 chính, phụ C6/C10). Mức xác minh: IG reel (4 pane + 3 mốc 560/980/1280 ghi đúng từ trích xuất; tên từng pane và code media query chính xác chưa xác minh).
- **Phạm vi:** Mọi màn danh sách + chi tiết (chi tiết trận đấu, chi tiết cầu thủ, chi tiết tour/dịch vụ, admin).
- **Ngoại lệ cho phép:** Danh sách ngắn (≤5 dòng) thì không cần 2 pane — mở chi tiết dạng modal/sheet; màn hình chỉ xem chi tiết (link trực tiếp) thì không cần pane list.
- **Cách thực thi:** 2 pane cạnh nhau trên 1 màn hình: list (trái) + detail (phải); bấm dòng nào, detail đổi ngay tại chỗ, list giữ nguyên vị trí cuộn; responsive theo breakpoint: mobile chỉ hiện 1 pane tại 1 thời điểm (chuyển qua lại bằng bấm/quay lại), tablet 560px mở 2 pane hẹp, laptop 980px + desktop 1280px mở đủ 4 pane; pane chính rộng nhất, pane phụ thu hẹp không tranh chỗ với detail.
- **Tiêu chí fail:** Bấm dòng list mà mở trang mới (mất vị trí cuộn); mobile hiện 2 pane chồng nhau; pane phụ rộng bằng hoặc hơn detail; chuyển pane không có nút quay lại.
- **Bằng chứng verify:** Screenshot ở 390px / 768px / 1280px (số pane đúng mốc) + test tay: bấm 3 dòng liên tiếp, detail đổi tại chỗ, list không nhảy cuộn.

## R-UIUX-52 — Container Queries: component tự đổi layout theo bề rộng của chính nó, không đo viewport

- **Nguồn:** `david-mraz/HOC-DAVID-MRAZ-CONTAINER-QUERIES.md` (C5 chính, phụ C10/C4). Mức xác minh: IG reel (1 component + 3 mốc MINI/STANDARD/EXPANDED + dải 200–600px ghi đúng từ trích xuất; code `@container` chính xác chưa xác minh).
- **Phạm vi:** Mọi component tái dùng đặt ở nhiều chỗ khác nhau (card, widget số liệu, panel cầu thủ, chip thống kê).
- **Ngoại lệ cho phép:** Component chỉ xuất hiện ở 1 chỗ duy nhất thì dùng breakpoint viewport cho đơn giản; trình duyệt đích không hỗ trợ container queries thì dùng breakpoint + biến thể class.
- **Cách thực thi:** Component đo bề rộng của chính container chứa nó (`container-type: inline-size` + `@container`), không đo viewport: MINI <240px chỉ hiện tối thiểu (ảnh + tên), STANDARD 240–389px thêm thông tin phụ, EXPANDED >389px hiện đầy đủ; 1 component, 3 trạng thái theo container — đặt ở đâu cũng tự đúng, không cần biến thể riêng; đặt tên mốc theo nội dung (MINI/STANDARD/EXPANDED), không theo số px trần.
- **Tiêu chí fail:** Component đo viewport thay vì container; cùng 1 component phải viết 2 biến thể riêng cho 2 chỗ đặt; mốc đặt tên bằng số px; nội dung tràn khi container hẹp.
- **Bằng chứng verify:** Đặt cùng 1 component vào 2 container rộng khác nhau, screenshot cả 2 (layout đổi theo container, không tràn) + grep: component dùng `@container`, không dùng media query viewport cho nội dung trong component.

## R-UIUX-53 — Bento Skyline: bento 5 breakpoint, Ultra không kéo giãn khối cũ; khối dọc skyline làm trục

- **Nguồn:** `david-mraz/HOC-DAVID-MRAZ-BENTO-SKYLINE.md` (C1 chính, phụ C4/C10). Mức xác minh: IG reel (5 breakpoint + 9 khối + slider 480–1280 ghi đúng từ trích xuất; chuỗi areas chính xác từng breakpoint và mốc Ultra bằng bao nhiêu px chưa xác minh).
- **Phạm vi:** Màn hình chính dạng bento (dashboard, HUD, trang tổng quan) khi có màn rất rộng.
- **Ngoại lệ cho phép:** Không có màn Ultra (màn lớn nhất ≤1280px) thì chỉ cần 4 breakpoint như Bento Grid; không có khối dọc phù hợp (số liệu theo cột) thì không bắt buộc khối skyline.
- **Cách thực thi:** Thêm breakpoint thứ 5 — Ultra (>1280px): Ultra không kéo giãn khối cũ mà thêm cột / đổi areas để khối xếp lại, hero giữ tỉ lệ, khoảng trắng được lấp bằng khối phụ; thêm khối SKYLINE: khối dọc cao (kiểu đường chân trời/tháp số liệu) làm trục dọc cho grid — neo chiều cao, mắt có đường quét dọc; các khối STAT/CHART/LIST/QUOTE/CTA xếp quanh nó; 1 grid, named areas, mỗi breakpoint chỉ đổi columns + areas.
- **Tiêu chí fail:** Màn Ultra chỉ kéo giãn khối cũ (hero méo, khoảng trắng lớn); không có trục dọc, mắt không có đường quét; breakpoint Ultra không có areas riêng.
- **Bằng chứng verify:** Screenshot ở 5 mốc (khối xếp lại đúng, hero giữ tỉ lệ, không khoảng trắng lớn) + plan ghi areas từng breakpoint.

## R-UIUX-54 — Expanding Bento: bấm ô mở rộng ngay trong grid, kéo mép resize, ô mở rộng hiện thêm 1 lớp thông tin

- **Nguồn:** `david-mraz/HOC-DAVID-MRAZ-EXPANDING-BENTO.md` (C1 chính, phụ C7/C5). Mức xác minh: IG reel (6 card + tap-to-expand + drag-resize + dải breakpoint 789–968px + areas trong code ghi đúng từ trích xuất; cơ chế mở rộng chính xác chưa xác minh).
- **Phạm vi:** Dashboard/bento có ô cần xem chi tiết mà không rời trang (thống kê, biểu đồ, panel cầu thủ).
- **Ngoại lệ cho phép:** Ô chỉ có 1 số duy nhất (không có lớp thông tin thứ 2) thì không cần mở rộng — mở rộng mà không thêm gì là thừa; màn hình mobile 1 cột thì mở rộng = cuộn tới ô đó thay vì đổi grid.
- **Cách thực thi:** Bấm 1 ô → ô đó mở rộng ngay trong grid (chiếm thêm cột/hàng), các ô còn lại tự xếp lại quanh nó — không rời trang, không che hết dashboard; kéo mép ô để resize tay (người dùng tự quyết ô nào to); motion mở rộng kể chuyện (ô nở ra từ vị trí cũ, các ô khác trượt sang chỗ mới — không nhảy đột ngột); ô mở rộng hiện thêm 1 lớp thông tin (chi tiết/biểu đồ), ô thường chỉ hiện số chính — đúng nguyên tắc MINI/STANDARD/EXPANDED của Container Queries (R-UIUX-52).
- **Tiêu chí fail:** Mở rộng ô mà rời trang hoặc che hết dashboard; các ô khác nhảy vị trí đột ngột không có motion; ô mở rộng không thêm thông tin gì; không có cách thu lại ô.
- **Bằng chứng verify:** Video/test tay: bấm 1 ô (mở rộng tại chỗ, các ô khác trượt mượt), kéo mép resize được, bấm lại thu về; screenshot ô thường vs ô mở rộng (lớp thông tin thêm vào nhìn thấy được).

## R-UIUX-55 — Responsive Grid: 1 grid, named areas, 1 điểm gãy; vẽ sơ đồ vùng trước khi viết code

- **Nguồn:** `david-mraz/HOC-DAVID-MRAZ-RESPONSIVE-GRID.md` (C4 chính, phụ C1/C10). Mức xác minh: IG reel (6 vùng + named areas + breakpoint 480px ghi đúng từ trích xuất; code areas chính xác chưa xác minh).
- **Phạm vi:** Mọi layout grid responsive (clone, viewer, mọi dự án).
- **Ngoại lệ cho phép:** Layout chỉ 1 cột mọi cỡ màn hình thì không cần areas; điểm gãy 480px đổi theo nội dung thật (mốc mobile của sản phẩm), không cứng 480px.
- **Cách thực thi:** 1 grid duy nhất, đặt tên vùng bằng `grid-template-areas` (header / nav / main / widget / statistics / footer); media query gãy ở 480px: dưới 480px xếp dọc 1 cột, trên 480px mở nhiều cột — 1 điểm gãy duy nhất cho 2 trạng thái, không làm 2 layout riêng; vẽ sơ đồ vùng trước khi viết code — quyết vị trí từng vùng rồi mới gõ CSS.
- **Tiêu chí fail:** 2 layout riêng cho mobile/desktop thay vì 1 grid; vùng không có tên; nhiều điểm gãy không lý do; code viết trước khi có sơ đồ vùng.
- **Bằng chứng verify:** Sơ đồ vùng trong plan + screenshot dưới/trên 480px (1 cột dọc vs nhiều cột, đúng thứ tự đọc) + grep: 1 grid, areas có tên.

## R-UIUX-56 — Scroll Snap: cuộn dừng đúng điểm, mandatory không proximity, indicator theo snap event

- **Nguồn:** `david-mraz/HOC-DAVID-MRAZ-SCROLL-SNAP.md` (C7 chính, phụ C6/C10). Mức xác minh: IG reel — xác minh một phần (bài đăng thật, tác giả/ngày/caption khớp qua post_url lookup; media: null nên giá trị CSS cụ thể trong demo chưa xác minh).
- **Phạm vi:** Mọi vùng cuộn theo item (carousel, timeline, map, danh sách ngang).
- **Ngoại lệ cho phép:** Vùng cuộn tự do để so sánh (canvas nhiều màn hình) thì dùng `proximity` hoặc không snap — xem R-UIUX-58; danh sách dọc dài (feed, bảng) thì không snap từng dòng.
- **Cách thực thi:** Bật scroll snap trên container: `scroll-snap-type: x mandatory` (cuộn ngang) hoặc `y mandatory` (cuộn dọc); mỗi item `scroll-snap-align: start` (canh lề đầu — hợp layout đọc từ trái sang) hoặc `center` (khi item là hero cần căn giữa); dùng `mandatory` (không phải `proximity`): bắt buộc dừng đúng điểm sau mỗi lần vuốt — `proximity` chỉ gợi ý, vẫn dừng lưng chừng khi vuốt nhẹ; kèm `scroll-behavior: smooth` cho nút bấm nhảy tới item (dot, mũi tên), nhưng tôn trọng `prefers-reduced-motion`; gắn indicator theo snap event (IntersectionObserver hoặc `scrollend`), không đoán vị trí bằng scroll offset thô.
- **Tiêu chí fail:** Dùng `proximity` cho carousel (dừng lưng chừng); item không có `scroll-snap-align`; indicator tính bằng scroll offset thô (lệch khi vuốt nhanh); smooth scroll không tắt khi reduced-motion.
- **Bằng chứng verify:** Test tay: vuốt nhẹ + vuốt mạnh đều dừng đúng item; indicator đổi đúng item đang xem; bật reduced-motion, smooth scroll tắt.

## R-UIUX-57 — Island Carousel: thu carousel về island pill, mở ra khi cần, morph từ đúng vị trí item

- **Nguồn:** `david-mraz/HOC-DAVID-MRAZ-ISLAND-CAROUSEL-0927.md` (C7 chính, phụ C1/C5). Mức xác minh: IG reel — xác minh một phần (bài đăng thật, tác giả/ngày/caption khớp qua post_url lookup; media: null nên hình dạng island lúc thu gọn, cách mở rộng, số item hiển thị chưa xác minh).
- **Phạm vi:** Carousel phụ trên màn hình chính (highlights, khoảnh khắc chính, gợi ý) khi không muốn nó chiếm cả màn hình.
- **Ngoại lệ cho phép:** Carousel là nội dung chính của màn hình thì hiện đầy đủ, không thu về island; chỉ có 1 item thì không cần carousel.
- **Cách thực thi:** Thu carousel về dạng island: một pill/thanh nhỏ gọn (kiểu Dynamic Island) chỉ hiện item hiện tại + hướng vuốt; bấm/vuốt thì mở rộng thành carousel đầy đủ; bên trong island dùng scroll snap (`scroll-snap-type: x mandatory`, item `scroll-snap-align: center`) để mỗi lần vuốt là đúng 1 item; morph có chủ đích: island nở ra từ vị trí item đang xem, thu lại về đúng vị trí đó khi đóng (không teleport về góc màn hình); indicator nằm ngay trong island (số "2/5" hoặc dot), không để rời ra ngoài.
- **Tiêu chí fail:** Island mở ra ở vị trí khác với item đang xem; đóng island mà nhảy về góc màn hình; mỗi vuốt không đúng 1 item; indicator nằm ngoài island, rời khỏi ngữ cảnh.
- **Bằng chứng verify:** Test tay: thu gọn → mở rộng (nở ra từ đúng vị trí item), vuốt từng item (snap đúng 1 item), đóng (thu về đúng vị trí); indicator "x/y" nằm trong island.

## R-UIUX-58 — Multi-screen canvas: phân biệt snap mode với free mode, đặt tên pattern trước khi build

- **Nguồn:** `david-mraz/HOC-DAVID-MRAZ-ISLAND-CAROUSEL-1030.md` (C7 chính, phụ C1/C6). Mức xác minh: IG reel — xác minh một phần (bài đăng thật, tác giả/ngày/caption khớp qua post_url lookup; media: null nên demo trong video có phải cùng demo island carousel bản 09-27 hay không chưa xác minh — file riêng vì caption bản này nhấn scroll snap + multi screen canvas, không nhắc island carousel).
- **Phạm vi:** Vùng cuộn chứa nhiều màn hình/canvas để so sánh (so sánh 2 đội, 2 trận, 2 phương án).
- **Ngoại lệ cho phép:** Chỉ có 1 màn hình thì không cần phân biệt 2 chế độ; carousel thuần (không so sánh) thì chỉ dùng snap mode — xem R-UIUX-56/R-UIUX-57.
- **Cách thực thi:** Chọn một ứng dụng chuẩn của scroll snap làm mẫu cho cả hệ thống rồi nhân bản pattern đó: container `scroll-snap-type: x mandatory`, item `scroll-snap-align: start` (list) hoặc `center` (hero/canvas); phân biệt rõ 2 chế độ: snap mode (carousel, island — mỗi vuốt 1 item) vs free mode (canvas nhiều màn hình — cuộn tự do để so sánh, chỉ snap khi thả tay gần điểm dừng, dùng `proximity`); đặt tên pattern trước khi build ("island carousel", "multi-screen canvas") để AI builder sinh đúng component — đúng ý bài Scroll Patterns (R-UIUX-62); mọi snap trong cùng 1 app dùng chung timing/easing, không mỗi chỗ một kiểu.
- **Tiêu chí fail:** 1 app có 2 kiểu snap khác timing/easing; canvas so sánh bị ép snap mandatory (không cuộn tự do được); pattern không có tên trong plan (AI sinh sai component).
- **Bằng chứng verify:** Bảng pattern cuộn của app ghi rõ chế độ từng vùng (snap/free) + test tay: canvas so sánh cuộn tự do được, carousel snap đúng 1 item; timing/easing giống nhau mọi chỗ.

## R-UIUX-59 — macOS Dock: magnification theo khoảng cách thật từ con trỏ, tối đa ~1.5–2x, glass là trang trí

- **Nguồn:** `david-mraz/HOC-DAVID-MRAZ-MACOS-DOCK.md` (C7 chính, phụ C5/C10). Mức xác minh: IG reel — xác minh một phần (bài đăng thật, tác giả/ngày/caption khớp qua post_url lookup; media: null nên hệ số phóng to, vùng ảnh hưởng, hiệu ứng liquid glass cụ thể chưa xác minh — ngưỡng 1.5–2x là thực hành chung, không phải số của video).
- **Phạm vi:** Thanh công cụ/icon dọc/ngang có nhiều mục (dock, toolbar, thanh tab) trên desktop.
- **Ngoại lệ cho phép:** Màn hình cảm ứng (không có con trỏ) thì không dùng magnification — dùng tap + label; dock ít hơn 4 icon thì phóng to không tạo khác biệt, không cần làm.
- **Cách thực thi:** Magnification theo khoảng cách: icon gần con trỏ nhất phóng to nhất, icon càng xa càng nhỏ dần (falloff mượt, thường ảnh hưởng 1–2 icon mỗi bên); dùng `transform: scale()` + `transform-origin: bottom` để icon "mọc" lên từ đáy dock, không trôi khỏi vị trí; tính theo khoảng cách thật từ con trỏ (mousemove → khoảng cách tới tâm mỗi icon), không phải hover on/off nhị phân — nhị phân thì icon nhảy cỡ đột ngột; liquid glass: nền dock kính mờ (`backdrop-filter: blur` + gradient sáng viền), icon phản chiếu nhẹ — nhưng glass là lớp trang trí, magnification mới là phần tương tác; làm magnification trước, glass sau; giới hạn: chỉ phóng to tối đa ~1.5–2x icon gốc.
- **Tiêu chí fail:** Magnification theo hover on/off nhị phân (nhảy cỡ); phóng to quá 2x (icon che nhau, dock nhảy chiều cao liên tục); làm glass trước, magnification sau hoặc không có magnification; icon trôi khỏi vị trí khi phóng to.
- **Bằng chứng verify:** Video/test tay rê chuột qua dock (icon gần to nhất, xa nhỏ dần, không nhảy cỡ, không che nhau) + reduced-motion tắt magnification.

## R-UIUX-60 — Card Stack: chồng lệch + mờ dần, xòe khi cần, đếm rõ số lượng, cho quay lại

- **Nguồn:** `david-mraz/HOC-DAVID-MRAZ-CARD-STACK.md` (C7 chính, phụ C5/C1). Mức xác minh: IG reel — xác minh một phần (bài đăng thật, tác giả/ngày/caption khớp qua post_url lookup; media: null nên số thẻ trong stack, độ lệch từng lớp, hướng xòe chưa xác minh).
- **Phạm vi:** Nhóm thẻ cùng loại cần xem từng cái một (so sánh cầu thủ, thẻ trận đấu, gợi ý).
- **Ngoại lệ cho phép:** Chỉ có 1–2 thẻ thì không cần stack — hiện thẳng; danh sách cần quét nhanh toàn bộ thì dùng list/grid thay vì stack.
- **Cách thực thi:** Stack mặc định: các thẻ chồng lên nhau, mỗi lớp lệch 1 chút (translateY + scale nhỏ dần + mờ dần) để lộ "còn nữa"; chỉ thẻ trên cùng tương tác được; xòe khi cần: bấm/vuốt thì thẻ trên cùng trượt ra (theo hướng vuốt), thẻ kế tiếp scale lên 1.0 và sáng lên — chuyển đổi ~200–300ms, có easing, không nhảy; đếm rõ: ghi "3/8" hoặc chấm số lượng ngay trên stack — micro-interaction không thay được con số; quay lại được: cho phép vuốt ngược / nút hoàn tác để lấy lại thẻ vừa bỏ qua; stack mà chỉ đi 1 chiều thì người dùng sợ bỏ lỡ nên không dám vuốt.
- **Tiêu chí fail:** Không ghi số lượng còn lại; thẻ trượt ra không có easing (nhảy); không có cách quay lại thẻ đã bỏ; thẻ dưới cùng cũng bấm được (tương tác nhầm).
- **Bằng chứng verify:** Test tay: vuốt 3 thẻ (thẻ kế tiếp sáng lên đúng lúc), số "x/y" đổi đúng, vuốt ngược/hoàn tác lấy lại được thẻ vừa bỏ.

## R-UIUX-61 — FAB: 1 nút nổi / 1 màn hình, 1 hành động chính, không che nội dung, ẩn/hiện theo hướng cuộn

- **Nguồn:** `david-mraz/HOC-DAVID-MRAZ-FAB.md` (C10 chính, phụ C5/C7). Mức xác minh: IG reel — xác minh một phần (bài đăng thật, tác giả/ngày/caption khớp qua post_url lookup; media: null nên FAB mở ra mấy action phụ, icon đổi thành gì khi mở, vị trí đặt chưa xác minh).
- **Phạm vi:** Màn hình mobile có 1 hành động chính lặp lại (tạo mới, gọi, chia sẻ).
- **Ngoại lệ cho phép:** Màn hình đã có bottom nav chứa hành động chính thì không cần FAB (tránh 2 nút cùng việc); desktop thì dùng nút thường trong toolbar thay vì FAB nổi.
- **Cách thực thi:** 1 FAB / màn hình, 1 hành động chính duy nhất — nút tròn 56px (chuẩn Material), đặt góc dưới phải (tay thuận phải), cách mép ≥16px, cách bottom nav (nếu có) 1 khoảng đủ để không đè lên; mở rộng có chủ đích: nếu cần thêm action phụ thì FAB bung thành speed dial (tối đa 3–4 action, label chữ rõ, không chỉ icon); icon chính đổi thành ✕ khi mở; bấm ra ngoài thì đóng; không che nội dung quan trọng: FAB không đè lên text đang đọc, không đè lên bottom nav, không đè lên toast; khi cuộn tới cuối trang mà FAB che footer thì cho FAB ẩn/hiện theo hướng cuộn (cuộn xuống ẩn, cuộn lên hiện); motion kể trạng thái: FAB xuất hiện bằng scale từ 0→1 (không fade đơn thuần), bung speed dial stagger từng action ~30ms; reduced-motion thì tắt stagger, chỉ hiện/ẩn.
- **Tiêu chí fail:** 2 FAB trên 1 màn hình; FAB che text/bottom nav/toast; speed dial quá 4 action hoặc không có label chữ; FAB không ẩn khi che footer ở cuối trang; icon chính không đổi khi mở speed dial.
- **Bằng chứng verify:** Screenshot mobile: FAB góc dưới phải, không đè nội dung; test tay: bung speed dial (≤4 action có label), bấm ra ngoài đóng, cuộn xuống FAB ẩn, cuộn lên FAB hiện.

## R-UIUX-62 — Scroll Patterns: đặt tên pattern trước khi prompt, 1 app 1 bảng pattern cho mọi vùng cuộn

- **Nguồn:** `david-mraz/HOC-DAVID-MRAZ-SCROLL-PATTERNS.md` (C6 chính, phụ C7/C10). Mức xác minh: Threads — xác minh một phần (bài đăng thật, tác giả/ngày/caption khớp qua post_url lookup; danh sách các pattern cụ thể trong video chưa xác minh — bài học chỉ dựa trên điểm caption khẳng định).
- **Phạm vi:** Mọi vùng cuộn trong app, đặc biệt khi build bằng AI (prompt cho AI builder) và khi review.
- **Ngoại lệ cho phép:** App chỉ có 1 vùng cuộn duy nhất (trang đọc dài) thì không cần bảng pattern — ghi 1 dòng trong plan là đủ.
- **Cách thực thi:** Đặt tên pattern trước khi prompt: gọi đúng tên kiểu cuộn mình muốn ("scroll snap mandatory, align start", "horizontal free scroll", "vertical list, no snap") thay vì tả cảm giác ("trượt mượt"); 1 app, 1 bảng pattern: liệt kê mọi vùng cuộn của app, gán mỗi vùng 1 pattern đã đặt tên — bảng này là chuẩn để prompt AI và để QC đối chiếu; mô tả bằng thuộc tính, không bằng tính từ: snap-type (mandatory/proximity/none) + hướng (x/y) + align (start/center) + item có đều nhau không — 4 thuộc tính này mô tả đủ 1 pattern cuộn; áp cho cả 2 phía: prompt cho AI builder VÀ brief cho người review — cùng 1 bảng tên, không 2 ngôn ngữ khác nhau.
- **Tiêu chí fail:** Prompt tả cảm giác thay vì tên pattern; 2 vùng cuộn cùng kiểu nhưng gọi 2 tên khác nhau; bảng pattern thiếu vùng cuộn (AI tự chọn kiểu sai); review dùng ngôn ngữ khác với prompt.
- **Bằng chứng verify:** Bảng pattern cuộn trong plan (đủ mọi vùng, đủ 4 thuộc tính mỗi vùng) + đối chiếu code: mỗi vùng cuộn khớp đúng pattern đã đặt tên.

## R-UIUX-63 — Profile Card: 1 thứ tự đọc duy nhất, số liệu kèm nhãn, tags ≤5 chip, 1 CTA, token từ 1 file design

- **Nguồn:** `david-mraz/HOC-DAVID-MRAZ-PROFILE-CARD.md` (C5 chính, phụ C1/C2). Mức xác minh: Facebook reel — đã xác minh (nội dung + caption + số liệu đọc từ facebook-cli post read thật; file `design.md` tương thích ra sao và breakpoint nào chưa xác minh).
- **Phạm vi:** Mọi card hồ sơ (cầu thủ, đội, người dùng, tác giả).
- **Ngoại lệ cho phép:** Card chỉ để nhận diện nhanh (avatar + tên trong list) thì không cần đủ thứ tự đọc đầy đủ; số liệu không có thì để BLANK, không bịa số.
- **Cách thực thi:** 1 thứ tự đọc duy nhất, từ trên xuống: tên → chức danh + công ty → 1 câu mô tả việc đang làm → tags kỹ năng → số liệu có nhãn → 1 CTA duy nhất; số liệu luôn đi kèm nhãn và đơn vị thời gian: "Experiments this week: 12" (không để số trơ trọi), "45 projects" (tổng tích lũy) — 2 loại số khác nhau thì nhãn phải khác nhau, không xếp chung 1 hàng như nhau; tags kỹ năng là chip ngắn (PyTorch, CUDA, Transformers, BLIP), không phải câu dài; quá 4–5 tags thì gom lại, không để tràn 2 hàng; CTA chỉ 1 nút chính ("View a call") — mọi link phụ lùi về nền; responsive + `design.md`: card đọc token từ 1 file design.md duy nhất (màu, cỡ chữ, radius) thay vì ghi cứng — đổi theme là đổi file design, không sửa từng card.
- **Tiêu chí fail:** Số liệu không có nhãn/đơn vị thời gian; 2 loại số khác nhau xếp chung 1 hàng như nhau; tags tràn 2 hàng; 2 CTA ngang hàng tranh nhau; token ghi cứng trong card thay vì đọc từ design file.
- **Bằng chứng verify:** Screenshot card (thứ tự đọc 1 chiều, số có nhãn, tags ≤5 chip, đúng 1 CTA) + grep: card không có mã màu/px cứng, token đọc từ 1 file design.

## R-UIUX-64 — Drag & Drop Kanban: 3 cột = 3 trạng thái, thẻ 1 component, phản hồi 3 nhịp, kéo là đổi trạng thái thật

- **Nguồn:** `david-mraz/HOC-DAVID-MRAZ-DRAG-DROP-ASANA.md` (C7 chính, phụ C5/C6). Mức xác minh: Threads — đã xác minh (caption + toàn bộ cấu trúc bảng/thẻ/tag/hành vi kéo đọc từ tóm tắt trang Threads thật; code chi tiết sau paywall chưa xác minh; trạng thái thẻ sau khi thả có lưu lại không chưa xác minh).
- **Phạm vi:** Mọi bảng kanban / kéo-thả đổi trạng thái (task, pipeline, phân loại).
- **Ngoại lệ cho phép:** Chỉ có 2 trạng thái thì dùng toggle/switch thay vì kéo-thả; màn hình cảm ứng nhỏ thì dùng nút "chuyển sang…" thay vì kéo (kéo chỉ là 1 trong 2 cách).
- **Cách thực thi:** 3 cột = 3 trạng thái, hiện cùng lúc (To Do / Doing / Done) — trạng thái là vị trí, không phải field ẩn trong form; thẻ 1 component duy nhất: tên việc + 1 tag phân loại (Frontend / Backend / Research / Marketing) — tag bằng màu + chữ, không chỉ màu (người mù màu vẫn đọc được); phản hồi 3 nhịp: (1) lúc cầm: thẻ nổi lên + hơi nghiêng/phóng to nhẹ; (2) lúc rê qua cột: cột đích highlight (viền/sáng nền); (3) lúc thả: hiệu ứng "swoosh" + thẻ khớp vào vị trí mới — thiếu 1 trong 3 nhịp thì người dùng không chắc thao tác đã nhận; kéo là đổi trạng thái thật (không phải chỉ đổi hình): thả vào Done thì trạng thái dữ liệu đổi theo; load lại trang vẫn ở Done; mobile: kéo–thả bằng chạm giữ (long-press) rồi kéo; phải có phương án dự phòng (nút "chuyển sang…" hoặc vuốt) cho người không kéo được.
- **Tiêu chí fail:** Thiếu 1 trong 3 nhịp phản hồi; tag chỉ phân biệt bằng màu; thả xong load lại trang thì thẻ về cột cũ (trạng thái không lưu); mobile chỉ có kéo, không có cách khác.
- **Bằng chứng verify:** Test tay: kéo 1 thẻ qua 3 cột (đủ 3 nhịp phản hồi), load lại trang (thẻ vẫn ở cột mới), tag đọc được khi tắt màu (grayscale); mobile: long-press kéo được + nút dự phòng hoạt động.

## R-UIUX-65 — Pagination: 3 kiểu xem theo ngữ cảnh, skeleton khi chuyển trang, thu gọn quá 7 trang

- **Nguồn:** `david-mraz/HOC-DAVID-MRAZ-PAGINATION-COSMIC-ATLAS.md` (C6 chính, phụ C9/C3). Mức xác minh: Threads — đã xác minh (caption + 3 kiểu xem + hành vi chuyển trang + skeleton/theme đọc từ tóm tắt trang Threads thật; code chi tiết chưa xác minh — link trong comment chỉ mở 24h, hết hạn từ 2026-04-24; mỗi kiểu xem hiển thị cụ thể ra sao ngoài tên gọi chưa xác minh).
- **Phạm vi:** Mọi danh sách phân trang (bảng, danh sách trận đấu, kết quả tìm kiếm).
- **Ngoại lệ cho phép:** Danh sách ≤1 trang thì không hiện phân trang; danh sách vô hạn (feed) thì dùng infinite scroll thay vì phân trang.
- **Cách thực thi:** Cho 3 kiểu xem, mặc định 1 kiểu theo ngữ cảnh: Classic (số trang + mũi tên) khi tổng số trang vừa phải (≤7) và người dùng cần nhảy tới trang cụ thể; Counter ("Trang 3 / 12") khi danh sách dài, chỉ cần biết vị trí + tổng số — gọn nhất trên mobile; Dots (chấm tròn) khi danh sách là carousel/gallery, vị trí tương đối quan trọng hơn số tuyệt đối; skeleton loading khi chuyển trang: khung thẻ giữ nguyên vị trí/kích thước, chỉ shimmer — không màn hình trắng, không layout nhảy; theme selector: đổi theme (dark/light) đổi cả phân trang theo token, không vẽ lại riêng; mũi tên Trước/Sau luôn có, tap ≥44px, trang hiện tại nhìn 1 phát là biết (đậm / nền khác / không bấm được nữa); không hiện tất cả số trang: quá 7 trang thì thu gọn (1 … 4 5 6 … 12), không bao giờ hiện 20 số.
- **Tiêu chí fail:** 1 kiểu phân trang cho mọi ngữ cảnh; chuyển trang hiện màn trắng hoặc layout nhảy; hiện đủ 20 số trang; trang hiện tại không phân biệt được; mũi tên Trước/Sau tap <44px.
- **Bằng chứng verify:** Screenshot 3 kiểu xem (đúng ngữ cảnh từng kiểu) + test tay chuyển trang (skeleton giữ layout, không trắng màn hình) + danh sách 20 trang chỉ hiện dạng thu gọn.

## R-UIUX-66 — Mobile Login: chỉ 2 field, Google + Apple ngang hàng, password có nút hiện/ẩn, lỗi chỉ đúng field

- **Nguồn:** `david-mraz/HOC-DAVID-MRAZ-MOBILE-LOGIN.md` (C8 chính, phụ C10/C11). Mức xác minh: Threads — đã xác minh (caption + toàn bộ thành phần màn hình + voiceover đọc từ tóm tắt trang Threads thật; code chi tiết chưa xác minh; màn hình xử lý lỗi/validation ra sao chưa xác minh).
- **Phạm vi:** Mọi màn hình đăng nhập mobile (clone, viewer, mọi dự án).
- **Ngoại lệ cho phép:** Đăng nhập chỉ có 1 cách (chỉ email hoặc chỉ SSO) thì không bắt buộc đủ Google + Apple; app không phát hành qua App Store thì Apple Sign-In không bắt buộc (nhưng có Google thì nên có Apple cho đủ cặp).
- **Cách thực thi:** Chỉ 2 field: email + password — không thêm field nào khác lên màn login (đăng ký là màn khác, đừng gộp); email điền sẵn khi biết trước (email đã lưu, không điền email mẫu của người khác); Google + Apple là 2 nút riêng, ngang hàng, dưới form chính — không giấu trong menu "thêm lựa chọn"; Apple bắt buộc có trên iOS nếu có Google (luật App Store); password có nút hiện/ẩn (mắt) — không có thì người dùng gõ sai không tự sửa được; nút đăng nhập 1 nút duy nhất, full-width, ≥44px chiều cao; link "Quên mật khẩu" là text link nhỏ, không phải nút thứ hai tranh chỗ với nút chính; lỗi phải chỉ đúng field: sai password thì báo ngay dưới field password ("Mật khẩu chưa đúng"), không báo chung chung "Đăng nhập thất bại" ở đầu trang.
- **Tiêu chí fail:** Quá 2 field trên màn login; Google/Apple giấu trong menu; password không có nút hiện/ẩn; 2 nút đăng nhập ngang hàng; lỗi báo chung chung ở đầu trang thay vì dưới đúng field; nút đăng nhập <44px.
- **Bằng chứng verify:** Screenshot màn login (đúng 2 field, 2 nút SSO ngang hàng, 1 nút chính full-width) + test tay: gõ sai password (báo lỗi ngay dưới field password, nút mắt hiện/ẩn hoạt động).

## R-UIUX-67 — AI Steppers: stepper luôn hiện 3 trạng thái, có tên bước, cho quay lại, chọn kiểu theo ngữ cảnh

- **Nguồn:** `david-mraz/HOC-DAVID-MRAZ-AI-STEPPERS.md` (C5 chính, phụ C1/C9). Mức xác minh: IG reel — đã xác minh (caption + tên 5 biến thể + 3 tên bước + "8 ways" đọc từ tóm tắt trang Instagram thật; 3 trong 8 cách còn lại, code chi tiết, từng biến thể hoạt động ra sao ngoài tên gọi chưa xác minh).
- **Phạm vi:** Mọi wizard/form nhiều bước (onboarding, tạo mới, thanh toán, cài đặt).
- **Ngoại lệ cho phép:** Chỉ 2 bước thì không cần stepper đầy đủ — dùng tiêu đề "Bước 1/2" + nút Tiếp/Quay lại; bước không cho quay lại (đã thanh toán) thì ghi rõ là không quay lại được, không giả vờ bấm được.
- **Cách thực thi:** Stepper luôn hiện 3 thứ: bước hiện tại (nổi nhất — đậm/màu nhấn/nhãn rõ), bước đã xong (tick ✓), bước chưa tới (mờ, không bấm được nếu chưa đủ điều kiện — hoặc bấm được thì ghi rõ); hiện tổng số bước + tên bước hiện tại: "Bước 2 / 4 — Configure", không chỉ hiện chấm tròn không nhãn; cho quay lại bước đã xong để sửa (bấm vào bước có tick) — wizard không phải đường 1 chiều; chọn 1 trong 8 kiểu theo ngữ cảnh, không dùng kiểu cầu kỳ cho wizard nghiêm túc: Classic Horizontal (số + tên bước nối bằng đường) mặc định cho form/wizard chuẩn; Segmented Bar (thanh chia đoạn) khi bước là tiến độ (upload, xử lý); Chevron Path (mũi tên nối tiếp) khi các bước có quan hệ nhân–quả chặt; Hex Trail / Ring Pulse chỉ dùng cho demo/sản phẩm AI có tính trình diễn — không dùng cho form nghiêm túc; mobile: stepper thu gọn thành Counter ("Bước 2 / 4 — Configure") + thanh tiến độ mỏng — không cố nhét 4 tên bước lên 390px.
- **Tiêu chí fail:** Stepper chỉ có chấm tròn không nhãn/tổng số bước; bước hiện tại không nổi nhất; không cho quay lại bước đã xong; dùng Hex Trail/Ring Pulse cho form nghiêm túc; mobile nhét đủ 4 tên bước lên 390px.
- **Bằng chứng verify:** Screenshot wizard ở bước giữa (đủ 3 trạng thái, có "Bước x/y — Tên bước") + test tay: bấm bước đã xong quay lại sửa được; mobile 390px chỉ hiện Counter + thanh tiến độ.

## R-UIUX-68 — Sidebar dashboard: 3 tầng cố định logo → search → menu → profile, menu ≤7 mục, mobile thành bottom nav/drawer

- **Nguồn:** `david-mraz/HOC-DAVID-MRAZ-VERCEL-DASHBOARD.md` (C6 chính, phụ C5/C1). Mức xác minh: Threads — xác minh một phần (cấu trúc sidebar + toàn bộ mục menu + vị trí search/profile đọc từ tóm tắt trang Threads thật; video chỉ 1 giây, tĩnh, không có tương tác/state nào được demo; không có code để đối chiếu).
- **Phạm vi:** Mọi sidebar điều hướng dashboard/admin (clone admin, viewer, mọi dự án).
- **Ngoại lệ cho phép:** App chỉ có ≤3 mục thì không cần search trong sidebar; sidebar 1 tầng (chỉ menu) cho tool nội bộ đơn giản thì ghi rõ trong plan.
- **Cách thực thi:** Sidebar 3 tầng cố định, đúng thứ tự: (1) trên cùng: logo; (2) giữa: search rồi tới menu; (3) dưới cùng: profile — không đảo thứ tự; search đặt ngay dưới logo, trước menu — search là lối tắt, phải thấy trước khi quét menu; menu 6–7 mục tối đa, 1 mục active nổi bật (nền khác + chữ đậm + vạch chỉ báo bên trái) — quá 7 mục thì gom nhóm, không kéo sidebar dài ra; mục active là mục đang mở, không phải mục vừa bấm; profile ở góc dưới-trái, cố định (ảnh tròn + tên + email) — vị trí này là "neo tài khoản": bấm vào thì ra menu tài khoản/đăng xuất, không phải ra trang profile dài; sidebar thu gọn được trên màn hẹp: desktop sidebar đầy đủ; mobile thành bottom nav hoặc drawer (xem R-UIUX-46: bottom nav 3–5 tab) — không cố nhét 6 mục sidebar dọc lên 390px.
- **Tiêu chí fail:** Đảo thứ tự 3 tầng (profile lên trên, search xuống dưới); menu quá 7 mục không gom nhóm; active chỉ đổi màu chữ (không có nền/vạch — xem R-UIUX-41); profile không cố định ở góc dưới; mobile nhét nguyên sidebar dọc.
- **Bằng chứng verify:** Screenshot sidebar (đúng 3 tầng, search dưới logo, active có nền + vạch, profile góc dưới) + mobile 390px (bottom nav/drawer thay sidebar).

## R-UIUX-69 — Prompt component chuẩn: code chạy được + hướng dẫn porting + điểm chèn/thay thế + map token

- **Nguồn:** `lucian/HOC-LUCIAN-KHO-PROMPT.md` (C5 chính, phụ C1). Mức xác minh: website + GitHub README + API index.json — đã xác minh (gallery mở trực tiếp đủ 400 prompt 001–400; README đọc trực tiếp; API count 400, 27 categories); nội dung prompt đầy đủ từng element chưa mở (sau nút Copy prompt / file API {lang}/e/{id}.txt) — bài học chỉ dựa trên format + cách dùng đã xác minh.
- **Phạm vi:** Mọi component sinh bằng AI (clone, viewer, mọi dự án): khi nhờ AI làm 1 component cụ thể thì prompt phải theo mẫu này.
- **Ngoại lệ cho phép:** Component đã có sẵn trong design system nhà thì dùng component nhà, không prompt lại; prototype vứt đi (demo-only) thì prompt ngắn được, ghi rõ demo-only.
- **Cách thực thi:** Prompt 1 component phải có đủ 4 phần: (1) code chạy được của component mẫu (demo live đã thử trước khi chọn); (2) hướng dẫn porting (đưa vào framework/theme nào, đổi gì); (3) điểm chèn `[Insertion point]` + điểm thay thế `[Replacement target]` nếu thay component cũ; (4) bảng map token (`--ux-*` → biến theme dự án) — AI map xong phải báo lại đã đổi gì và cái gì chưa kiểm chứng được; hành vi mô tả bằng bước (wait/tap/hover/type/scroll...) như `@demo`, không bằng tính từ ("mượt", "đẹp"); CSS của component phải giới hạn phạm vi (class riêng, token riêng) để không rò sang component khác; màu chỉ lấy từ token registry (light + dark), không ghi hex cứng.
- **Tiêu chí fail:** Prompt chỉ có mô tả cảm tính, không có code mẫu; không ghi điểm chèn/thay thế (AI tự đoán vị trí); token không map (AI tự chọn màu); component sinh ra rò style sang component khác; AI không báo lại cái chưa kiểm chứng.
- **Bằng chứng verify:** Prompt đã dùng (đủ 4 phần) + code sinh ra chạy được + grep: không hex cứng mới, không selector rò ra ngoài component + báo cáo thay đổi của agent (đã đổi gì / chưa kiểm chứng gì).

## R-UIUX-70 — Nút phải có phản hồi nhìn thấy được + copy phải đổi trạng thái thật

- **Nguồn:** `lucian/HOC-LUCIAN-BUTTONS.md` (C5 chính, phụ C7). Mức xác minh: gallery — đã xác minh tiêu đề 24 prompt 001–024 (Buttons 12 + Toggles & Pickers 12) + reel AI xàm xí thấy trực tiếp 001/002/010/011; nội dung prompt đầy đủ từng nút chưa mở.
- **Phạm vi:** Mọi nút/toggle trong app (CTA, gửi, mua, copy, đăng nhập, công tắc, chip chọn).
- **Ngoại lệ cho phép:** Nút text-link điều hướng chỉ cần đổi màu + gạch chân (không cần scale/ripple); prototype demo-only thì ghi rõ.
- **Cách thực thi:** Mỗi nút có phản hồi bấm nhìn thấy được trong 150–250ms: scale 0.97 khi nhấn, ripple lan ra từ điểm bấm, morph icon, hoặc đổi icon/trạng thái — chọn 1 kiểu / 1 hệ thống, không mỗi nút 1 kiểu; copy xong thì icon đổi thành ✓ chỉ khi `clipboard.writeText` thành công, lỗi thì báo "Copy thất bại" + giữ icon copy (không bao giờ báo "đã copy" khi chưa copy); tải xuống hiện % tiến độ thật; like thì tim đổi trạng thái + số tăng; đủ 3 trạng thái idle / hover-press / disabled (disabled mờ 50% + `cursor:not-allowed`); shadow/glow theo luật design nhà hiện hành (audit F-01 chưa chốt — glow chỉ 1 điểm nhấn đã chọn, viewer giữ glow theo luật nhà), không tự chọn phe R-40.
- **Tiêu chí fail:** Nút bấm xong không đổi gì nhìn thấy được; báo "đã copy/thành công" khi thao tác chưa thành công; nút disabled nhìn như bấm được; mỗi nút 1 kiểu hiệu ứng khác nhau.
- **Bằng chứng verify:** Test tay bấm từng nút chính (thấy phản hồi trong 250ms) + test copy (dán ra có nội dung thật; tắt clipboard thì báo lỗi) + screenshot 3 trạng thái idle / hover-press / disabled.

## R-UIUX-71 — Input phải có label nổi + lỗi chỉ đúng field + search có gợi ý

- **Nguồn:** `lucian/HOC-LUCIAN-INPUTS-SEARCH.md` (C8 chính, phụ C5). Mức xác minh: gallery — đã xác minh tiêu đề 12 prompt 025–036 + reel AI xàm xí thấy trực tiếp 026/027/028/029/030; nội dung prompt đầy đủ từng input chưa mở.
- **Phạm vi:** Mọi form/search trong app (đăng nhập, đăng ký, tìm kiếm, filter, converter).
- **Ngoại lệ cho phép:** Ô ghi chú tự do 1 lần (không validate) thì label tĩnh là đủ; input chỉ đọc (readonly) không cần trạng thái lỗi.
- **Cách thực thi:** Label nổi lên theo viền khi focus/gõ (floating label) — không dùng placeholder làm label; lỗi báo ngay dưới ô sai (sai password thì báo dưới field password, không báo chung ở đầu trang); mã OTP 6 ô tự nhảy ô tiếp theo, ô sai tô đỏ riêng; số tiền tự format dấu phân cách khi gõ; search mở rộng khi focus + hiện gợi ý recent/suggested, focus ring bằng token (không `outline:none` mà không có chỉ báo thay thế); mobile: OTP mở đúng bàn phím số, search mở rộng toàn chiều rộng khi focus.
- **Tiêu chí fail:** Placeholder làm label (biến mất khi gõ); lỗi báo chung chung ở đầu trang; search không gợi ý, không focus ring; OTP không tự nhảy; số không tự format.
- **Bằng chứng verify:** Test tay: gõ sai 1 field (lỗi hiện đúng dưới field đó); tab tới ô search (thấy focus ring); gõ OTP (ô tự nhảy); gõ search (gợi ý hiện ra).

## R-UIUX-72 — Nav/tab active ≥2 dấu hiệu + trượt đồng bộ với nội dung

- **Nguồn:** `lucian/HOC-LUCIAN-MENUS-TABS.md` (C6 chính, phụ C5). Mức xác minh: gallery — đã xác minh tiêu đề 12 prompt 037–048; nội dung prompt đầy đủ từng menu/tab chưa mở.
- **Phạm vi:** Mọi điều hướng/tab trong app (nav chính, bottom nav, tab đổi nội dung, segment control, sidebar).
- **Ngoại lệ cho phép:** Trang chỉ có 1 nội dung duy nhất thì không cần tab; menu chỉ 2 mục thì dùng 2 nút thường, không cần pill trượt.
- **Cách thực thi:** Active ≥2 dấu hiệu cùng lúc: nền khác + chữ đậm + vạch/pill trượt (hoặc icon filled) — không bao giờ chỉ đổi màu chữ; active = trang/nội dung đang mở, không phải mục vừa bấm (sửa logic route trước khi sửa giao diện); tab đồng bộ với nội dung: vuốt nội dung thì gạch dưới/tab chạy theo, bấm tab thì nội dung trượt tới đúng vị trí; segment đổi đoạn thì dữ liệu bên dưới đổi theo, không để dữ liệu cũ ở lại; menu phụ (tài khoản, command palette `Ctrl+K`) mở trên lớp phủ riêng, bấm ra ngoài thì đóng; mobile: bottom tab 3–5 tab, quá 5 mục gom vào "More"/drawer.
- **Tiêu chí fail:** Active chỉ đổi màu; active kẹt ở trang trước sau khi chuyển trang; vuốt nội dung mà tab không chạy theo; menu phụ không đóng được bằng bấm ra ngoài; mobile nhét quá 5 tab dọc.
- **Bằng chứng verify:** Test tay: chuyển trang (tab active đổi theo route thật); mobile 390px (đếm dấu hiệu active ≥2); vuốt nội dung (tab chạy theo); bấm ra ngoài menu phụ (menu đóng).

## R-UIUX-73 — Nút 2 trạng thái: trạng thái đọc được + cập nhật lạc quan + overshoot + số cuộn

- **Nguồn:** `charles-liu/HOC-CHARLES-LIU-UNSLP-LIKE-BUTTON.md` (C7 chính, phụ C5/C9). Mức xác minh: reel Facebook đọc trực tiếp qua facebook-cli — owner_id 61587620532182 khớp profile id, transcript đầy đủ; 4 comments chưa đọc.
- **Phạm vi:** Mọi nút tương tác 1 chạm có 2 trạng thái (like, tim, bookmark, follow, favourite) trong feed/list của clone, viewer và mọi dự án.
- **Ngoại lệ cho phép:** Thao tác không đảo ngược được (thanh toán, xóa, gửi tiền) thì KHÔNG cập nhật lạc quan — phải chờ xác nhận thật; double-tap = like chỉ áp khi ảnh là nội dung chính của feed, ảnh trong form/detail cần tap để zoom thì không gán; âm thanh + particle tắt khi người dùng bật `prefers-reduced-motion` hoặc thiết bị đang im lặng.
- **Cách thực thi:** Theo đúng thứ tự 6 bước: (1) trạng thái đọc được ngay bằng màu + hình dạng — chỉ tô màu nhấn khi ĐÃ kích hoạt (tim đỏ chỉ khi đã like, chưa like thì rỗng); (2) bỏ spinner, cập nhật lạc quan — đổi trạng thái ngay khi bấm (< 250ms), đồng bộ server sau, lỗi thì hoàn tác + báo; (3) animate chuyển trạng thái + overshoot nhẹ khi thả tay; (4) số đếm cuộn lên/xuống thay vì nhảy khô, kèm tiếng tick nhỏ; (5) double-tap vào ảnh để like (hiện tim bay tại điểm bấm); (6) particle chỉ thêm cuối cùng như cá tính, không thay 5 bước trên. Roll count chỉ khi số thay đổi ±1 mỗi lần; số nhảy lớn do đồng bộ lại thì hiện số mới luôn.
- **Tiêu chí fail:** Nút bấm xong không đổi gì nhìn thấy được (chỉ hiện toast); tim đỏ sẵn cả khi chưa like; spinner chờ server cho thao tác 1 chạm; báo "đã thêm/đã copy" khi thao tác chưa thành công; số đếm nhảy khô; double-tap ảnh không làm gì trong feed.
- **Bằng chứng verify:** Test tay bấm từng nút 2 trạng thái (thấy đổi trạng thái < 250ms, không spinner) + tắt mạng sau khi bấm (thấy hoàn tác + báo lỗi, không kẹt ở trạng thái sai) + screenshot 2 trạng thái idle/active + đo thời gian phản hồi bằng Playwright (< 250ms).

## R-UIUX-74 — Công cụ AI làm nhanh 3 khâu màu/khung/asset — output AI phải qua đúng cổng kiểm của làm tay

- **Nguồn:** `memorisedly/HOC-MEMORISELY-AI-TOOLS.md` (C5 chính, phụ C3/C1). Mức xác minh: verified (tiêu đề + URL + mô tả video xác minh trực tiếp — 3 công cụ: Khroma.co, Uizard.io, remove.bg; tên kênh hiển thị trên trang video + ngày đăng chưa xác minh).
- **Phạm vi:** Mọi màn hình dùng công cụ AI hỗ trợ thiết kế (tạo bảng màu, biến sketch thành mockup, tách nền ảnh) trong clone, viewer và mọi dự án.
- **Ngoại lệ cho phép:** Thử nghiệm ý tưởng ở giai đoạn phác thảo thì không cần qua đủ cổng kiểm — nhưng bất cứ thứ gì đưa vào sản phẩm thì phải qua đủ cổng; ảnh minh họa AI cho trạng thái trống tuân theo ngoại lệ đã có của R-UIUX-15.
- **Cách thực thi:** Theo đúng 3 khâu, mỗi khâu có cổng kiểm riêng — (1) **Màu (AI tạo bảng màu):** chỉ bảng màu nào qua được contrast ≥4.5:1 + tỉ lệ 60–30–10 mới được đưa vào token registry; không đưa hex rời vào file (theo R-UIUX-01/05); (2) **Khung (AI biến sketch thành mockup):** coi output AI là wireframe có hình — tự sửa hierarchy bằng tay trước khi code (1 hero/câu hỏi quyết định + thứ tự đọc rõ), không bao giờ ship nguyên mockup AI; (3) **Asset (AI tách nền/xử lý ảnh):** chọn asset theo mood reference + 3 kiểm tra (phong cách khớp hệ thống / ánh sáng-màu khớp token / crop đúng tỉ lệ), tách nền xong thử trên cả nền sáng và nền tối trước khi dùng. Ghi rõ tên công cụ + ngày xác minh vào quy ước asset/màu của dự án (công cụ đổi chủ/đóng nhanh: Uizard về Miro 27/05/2024; remove.bg đóng dịch vụ độc lập 01/12/2026 — theo nguồn thứ cấp dẫn thông báo chính thức, chưa đối chiếu trực tiếp trang thông báo gốc).
- **Tiêu chí fail:** Bảng màu AI chưa qua contrast mà đã vào token registry; mockup AI ship nguyên không sửa hierarchy; asset tách nền chỉ thử 1 nền (sáng hoặc tối) rồi dùng cả 2; quy ước dự án vẫn ghi công cụ đã đóng/chuyển chủ.
- **Bằng chứng verify:** Bảng màu AI qua test contrast (≥4.5:1) + tỉ lệ 60–30–10 ghi trong token registry; mockup AI có bản sửa hierarchy tay trước khi code; asset có screenshot thử trên cả 2 nền; grep quy ước dự án: không còn tên công cụ đã đóng.

## R-UIUX-75 — Thiết kế quanh câu hỏi quyết định: hiện cái giúp quyết, ẩn cái còn lại sau 1 chạm có nhãn

- **Nguồn:** `uxpeak/HOC-UXPEAK-BAD-VS-GREAT.md` (C1 chính, phụ C6/C12). Mức xác minh: verified (mô tả video đọc trực tiếp — cùng 1 bài toán giải ở 4 cấp Junior → Mid → Senior → Staff; chi tiết từng cấp chưa xác minh — không có transcript/chapters; ngày đăng chưa xác minh).
- **Phạm vi:** Mọi màn hình có dữ liệu để người dùng ra quyết định (chọn tour, chọn phòng, so sánh gói, lọc kết quả, bảng số liệu) trong clone, viewer và mọi dự án.
- **Ngoại lệ cho phép:** Màn so sánh thì câu hỏi quyết định là cặp so sánh (hiện song song 2 cột, không ẩn 1 bên); màn feed giải trí thì câu hỏi là "xem tiếp hay dừng" (hiện nội dung tiếp theo là chính); người dùng chuyên nghiệp dùng hàng ngày thì mật độ cao + shortcut thắng "sạch" (theo nguyên tắc 1).
- **Cách thực thi:** Trước khi vẽ, viết câu hỏi quyết định của màn hình thành 1 dòng ("người dùng đang quyết cái gì?"); dữ liệu giúp trả lời câu hỏi đó hiện trực tiếp (≤2 chạm để quyết); phần còn lại gom nhóm hoặc ẩn sau 1 chạm có nhãn (label + số lượng, không bao giờ là vùng ẩn không tên); review bằng cách so 2 bản Junior (chỉ dọn visual) với Staff (đổi luồng quyết định) — bản Staff phải khác luồng, không chỉ khác màu/căn lề. Nguyên tắc nền: "less UI ≠ better UX — đôi khi UX tốt hơn nghĩa là hiện nhiều hơn, không phải ít hơn".
- **Tiêu chí fail:** Không viết được câu hỏi quyết định thành 1 dòng; dữ liệu quyết định cần ≥2 chạm mới thấy; vùng ẩn không có nhãn; test 5 giây không trả lời được "trang này giúp tôi quyết cái gì?".
- **Bằng chứng verify:** Câu hỏi quyết định ghi trong file bài học/design doc của màn hình + test 5 giây với 3 người (đều trả lời đúng câu hỏi quyết định) + screenshot 2 bản Junior/Staff kèm ghi chú luồng khác nhau ở đâu.

## R-UIUX-76 — Chấm UI và UX riêng bằng ma trận 2×2 (không gộp thành 1 điểm "đẹp")

- **Nguồn:** `maisha/HOC-MAISHA-EP01-UIUX-LA-GI.md` (C1 chính, phụ C6/C12). Mức xác minh: verified (mô tả + chapters đọc trực tiếp; lời thoại/hình minh họa trong video chưa nghe trực tiếp; ngày đăng chưa xác minh).
- **Phạm vi:** Mọi màn hình khi review/nhận xét (clone, viewer, mọi dự án) — dùng thay cho nhận xét chung chung "đẹp/xấu".
- **Ngoại lệ cho phép:** Màn hình thuần thương hiệu/splash (UI + 1 việc UX duy nhất: "nhận ra thương hiệu trong 2 giây") thì chỉ chấm 1 ô UX đó.
- **Cách thực thi:** Mỗi màn hình trả lời 2 câu hỏi độc lập — "nhìn có rõ/đẹp không?" (UI) và "làm được việc không?" (UX); chỉ pass khi cả 2 đều tốt; 1 tốt + 1 xấu vẫn phải sửa nửa xấu (không bù bằng nửa tốt). Ghi kết quả dạng ma trận 2×2 trong review: UI tốt/xấu × UX tốt/xấu + bằng chứng từng ô (screenshot cho UI, test thao tác cho UX).
- **Tiêu chí fail:** Màn hình ký duyệt khi chỉ 1 nửa tốt; review chỉ nói "nhìn đẹp" mà không test thao tác; lỗi UX được lấp bằng "nhưng nhìn đẹp".
- **Bằng chứng verify:** Review có ma trận 2×2 + bằng chứng từng ô; màn hình pass có cả screenshot UI và log test thao tác thành công.

## R-UIUX-77 — Research tối thiểu 4 phương pháp trước khi vẽ cấu trúc; tách findings khỏi insights; qualitative tìm "vì sao", chỉ quantitative mới kết luận "bao nhiêu %"

- **Nguồn:** `maisha/HOC-MAISHA-EP04-UX-RESEARCH.md` (C6 chính, phụ C12/C1). Mức xác minh: verified (mô tả + chapters đọc trực tiếp; "3 tips before you start" chưa xác minh — mô tả chỉ nhắc tên; ngày đăng chưa xác minh).
- **Phạm vi:** Mọi quyết định cấu trúc màn hình/route mới (clone, viewer, mọi dự án) — áp trước khi vẽ wireframe.
- **Ngoại lệ cho phép:** Sửa lỗi đã rõ nguyên nhân thì sửa trực tiếp không cần research; clone dummy dùng giả định đã ghi nhãn ("giả định, chưa test với người dùng thật").
- **Cách thực thi:** Tối thiểu: 5 phỏng vấn/quan sát người dùng (20–30 phút mỗi người) + khảo sát 3–5 câu + đối chiếu 2–3 app đối thủ; mọi quyết định cấu trúc phải truy được tới 1 bằng chứng, không có thì ghi BLANK; ghi riêng 2 cột — findings (quan sát được gì) và insights (suy ra điều gì); qualitative chỉ kết luận "vì sao", không kết luận tỉ lệ % (muốn % thì cần mẫu lớn + số liệu định lượng).
- **Tiêu chí fail:** Quyết định cấu trúc không truy được bằng chứng và không ghi BLANK; dùng 5 phỏng vấn để kết luận "80% người dùng..."; copy cấu trúc đối thủ mà không ghi đã học được gì.
- **Bằng chứng verify:** File research có đủ 4 phương pháp + bảng findings/insights + mọi quyết định cấu trúc có link tới bằng chứng hoặc nhãn BLANK.

## R-UIUX-78 — Quy trình 6 bước discover → define → ideate → design → prototype → test, một vòng lặp (double diamond), mỗi bước có output; không bỏ define và test

- **Nguồn:** `maisha/HOC-MAISHA-EP05-DESIGN-PROCESS.md` (C6 chính, phụ C9/C1). Mức xác minh: verified (mô tả + chapters đọc trực tiếp; "3 common beginner mistakes" chưa xác minh — mô tả chỉ nhắc tên; ngày đăng chưa xác minh).
- **Phạm vi:** Mọi route/màn hình mới hoặc làm lại lớn (clone, viewer, mọi dự án).
- **Ngoại lệ cho phép:** Sửa bug nhỏ đã rõ thì sửa trực tiếp + test nhanh với 1–2 người; màn hình 1 section có thể gộp ideate/design (ghi rõ đã gộp).
- **Cách thực thi:** Mỗi route/màn hình có bảng tracker 6 cột (ngày + output của từng bước, hoặc BLANK); route thiếu Define hoặc Test thì gắn cờ "chưa sẵn sàng ký duyệt"; mục tiêu thành công đặt ở bước define (trước khi vẽ); test với 5 người dùng thật, nhiệm vụ thật + nghĩ thành tiếng, bug xếp hạng theo số người gặp.
- **Tiêu chí fail:** Màn hình ký duyệt khi thiếu Define hoặc Test; prototype không bấm được qua nhánh lỗi; mục tiêu thành công đặt sau khi đã vẽ xong.
- **Bằng chứng verify:** Tracker 6 cột đầy đủ (hoặc BLANK có lý do) + log test 5 người (nhiệm vụ + số người gặp từng bug) + mục tiêu thành công ghi trước ngày vẽ.

## R-UIUX-79 — 1 persona chính + 1 trang 5 mục; màn hình chính phục vụ persona chính trước

- **Nguồn:** `maisha/HOC-MAISHA-EP06-USER-PERSONA.md` (C6 chính, phụ C1/C12). Mức xác minh: partial (tiêu đề + URL xác minh; chapters/ví dụ persona cụ thể trong video chưa xác minh — trang video trả 429).
- **Phạm vi:** Mọi sản phẩm có ≥2 nhóm người dùng khác nhau (clone, viewer, mọi dự án).
- **Ngoại lệ cho phép:** Clone dummy dùng persona PROVISIONAL (ghi rõ giả định + ngày hết hạn); viewer có 1 người dùng thật (ba) — chỉ viết persona cho ba, không bịa thêm persona phụ.
- **Cách thực thi:** Research 5–8 người dùng → gom nhóm theo hành vi → 1 trang/persona với 5 mục (mô tả 1 dòng / công việc + bối cảnh / mục tiêu + động lực / 3 pain point có bằng chứng / hành vi hiện tại) → 1 persona chính + tối đa 2 persona phụ → mỗi route/màn hình ghi persona chính của nó trong comment đầu file → nhu cầu của persona phụ đưa vào đường phụ, không chặn luồng chính.
- **Tiêu chí fail:** Màn hình không nêu được persona chính của nó; persona toàn tuổi/sở thích mà không có công việc + pain point; >3 persona cho sản phẩm nhỏ; persona PROVISIONAL không có ngày hết hạn.
- **Bằng chứng verify:** File persona 1 trang/persona (đủ 5 mục, pain point có bằng chứng) + comment đầu mỗi route/màn hình ghi persona chính + luồng chính không bị chặn bởi nhu cầu persona phụ.

## R-UIUX-80 — File Figma: 4 pages chuẩn + đặt tên mọi layer theo vai trò, không tên mặc định

- **Nguồn:** `maisha/HOC-MAISHA-EP16-FIGMA-INTRO.md` (C5 chính, phụ C6/C1). Mức xác minh: verified (mô tả + chapters đọc trực tiếp; ngày đăng chưa xác minh).
- **Phạm vi:** Mọi file Figma mới của dự án (clone, viewer, mọi dự án).
- **Ngoại lệ cho phép:** Phác thảo 5 phút trong Playground; file chỉ xuất 1 asset; tên layer con do Figma tự sinh bên trong 1 frame đã đặt tên rõ.
- **Cách thực thi:** File mới có 4 pages: Cover / Wireframes / Designs / Playground; mỗi màn hình = 1 frame đặt tên theo route/màn hình; mọi layer đặt tên theo vai trò ngay khi tạo (không để "Rectangle N", "Frame N"); trước mỗi lần handoff, kiểm tra panel layers — không còn tên mặc định trong Designs.
- **Tiêu chí fail:** Layer tên mặc định (Rectangle N, Frame N…) trong Designs; màn hình nằm ngoài frame; dev phải hỏi "cái nào là bản final".
- **Bằng chứng verify:** Screenshot panel layers của file (4 pages + không tên mặc định trong Designs) + dev tìm được đúng màn hình final không cần hỏi.

## R-UIUX-81 — Frame là container, group chỉ gom: mọi màn hình/component bắt đầu bằng frame; shape không bao giờ nằm ngoài frame

- **Nguồn:** `maisha/HOC-MAISHA-EP17-SHAPES-FRAMES-LAYERS.md` (C5 chính, phụ C1/C4). Mức xác minh: partial (tiêu đề/URL/vị trí series xác minh qua playlist + mô tả Ep 16/18; mô tả/chapters chưa đọc được — trang video trả 429; nội dung chuyên môn đối chiếu tài liệu Figma Learn).
- **Phạm vi:** Mọi màn hình/component trong Figma (clone, viewer, mọi dự án).
- **Ngoại lệ cho phép:** 1 illustration/asset xuất riêng (frame ôm sát asset là đủ); moodboard nhanh; phác thảo bằng Pen chưa đóng frame.
- **Cách thực thi:** Màn hình = frame (preset thiết bị); component = frame con; group chỉ dùng để di chuyển nhiều layer cùng lúc — không bao giờ dùng group làm frame khi cần resize/căn lề/làm component; kiểm tra bằng panel layers (không shape mồ côi, không group đóng vai màn hình/component).
- **Tiêu chí fail:** Shape nằm trực tiếp trên canvas; group chứa cả 1 màn hình hoặc 1 component cần resize; resize card làm vỡ nội dung bên trong.
- **Bằng chứng verify:** Screenshot panel layers (mọi màn hình/component đều là frame, không shape mồ côi) + test resize 1 card (nội dung không vỡ).

## R-UIUX-82 — Component tự co giãn theo nội dung: hug/fixed/fill + text resize, kiểm bằng test tên dài gấp đôi

- **Nguồn:** `maisha/HOC-MAISHA-EP18-AUTO-LAYOUT.md` (C4 chính, phụ C5/C10). Mức xác minh: verified (mô tả + chapters đọc trực tiếp; ngày đăng chưa xác minh).
- **Phạm vi:** Mọi component có nội dung thay đổi được (card, nút, tag, chip, hàng list) trong Figma và code (clone, viewer, mọi dự án).
- **Ngoại lệ cho phép:** Artwork/illustration layout cố định; hero trang trí có vị trí pixel cố định (ghi rõ); splash screen 1 lần — nhưng chữ bên trong vẫn dùng auto height để dịch không bị cắt.
- **Cách thực thi:** Bật Auto Layout (Shift+A); padding/gap theo hệ 8/16/24 (phần spacing dẫn chiếu R-UIUX-24, không lặp lại); resize theo vai trò — hug cho nội dung vừa khít, fixed cho khung cố định, fill cho lấp đầy parent, min/max để giới hạn; text chọn auto width / auto height / fixed size kèm lý do; căn bằng lưới 9 điểm; kiểm bắt buộc: **gấp đôi độ dài 1 tên** — card giãn ra, nút giữ nguyên vị trí, 0 chữ bị cắt — cộng thêm kiểm responsive nhanh 1440→390.
- **Tiêu chí fail:** Nút/card/tag đặt tay trong khi nội dung có thể đổi; chữ tràn/cắt khi tên dài gấp đôi; card không giãn mà nút bị đẩy lệch vị trí; padding/gap ngoài thang 8-point mà không ghi lý do.
- **Bằng chứng verify:** Screenshot test tên dài gấp đôi (card giãn, nút đúng vị trí, 0 chữ cắt) + screenshot 1440→390 của cùng component.

## R-UIUX-83 — Component: 1 nguồn sự thật — main → instance, variant theo state, property ≤5–8, tên theo vai trò

- **Nguồn:** `maisha/HOC-MAISHA-EP19-COMPONENTS-VARIANTS.md` (C5 chính, phụ C9/C1). Mức xác minh: partial (tiêu đề + URL xác minh; mô tả/chapters/ví dụ trong video chưa xác minh — trang video lỗi fetch).
- **Phạm vi:** Mọi element lặp lại ≥2 lần trong Figma (clone, viewer, mọi dự án).
- **Ngoại lệ cho phép:** Element chỉ xuất hiện đúng 1 lần thì không cần component; variant khác hẳn về cấu trúc thì tách thành component riêng thay vì ép vào 1 set.
- **Cách thực thi:** Element lặp ≥2 lần → tạo main component trước khi nhân bản; trạng thái khác nhau = variant trong 1 set, property đặt tên (`State`/`Size`…); chỉ mở property mà instance thật sự cần, ≤5–8 property/component; đặt tên theo vai trò + gom nhóm bằng `/` (vd. `Button/Primary/Large`); override chỉ đổi nội dung, không đổi cấu trúc; detach phải ghi lý do.
- **Tiêu chí fail:** ≥2 bản copy rời của cùng 1 element; trạng thái làm thành component riêng thay vì variant; property mở ra mà không instance nào dùng; tên kiểu "Button 2"/"Card copy"; đổi 1 màu phải sửa nhiều chỗ.
- **Bằng chứng verify:** Panel assets: không còn bản copy rời của element lặp; đổi 1 màu ở main thì mọi instance đổi theo (test 1 lần) + screenshot panel variants của 1 component (đủ state, property ≤8).

## R-UIUX-84 — Prototype bấm được: flow starting point có tên, mọi hotspot có đích, test Present mode trước khi gửi review

- **Nguồn:** `maisha/HOC-MAISHA-EP20-CLICKABLE-PROTOTYPE.md` (C7 chính, phụ C6/C9). Mức xác minh: partial (tiêu đề + URL xác minh; mô tả/chapters/luồng ví dụ trong video chưa xác minh — trang video lỗi fetch).
- **Phạm vi:** Mọi prototype Figma gửi review (clone, viewer, mọi dự án).
- **Ngoại lệ cho phép:** Wireframe xám không cần prototype; sửa 1 label/1 màu thì không cần nối lại flow.
- **Cách thực thi:** 1 nhiệm vụ = 1 flow có tên + starting point; hotspot chỉ đặt trên element người dùng thật sự bấm, nối trigger On Click/Tap → Navigate To → transition (lượt đầu dùng Instant/Dissolve); mọi hotspot đều có đích, không hotspot chết; tự bấm hết flow bằng tay ở Present mode trước khi gửi; ghi rõ prototype không gọi API/không lưu dữ liệu — không bao giờ demo nó như sản phẩm thật. Mở rộng R-UIUX-33 (thang fidelity) mà không lặp lại yêu cầu "happy path + 1 nhánh lỗi" của rule đó.
- **Tiêu chí fail:** Không có flow starting point; nút bấm không làm gì; chỉ có happy path, không có nhánh lỗi; gửi review mà chưa tự bấm qua 1 lần; hotspot đặt trên element trang trí.
- **Bằng chứng verify:** Screenshot panel Prototype (flow có tên + starting point + mọi hotspot có đích) + log tự bấm Present mode (đã qua happy path + 1 nhánh lỗi) trước giờ gửi.

## R-UIUX-85 — Màn đăng ký tách khỏi đăng nhập: đúng field + hiện quy tắc mật khẩu trước khi nhập + link qua lại 2 chiều

- **Nguồn:** `maisha/HOC-MAISHA-EP21-LOGIN-SIGNUP.md` (C8 chính, phụ C10/C6). Mức xác minh: partial (tiêu đề + URL xác minh; mô tả/chapters/bố cục/màu sắc trong video chưa xác minh — trang video lỗi fetch).
- **Phạm vi:** Mọi màn đăng nhập/đăng ký (clone, viewer, mọi dự án).
- **Ngoại lệ cho phép:** Bỏ field tên nếu sản phẩm không dùng tên hiển thị; cân nhắc bỏ xác nhận mật khẩu nếu đã có nút hiện mật khẩu (mắt) + hint rõ (ghi lý do); chỉ có 1 phương thức đăng ký thì không bắt buộc cặp Google+Apple (theo R-UIUX-66).
- **Cách thực thi:** Phần đăng nhập dẫn chiếu hoàn toàn R-UIUX-66, không lặp lại. Màn đăng ký: tên → email → mật khẩu → xác nhận mật khẩu → điều khoản → nút "Create account"; quy tắc mật khẩu hiện dưới field TRƯỚC khi nhập; nút hiện mật khẩu (mắt) trên cả 2 field mật khẩu; lỗi chỉ đúng field sai + giữ lại dữ liệu đã nhập đúng; link 2 chiều nhìn thấy trong 1 giây ("No account? Sign up" / "Already have an account? Log in"); input/nút/SSO là component dùng chung cho cả 2 màn (liên kết Ep 19 / R-UIUX-83).
- **Tiêu chí fail:** Đăng ký gộp vào màn đăng nhập; form đăng ký >5 field mà không có lý do từng field; quy tắc mật khẩu chỉ hiện sau khi báo lỗi; lỗi chung chung ở đầu trang; từ đăng ký không tìm được đường về đăng nhập trong 1 giây.
- **Bằng chứng verify:** Test tay: nhập sai 1 field (lỗi hiện đúng field, dữ liệu đúng còn nguyên) + đo thời gian tìm link qua lại 2 chiều (≤1 giây) + screenshot 2 màn (field + quy tắc mật khẩu hiện trước khi nhập).

## R-UIUX-86 — Màn OTP: bỏ gradient + chữ thừa + viền, trạng thái từng ô số rõ, tự điền mã từ SMS

- **Nguồn:** `charles-liu/HOC-CHARLES-LIU-UNSLP-OTP.md` (C8 chính, phụ C9/C12). Mức xác minh: reel Facebook đọc trực tiếp qua facebook-cli — owner_id 61587620532182 khớp profile id, transcript đầy đủ; caption không trả về trong lần đọc; 11 comments.
- **Phạm vi:** Mọi màn xác minh mã OTP / mã xác thực (đăng nhập, đăng ký, đổi mật khẩu, xác minh giao dịch) trên clone, viewer và mọi dự án.
- **Ngoại lệ cho phép:** Thao tác nhạy cảm (chuyển tiền, đổi mật khẩu, đổi số điện thoại) thì KHÔNG tự gửi/xác nhận khi vừa đủ số — phải bắt người dùng bấm xác nhận sau khi mã đã điền (autofill được, auto-submit không); autofill chỉ khi SMS đến đúng thiết bị đang dùng — trên desktop hoặc SMS đến máy khác thì hiện link "gửi lại mã" rõ ràng thay vì chờ autofill.
- **Cách thực thi:** Theo đúng thứ tự 5 bước: (1) bỏ gradient nền + nút tự gửi — màn OTP chỉ còn tiêu đề ngắn + dãy ô số + link "gửi lại mã"; (2) cắt chữ thừa, bỏ viền ô — hướng dẫn gọn 1 dòng ("Nhập mã 6 số đã gửi tới …" + số điện thoại che giữa), ô số chỉ là khoảng trống có số; (3) nền óng ánh nhẹ (iridescent) + tăng tương phản ô số — cảm giác premium, không lòe loẹt; (4) animate từng ô khi nhập + phản hồi trực quan từng trạng thái (trống / đang nhập / đã nhập / sai) — ô đang nhập nổi nhất, ô sai rung nhẹ + đỏ; (5) tự điền mã từ SMS — người dùng không phải mở SMS, nhớ mã hay gõ tay, chỉ bấm xác nhận. Số ô = đúng độ dài mã (thường 6).
- **Tiêu chí fail:** Màn OTP còn gradient nền hoặc nút tự gửi gây nhầm; chữ hướng dẫn dài >2 dòng; ô số không phân biệt được ô nào đang nhập; nhập sai không biết sai ô nào, phải xóa hết gõ lại; người dùng phải mở SMS, nhớ mã, quay lại gõ tay trong khi thiết bị có thể tự điền; thao tác nhạy cảm auto-submit khi vừa đủ số.
- **Bằng chứng verify:** Test tay nhập mã đúng/sai (ô sai báo đúng ô, không xóa hết mã đã nhập đúng) + tắt autofill (nhập tay vẫn có phản hồi từng ô) + screenshot 4 trạng thái ô (trống / đang nhập / đã nhập / sai) + đo thời gian từ lúc SMS đến đến lúc xác nhận xong (mục tiêu < 10 giây với autofill).

## R-UIUX-87 — Màn đăng nhập: 1 tiêu đề + 1 CTA, nền kể chuyện, card đồng tâm + bóng nhuộm màu nền, chuyển cảnh + kết thúc có thưởng

- **Nguồn:** `charles-liu/HOC-CHARLES-LIU-UNSLP-LOGIN.md` (C1 chính, phụ C5/C7). Mức xác minh: reel Facebook đọc trực tiếp qua facebook-cli — owner_id 61587620532182 khớp profile id, transcript đầy đủ, caption đầy đủ; 66 comments. Chi tiết boarding pass + phản hồi khi nhập mật khẩu theo tóm tắt video của social.search (transcript không nhắc tới).
- **Phạm vi:** Mọi màn đăng nhập / đăng ký / onboarding đầu tiên của sản phẩm (clone, viewer, mọi dự án); áp cả cho card chào mừng / hero card.
- **Ngoại lệ cho phép:** Màn đăng nhập doanh nghiệp / SSO nhiều phương thức thì giữ tối đa 2 CTA chính (SSO + email) thay vì 1 — ghi lý do; nền ảnh chỉ dùng khi ảnh đúng bối cảnh sản phẩm (app bay → bầu trời; app thể thao → sân đấu) — nền trang trí không liên quan thì bỏ; shared element transition chỉ khi 2 màn có element chung thật (logo, card) — không có thì dùng fade/slide đơn giản; peak-end chỉ thêm khi là kết quả thật của thao tác vừa làm, không bịa phần thưởng giả (theo R-UIUX-22).
- **Cách thực thi:** Theo đúng thứ tự 6 bước: (1) cắt màn đăng nhập còn 1 tiêu đề + 1 CTA duy nhất (xóa tiêu đề phụ, link thừa, nút thứ hai); (2) thêm nền kể đúng bối cảnh sản phẩm (app theo dõi chuyến bay → bầu trời trên mây), nền mờ, không tranh chữ với form; (3) bo góc lồng nhau đồng tâm — inner radius = outer radius − padding (dẫn chiếu R-UIUX-01); (4) bóng đổ layer nhuộm màu nền (nhiều lớp bóng lấy màu từ ảnh nền) thay bóng xám mặc định; (5) logo gợi đúng sản phẩm (cửa sổ máy bay cách điệu) + microinteraction khi nhập mật khẩu (phản hồi từng ký tự); (6) chuyển cảnh bay vào (shared element transition) khi đăng nhập thành công + kết thúc có thưởng (peak-end: hiện boarding pass / vé / kết quả đẹp).
- **Tiêu chí fail:** Màn đăng nhập có 2 tiêu đề trở lên hoặc 2 CTA ngang nhau; card bo góc trong–ngoài lệch (không theo công thức đồng tâm); bóng đổ xám mặc định trên nền màu (card "nổi" giả); đăng nhập xong chuyển màn đột ngột, không có kết thúc; nền ảnh không liên quan đến sản phẩm; màn SSO nhiều phương thức bị ép 1 CTA sai chỗ.
- **Bằng chứng verify:** Screenshot màn đăng nhập (đếm tiêu đề + CTA) + zoom 200% góc card (kiểm công thức đồng tâm) + test tay đăng nhập (thấy chuyển cảnh + màn kết thúc) + đo thời gian nhìn thấy CTA chính (≤1 giây, squint test).

## R-UIUX-88 — Dashboard kể chuyện: 1 câu tóm tắt ngày + 4 KPI nhuộm màu theo loại + biểu đồ so sánh kỳ trước + hàng đợi theo giờ

- **Nguồn:** `code-and-chill/HOC-CODE-AND-CHILL-DASHBOARD-LAYOUT.md` (C1 chính, phụ C5/C3). Mức xác minh: reel Facebook đọc trực tiếp qua facebook-cli (owner_id 61590943691457 khớp profile id, caption đầy đủ, không transcript); video tải về bằng yt-dlp (720×1280, 5,22s, 30fps) và trích frame xem bằng mắt (frame-01 → frame-05 + crop phóng to). Số liệu trong dashboard là dữ liệu demo của tác giả (tiệm bánh hư cấu "Levra"), không phải dữ liệu thật.
- **Phạm vi:** Mọi dashboard vận hành (bán hàng, kho, đơn hàng, CRM, viewer trận đấu); áp cho trang home clone StatsHub (câu tóm tắt ngày thi đấu + card phân loại) và panel KPI viewer v8.7 (câu tóm tắt trận + card nhuộm màu theo loại chỉ số).
- **Ngoại lệ cho phép:** Dashboard so sánh nhiều chi nhánh/đội song song thì mỗi chi nhánh/đội có câu tóm tắt riêng, không gộp chung 1 câu; dashboard báo cáo in ấn/export PDF thì dùng bảng đầy đủ số thay vì câu chuyện; số loại KPI > 4–5 thì bỏ màu nền, chỉ dùng label + icon.
- **Cách thực thi:** Theo đúng thứ tự 5 tầng: (1) 1 câu tóm tắt dưới lời chào/H1 — chứa đúng 4 thông tin quyết định (kết quả tới giờ + so sánh kỳ trước + số việc chờ xử lý + 1 cảnh báo), đọc trong 3 giây; (2) tối đa 4 KPI, mỗi ô 1 màu nền nhạt mang nghĩa cố định (tiền / việc cần làm / đặt trước / nợ-cảnh báo) + số to nhất + dòng phụ "vậy thì sao" (next action / cảnh báo) + icon góc phải trên; (3) biểu đồ chính luôn có đường đứt nét kỳ trước + toggle kỳ 7/30/90 ngày; (4) hàng đợi sắp theo thời gian ("Next up today") — giờ + tên + mã + nơi + trạng thái + tiền, việc gấp nhất lên đầu; (5) mỗi dòng trong bảng có trạng thái (pill màu + chữ) + đúng 1 nút hành động tiếp theo + footer tổng số lượng và tổng tiền.
- **Tiêu chí fail:** Mở dashboard 3 giây mà không đọc được câu tóm tắt + việc gấp nhất (squint test); 4 KPI cùng màu nền, phải đọc hết label mới phân biệt được loại; biểu đồ không có đường kỳ trước; dòng trong bảng không có trạng thái hoặc có 2 nút hành động ngang nhau; footer bảng thiếu tổng.
- **Bằng chứng verify:** Screenshot dashboard (đếm giây đọc câu tóm tắt + việc gấp nhất) + bỏ hết chữ, chỉ nhìn màu nền có phân biệt được loại KPI không + kiểm tra đường kỳ trước và toggle kỳ + đếm nút hành động mỗi dòng bảng.

---

## R-UIUX-89 — Pill trượt co giãn (slidePill): nav active đổi bằng clip-path, cạnh dẫn 0.36s power3.out, cạnh đuôi 0.55s power3.inOut

- **Nguồn:** `code-and-chill/HOC-CODE-AND-CHILL-SLIDE-PILL.md` (C7 chính, phụ C6). Mức xác minh: code thật trong reel (`src/motion.ts`, hàm `slidePill`, đọc nguyên văn từ frame); frame `mid-t1.85.png` bắt được pill kéo dài giữa 2 tab giữa chuyển động; frame t0.85/frame-05 bắt được tiêu đề đang trượt vào. Số 0.36s/0.55s là số trong code của tác giả, chưa đo lại bằng quay 60fps.
- **Phạm vi:** Mọi thanh tab/nav có active state duy nhất trong 1 hàng (nav chính, sub-tab, segmented toggle 7/30/90 ngày, chip filter có active) — clone, viewer, mọi dự án; áp cả cho phase-seg và chip filter của viewer v8.7.
- **Ngoại lệ cho phép:** Nav dọc dài / menu xổ xuống thì không dùng pill co giãn (dùng fade/slide đơn giản); tab đổi kích thước liên tục theo nội dung thì đo lại `offsetLeft/offsetWidth` mỗi lần chuyển; mobile rút ngắn còn ~0.25s/0.4s; `prefers-reduced-motion` thì pill nhảy thẳng, không tween; không bắt buộc GSAP — CSS `transition` trên `clip-path: inset()` hoặc Web Animations API làm được tương đương, miễn giữ 2 tween lệch pha.
- **Cách thực thi:** (1) Pill là 1 element phủ toàn bộ thanh nav, vị trí hiện vẽ bằng clip-path 4 cạnh (l/t/r/b) — đổi tab = đổi 4 cạnh, không đổi `left`/`transform`; (2) xác định hướng: đi sang phải thì cạnh phải `r` là lead, cạnh trái `l` là trail (đi sang trái ngược lại); (3) cạnh dẫn tween nhanh 0.36s `power3.out`, cạnh đuôi tween chậm 0.55s `power3.inOut` — khoảng lệch 0.19s tạo khoảnh khắc pill kéo dài, mắt người dùng đi theo; (4) nội dung đi kèm cùng nhịp: tiêu đề trang mới trượt + fade vào, gạch dưới sub-tab trượt sang vị trí mới — nav chuyển + nội dung chuyển là 1 chuyển động duy nhất.
- **Tiêu chí fail:** Bấm tab mà pill biến mất ở tab cũ rồi hiện ở tab mới (không có khoảnh khắc kéo dài); đổi hướng mà cạnh dẫn không đổi bên; tiêu đề trang mới hiện đột ngột, không trượt/fade cùng nhịp; `prefers-reduced-motion` mà pill vẫn tween; chỉ dùng 1 transition duy nhất cho cả 4 cạnh (trượt thẳng, mất hiệu ứng co giãn).
- **Bằng chứng verify:** Quay màn hình 60fps cú bấm tab, xem frame-by-frame có khoảnh khắc pill kéo dài không + kiểm tra cạnh dẫn đổi bên khi đổi hướng + test `prefers-reduced-motion` (pill nhảy thẳng) + so sánh bản CSS/WAAPI với bản GSAP cạnh nhau.

---

## R-UIUX-90 — 1 màu nhấn duy nhất + card nhuộm màu theo loại + chữ to cho số, nhỏ cho label

- **Nguồn:** `code-and-chill/HOC-CODE-AND-CHILL-WARM-COLOR-TYPE.md` (C3 chính, phụ C2). Mức xác minh: màu sắc và chữ đọc từ frame thật (frame-01 → frame-05 + crop phóng to); mã hex chỉ ước lượng bằng mắt, chưa đo bằng color picker — không ghi số hex vào rule; tương phản label nhỏ chưa đo, không khẳng định đạt 4.5:1.
- **Phạm vi:** Mọi dashboard và màn hình dữ liệu (clone, viewer, mọi dự án); áp cho card feature trang home clone, bảng fixture/screener, card KPI + Gantt viewer v8.7.
- **Ngoại lệ cho phép:** Sản phẩm có 2 hành động chính ngang nhau thì được 2 màu nhấn, nhưng phải ghi rõ trong design token; màu trạng thái theo quy ước của miền (thể thao/tài chính có quy ước riêng thì theo miền đó, không copy mù xanh lá/vàng/xám); màn sáng (light theme) phải test lại tương phản trước khi nhuộm nền card; gradient mang dữ liệu (vùng fill dưới đường biểu đồ) được dùng — gradient trang trí và shadow thì chờ ba chốt F-01/F-02, không tự áp.
- **Cách thực thi:** (1) Đúng 1 màu nhấn cho mọi thứ bấm được + active (pill nav, nút chính, đường biểu đồ kỳ này + fill, thanh tiến độ, toggle bật, logo); (2) màu nền card nhuộm nhạt theo loại việc, tối đa 4–5 loại, màu có nghĩa cố định (tiền / việc cần làm / đặt trước / nợ-cảnh báo); trạng thái 3 màu cố định (xanh lá = xong, vàng = đang làm, xám = mới; hết hàng = hồng/đỏ) và luôn kèm chữ, không dùng màu làm dấu hiệu duy nhất; (3) thang chữ: H1 lời chào lớn nhất → số KPI to thứ hai → tiêu đề section vừa → label nhỏ nhất; trong bảng: giờ đậm, tiền căn phải 1 cột; (4) tách lớp bằng viền + màu nền nhạt, không thêm shadow mới cho tới khi ba chốt F-01.
- **Tiêu chí fail:** Đếm được 2 màu nhấn trở lên cho thứ bấm được + active; bỏ hết chữ mà không phân biệt được loại KPI bằng màu nền; trạng thái chỉ có màu, không có chữ (người mù màu không đọc được); số và label cùng cỡ (mắt không gặp số trước); gradient trang trí hoặc shadow mới thêm vào khi F-01/F-02 chưa chốt; label nhỏ tương phản < 4.5:1.
- **Bằng chứng verify:** Screenshot đếm màu nhấn + bỏ chữ kiểm tra phân biệt loại KPI bằng màu + kiểm tra trạng thái có chữ kèm không + squint test (số quan trọng nhất có to nhất không) + đo tương phản label nhỏ bằng color picker (ghi số thật).

---

---

## R-UIUX-91 — Dòng chào tình huống: 1 câu dưới H1, ngày + việc hôm nay + việc cần làm

- **Nguồn:** `code-and-chill/HOC-CODE-AND-CHILL-CINEMA-DASHBOARD.md` (C1 chính, phụ C7/C5). Mức xác minh: reel Facebook đọc trực tiếp qua facebook-cli (owner_id 61590943691457 khớp profile id, không transcript); video tải về bằng yt-dlp (1080×1920, 5,06s, 30fps), frame thật trong `code-and-chill/shots-cinema/` đã mở xem bằng mắt. App trong reel là hư cấu ("Kinlo — The Halcyon · Bristol"), mọi số là dữ liệu demo, không phải dữ liệu thật.
- **Quy tắc:** Dưới tiêu đề chính của màn Tổng quan phải có đúng 1 dòng tình huống theo mẫu "[Thứ + ngày] · [N] việc hôm nay, [M] khách · [K] việc cần làm", tính từ dữ liệu thật đã có. Ví dụ reel: "Monday 26 October · 8 shows tonight, 535 seats sold · 8 things need you" (frame crop-c1-dashboard.png). Ví dụ CRM: "Thứ Hai 26/10 · 3 tour hôm nay, 42 khách · 5 yêu cầu chờ xác nhận".
- **Phạm vi:** Màn Tổng quan của mọi back-office dashboard. Chỉ 1 dòng, không thêm dòng thứ 2.
- **Ngoại lệ cho phép:** Khi chưa có dữ liệu (đang loading) thì ẩn dòng, hiện skeleton — không hiện dòng với số 0. Màn không phải Tổng quan (Lịch, Yêu cầu, Hộp thư…) không bắt buộc có dòng này.
- **Cách thực thi:** Kiểm tra bằng mắt trên screenshot Tổng quan desktop + mobile; đối chiếu 3 số với `/api/admin`.
- **Tiêu chí fail:** Dòng chào thiếu 1 trong 3 thành phần (ngày / việc hôm nay / việc cần làm); số không khớp dữ liệu thật; dòng chào dài quá 2 dòng trên mobile 390px.
- **Bằng chứng verify:** Screenshot Tổng quan + trích dữ liệu `/api/admin` cùng thời điểm cho thấy 3 số khớp.

---

## R-UIUX-92 — Chuyển view trong cùng khung admin bằng View Transitions, khung chung đứng yên

- **Nguồn:** `code-and-chill/HOC-CODE-AND-CHILL-CINEMA-DASHBOARD.md` (C1 chính, phụ C7/C5). Mức xác minh: reel Facebook đọc trực tiếp qua facebook-cli (owner_id 61590943691457 khớp profile id, không transcript); video tải về bằng yt-dlp (1080×1920, 5,06s, 30fps), frame thật trong `code-and-chill/shots-cinema/` đã mở xem bằng mắt. App trong reel là hư cấu ("Kinlo — The Halcyon · Bristol"), mọi số là dữ liệu demo, không phải dữ liệu thật.
- **Quy tắc:** Khi đổi view trong cùng khung admin (sidebar + topbar + breadcrumb giữ nguyên), bọc đổi view trong `document.startViewTransition()` — nội dung cross-fade/morph, clip-path wipe hình tròn từ nút vừa bấm, duration **450ms**, easing ease-out. Khung chung không được animate lại. Không hỗ trợ API hoặc `prefers-reduced-motion: reduce` → đổi tức thì. Mẫu code từ reel (16 dòng, xem spec §8): `document.startViewTransition()` + `clipPath: circle(0px → Rpx)` + fallback `if (!vt || reduced()) return apply()`.
- **Phạm vi:** Mọi lần đổi view trong cùng khung admin (Tổng quan ↔ Lịch ↔ Yêu cầu ↔ Hộp thư ↔ Nguồn lực).
- **Ngoại lệ cho phép:** Chuyển khung khác hẳn (đăng nhập → admin, CRM → CMS) không áp. Trình duyệt không hỗ trợ View Transitions thì đổi tức thì — không được chặn tính năng.
- **Cách thực thi:** Ghi video màn hình 2 lần đổi view liên tiếp; kiểm tra sidebar/topbar không nhấp nháy; kiểm tra reduced-motion trong DevTools.
- **Tiêu chí fail:** Sidebar/topbar/breadcrumb animate lại theo nội dung; đổi view quá 600ms (trần R-03/D-19); reduced-motion vẫn còn hiệu ứng; trình duyệt không hỗ trợ thì lỗi console hoặc đứng màn hình.
- **Bằng chứng verify:** Video quay màn hình đổi view + screenshot DevTools reduced-motion + log console sạch.

---

## R-UIUX-93 — KPI đếm lên, biểu đồ vẽ dần khi view vào

- **Nguồn:** `code-and-chill/HOC-CODE-AND-CHILL-CINEMA-DASHBOARD.md` (C1 chính, phụ C7/C5). Mức xác minh: reel Facebook đọc trực tiếp qua facebook-cli (owner_id 61590943691457 khớp profile id, không transcript); video tải về bằng yt-dlp (1080×1920, 5,06s, 30fps), frame thật trong `code-and-chill/shots-cinema/` đã mở xem bằng mắt. App trong reel là hư cấu ("Kinlo — The Halcyon · Bristol"), mọi số là dữ liệu demo, không phải dữ liệu thật.
- **Quy tắc:** Số KPI (hero + stat phụ) phải **đếm lên** từ số cũ (hoặc từ 0) tới số mới trong ≤450ms, ease-out, khi view vào. Biểu đồ **vẽ dần** (cột trái → phải, đường vẽ theo thời gian) thay vì hiện đủ ngay. Bằng chứng reel: "Money in" £169,335 (frame-03) → £182,013 (frame-04); đường "In and out" dài ra qua frame-02 → 04; thẻ Cards vào theo stagger, thẻ thứ 3 mờ dần hiện ra (frame-05).
- **Phạm vi:** KPI số + biểu đồ trên màn Tổng quan (và màn nào có KPI tương tự).
- **Ngoại lệ cho phép:** Chỉ đếm/vẽ khi **số đã tính xong** — đang loading thì dùng skeleton, không đếm. Không áp cho bảng dài (Requests 20 dòng/trang) và không áp cho số đang cập nhật liên tục (polling) — tránh số chạy mãi.
- **Cách thực thi:** Ghi video màn hình lúc vào Tổng quan; kiểm tra số cuối dừng đúng số thật.
- **Tiêu chí fail:** Số nhảy cóc từ 0 lên số cuối không qua trung gian; số cuối dừng sai số thật; biểu đồ hiện đủ ngay không vẽ dần; count-up chạy trong lúc skeleton còn hiện.
- **Bằng chứng verify:** Video quay màn hình vào Tổng quan + đối chiếu số cuối với `/api/admin`.

---

## R-UIUX-94 — Rail "Hôm nay": 3 khối — việc hôm nay + người vắng + tour hôm nay có sức chứa

- **Nguồn:** `code-and-chill/HOC-CODE-AND-CHILL-CINEMA-DASHBOARD.md` (C1 chính, phụ C7/C5). Mức xác minh: reel Facebook đọc trực tiếp qua facebook-cli (owner_id 61590943691457 khớp profile id, không transcript); video tải về bằng yt-dlp (1080×1920, 5,06s, 30fps), frame thật trong `code-and-chill/shots-cinema/` đã mở xem bằng mắt. App trong reel là hư cấu ("Kinlo — The Halcyon · Bristol"), mọi số là dữ liệu demo, không phải dữ liệu thật.
- **Quy tắc:** Rail ngày bên phải màn Lịch gồm đúng 3 khối theo thứ tự: **(a)** việc hôm nay (họp, việc cần làm), **(b)** người vắng (tên + lý do), **(c)** tour/suất hôm nay — mỗi dòng: giờ + tên + **khách đã đặt / sức chứa** (vd reel: "13:30 The Salt Orchard, Screen 1 · Old Market, 61/148"). Khối nào chưa có dữ liệu thì **ẩn hẳn**, không hiện số 0 hay dòng giả.
- **Phạm vi:** Day panel / rail ngày của màn Lịch trong back-office có lịch hẹn + nhân sự + suất bán theo sức chứa.
- **Ngoại lệ cho phép:** (b) chỉ hiện khi có người vắng thật; (c) chỉ hiện khi có field sức chứa mỗi lượt tour (CRM hiện chưa có — xem spec §5; chưa có field thì ẩn khối (c), không suy sức chứa từ `resource.capacity`).
- **Cách thực thi:** Screenshot màn Lịch desktop + mobile; đối chiếu từng dòng với `/api/admin` (booking hôm nay, assignment hôm nay).
- **Tiêu chí fail:** Hiện khối (c) với sức chứa bịa/suy từ capacity phương tiện; hiện khối (b) với người không vắng; thứ tự 3 khối bị đảo; rail tràn màn hình mobile 390px.
- **Bằng chứng verify:** Screenshot Lịch + trích `/api/admin` cho thấy từng dòng (giờ, tên, khách đã đặt, sức chứa) đều có nguồn thật.

---

## R-UIUX-95 — Audit bằng signs checklist + direction 5 dòng là cổng chặn trước khi sửa

- **Nguồn:** `charles-liu/HOC-UNSLP-REPO-HEYDAMIR-TONG-QUAN.md` (C1 chính, C12 phụ). Mức xác minh: repo heydamir/unslop đọc trực tiếp qua GitHub CLI (SKILL.md + signs.md + tokens.md, commit `a6f121e`, 08/11/2026); số liệu đối chiếu clone/viewer/CRM bằng grep thật (xem bài học).
- **Phạm vi:** Mọi màn hình cần sửa lớn (clone, viewer, CRM admin, mọi dự án); áp trước mọi đợt sửa UI.
- **Ngoại lệ cho phép:** Sửa nhỏ 1 lỗi rõ ràng (vd. typo, nút không bấm được) thì audit rút gọn 1 dòng ghi vị trí + dấu, không cần đủ checklist; màn hình đã qua audit gần đây (cùng vòng) thì dùng lại audit cũ, ghi rõ ngày audit.
- **Cách thực thi:** (1) Chạy audit bằng checklist signs.md của repo (màu/chữ/icon/spacing/copy/component/landing/visual/motion/template look), mỗi dấu 1 dòng + vị trí file:dòng; (2) phân loại heavy / light / no slop; (3) viết direction 5 dòng (Product · Character 2–3 từ cụ thể, cấm clean/modern/sleek/minimal/premium · World · Moments 1–2 chỗ · Signature 1 chi tiết) từ chính sản phẩm, không theo trend; (4) cho ba/người dùng xem audit + direction rồi mới sửa — đổi direction sau nghĩa là làm lại hết; (5) nếu no slop thì nói rõ + tối đa 2–3 tinh chỉnh nhỏ, không redesign màn hình tốt chỉ để cho khác.
- **Tiêu chí fail:** Sửa UI mà không có file audit + direction 5 dòng; direction dùng từ cấm (clean/modern/sleek/minimal/premium) hoặc copy từ ví dụ của repo thay vì từ sản phẩm; màn hình không có slop vẫn bị redesign; audit không ghi vị trí file:dòng.
- **Bằng chứng verify:** File audit (danh sách dấu + vị trí) + direction 5 dòng đã được ba duyệt (hoặc ghi rõ ba đã lệnh "làm luôn") + screenshot trước/sau đối chiếu từng dấu trong audit (dấu nào còn thì sửa tiếp).

---

## R-UIUX-96 — Thứ tự 9 pass cố định: spacing → color → icons → copy → type → layout → details → visuals → motion

- **Nguồn:** `charles-liu/HOC-UNSLP-REPO-HEYDAMIR-9-PASS.md` (C5 chính, C4/C1 phụ). Mức xác minh: 9 pass + tokens.md đọc trực tiếp từ repo (commit `a6f121e`); thứ tự và lý do từng pass theo SKILL.md (spacing đầu vì mọi thứ đọc khác khi nhịp đúng; copy trước type/layout vì độ dài headline quyết cỡ chữ; visuals + motion cuối vì phải vừa màn hình đã đứng vững).
- **Phạm vi:** Mọi đợt sửa UI lớn (heavy slop) trên clone, viewer, CRM admin, mọi dự án.
- **Ngoại lệ cho phép:** Light slop thì chỉ sửa pass có dấu trong audit, giữ palette/type/layout/visual của brand; khi gần như mọi dòng đều đổi thì được viết lại màn hình 1 lần, miễn là áp đủ 9 pass theo thứ tự; màn hình chỉ có 1 lỗi đơn (vd. chỉ sai copy) thì chỉ chạy pass đó, ghi rõ lý do.
- **Cách thực thi:** Chạy đúng thứ tự: (1) Spacing — gom về 1 thang, cùng loại cùng cỡ, khoảng trong nhóm < giữa nhóm; (2) Color — 1 ramp neutral + 3 vai trò chữ + 1 accent; (3) Icons — 1 set, 1 cỡ, không emoji; (4) Copy — headline nói sản phẩm làm gì cho ai, không "!", không chào, không hype, thay đổi có mốc so sánh; (5) Type — 1 family + tối đa 1 partner, weight 400/500 (600 hiếm), sentence case, `tabular-nums` + 1 format số; (6) Layout — giữ section + thứ tự, sidebar 240–280, content cap ~1440–1600, hero scene hoặc split bất đối xứng; (7) Details — radius lồng nhau, stat card chỉ là số, 1 chart chính, 1 accent mỗi chart, active = bước surface + hairline; (8) Visuals — bỏ filler, moment từ chính sản phẩm; (9) Motion — gỡ loop/spring/`transition-all`/`hover:scale`, 1 easing `cubic-bezier(0.22, 1, 0.36, 1)`, thời gian theo tokens. Xong 1 pass trên toàn màn hình mới sang pass sau.
- **Tiêu chí fail:** Sửa màu/type/motion trước khi xong pass spacing; sửa layout sau khi đã chốt copy dài (chữ tràn phải đập lại); thêm motion khi màn hình chưa đứng vững; bỏ pass mà không ghi lý do (light slop) trong report.
- **Bằng chứng verify:** Report mỗi pass 1–2 dòng ghi cái gì đổi (theo mẫu report của repo) + screenshot trước/sau từng pass chính + checklist cuối file của repo đã tick hết.

---

## R-UIUX-97 — 1 bright element + quiet chrome: richness dồn vào 1–2 moment của nội dung

- **Nguồn:** `charles-liu/HOC-UNSLP-REPO-HEYDAMIR-TONG-QUAN.md` + `HOC-UNSLP-REPO-HEYDAMIR-9-PASS.md`. Mức xác minh: nguyên tắc "one bright element / quiet chrome" + "the difference between slop and craft is where the richness goes" đọc trực tiếp từ SKILL.md repo; đối chiếu: clone chưa có moment (shot map minh họa CSS), viewer có 135 hex rải khắp (chưa có 1 moment dẫn), CRM overview có chart (moment tiềm năng, chưa xác minh màn thật).
- **Phạm vi:** Mọi màn hình (clone, viewer, CRM admin, mọi dự án); áp khi chọn accent/màu/visual cho 1 màn hình.
- **Ngoại lệ cho phép:** **Luật nhà thắng khi đụng repo (F-01 chưa chốt):** repo cấm blanket glow/shadow/gradient trang trí — KHÔNG áp phần cấm này; glow/shadow/gradient chỉ dùng cho **1 accent đã chọn** (hướng đã ghi ở evondevKit + R-90), không rải khắp chrome. Dashboard/app được 2 moment khi có 2 dữ liệu quan trọng ngang nhau (vd. chart chính + vật thật), nhưng phải ghi rõ trong direction; landing hero chỉ 1 scene.
- **Cách thực thi:** (1) Chọn 1–2 moment từ chính thứ sản phẩm hiển thị (chart vẽ kỹ mà mỗi màu có nghĩa 1 series, vật thật từ world của sản phẩm, ảnh từ thế giới sản phẩm); (2) chrome lặng: nav/nút/chữ dùng neutral nhuộm + 1 accent, không glow, không tranh với moment; (3) kiểm tra template: đổi tên sản phẩm thành tên khác mà màn hình vẫn vừa thì direction chưa đủ mạnh — đẩy mạnh hơn ở copy/visual/signature; (4) headline đặt trên khoảng trống lặng đã chừa sẵn, ngắn + cụ thể + 1 CTA chính (tối đa 1 phụ).
- **Tiêu chí fail:** Màu/effect rải đều khắp chrome (mọi card đều highlight, mọi nút đều glow) nên không có gì nổi bật; moment không giải thích được bằng 1 câu ("visual này cho thấy gì và vì sao thuộc về sản phẩm này"); đổi tên sản phẩm mà màn hình vẫn vừa; gradient/glow/shadow dùng ngoài 1 accent đã chọn khi F-01 chưa chốt.
- **Bằng chứng verify:** Screenshot + khoanh moment (1–2 chỗ) + kiểm tra template (đổi tên sản phẩm) + đếm số chỗ dùng accent/glow (chỉ 1 accent, đúng chỗ đã chọn trong direction).

---

## R-UIUX-104 — Motion drop-in: animate bằng cách đổi import primitive, không viết lại component/API; 1 lệnh animate toàn dự án; --dry-run + audit trước khi chốt

- **Nguồn:** `animate-ui/HOC-ANIMATE-UI-TONG-QUAN.md` (C7 chính, C5 phụ). Mức xác minh: repo imskyleen/animate-ui 4.937 stars / 283 forks, MIT, cập nhật 09/11/2026 (GitHub API); docs animate-ui.com/docs/cli + /docs/installation mở trực tiếp 09/11/2026. CLI `npx @animate-ui/cli@latest animate all`, Node 22.12+, tìm component qua components.json, đổi import tại chỗ, gỡ class CSS animation Motion thay thế.
- **Phạm vi:** Mọi dự án React/Next.js dùng Radix UI, Base UI hoặc React Aria (đặc biệt shadcn/ui). Áp cho NhaTrangTour admin (đã có @base-ui/react ^1.7.0 — cần thêm components.json + xác minh chỗ dùng Base UI trước khi chạy CLI).
- **Ngoại lệ cho phép:** Dự án không dùng 3 thư viện trên (clone vanilla, viewer file đơn) thì KHÔNG áp tool, chỉ áp nguyên tắc motion ở R-UIUX-105; component chưa được Animate UI hỗ trợ (CLI liệt kê "Not animated yet") thì để nguyên, không tự chế animation thay thế; Node < 22.12 thì không chạy CLI.
- **Cách thực thi:** (1) `npm install @animate-ui/react motion`; (2) chạy `npx @animate-ui/cli@latest animate all --dry-run` xem trước danh sách đổi; (3) chạy `animate all` (hoặc `animate <tên>` từng component); (4) chạy `audit` liệt kê cái gì chuyển động và mỗi animation đổi thuộc tính nào; (5) kiểm tra lại API + accessibility không đổi (focus/keyboard vẫn hoạt động).
- **Tiêu chí fail:** Viết lại component để thêm motion thay vì đổi import; animate lẻ từng component bằng tay khi CLI làm được cả loạt; chạy CLI lần đầu không --dry-run; motion phá API (prop đổi tên) hoặc phá accessibility (mất focus/keyboard); bật hết hiệu ứng của kho (Gradient Text, Particles...) thay vì chọn hiệu ứng phục vụ nội dung (xem R-UIUX-97).
- **Bằng chứng verify:** Output --dry-run + audit (danh sách file đổi + import mới) + screenshot trước/sau 1 component + kiểm tra keyboard/focus vẫn hoạt động như trước.

---

## R-UIUX-105 — Giá trị đổi thì swap có blur ~400ms, số đổi thì trượt/đếm, menu mở thì stagger hàng

- **Nguồn:** `animate-ui/HOC-ANIMATE-UI-MOTION-CHI-TIET.md` (C7 chính, C9 phụ). Mức xác minh: animate-ui.com/docs/changelog + /docs/primitives (đọc qua kết quả tìm kiếm 09/11/2026, crawl 1–9 ngày trước): Select/Combobox swap text 400ms, menu/list stagger hàng khi mở, Page Transition bằng view transitions, Sliding/Counting Number. Số 400ms nên mở lại docs đối chiếu khi áp vào code thật.
- **Phạm vi:** Mọi giá trị đổi theo thời gian trên màn hình (tỉ số live, phút thi đấu, KPI, tổng tiền, text đã chọn trong Select/Combobox) + mọi menu/list khi mở + chuyển trang/view. Áp cho clone StatsHub, viewer v8.8, NhaTrangCRM (tổng kanban R-102, phễu R-103).
- **Ngoại lệ cho phép:** Màn hình cần đọc ngay (bảng số liệu khẩn, cảnh báo) thì hiện ngay, không animation (như R-UIUX-03); người dùng bật `prefers-reduced-motion` thì tắt toàn bộ; số đổi liên tục ở tần suất cao (mỗi frame) thì chỉ cập nhật số, không swap từng lần; 400ms là số của Animate UI cho Select/Combobox — tỉ số live và KPI giữ trong khoảng 150–400ms, tổng > 600ms là quá chậm (R-UIUX-03).
- **Cách thực thi:** (1) Select/Combobox: text cũ bay lên mờ dần, text mới bay vào từ mờ, ~400ms — không đổi trong 1 frame; (2) số live (tỉ số, phút, KPI, tổng tiền): trượt/đếm tới giá trị mới; (3) menu/list mở: stagger từng hàng từ trên xuống; (4) chuyển trang/view: view transition, khung chung đứng yên, chỉ phần đổi chuyển động (nối R-UIUX-92).
- **Tiêu chí fail:** Giá trị đổi trong 1 frame (nhảy cắt); số live nhảy số không transition; menu mở tất cả hàng cùng lúc; chuyển trang cắt đột ngột; motion không trả lời được câu hỏi nào (cái gì đổi / đang ở đâu / xong chưa) mà vẫn giữ lại.
- **Bằng chứng verify:** Quay màn hình lúc giá trị đổi (thấy blur + ~400ms, không đổi trong 1 frame) + quay màn hình lúc menu mở (hàng stagger) + kiểm tra `prefers-reduced-motion` tắt hết + mỗi motion ghi được câu hỏi nó trả lời.

---

## R-UIUX-110 — Elevation trên nền tối: mặt sáng hơn + viền trắng mảnh + highlight trên cùng, không dùng shadow

- **Nguồn:** `charles-liu/HOC-CHARLES-LIU-UNSLP-DAY-07-DARK-MODE.md` (C7 chính, C1/C3 phụ). Mức xác minh: reel facebook.com/reel/1152856733916535 (10/11/2026 22:21 +07), transcript + caption đầy đủ qua facebook-cli post read; tác giả "Charles Unemployed" (owner_id 61596118783533) — ba xác nhận 11/11/2026 là cùng Charles Liu.
- **Phạm vi:** Mọi card/lớp nổi trên nền tối (dark mode, viewer 3D, sidebar tối). Áp cho card HUD viewer v8.8, card admin NhaTrangCRM, card tối trong clone.
- **Ngoại lệ cho phép:** Màn sáng thì elevation bằng shadow vẫn đúng — rule này chỉ cho nền tối; card trên nền tối nhưng đã đủ tương phản bằng màu (vd accent mạnh) thì không bắt buộc thêm highlight.
- **Cách thực thi:** (1) mặt card sáng hơn nền 1 bậc (surface cao hơn); (2) viền trắng mảnh (hairline, ~1px, trắng mờ); (3) highlight trên cùng (top edge sáng hơn) — cả 3 cùng lúc, thiếu 1 thì chiều sâu yếu; (4) không tăng shadow để tạo chiều sâu trên nền tối.
- **Tiêu chí fail:** Card tối chỉ dùng shadow (gần như vô hình) — không đọc được chiều sâu; chỉ dùng 1 trong 3 (vd chỉ viền, không mặt sáng hơn); shadow đậm trên nền tối làm card trông bẩn thay vì nổi.
- **Bằng chứng verify:** Screenshot card trên nền tối (đọc được 3 yếu tố: mặt sáng hơn + viền + highlight) + tắt hết shadow mà card vẫn nổi + kiểm tra tương phản chữ trên mặt card ≥ 4.5:1.

---

## R-UIUX-111 — Thay đổi phải lan ra từ điểm bấm (spatial continuity): hiệu ứng bắt đầu tại chỗ tương tác, lan theo khoảng cách

- **Nguồn:** `charles-liu/HOC-CHARLES-LIU-UNSLP-DAY-07-DARK-MODE.md` (C7 chính, C1/C3 phụ). Mức xác minh: cùng reel Day 7 (caption: "the night spreads out from the option you tap"; "city lights come on one by one by distance from your finger").
- **Phạm vi:** Mọi thay đổi trạng thái do người dùng kích hoạt (bấm option/filter/chip, đổi tab, mở menu) trên mọi màn hình. Áp cho clone (filter/date strip), viewer v8.8 (bấm cầu thủ/phase), NhaTrangCRM (đổi filter).
- **Ngoại lệ cho phép:** Thay đổi do hệ thống tự động (dữ liệu live về, thông báo đẩy) thì không có điểm bấm — dùng stagger thường (R-UIUX-03); người dùng bật `prefers-reduced-motion` thì tắt motion lan, chỉ giữ đổi trạng thái tức thì.
- **Cách thực thi:** (1) xác định điểm bắt đầu = vị trí bấm/chạm; (2) hiệu ứng lan ra từ điểm đó (đêm lan, highlight lan, số đổi); (3) thứ tự lan theo khoảng cách từ điểm bấm — gần trước, xa sau (choreography); (4) người dùng nhìn thấy nguyên nhân (điểm bấm) → kết quả (vùng đổi) trong cùng 1 chuyển động.
- **Tiêu chí fail:** Hiệu ứng bắt đầu ở giữa màn hình trong khi người dùng bấm ở góc; mọi phần tử đổi cùng lúc, không có thứ tự theo khoảng cách; người dùng không biết cái gì gây ra thay đổi (phải tìm lại).
- **Bằng chứng verify:** Quay màn hình lúc bấm (hiệu ứng bắt đầu đúng điểm bấm + lan theo khoảng cách) + kiểm tra `prefers-reduced-motion` tắt motion lan.

---

## Lịch sử revise

## R-UIUX-98 — Luồng khách kanban 4 cột: 1 cột = 1 trạng thái trong ngày, mỗi thẻ đúng 1 nút hành động tiếp theo, bấm 1 nút mọi số đếm đổi cùng lúc

- **Nguồn:** `code-and-chill/HOC-CODE-AND-CHILL-CLINIC-CRM.md` Bài 1 (C1 chính, phụ C5/C9). Mức xác minh: frame `best/01-patient-flow-overview.png` (t0) và `best/02-patient-flow-after-call-in.png` (t1) — bấm "Call in" ở Adaeze Wood: Waiting 5→4, In consult 5→6, "avg 9 min"→"avg 8 min", thẻ trượt sang cột In consult, phòng Room 2. Số đếm + tên + giờ đọc được rõ trên frame.
- **Phạm vi:** Màn Tổng quan / vận hành trong ngày của mọi back-office có quy trình khách (CRM đặt tour, phòng khám, đặt bàn, đặt phòng). Áp cho NhaTrangCRM: kanban "Luồng khách hôm nay" — Yêu cầu mới (new) → Đang chờ (confirmed, chưa tới giờ) → Đang diễn ra (confirmed + trong khoảng start–end) → Hoàn tất (completed hôm nay).
- **Ngoại lệ cho phép:** Quy trình < 3 trạng thái thì không làm kanban (dùng danh sách + filter); quy trình > 5 trạng thái thì gộp trạng thái phụ vào cột gần nhất, không làm 6+ cột; mobile ≤900px xếp 4 cột dọc hoặc trượt ngang có snap (không cuộn ngang toàn trang); `prefers-reduced-motion` thì thẻ đổi cột tức thì, không trượt.
- **Cách thực thi:** (1) Đúng 4 cột theo thứ tự thời gian, mỗi cột có số đếm trên tiêu đề; tổng số thẻ = số khách/lịch trong ngày (đếm được từ dữ liệu thật); (2) mỗi thẻ: avatar chữ cái đầu + tên + giờ + tên dịch vụ + chip trạng thái + **đúng 1 nút hành động tiếp theo** (nút đậm nhất trên thẻ; thẻ hoàn tất không có nút); (3) bấm nút = chuyển thẻ sang cột tiếp theo + cập nhật mọi số đếm (cột + KPI) trong cùng 1 nhịp, không tải lại trang; lỗi API thì thẻ quay lại cột cũ + báo lỗi; (4) thẻ đang chờ hiện thời gian chờ thật (đỏ khi lâu nhất, vàng khi trung bình) + header cột hiện "N đang chờ · M nguồn lực trống".
- **Tiêu chí fail:** Thẻ có 2 nút hành động ngang nhau hoặc không có nút nào mà vẫn cần làm gì đó; bấm nút mà số đếm không đổi cho tới khi tải lại trang; tổng số thẻ các cột ≠ số lịch trong ngày (thừa/thiếu); "thời gian chờ" tính từ giờ hẹn thay vì mốc check-in thật (số bịa); cột "Đang diễn ra" cần field mới trong khi suy được từ giờ (làm thừa).
- **Bằng chứng verify:** Screenshot kanban (đếm tay tổng thẻ các cột so với `/api/admin` cùng ngày) + video quay cú bấm nút 1 lần (thẻ trượt cột + số đếm đổi cùng lúc) + test tắt mạng: thẻ quay lại cột cũ + báo lỗi. ---

---

## R-UIUX-99 — Inbox vận hành: 4 số đầu màn (chưa đọc / đang chờ mình / trả lời TB / đang mở) + filter Tất cả / Chưa đọc / Của tôi + tag loại việc + badge chưa đọc trên từng dòng

- **Nguồn:** `code-and-chill/HOC-CODE-AND-CHILL-CLINIC-CRM.md` Bài 2 (C6 chính, phụ C9). Mức xác minh: frame `best/03-inbox-list-empty-state.png` (5 Unread, 5 Waiting on us, 6 min Median reply, 7 Open; filter All 11 / Unread 5 / Mine 7; dòng Amina Khan 2 unread + tag Booking, Noah Bennett tag Booking + Urgent) và `best/05-inbox-thread-open.png` (sau khi trả lời Elena Rossi: Unread 5, Median reply 10 min, Mine 8 — số đổi cùng lúc). Tên/tag/số đọc được rõ trên frame.
- **Phạm vi:** Mọi hộp thư vận hành (chat khách, email hỗ trợ, ticket). Áp cho NhaTrangCRM `app/admin/inbox.tsx`: 4 số đầu màn + filter + dòng hội thoại (tên/mã phiên + giờ + 1 dòng tin + badge chưa đọc + tag + người phụ trách).
- **Ngoại lệ cho phép:** Kênh chat chưa có read-state thì 2 số "Chưa đọc" và "Trả lời TB" được thay bằng "Đang chờ trả lời" (tin cuối là của khách) — **không được hiện số chưa đọc khi chưa đếm được thật**; chưa có assignee thì filter "Của tôi" được ẩn, không hiện số 0; tag chưa có dữ liệu thì gán theo từ khóa và cho sửa tay, không gán tag cố định sai loại việc.
- **Cách thực thi:** (1) 4 số đầu màn tính từ dữ liệu thật, đặt ngay dưới tiêu đề Hộp thư (không giấu trong tab phụ); (2) filter Tất cả / Chưa đọc / Của tôi ngay dưới ô tìm kiếm (tìm theo tên, SĐT, nội dung); (3) mỗi dòng: avatar chữ cái đầu + tên (hoặc mã phiên khi chưa nối được khách) + giờ + 1 dòng tin nhắn + badge số tin chưa đọc (màu nhấn) + tag loại việc (Đặt tour / Khẩn cấp / Kết quả / Câu hỏi — tag Khẩn cấp màu đỏ) + avatar người phụ trách; (4) trả lời 1 tin xong thì 4 số đầu màn đổi cùng lúc (chưa đọc giảm, đang chờ mình giảm); (5) empty state dạy cách dùng: ghi rõ kênh gửi + phím tắt (↑↓ chuyển hội thoại, / mở mẫu trả lời).
- **Tiêu chí fail:** Đầu màn chỉ có tiêu đề + tổng số phiên (không biết việc nào đang chờ mình); dòng hội thoại không đọc được "ai, việc gì, gấp không" trong 1 giây; badge chưa đọc hiện số nhưng đếm từ dữ liệu sai (vd đếm tổng số tin thay vì tin chưa đọc); filter "Của tôi" hiện khi chưa có assignee; empty state để trắng không dạy gì.
- **Bằng chứng verify:** Screenshot Inbox + đếm tay từ `/api/admin/chat`: số phiên mở, số phiên có tin cuối của khách (đang chờ mình), số tin chưa đọc (khi có read-state) có khớp 4 số đầu màn không + mở 1 hội thoại, trả lời, chụp lại 4 số trước/sau. ---

---

## R-UIUX-100 — Giới hạn của kênh phải hiện TRƯỚC nút gửi; hết cửa sổ trả lời chỉ được gửi mẫu

- **Nguồn:** `code-and-chill/HOC-CODE-AND-CHILL-CLINIC-CRM.md` Bài 2 (C9 chính, phụ C8/C12). Mức xác minh: frame `best/05-inbox-thread-open.png` (chip "Reply window 23 h 12 min left" + "WhatsApp opted in" + tag Question đặt ngay dưới tên Elena Rossi, trên ô soạn) và `best/04-thread-quick-replies.png` (quick-reply chips Parking / Opening hours / What to bring + ô soạn "Message Elena..." + nút gửi; tin đang gửi có icon đồng hồ). Chữ/số đọc được rõ trên frame.
- **Phạm vi:** Mọi ô soạn tin nhắn trong back-office có giới hạn theo kênh (WhatsApp 24h, Zalo, SMS, email marketing). **Nguyên tắc chung (áp cả khi kênh không có cửa sổ):** mọi giới hạn thật của kênh phải hiện trước nút gửi, không được để người dùng bấm gửi rồi mới biết không gửi được.
- **Ngoại lệ cho phép:** Kênh không có cửa sổ thời gian (chat web Toura) thì **không copy chip "Reply window 24h"** — thay bằng giới hạn thật của kênh đó (vd NhaTrangCRM: phiên ẩn danh, tin Toura chưa được máy chủ xác thực); kênh không có mẫu tin thì khi hết cửa sổ chỉ hiện "Đã hết cửa sổ trả lời — không gửi được", không cho soạn; `prefers-reduced-motion` không ảnh hưởng rule này.
- **Cách thực thi:** (1) Trong thread, ngay dưới tên khách: chip giới hạn (còn bao lâu được trả lời tự do / đã hết cửa sổ / khách đã đồng ý nhận tin hay chưa) + tag loại việc; (2) ô soạn chỉ bật khi còn trong cửa sổ hoặc khi đang gửi mẫu; hết cửa sổ thì ô soạn khóa, chỉ hiện quick-reply chips là các mẫu được phép; (3) quick-reply chips đặt trên ô soạn (mẫu trả lời 1 chạm), mỗi chip là 1 câu hoàn chỉnh có chỗ điền tên; (4) tin đang gửi hiện trạng thái đang gửi (icon đồng hồ), gửi xong hiện ✓, gửi lỗi hiện lỗi + nút gửi lại — không hiện ✓ giả khi chưa gửi được.
- **Tiêu chí fail:** Người dùng bấm gửi rồi mới biết tin không đi được (giới hạn giấu sau nút gửi); hết cửa sổ mà vẫn cho soạn tin tự do rồi báo lỗi; chip "Reply window 24h" xuất hiện trong CRM dùng chat web (copy mù luật WhatsApp); tin chưa gửi xong đã hiện ✓; ô soạn hiện trong khi chưa có API gửi (bấm gửi không có tác dụng — lỗi toast láo, xem F-04 clone).
- **Bằng chứng verify:** Screenshot thread (chip giới hạn có trước ô soạn không) + test hết cửa sổ: ô soạn có khóa không, chỉ còn mẫu không + test gửi khi tắt mạng: có hiện lỗi + nút gửi lại không, có hiện ✓ giả không. ---

---

## R-UIUX-101 — Chiến dịch gửi hàng loạt: số bị loại vì chưa đồng ý phải hiện TRƯỚC nút gửi; modal xác nhận ghi đúng số người nhận + số bị loại

- **Nguồn:** `code-and-chill/HOC-CODE-AND-CHILL-CLINIC-CRM.md` Bài 2 (C12 chính, phụ C9). Mức xác minh: frame `best/08-campaigns-full.png` (thẻ chiến dịch: "19 excluded — no WhatsApp consent", "25 excluded — no WhatsApp consent", "141 excluded — no WhatsApp consent (42 opted out, 99 consent pending)", phễu Sent/Delivered/Read/Replied/Booked, "Sending 0 of 150") và `best/07-campaign-confirm-modal.png` (modal "Send 'Well-child check-ups' now? 150 patients will get annual_checkup_recall on WhatsApp. 25 without consent are skipped." — nút "Send to 150"). Số/chữ đọc được rõ trên frame 11 (nét); frame 10 bị mờ do modal làm mờ nền — số KPI chiến dịch lấy từ frame 11, không lấy từ frame 10.
- **Phạm vi:** Mọi tính năng gửi hàng loạt tới khách (chiến dịch nhắc lịch, ưu đãi, thông báo) trên mọi kênh (WhatsApp, Zalo, SMS, email). Áp cho module Chiến dịch mới của NhaTrangCRM (Phase 3 — sau khi có consent field + template store + broadcast API).
- **Ngoại lệ cho phép:** Chưa có field consent thì **không được hiện modal gửi** — chỉ hiện màn xem trước + dòng "Chưa đủ dữ liệu để gửi (thiếu trạng thái đồng ý)"; số bị loại = 0 thì vẫn hiện "0 excluded" (đúng) thay vì giấu đi; chiến dịch nháp (Draft, chưa lên lịch) không bắt buộc có phễu — phễu chỉ hiện khi đã gửi ít nhất 1 tin.
- **Cách thực thi:** (1) Thẻ chiến dịch luôn có: tên + mã mẫu + trạng thái (Lên lịch/Đang gửi/Nháp) + số người nhận + dòng "N bị loại — chưa đồng ý nhận tin" (kèm chi tiết: bao nhiêu từ chối, bao nhiêu đang chờ đồng ý) + xem trước tin nhắn có merge field {tên, tour} + phễu 5 nấc (Đã gửi → Đã nhận → Đã đọc → Đã trả lời → Đã đặt) với số + % từng nấc; (2) nút "Gửi ngay" mở modal xác nhận ghi đúng 3 số: tên chiến dịch + mã mẫu + **số người nhận thật + số bị loại thật** ("{N} khách sẽ nhận mẫu {mã} qua {kênh}. {M} khách chưa đồng ý sẽ bị bỏ qua."); nút chính ghi "Gửi cho {N} khách", không ghi "Gửi" chung chung; (3) trong lúc gửi, thẻ hiện "Đang gửi X trong tổng N" trực tiếp; (4) KPI đầu màn: Tin đã gửi · Tỉ lệ đã đọc · Tỉ lệ trả lời · Lịch đặt lại từ chiến dịch — chỉ tính từ tracking thật, chưa có tracking thì ẩn KPI.
- **Tiêu chí fail:** Modal xác nhận chỉ ghi "Gửi ngay?" mà không ghi số người nhận/số bị loại; số bị loại bị giấu đi (chỉ hiện số người nhận); nút chính ghi "Gửi" chung chung; gửi cho người chưa đồng ý (không có bước lọc consent); KPI đọc/trả lời hiện % mà không có tracking thật; "Sending X of N" đứng yên ở 0 trong khi đã gửi xong (số giả).
- **Bằng chứng verify:** Screenshot thẻ chiến dịch + modal xác nhận (đọc 3 số: người nhận, bị loại, mã mẫu) + đối chiếu với dữ liệu thật: đếm tay số khách có consent / không có consent trong danh sách nhận + kiểm tra log gửi: số đã gửi = số trên phễu không.


## R-UIUX-102 — Kanban pipeline: mỗi cột mang số deal + tổng tiền + % xác suất giai đoạn; câu đầu màn ghi cả tổng thô + tổng có trọng số

- **Nguồn:** `code-and-chill/HOC-CODE-AND-CHILL-CRM-PIPELINE.md` (C1 chính, phụ C5/C12). Mức xác minh: frame `shots-crm/frame-05.png` (Pipeline: "20 open commissions — Worth $402,744 in total, $185,671 weighted by the odds of each stage"; 4 cột Enquiry 5/$71k/15% – Concept 6/$154k/35% – Proposal 6/$123k/60% – Contract 3/$57k/85%). Số/chữ đọc được rõ trên frame. Kiểm tra tay: 5+6+6+3=20; 71+154+123+57=405k ≈ 402.744; tổng có trọng số 71×15%+154×35%+123×60%+57×85% = 186,8k ≈ 185.671 (sai số làm tròn k).
- **Phạm vi:** Mọi kanban pipeline có giá trị tiền theo giai đoạn (CRM báo giá/đặt tour, sales pipeline, đầu tư). Áp cho view Requests của NhaTrangCRM (sau khi có % giai đoạn) và màn Prop Screener của clone StatsHub (hit rate đóng vai trò % xác suất).
- **Ngoại lệ cho phép:** Giai đoạn chưa có dữ liệu lịch sử thì ghi "chưa có xác suất" thay vì bịa % — tổng có trọng số lúc đó tính thiếu giai đoạn đó và phải ghi chú rõ; kanban trạng thái thuần túy không liên quan tiền (vd Patient flow — R-UIUX-98) thì **không áp** rule này.
- **Cách thực thi:** (1) Header mỗi cột ghi đúng 3 số: số deal + tổng tiền + % xác suất chốt của giai đoạn; % là của giai đoạn, không phải của từng deal; (2) câu đầu màn ghi cả 2 tổng, nhãn rõ ("in total" vs "weighted by the odds of each stage") — tổng có trọng số **không thay** tổng thô; (3) thẻ deal ghi đủ 5 field cùng thứ tự: tên việc / tên khách / tiền / ngày hẹn / avatar người phụ trách; (4) 1 nút hành động duy nhất đầu màn ("+ New commission") khi hành động không gắn với 1 thẻ cụ thể; (5) filter người phụ trách bằng pill avatar + ô tìm kiếm — lọc chỉ giấu thẻ, không giấu cột, không đổi % giai đoạn.
- **Tiêu chí fail:** Chỉ hiện tổng thô mà không hiện tổng có trọng số; % giai đoạn bịa khi chưa có dữ liệu lịch sử; % của giai đoạn bị gán cho deal riêng lẻ; tổng có trọng số thay hẳn tổng thô (giấu tổng thô); thẻ deal thiếu field hoặc thừa field thứ 6; lọc làm mất cột hoặc đổi % giai đoạn.
- **Bằng chứng verify:** Screenshot kanban (đọc 3 số mỗi cột + 2 tổng đầu màn) + tính tay tổng có trọng số từ số cột, đối chiếu với số đầu màn (sai số chỉ do làm tròn) + kiểm tra dữ liệu lịch sử: % giai đoạn có tính từ dữ liệu thật không.

---

## R-UIUX-103 — Phễu analytics: mỗi bước ghi số tuyệt đối + % so với bước đầu, giữa 2 bước ghi tỉ lệ chuyển đổi, dưới phễu ghi điểm rò lớn nhất + so sánh kỳ trước bằng vạch đứt

- **Nguồn:** `code-and-chill/HOC-CODE-AND-CHILL-SAAS-FUNNEL.md` (C1 chính, phụ C6/C12). Mức xác minh: frame `shots-saas/frame-03.png` (phễu "Visit to paid": 48k 100% → 9,6k 20% → 4,4k 9,1% → 2,8k 5,8% → 1,8k 3,8%; pill chuyển đổi 19,9/45,7/63,6/66,1%; footer "Overall 3,83% · Last period 3,72% · Dashed ticks: last period"; dòng "2. Started trial — 38,605 left after 'Visited pricing'"). Số/chữ đọc được rõ trên frame. Kiểm tra tay: 9,6/48=20% ≈ 19,9%; 4,4/9,6=45,8% ≈ 45,7%; 2,8/4,4=63,6%; 1,8/2,8=64,3% vs pill 66,1% — lệch ~2 điểm % do số hiển thị làm tròn k.
- **Phạm vi:** Mọi phễu chuyển đổi ≥3 bước đếm được thật (đặt tour, đăng ký, mua hàng, funnel SaaS). Áp cho route `#/prop-screener` của clone StatsHub, panel thống kê viewer v8.8 (phễu Sút → Trúng đích → Bàn), và phễu đặt tour của NhaTrangCRM khi đủ dữ liệu hành trình.
- **Ngoại lệ cho phép:** Phễu 2 bước thì chỉ ghi tỉ lệ chuyển đổi, không cần dòng "điểm rò lớn nhất"; số hiển thị làm tròn k được lệch tối đa ~2 điểm % so với pill (pill tính từ số thật chưa làm tròn) — lệch hơn thì hiện thêm 1 chữ số thập phân thay vì sửa pill; cohorts heatmap chỉ áp khi có ≥6 tháng dữ liệu.
- **Cách thực thi:** (1) Mỗi bước phễu ghi 2 số: số tuyệt đối + % so với bước đầu, gắn ngay dưới số tuyệt đối; (2) pill tỉ lệ chuyển đổi của đúng cặp bước đặt trên khe giữa 2 cột, không đặt trong cột; (3) dưới phễu 1 dòng "điểm rò lớn nhất": tên bước + số người rời + rời sau bước nào ("38,605 left after 'Visited pricing'"); (4) so sánh kỳ trước vẽ bằng vạch đứt trên cùng cột + 1 dòng chú thích ("Dashed ticks: last period") — không dùng 2 cột song song; (5) doanh thu ghi kèm định nghĩa quy đổi ngay dưới tiêu đề ("First paid month after a click, per campaign"); (6) cohorts: heatmap hàng = tháng đăng ký, cột = tháng kể từ đăng ký (M0–M11) + 4 thẻ headline (Month 1 / Month 6 / Month 11 / Strongest start) + toggle Clinics/Revenue + nút CSV/Save to Reports.
- **Tiêu chí fail:** Phễu chỉ ghi số tuyệt đối mỗi bước, không có % "of start"; không có pill chuyển đổi giữa 2 bước; không có dòng điểm rò lớn nhất; so sánh kỳ trước bằng 2 cột song song thay vì vạch đứt; doanh thu "attributed" không ghi định nghĩa quy đổi; pill chuyển đổi sửa cho khớp số làm tròn thay vì tính từ số thật; cohorts vẽ khi chưa đủ 6 tháng dữ liệu mà không ghi rõ heatmap đang thiếu.
- **Bằng chứng verify:** Screenshot phễu (đọc 2 số mỗi bước + 4 pill chuyển đổi + dòng điểm rò + footer so sánh kỳ trước) + tính tay 4 tỉ lệ từ số tuyệt đối, đối chiếu với pill (chênh lệch chỉ do làm tròn k) + kiểm tra dữ liệu thật: mỗi bước phễu có đếm từ dữ liệu thật không, "attributed revenue" có đúng định nghĩa đã ghi không.

---

## R-UIUX-106 — Điểm tổng hợp phải có vòng đo đếm lên: số đếm tới giá trị + vòng tick sáng dần cùng nhịp 1,6s power3.out; dưới vòng 3 chỉ số thành phần + 1 dòng so sánh kỳ trước ghi rõ nguyên nhân

- **Nguồn:** `code-and-chill/HOC-CODE-AND-CHILL-HEALTH-TRACKER.md` (C7 chính, phụ C1/C5). Mức xác minh: frame `shots-health/frame-01.png` (83/100, vòng đang đếm) và `frame-03.png` (90/100, vòng đã dừng); code `Dial` đọc trực tiếp từ panel (16 dòng, `size = 230, ticks = 56`, quét 300° chừa khe dưới, `gsap.to` 1,6s `power3.out`, `onUpdate: schedule(paint)`, `is-on` cho `i < Math.round(st.v)`).
- **Phạm vi:** Mọi điểm tổng hợp 0–100 có max rõ (điểm sức khỏe, form score đội, điểm vận hành hôm nay, tỉ lệ đúng giờ) trên clone StatsHub, viewer v8.8, NhaTrangCRM. Áp cho cả vòng nhỏ tái dùng (vòng "On time" 91% ở màn Medicines dùng cùng component `Dial`).
- **Ngoại lệ cho phép:** Điểm chỉ từ 1 chỉ số thì không vẽ vòng — ghi luôn chỉ số đó; điểm không có max (tổng tiền) thì chỉ count-up số thuần, không vẽ vòng; `prefers-reduced-motion` thì hiện ngay giá trị cuối, không đếm; điểm thay đổi nhỏ (vd 89 → 90) thì đếm nhanh theo độ lớn thay đổi, không giữ cứng 1,6s.
- **Cách thực thi:** (1) Component `Dial({value, max, size, ticks})`: 56 vạch radial quét 300° (chừa khe dưới), số ở giữa; (2) `gsap.to` 1,6s `power3.out`, mỗi frame bật class `is-on` cho các vạch `i < round(giá trị hiện tại)` — số và vòng chạy cùng nhịp, không lệch nhau; (3) dưới vòng ghi đúng 3 chỉ số thành phần (mỗi cái 1 thanh ngang) + 1 dòng so sánh kỳ trước ghi rõ nguyên nhân lớn nhất ("+4 since last week — steadier sleep did most of it"); (4) mọi chỉ số khác trên cùng màn cũng có so sánh kỳ trước tại chỗ (vs previous 7 days, đường đứt kỳ trước, "Days in range 30 of 30") — không giấu vào tooltip.
- **Tiêu chí fail:** Điểm hiện ngay giá trị cuối trong 1 frame (không đếm); vòng sáng hết trước khi số đếm xong (số và vòng lệch nhịp); dưới vòng không có chỉ số thành phần hoặc không có dòng so sánh kỳ trước; dòng so sánh ghi nguyên nhân không xác định được từ dữ liệu (bịa nguyên nhân); điểm tổng hợp tính từ < 3 chỉ số thành phần mà vẫn vẽ vòng.
- **Bằng chứng verify:** Quay màn hình lúc mở màn (số đếm 83 → 90 trong ~1,6s, vạch sáng dần cùng nhịp, dừng đúng 90/100) + screenshot vòng đã dừng (đếm vạch sáng ≈ value/max × ticks) + kiểm tra tay: 3 chỉ số thành phần có đo thật không, dòng nguyên nhân có suy được từ dữ liệu không.

---

## R-UIUX-107 — Sidebar thu thành rail: đo vị trí trước/sau rồi trượt main về 0 (0,6s expo.out, clearProps transform); mở lại thì wipe bằng clip-path; reduced-motion thì đổi tức thì

- **Nguồn:** `code-and-chill/HOC-CODE-AND-CHILL-PROJECT-MANAGEMENT.md` (C7 chính, phụ C6/C1). Mức xác minh: frame `shots-pm/frame-01.png` (sidebar đầy đủ) và `frame-03.png` (rail icon, main đã trượt, không nhảy cắt); code `toggleRail` đọc trực tiếp từ panel (16 dòng, `src/App.tsx`).
- **Phạm vi:** Mọi sidebar thu/mở 2 trạng thái rời rạc (đầy đủ ↔ rail icon) trong viewer v8.8 (rail điều khiển + khung 3D), NhaTrangCRM (sidebar admin), clone StatsHub (khi có sidebar). Áp cho cả nav rail dọc của CRM/clone.
- **Ngoại lệ cho phép:** Kéo-resize liên tục thì không dùng đo-trước/đo-sau (dùng CSS transition trực tiếp); panel nhỏ (quãng trượt ≤64px) thì rút thời gian xuống 0,3–0,4s thay vì 0,6s; mục nav không có icon riêng thì không thu thành rail (giữ sidebar đầy đủ hoặc dùng menu khác).
- **Cách thực thi:** (1) Trước khi đổi class: `x0 = main.getBoundingClientRect().left`, `w0 = side.offsetWidth`; (2) `html.classList.toggle('is-rail', going)` — layout nhảy tức thì ở tầng CSS; (3) sau toggle: `x1 = main.getBoundingClientRect().left`; `gsap.fromTo(main, { x: x0 - x1 }, { x: 0, duration: 0.6, ease: 'expo.out', clearProps: 'transform' })` — main bắt đầu ở độ lệch rồi trượt về 0, xong xóa `transform`; (4) chỉ khi MỞ lại (`going === false`): `grow = side.offsetWidth - w0; gsap.fromTo(side, { clipPath: 'inset(0 ${grow}px 0 0)' }, { clipPath: 'inset(0 0 0 0)', duration: 0.6, ease: 'expo.out' })` — sidebar wipe từ phải sang; (5) guard `if (reduced() || !main || !side) return;` đứng SAU toggle class, TRƯỚC mọi `gsap.fromTo` — trạng thái đúng vẫn đổi, chỉ bỏ animation.
- **Tiêu chí fail:** Sidebar thu/mở làm main nhảy 1 frame (không có trượt nối); mở lại dùng cùng animation đảo chiều thay vì wipe clip-path; còn sót `transform` trên main sau khi xong (phá sticky/fixed con); guard `reduced()` return TRƯỚC toggle class (sidebar không thu được); rail icon mất badge số hoặc mục nav không nhận ra bằng icon duy nhất.
- **Bằng chứng verify:** Quay màn hình 1 lần thu + 1 lần mở (main trượt mượt, không frame nào nhảy cắt; mở lại thấy wipe clip-path) + kiểm tra `prefers-reduced-motion` bật: sidebar vẫn thu/mở tức thì, không animation + kiểm tra DevTools sau khi xong: main không còn `transform` inline.

## R-UIUX-108 — Chat AI phải cho thấy việc + trích nguồn từng khẳng định + giữ layout ổn định: hiện từng bước xử lý thật, gợi ý bấm thay ô trống, đặt chỗ trước cho từng đoạn, AI gợi ý nhưng hỏi trước khi đổi đồ người dùng, hiện kết quả ngay rồi đồng bộ sau

- **Nguồn:** `charles-liu/HOC-CHARLES-LIU-UNSLP-AI-CHAT.md` (C12 chính, phụ C9/C7). Mức xác minh: facebook-cli post read trực tiếp (owner_id 61587620532182 khớp profile id, transcript + caption đầy đủ); chi tiết "10% rule", nhãn từng bước xử lý và nguồn 'Your runs' theo tóm tắt social.search — transcript không nhắc tới, đã ghi rõ trong bài học.
- **Phạm vi:** Mọi màn chat/trợ lý AI có trả lời dài + dùng dữ liệu thật của người dùng (lịch, dữ liệu sức khỏe, dữ liệu tour/khách) trong clone StatsHub (tóm tắt AI), viewer (phân tích trận), NhaTrangCRM (inbox AI gợi ý trả lời).
- **Ngoại lệ cho phép:** Trả lời ngắn 1 đoạn thì không cần đặt chỗ trước cho từng đoạn; labor illusion bỏ qua khi xử lý < 300ms (hiện bước xử lý rồi tắt ngay chỉ gây nhấp nháy); brushing and linking bỏ qua khi màn hình chỉ có 1 vùng dữ liệu duy nhất; film grain bỏ qua trên nền trơn (không có gradient thì không có banding để sửa).
- **Cách thực thi:** (1) Đưa 2–4 prompt gợi ý để bấm thay vì ô chat trống (recognition over recall); (2) lúc xử lý: hiện từng bước THẬT lần lượt ('Thinking' → 'Reading your last 24 runs' → 'Checking your calendar') — không bịa bước giả; (3) từng khẳng định/con số kèm trích nguồn bấm được (số lấy từ đâu, bấm vào thì tới đúng dữ liệu đó; popup mọc từ chỗ bấm — origin-aware); (4) đặt chỗ trước cho từng đoạn văn rồi mới cho chữ điền vào (layout stability — chữ không nhảy trong lúc stream); (5) AI gợi ý thoải mái nhưng PHẢI hỏi trước khi đổi đồ của người dùng (human in the loop); (6) thao tác đảo ngược được thì hiện kết quả ngay, đồng bộ sau (optimistic update — dẫn chiếu R-UIUX-73); (7) phủ film grain nhẹ lên gradient nền để hết banding.
- **Tiêu chí fail:** Màn chat chỉ có ô trống không gợi ý; AI xử lý im lặng không hiện bước nào; khẳng định/con số không có trích nguồn; chữ nhảy vị trí trong lúc stream (CLS > 0); AI đổi lịch/file/tiền của người dùng mà không hỏi trước; optimistic update dùng cho thao tác không đảo ngược được (thanh toán, xóa, gửi tin).
- **Bằng chứng verify:** Quay màn hình 1 lượt chat đầy đủ (gợi ý bấm được → từng bước xử lý hiện lần lượt → trích nguồn bấm tới đúng dữ liệu → chữ không nhảy khi stream) + đo CLS bằng Playwright (mục tiêu 0 trong lúc stream) + kiểm tra thao tác AI đề xuất: chưa bấm duyệt thì dữ liệu người dùng không đổi.

## R-UIUX-109 — Màn xác nhận phải viết tay thật + chuyển động chồng chéo + vật lý thật: xóa confetti + chữ AI chung chung; lời cảm ơn ghi tên người + chi tiết đơn thật; bước sau bắt đầu trước khi bước trước xong; coupon xé dùng vật lý thật; ký nét mực + ánh sáng buổi sáng; thư phản ứng theo con trỏ

- **Nguồn:** `charles-liu/HOC-CHARLES-LIU-UNSLP-THANK-YOU.md` (C7 chính, phụ C12/C3). Mức xác minh: facebook-cli post read trực tiếp (owner_id 61587620532182 khớp profile id, transcript + caption đầy đủ); chi tiết tiệm 'Little Kiln', men gốm độc nhất, vật lý stick-slip theo tóm tắt social.search — transcript chỉ nói "real physics"/"morning light"/"sign it with ink", đã ghi rõ trong bài học.
- **Phạm vi:** Mọi màn xác nhận/hoàn tất sau hành động có giá trị (mua hàng, đặt tour, đăng ký, gửi đơn) trong clone StatsHub (toast thêm vào favourites), viewer (tóm tắt cuối trận), NhaTrangCRM (xác nhận đặt tour).
- **Ngoại lệ cho phép:** Đơn không có chi tiết riêng đáng kể thì lời cảm ơn ghi tên người + tên dịch vụ là đủ (không bịa chi tiết); touch (không có con trỏ) thì bỏ bước thư phản ứng theo con trỏ; màn xác nhận trên màn hình nhỏ (mobile) thì rút chuyển động chồng chéo xuống 1 bước (phong bì mở → thư hiện) thay vì đủ 6 bước.
- **Cách thực thi:** (1) Xóa confetti + chữ cảm ơn chung chung; viết lời cảm ơn bằng tay — ghi tên người mua + chi tiết đơn THẬT lấy từ dữ liệu đơn hàng; (2) đặt thư vào phong bì, chuyển động chồng chéo (overlapping action): bước sau bắt đầu TRƯỚC khi bước trước kết thúc; (3) coupon tặng bạn (nếu có chương trình thật) xé bằng vật lý thật (stick-slip — có cảm giác xé giấy); (4) ký bằng nét mực vẽ dần + cho ánh sáng buổi sáng vào (chỉnh nhiệt độ màu ấm cho khớp); (5) thư phản ứng nhẹ theo chuyển động con trỏ — làm cuối cùng; (6) `prefers-reduced-motion` bật thì hiện trạng thái cuối ngay, không animation.
- **Tiêu chí fail:** Còn confetti hoặc chữ cảm ơn chung chung; lời "viết tay" bịa chi tiết giả (tên món/đơn không đúng dữ liệu thật); chuyển động rời rạc từng bước (xong bước này mới bắt đầu bước kia); coupon vẽ ra nhưng không có chương trình giới thiệu thật; reduced-motion bật mà animation vẫn chạy; màn hủy/lỗi lại chúc mừng.
- **Bằng chứng verify:** Chụp màn xác nhận trước/sau (chữ chung chung → tên + chi tiết đơn thật) + quay màn hình 1 lần (chuyển động chồng chéo thấy rõ: bước sau bắt đầu trước khi bước trước xong; coupon xé có cảm giác vật lý) + kiểm tra `prefers-reduced-motion` bật: màn xác nhận hiện trạng thái cuối ngay + kiểm tra dữ liệu: chi tiết trong lời cảm ơn khớp đúng đơn hàng vừa tạo.

---

## R-UIUX-112 — Hàng đợi trả lời review: xếp cũ nhất trước + ghi rõ lời hứa thời gian + 3 tab trạng thái có số đếm + gợi ý trả lời + nhắc tính công khai trong ô nhập

- **Nguồn:** `code-and-chill/HOC-CODE-AND-CHILL-REVIEW-MANAGEMENT.md` Bài 1 (C1 chính, phụ C6/C5). Mức xác minh: frame `shots-reviews/frame-01.png` (Overview: câu "16 reviews are waiting for a reply and 3 are held for a check", thẻ "Needs a reply — Oldest first answers keep the 24-hour promise", nút "Reply queue 16") và `frame-05.png` (tab To reply 16 / Flagged 3 / Answered 74, chi tiết review R-4809, 2 gợi ý trả lời, ô nhập "Reply to Hamza — it is public on Lena's page."). Số liệu là demo hư cấu của tác giả — bài học lấy thiết kế, không lấy số.
- **Phạm vi:** Mọi hàng đợi trả lời (review, inbox chat khách, ticket hỗ trợ) có cam kết thời gian trả lời. Áp cho NhaTrangCRM (inbox + kanban "Luồng khách hôm nay": tin chờ trả lời xếp cũ nhất trước), clone StatsHub (khi có màn đánh giá).
- **Ngoại lệ cho phép:** Không có cam kết thời gian trả lời thì bỏ dòng lời hứa, xếp theo mức độ nghiêm trọng (1 sao trước) hoặc theo lượt xem thay vì cũ nhất trước; kênh chưa có quy tắc giữ review thì bỏ tab Flagged (không hiện tab trống); gợi ý trả lời chỉ dùng khi có dữ liệu thật để điền (tên khách + tên dịch vụ) — không có thì để người trả lời tự viết, không gợi ý chung chung; trả lời bằng tài khoản chính mình thì không cần dòng nhắc công khai trong ô nhập.
- **Cách thực thi:** (1) Câu đầu màn đếm sẵn việc ("N review đang chờ trả lời và M review đang giữ"); (2) thẻ "Cần trả lời" xếp cũ nhất trước, ghi rõ luật xếp hàng + lời hứa thời gian ngay dưới tiêu đề thẻ ("Oldest first answers keep the 24-hour promise"); (3) nút "Hàng đợi trả lời N" trên đầu màn là lối vào 1 bấm tới hàng đợi; (4) tách 3 tab có số đếm: Cần trả lời / Đang giữ (vi phạm quy tắc) / Đã trả lời — review đã trả lời không đếm lại vào việc còn lại; kèm filter (sao / loại) + sort Cũ nhất / Mới nhất / Ưu tiên; (5) chi tiết mỗi review ghi đủ bối cảnh (tên + thành phố + ngày giờ + công việc + ảnh đính kèm + điểm của người được review) + nút Giữ lại (Flag); (6) hiện 2 gợi ý trả lời điền dữ liệu thật + ô nhập ghi rõ tính công khai ("Trả lời … — tin này khách sẽ thấy") khi trả lời thay mặt người khác.
- **Tiêu chí fail:** Hàng đợi xếp mới nhất trước trong khi có cam kết thời gian (review cũ quá hạn chìm dưới); review bị giữ lẫn trong hàng đợi trả lời (trả lời nhầm review vi phạm); tab Đang giữ hiện số 0 nhưng không có quy tắc giữ nào; gợi ý trả lời là chữ chung chung không có dữ liệu thật; trả lời thay mặt người khác mà ô nhập không nhắc tính công khai; trả lời 1 review xong mà số đếm 3 tab + badge sidebar không đổi cùng lúc.
- **Bằng chứng verify:** Screenshot Overview (câu đầu màn đếm đúng N/M + thẻ "Cần trả lời" ghi luật xếp hàng + lời hứa) + screenshot màn Reviews (3 tab cộng lại = tổng review công khai; filter + sort đổi đúng danh sách) + test trả lời 1 review: số tab Cần trả lời giảm 1, Đã trả lời tăng 1, badge sidebar đổi cùng lúc + kiểm tra gợi ý trả lời: tên khách + tên dịch vụ trong gợi ý khớp dữ liệu thật.

---

## R-UIUX-113 — Directory pros + onboarding 4 bước: mỗi thẻ đúng 3 số (việc / % trả lời / năm tham gia) + pill trạng thái Live/Paused + pipeline xác minh mỗi cột 1 nút hành động

- **Nguồn:** `code-and-chill/HOC-CODE-AND-CHILL-REVIEW-MANAGEMENT.md` Bài 2 (C6 chính, phụ C1/C5). Mức xác minh: frame `shots-reviews/frame-07.png` và `frame-09.png` (Directory: 8 thẻ, mỗi thẻ tên + nghề · thành phố + sao + điểm + (số review) + jobs / replies / joined + pill Live/Paused; filter All/Live/Onboarding/Paused) và `frame-10.png` (Onboarding: 4 cột Applied / ID checked / Insured / Licence, mỗi cột 1 thợ + vòng tròn "x of 4 documents approved" + 1 nút hành động + cột Live 18). Số liệu là demo hư cấu của tác giả — bài học lấy thiết kế, không lấy số.
- **Phạm vi:** Mọi danh sách đối tác/người cung cấp dịch vụ + luồng xác minh hồ sơ đối tác. Áp cho NhaTrangCRM (danh sách đối tác + luồng xác minh: duyệt giấy tờ → duyệt bảo hiểm → duyệt giấy phép → kiểm tra lý lịch), clone StatsHub (khi có màn quản lý nguồn/đối tác).
- **Ngoại lệ cho phép:** Thợ/đối tác chưa có việc nào thì ghi "0 jobs", không giấu số 0; % trả lời chỉ tính khi có dữ liệu tin/review thật — chưa có thì ghi "chưa có dữ liệu", không bịa %; mỗi loại thợ cần số giấy tờ khác nhau thì vòng tròn ghi "x of N" theo loại đó, không giữ cứng 4; bước xác minh cần 2 người duyệt song song thì tách thành 2 cột, không nhét 2 nút vào 1 cột.
- **Cách thực thi:** (1) Lưới thẻ 4 cột (desktop), mỗi thẻ: avatar chữ cái đầu + tên + nghề · thành phố + sao + điểm + (số review) + đúng 3 số (việc đã làm / % trả lời / năm tham gia) + pill trạng thái ở góc thẻ — Live màu trung tính, Paused màu cảnh báo (vàng), khác nhau cả màu lẫn chữ; (2) filter trên đầu: search tên/nghề/thành phố + chọn loại + All / Live / Onboarding / Paused; (3) tab Directory / Onboarding là 2 mặt của cùng 1 view (cùng breadcrumb, cùng nút hành động chính "Mời đối tác", chuyển tab chỉ đổi nội dung lưới); (4) pipeline onboarding 4 cột theo thứ tự thời gian, mỗi cột: 1 đối tác + vòng tròn tiến độ giấy tờ (ô đã xong tô đầy, ô chưa xong để trống, ghi "x of N documents approved") + đúng 1 nút hành động duy nhất theo bước (Check photo ID / Check insurance / Check licence / Run background check); (5) cột cuối tóm tắt kết quả: "Live N — Ready to take bookings" + câu giải thích việc bấm nút cuối làm gì (duyệt giấy tờ cuối thì lên Live + nhận welcome pack) + nút mời thêm.
- **Tiêu chí fail:** Thẻ pros thiếu 1 trong 3 số hoặc ghi số không đo được từ dữ liệu; pill Paused chỉ khác chữ, không khác màu (người quét nhanh không phân biệt được); thợ Paused vẫn nhận việc vì không lọc được; 1 cột onboarding có 2 nút hành động ngang nhau hoặc không có nút nào mà vẫn cần làm gì đó; vòng tròn tiến độ ghi số giấy tờ không khớp quy định của loại thợ đó; bấm nút duyệt xong mà thẻ không chuyển cột + số đếm không đổi cùng lúc.
- **Bằng chứng verify:** Screenshot Directory (đếm tay 3 số trên 3 thẻ bất kỳ so với dữ liệu thật; filter Paused chỉ hiện thợ Paused) + screenshot Onboarding (4 cột + mỗi cột đúng 1 nút; vòng tròn "x of N" khớp số giấy tờ đã duyệt thật) + test bấm 1 nút duyệt: thẻ chuyển cột + số đếm cột đổi cùng lúc + kiểm tra cột Live: số thợ Live tăng đúng 1.

---

## R-UIUX-114 — Picker chọn số: kéo cả chiều rộng + số to nhất + 1 màu nhấn trên kim + số trượt/tabular/chỉ animate delta + snap số tròn + inertia + motion blur + haptic từng nấc + phát sáng khi hover

- **Nguồn:** `charles-liu/HOC-CHARLES-LIU-UNSLP-DAY-01-AGE-PICKER.md` (Day 1 of Removing AI Slop, C7 chính, phụ C5/C8). Mức xác minh: caption đầy đủ 13 kỹ thuật (facebook-cli post read trực tiếp, owner_id 61587620532182 khớp profile id, post_id 122129099799254017); transcript không trả về trong lần đọc — nội dung theo caption + đối chiếu tóm tắt social.search.
- **Phạm vi:** Mọi picker chọn 1 giá trị số có thứ tự, khoảng hẹp (tuổi 0–100, số lượng, số người, mức độ 1–10, ngày trong tháng). Áp cho clone StatsHub (bộ chọn số kỳ), viewer (scrubber chọn phút trận + tốc độ phát lại), NhaTrangCRM (số khách/số đêm trong form báo giá).
- **Ngoại lệ cho phép:** Nhập chính xác (số điện thoại, mã OTP, mã bưu điện — gõ bàn phím nhanh hơn cuộn); danh sách dài không thứ tự (chọn quốc gia/thành phố — dùng search, không cuộn); giá trị cần thập phân (tiền, cân nặng — dùng input số + stepper); haptic (rung từng nấc) chỉ có trên thiết bị hỗ trợ — web desktop bỏ haptic, giữ phản hồi thị giác, không giả haptic bằng âm thanh to; người dùng bật `prefers-reduced-motion` thì tắt inertia + motion blur + tiếng tick, chỉ giữ snapping + tabular + highlight khi hover.
- **Cách thực thi:** (1) Vùng kéo = cả chiều rộng control (Fitts's law), không phải chỉ núm slider nhỏ; (2) số đang chọn to nhất màn hình (visual hierarchy), kim chỉ là thứ duy nhất mang màu nhấn (Von Restorff); (3) số trượt thay vì nhảy chỗ (object constancy) + mọi chữ số cùng độ rộng (tabular figures, `font-variant-numeric: tabular-nums`) + chỉ animate chữ số đổi (animate only the delta — từ 25 sang 26 thì chỉ "5 → 6" chuyển động); (4) thả tay thì snap về số nguyên gần nhất; flick thì inertia trượt dần rồi dừng; số chạy nhanh thì motion blur nhẹ; (5) mỗi nấc có tick nhìn thấy + nghe thấy (multimodal feedback); hover thì picker phát sáng báo là tương tác được trước khi chạm (visual cues); (6) hành vi giống bánh xe thật (skeuomorphism hành vi — cách quay, không phải chất liệu giả da/kim loại) nên không cần label hướng dẫn; hướng cuộn trùng hướng tăng của giá trị (natural mapping — lên = già hơn).
- **Tiêu chí fail:** Chỉ kéo được núm nhỏ, không kéo được cả chiều rộng; số nhảy chỗ khi kéo nhanh (phải đọc lại từ đầu); thả tay dừng ở số lẻ (vd "25,4 tuổi"); từ 25 sang 26 mà cả cụm "25" chuyển động hoặc chữ số rung (không tabular); cuộn lên mà số giảm (mapping ngược); đi qua từng nấc mà không có phản hồi nào (không tick, không tiếng, không sáng).
- **Bằng chứng verify:** Video quay màn hình picker: kéo nhanh qua 10 nấc (số trượt, không nhảy) + thả tay giữa 2 số (tự trượt về số tròn) + chụp 2 trạng thái 25 → 26 (chỉ chữ số "5 → 6" đổi, chữ số "2" đứng yên, hàng không rung) + test hover (picker phát sáng trước khi bấm) + bật `prefers-reduced-motion` (inertia/blur/tiếng tắt, snapping + tabular còn).

---

## R-UIUX-115 — Stress grid 2 trục: hàng giá trị × cột lãi suất, ô = số khoản vỡ + % sổ sách, ô chọn viền lime, tổng tiền rủi ro + danh sách khoản vỡ kèm chỉ số từng khoản

- **Nguồn:** `code-and-chill/HOC-CODE-AND-CHILL-PRIVATE-CREDIT.md` Bài 2 (C1 chính, phụ C6). Mức xác minh: frame `shots-loan-a/frame-11.png` (lưới 4 hàng × 5 cột, ô −10%/+100bp viền lime: 7 khoản, 70%; "$10.54m of the book at risk" + danh sách khoản vỡ kèm LTV/DSCR từng khoản) và `frame-01.png`/`frame-03.png` (đồng hồ LTV đếm lên 63.1% → 63.8%, dẫn chiếu R-UIUX-106). Số liệu là demo hư cấu của tác giả — bài học lấy thiết kế, không lấy số.
- **Phạm vi:** Mọi danh mục có ngưỡng vỡ rõ (LTV/DSCR/covenant) + 2 biến căng thẳng (giá trị × lãi suất, cầu × giá, lượng × đơn giá). Áp cho NhaTrangCRM (lưới rủi ro: số khách × ngày cận), clone StatsHub (doanh thu theo mùa × giá).
- **Ngoại lệ cho phép:** Chỉ có 1 biến căng thẳng thì dùng thanh trượt 1 chiều + danh sách vỡ theo ngưỡng, không vẽ lưới 2 trục; số thực thể < 5 thì liệt kê trực tiếp từng khoản, không cần lưới; không có ngưỡng cứng thì dùng heatmap liên tục, không ghi số khoản vỡ.
- **Cách thực thi:** (1) Ghi policy ngay đầu màn, nơi nó được thực thi (vd "Credit policy LTV ≤ 70%, DSCR ≥ 1.25×") + 1 câu nói rõ màn này trả lời câu hỏi gì ("Where the book would break…"); (2) lưới hàng = biến 1 (giá trị: Today / −5% / −10% / −15%), cột = biến 2 (lãi suất: +0 / +50 / +100 / +150 / +200 bp); mỗi ô ghi **số khoản vỡ + % sổ sách**, đậm dần theo mức vỡ; (3) biến thứ 3 đổi bằng pill (Income flat / −10% / −20%, slidePill), không thêm trục; (4) ô đang chọn viền rõ (lime), không chỉ đổi màu; (5) bên phải lưới: tổng tiền rủi ro ("$10.54m of the book at risk") + danh sách khoản vỡ kèm chỉ số từng khoản (LTV + DSCR); (6) tabs 3 mặt cùng 1 view (Stress grid / Watchlist / Covenants) chuyển bằng slidePill (R-UIUX-89), không load lại trang.
- **Tiêu chí fail:** Ô lưới chỉ ghi số khoản mà không ghi % sổ sách (hoặc ngược lại — không biết nặng nhẹ); ô đang chọn chỉ đổi màu, không có viền (không biết đang xem kịch bản nào); không ghi policy đầu màn (người đọc không biết ngưỡng vỡ là bao nhiêu); danh sách khoản vỡ thiếu LTV hoặc DSCR từng khoản; lưới chỉ có 1 biến mà vẫn vẽ 2 trục.
- **Bằng chứng verify:** Screenshot màn Risk (policy đầu màn + lưới đủ 2 trục có đơn vị + ô chọn viền rõ + tổng tiền rủi ro + danh sách khoản vỡ đủ LTV/DSCR) + test bấm 1 ô khác: tổng tiền + danh sách đổi theo đúng kịch bản ô đó + kiểm tra 1 khoản trong danh sách: LTV/DSCR khớp dữ liệu thật.

---

## R-UIUX-116 — Overview đếm lên cùng nhịp: lời chào + số việc hôm nay + 4 hàng trạng thái 3 đoạn + thẻ tiền 1 màu nhấn + donut + pulse giờ/capacity

- **Nguồn:** `code-and-chill/HOC-CODE-AND-CHILL-STUDIO-MANAGEMENT.md` Bài 1 (C1 chính, phụ C5/C7). Mức xác minh: frame `shots-loan-b/frame-01.png` → `frame-05.png` (mọi số đếm lên cùng nhịp khi vào màn: Tasks 72 → 80, tiền £181,687.19 → £203,036.26, donut 50% → 56%, giờ 251.5h → 281h; số "đã xong" giữ nguyên trong lúc tổng đếm lên). Số liệu là demo hư cấu của tác giả — bài học lấy thiết kế, không lấy số.
- **Phạm vi:** Mọi overview của người quản lý 1 nhóm việc trong ngày (studio, agency, đội vận hành tour): có việc hôm nay + tiền chờ thu + giờ làm. Áp cho NhaTrangCRM (overview ngày: báo giá chờ trả lời + khách đi hôm nay + giờ làm), clone StatsHub.
- **Ngoại lệ cho phép:** Màn chi tiết 1 việc thì dùng dossier (1 màn = 1 thực thể, xem Bài 1 file `HOC-CODE-AND-CHILL-PRIVATE-CREDIT.md`), không dùng overview này; dashboard chỉ có số tiền thì dùng KPI thuần, không cần hàng trạng thái; việc chỉ có xong/chưa xong thì thanh 2 đoạn, không cố tách Moving/Waiting cho đủ 3 màu.
- **Cách thực thi:** (1) Câu đầu màn đếm việc của hôm nay ("9 tasks on your list, 4 sessions in the suites today") + ngày — không đếm tổng chung chung; (2) 4 hàng trạng thái, mỗi hàng: tên + tổng + số đã xong + thanh 3 đoạn **Done (trắng) / Moving (cam) / Waiting (tối)** + số từng đoạn, legend ghi ngay trên đầu bảng; (3) thẻ tiền là thứ duy nhất mang màu nhấn, đếm lên + 2 số phụ (chờ thu / trong tuần) + pill cảnh báo hóa đơn quá hạn; (4) donut tỉ lệ + bảng số từng trạng thái (2 cách đọc cùng 1 dữ liệu); (5) pulse: giờ log so với capacity + tabs kỳ (Whole team / 7 days / 8 weeks / 6 months, slidePill) + sparkline; (6) mọi số đếm lên cùng nhịp khi vào màn, số "đã xong" giữ nguyên trong lúc tổng đếm lên (R-UIUX-106); (7) rail "Up next for you — Tick one off and it moves to Done" + sidebar "Tracked today" + timer chạy.
- **Tiêu chí fail:** Câu đầu màn đếm tổng chung chung, không đếm việc hôm nay; hàng trạng thái chỉ ghi tổng, không tách Done/Moving/Waiting; tiền không nổi bật (nhiều màu nhấn ngang nhau) hoặc không có pill cảnh báo hóa đơn quá hạn; donut tỉ lệ không khớp số đếm bảng (vd 56% mà bảng cộng lại không phải 45/80); giờ log không so với capacity; số đếm lên lệch nhịp nhau (tiền xong trước, donut xong sau); số đếm kanban không khớp số đếm Overview.
- **Bằng chứng verify:** Screenshot Overview lúc vừa vào màn (câu đầu màn đếm việc hôm nay + 4 hàng đủ 3 đoạn + thẻ tiền 1 màu nhấn + donut + pulse) + video quay lúc load (mọi số đếm lên cùng nhịp, số đã xong giữ nguyên) + kiểm tra số đếm: tổng hàng trạng thái = tổng donut = tổng kanban (vd 35 mở + 45 xong = 80).

---

| Ngày | Thay đổi |
|---|---|
| 06/11/2026 | Tạo file DRAFT từ mẻ học Memorisedly 1 (17 bài) — 16 rules R-UIUX-01 → R-UIUX-16. Chưa LAP-10X, chưa QC độc lập, chưa phải chuẩn bắt buộc. |

| 06/11/2026 | Append mẻ học uxpeak 2 (17 bài) — 15 rules mới R-UIUX-17 → R-UIUX-31. Không sửa/xóa 16 rules cũ. Không có rule mới từ Ep 1 và Redesign-3 (trùng nguyên tắc cũ 1, 2, 13, 16 — đã dẫn chiếu). Vẫn DRAFT, ☐ Not done, chưa LAP-10X, chưa QC độc lập, chưa sync HTML, chưa check-docs. |
| 06/11/2026 | Đính chính kênh: series Beginner Ep 1–15 (gồm Ep 3) thuộc kênh Maisha Farzana Taki (34 sub), KHÔNG phải uxpeak — xác minh bằng cách mở trực tiếp từng trang video + liệt kê toàn bộ 22 video trên trang Videos của @uxpeak. 10 file bài học chuyển từ `uxpeak/` sang `maisha/`; rules R-17, R-21, R-22, R-25 đổi nguồn sang Maisha; R-23/24 đổi nguồn sang video Ep 3 của Maisha (sửa luôn câu 'đã mở trực tiếp Ep 3' ghi sai trước đó — Ep 3 chỉ học qua inventory paraphrase). uxpeak thật còn 21 bài đã học (14 cũ + 7 mẻ 2); Maisha 5 bài; tổng 44 bài giữ nguyên, chỉ đổi nguồn. Vẫn DRAFT, ☐ Not done. |
| 06/11/2026 | Append mẻ Maisha (Ep 7, 10, 11, 15 — nguồn thứ 3, ba quyết tối 06/11/2026) — 5 rules mới R-UIUX-32 → R-UIUX-36. Ep 11 mở trực tiếp trang video (mô tả + chapters đầy đủ); Ep 7, 10, 15 xác minh một phần (tiêu đề + URL đã xác minh, trang video trả lỗi khi mở lại — không thử lại; phương pháp đối chiếu tài liệu chính thức, đã ghi rõ 'chưa xác minh' trong file bài học). Maisha đã học 9/15 tập (Ep 2, 3, 7, 8, 9, 10, 11, 14, 15); còn 6 khung chuẩn tham khảo (Ep 1, 4, 5, 6, 12, 13). Vẫn DRAFT, ☐ Not done. |
| 06/11/2026 | Append mẻ evondevKit (skill `ui-ux` v0.6.0, repo github.com/evondev/evondevKit — ba quyết học thành bài học tối 06/11/2026) — 6 rules mới R-UIUX-37 → R-UIUX-42. Đã đọc trực tiếp SKILL.md đầy đủ + luật chính các file tham chiếu (mirror tại `~/workspace/ui-ux-statshub/evondev/`); chưa đọc budgets.md, brand-tokens.md, locked-rules.md, responsive.md, system.md, review.md, refactor.md, tailwind-v4-traps.md, tokens.css, layouts/form.md, overlay.md, pricing.md — đã ghi rõ 'chưa xác minh' trong file bài học. Mỗi bài học có mục 'Đối chiếu' (luật evondevKit ↔ rule BT-* ↔ R-UIUX) để chuẩn bị hợp nhất thành 1 bộ chuẩn; chưa viết bộ chuẩn hợp nhất. Vẫn DRAFT, ☐ Not done. |
| 06/11/2026 | Append mẻ David Mraz (7 video UI, nguồn thứ 6, ba quyết theo dõi dài hạn tối 06/11/2026) — 7 rules mới R-UIUX-43 → R-UIUX-49. 4 bài nguồn chính là 5 ảnh chụp reel Facebook do ba gửi (Bento Grid 2 breakpoint, Grid Concepts, 12 layouts, iOS Gestures) + bài đăng gốc Instagram/Threads đã xác minh qua social.search; 3 bài từ IG reel (Modal Animations, Clamp Playground, Skeleton Loading), nội dung đọc qua social.search. Reel AI Engineering +262% đã đọc, không phải UI nên không file. YouTube @davidm_ai mở ra không hiện video nào; X bị chặn bởi policy nên không đọc được post X. Vẫn DRAFT, ☐ Not done. |
| 06/11/2026 | Append mẻ David Mraz 2 (19 video UI còn lại trong queue — ba lệnh 'Tiếp tục phân tích các video khác bổ sung cho kho') — 19 rules mới R-UIUX-50 → R-UIUX-68. 3 agent chạy song song (Layout / Motion / Components); Output đối chiếu viewer v8.4 làm chính. Mobile Login là bài chính đầu tiên của C8 — mọi category C1–C12 đều có bài chính. Chưa học: Bento bản IG (chờ nguồn đọc được), Data Structures (không phải UI), ~30 carousel (chờ URL trực tiếp), 2 chưa phân loại. [Dòng này bổ sung khi làm mẻ Lucian vì lịch sử đang thiếu — mẻ 2 không có dòng revise.] Vẫn DRAFT, ☐ Not done. |
| 06/11/2026 | Append mẻ Lucian UX/UI Prompt (kho 400 prompt, lucianlabs.dev — ba gửi reel AI xàm xí tối 06/11/2026) — 4 rules mới R-UIUX-69 → R-UIUX-72. Nguồn xác minh: mở trực tiếp gallery (400 prompt 001–400) + GitHub README (Seokwoooo/lucian-uxui-prompt) + API index.json (count 400, 27 categories); reel AI xàm xí tìm được qua social.search (facebook.com/reel/1628184612079428, 03/11/2026). Chưa đọc nội dung prompt đầy đủ từng element (sau nút Copy prompt / file API {lang}/e/{id}.txt) — đã ghi rõ 'chưa xác minh' trong file bài học. Vẫn DRAFT, ☐ Not done. |
| 07/11/2026 | Append mẻ creator-watch-daily (cron sáng): 1 reel mới Charles Liu "Day 3 of Removing AI Slop" (05/11/2026, facebook.com/reel/1447477464194006) — 1 rule mới R-UIUX-73 (nút 2 trạng thái: trạng thái đọc được + optimistic update + overshoot + roll count). Tìm qua social.search, xác minh bằng facebook-cli post read trực tiếp (owner_id khớp profile id, transcript đầy đủ). Ania Kubow không có reel mới. Vẫn DRAFT, ☐ Not done, chưa LAP-10X, chưa QC độc lập, chưa sync HTML, chưa check-docs (theo lệnh cron). |
| 07/11/2026 | Append mẻ ui-ux-learn-20-daily (15 video): Memorisedly #6 (3 AI tools) + uxpeak Bad vs Great + Burger Short + Maisha Ep 1/4/5/6/12/13/16/17/18/19/20/21 — 12 rules mới R-UIUX-74 → R-UIUX-85. Ep 12/13 trùng R-UIUX-23/24 (chỉ dẫn chiếu; Ep 12/13 nay đã học đầy đủ nên có thể cập nhật dòng nguồn của R-23/24 khi QC cuối). Burger Short trùng R-UIUX-27 (dẫn chiếu). Đính chính: R-UIUX-67 là AI Steppers, không phải Midjourney — bài Midjourney chưa từng thành rule. Đính chính Module series Maisha: Ep 4/5 thuộc Module 1, Ep 6 mở đầu Module 2. Maisha Ep 1–21 đã học hết (21/21 tập đã phát hành); uxpeak hết queue (23/23 video đã biết); Memorisedly còn 3 reel chưa xác minh URL (#19/#20/#21). Vẫn DRAFT, ☐ Not done, chưa LAP-10X, chưa QC độc lập, chưa sync HTML, chưa check-docs (theo lệnh cron — chỉ làm khi hết queue). |
| 08/11/2026 | Append mẻ creator-watch-daily (cron sáng): 2 reel mới Charles Liu "Day 2 of Removing AI Slop" (04/11/2026, màn OTP, facebook.com/reel/2072116107510602) + "Day 4 of Removing AI Slop" (07/11/2026, màn đăng nhập Window Seat, facebook.com/reel/2162833030983946) — 2 rules mới R-UIUX-86 → R-UIUX-87 (màn OTP + màn đăng nhập). Tìm qua social.search, xác minh bằng facebook-cli post read trực tiếp (owner_id khớp profile id, transcript đầy đủ). Ania Kubow không có reel mới. Ghi nhận: dãy số rule thiếu R-UIUX-19 và R-UIUX-20 từ trước (không có trong file) — số rule cao nhất trước mẻ này là 85, ghi tiếp 86/87 đúng quy tắc; việc lấp/sửa gap 19/20 thuộc bước hoàn thiện, không tự đánh lại số. Vẫn DRAFT, ☐ Not done, chưa LAP-10X, chưa QC độc lập, chưa sync HTML, chưa check-docs (theo lệnh cron). |
| 08/11/2026 | Append mẻ Code & Chill (ba gửi link reel tối 08/11/2026, khen "Quá đẹp", lệnh chụp ảnh dashboard + hiệu ứng và theo dõi dài hạn — nguồn thứ 7) — 1 reel "Bakery sales dashboard" (facebook.com/reel/1933380840975509, 08/11/2026 22:15 +07) thành 3 bài (dashboard layout C1 + slidePill C7 + warm color/type C3) — 3 rules mới R-UIUX-88 → R-UIUX-90. Video tải về bằng yt-dlp (720×1280, 5,22s, 30fps), frame thật trong `code-and-chill/shots/` (đã mở xem bằng mắt); số liệu dashboard là dữ liệu demo của tác giả. Chưa đo mã hex/tương phản bằng color picker — đã ghi rõ 'chưa xác minh' trong bài học. Ghi nhận: reel thứ 2 của kênh (Cinema back office dashboard, 31/10/2026) và reel thứ 3 (WhatsApp clinic CRM dashboard, 28/10/2026) đang xử lý ở luồng khác (NhaTrangCRM spec) — không học ở đây. Vẫn DRAFT, ☐ Not done, chưa LAP-10X, chưa QC độc lập, chưa sync HTML, chưa check-docs. |
| 08/11/2026 | Append mẻ Code & Chill Cinema (ba gửi reel thứ 2, lệnh "Đặc biệt muốn làm cho NhatrangCRm") — 1 reel "Cinema back office dashboard" (facebook.com/reel/1473800611304190, 31/10/2026 14:25 +07) thành 1 bài (C1 chính, C7/C5 phụ) + spec áp dụng cho NhaTrangCRM (`UNG-DUNG-CINEMA-CHO-NHATRANGCRM.md`, mapping M-01→M-12, phase Overview → tab CRM → Inbox) — 4 rules mới R-UIUX-91 → R-UIUX-94. Video tải về bằng yt-dlp (1080×1920, 5,06s, 30fps), frame thật trong `code-and-chill/shots-cinema/` (đã mở xem bằng mắt); app trong reel là hư cấu ("Kinlo"), mọi số là dữ liệu demo. Theme wipe hình tròn chỉ thấy trong code panel, không thấy chạy trong video — đã ghi rõ 'chưa xác minh'. Dữ liệu CRM còn thiếu để áp được: trạng thái thanh toán + tiền đã thu, sức chứa mỗi lượt tour, trạng thái vắng mặt nguồn lực, tìm kiếm toàn cục (xem spec §5). Vẫn DRAFT, ☐ Not done, chưa LAP-10X, chưa QC độc lập, chưa sync HTML, chưa check-docs. |
| 09/11/2026 | Merge mẻ Code & Chill Clinic CRM (ba gửi reel thứ 3, không kèm lời) — 1 reel "WhatsApp clinic CRM dashboard" (facebook.com/reel/3357793731072539, 28/10/2026 13:02 +07) thành 2 bài trong 1 file (Patient flow kanban C1 + Inbox/Lịch/Chiến dịch C6) + spec áp dụng cho NhaTrangCRM (`UNG-DUNG-CLINIC-CRM-CHO-NHATRANGCRM.md`, phase 1 kanban/xem Tuần → phase 2 field nhỏ → phase 3 API gửi + chiến dịch) — 4 rules mới R-UIUX-98 → R-UIUX-101. ĐÁNH LẠI SỐ: agent Clinic đề xuất R-95→98 (PROVISIONAL, lúc viết draft đang ở R-94), nhưng mẻ repo unslop đã append R-95→97 trước, nên Clinic dời thành R-98→101 (không trùng). Video tải bằng yt-dlp (1080×1920, 11,2s, 30fps), frame thật trong `code-and-chill/shots-clinic-crm/best/` (01–08, đã mở xem bằng mắt); phòng khám trong reel là hư cấu ("Northside Family Clinic"), mọi số là dữ liệu demo. Vẫn DRAFT, ☐ Not done, chưa LAP-10X, chưa QC độc lập, chưa sync HTML, chưa check-docs. |
| 09/11/2026 | Append mẻ repo unslop (ba bổ sung link GitHub tối 08/11/2026, nguồn tham khảo cho chủ đề Removing AI Slop của Charles Liu) — repo heydamir/unslop (Damir Sokolovsky, tạo 29/10/2026, commit a6f121e, 11.834 stars, CC BY 4.0) thành 2 bài (tổng quan C1 + 9 pass/tokens/story video C5) — 3 rules mới R-UIUX-95 → R-UIUX-97. Đọc bằng GitHub CLI + browser.open; so sánh với series Charles Liu Day 2/3/4 (không có bằng chứng Charles dùng repo này — chỉ cùng chủ đề); xung đột repo ↔ luật nhà ghi rõ (F-01 glow/gradient, thang 4px vs 8pt, thang chữ F-04/F-05 — luật nhà thắng, không tự chọn phe). Số cao nhất lúc ghi là R-UIUX-94 (mẻ Cinema đã merge). Chưa chạy snapshot.mjs/story.mjs trong stack nhà; chart hierarchy overview CRM chưa mở admin thật để xác minh. Vẫn DRAFT, ☐ Not done, chưa LAP-10X, chưa QC độc lập, chưa sync HTML, chưa check-docs. |
| 09/11/2026 | Dọn mechanical (không đổi nội dung normative): đưa R-91→94 về đúng thứ tự số (trước R-95); gom bảng changelog thành 1 bảng liên tục (dòng unslop 09/11 trước đây nằm trên header bảng); sửa header "20 video" lỗi thời; sửa reference treo R-UIUX-19 trong file evondev (xem HOC-EVONDEVKIT-ANTI-SLOP.md). Vẫn DRAFT, ☐ Not done, chưa LAP-10X, chưa QC độc lập, chưa sync HTML, chưa check-docs. |
| 09/11/2026 | Append mẻ creator-watch-daily (cron sáng): 2 reel mới Code & Chill "Interior design studio CRM dashboard" (facebook.com/reel/28963847796605110, 08/11/2026) + "SaaS revenue analytics dashboard" (facebook.com/reel/1555972142999537, 08/11/2026) — 2 rules mới R-UIUX-102 → R-UIUX-103. Tìm qua social.search, xác minh bằng facebook-cli post read trực tiếp (owner_id 61590943691457 khớp profile id, không có transcript — học từ frame đã chụp: video tải bằng yt-dlp, 11 frame 2fps mỗi reel, đã mở xem bằng mắt). Charles Liu không có reel mới (không có Day 5 trong kết quả tìm kiếm); Ania Kubow không có reel mới. Tổng bài học: 116.
| 09/11/2026 | Append mẻ Animate UI (ba gửi link share + ảnh chụp reel trưa 09/11/2026, kênh "AI xàm xí" giới thiệu thư viện Animate UI) — 1 reel (facebook.com/reel/4481523892114780, 31/10/2026 16:50 +07) + repo imskyleen/animate-ui (4.937 stars, MIT, cập nhật 09/11/2026) + docs animate-ui.com thành 2 bài (tổng quan C7/C5 + motion chi tiết C7/C9) — 2 rules mới R-UIUX-104 → R-UIUX-105. Reel xác minh bằng facebook-cli post read trực tiếp (owner_id 61557693475646 "AI xàm xí" — kênh chỉ giới thiệu lại, KHÔNG theo dõi dài hạn theo quyết định ba 06/11/2026); repo + docs xác minh trực tiếp (GitHub API + browser.open). NhaTrangTour đã có @base-ui/react ^1.7.0 trong package.json nhưng chưa có components.json và chưa thấy import Base UI trong app/ — CLI chưa chạy được ngay, cần kiểm tra trước. Vẫn DRAFT, ☐ Not done, chưa LAP-10X, chưa QC độc lập, chưa sync HTML, chưa check-docs. | Vẫn DRAFT, ☐ Not done, chưa LAP-10X, chưa QC độc lập, chưa sync HTML, chưa check-docs (theo lệnh cron). |
| 10/11/2026 | Append mẻ creator-watch-daily (cron sáng): 2 reel mới Code & Chill "Personal health tracker app" (facebook.com/reel/1873253577136985, 09/11/2026) + "Project management dashboard" (facebook.com/reel/974898081905306, 09/11/2026) — 2 rules mới R-UIUX-106 → R-UIUX-107. Tìm qua social.search, xác minh bằng facebook-cli post read trực tiếp (owner_id 61590943691457 khớp profile id, không có transcript — học từ frame đã chụp: video tải bằng yt-dlp, 11/12 frame 2fps mỗi reel, đã mở xem bằng mắt). Charles Liu không có reel mới (không có Day 5 trong kết quả tìm kiếm; reel "20 AI Design Slop Indicators" 2004792910191599 từ 03/11/2026 là reel cũ, đã ghi là chưa file vì kết quả đọc không qua kiểm tra an toàn — không học lại); Ania Kubow không có reel mới. Tổng bài học: 123. Vẫn DRAFT, ☐ Not done, chưa LAP-10X, chưa QC độc lập, chưa sync HTML, chưa check-docs (theo lệnh cron). |
| 11/11/2026 | Append mẻ creator-watch-daily (cron sáng): 2 reel mới Charles Liu "Day 5 of Removing AI Slop" (facebook.com/reel/1860289291981830, 08/11/2026, màn chat AI cho trợ lý huấn luyện thể dục) + "Day 6 of Removing AI Slop" (facebook.com/reel/2179373636292582, 09/11/2026, màn cảm ơn sau mua hàng thành thư tay) — 2 rules mới R-UIUX-108 → R-UIUX-109. Tìm qua social.search, xác minh bằng facebook-cli post read trực tiếp (owner_id 61587620532182 khớp profile id, transcript + caption đầy đủ; chi tiết "10% rule"/'Little Kiln'/stick-slip theo tóm tắt social.search — transcript không nêu, đã ghi rõ trong bài học). Code & Chill không có reel mới; Ania Kubow không có reel mới. Day 7 CHƯA HỌC: reel facebook.com/reel/1152856733916535 (10/11/2026) hiển thị tác giả "Charles Unemployed" (owner_id 61596118783533), không phải Charles Liu — chờ ba quyết có phải cùng người/trang mới không. Tổng bài học: 128. Vẫn DRAFT, ☐ Not done, chưa LAP-10X, chưa QC độc lập, chưa sync HTML, chưa check-docs (theo lệnh cron — lệnh cron cấm chạy sync-md-html.py/check-docs ở mẻ này; AGENTS.md repo yêu cầu chạy 2 script đó khi sửa .md, mâu thuẫn này ghi lại để ba quyết ở bước hoàn thiện). |
| 11/11/2026 | Append mẻ Day 7 Charles Liu (ba quyết "Học Day 7 luôn — cùng Charles Liu") — 1 reel (facebook.com/reel/1152856733916535, 10/11/2026 22:21 +07, màn tóm tắt chạy bộ 'Evening Run' 10,24 km, dark mode + liquid glass) thành 1 bài (7 kỹ thuật polish dark mode, C7 chính/C1/C3 phụ) — 2 rules mới R-UIUX-110 → R-UIUX-111. Tác giả hiển thị "Charles Unemployed" (owner_id 61596118783533) — ba xác nhận là cùng Charles Liu (trang/tên mới). Caption không ghi "Day 7" (định danh theo chuỗi series); transcript "Dark Moist Switcher" có thể là lỗi chép tự động. Tabular nums đã có trong draft (R-96 pass Type) nên chỉ dẫn chiếu. Vẫn DRAFT, ☐ Not done, chưa LAP-10X, chưa QC độc lập, chưa sync HTML, chưa check-docs. |
| 12/11/2026 | Append mẻ creator-watch-daily (cron sáng): 1 reel mới Code & Chill "Customer review management dashboard" (facebook.com/reel/2318741945632261, 11/11/2026 23:03 +07, Raveno — review desk for Handwell) thành 2 bài trong 1 file (Hàng đợi trả lời review C1 chính/C6/C5 phụ + Directory pros/Onboarding C6 chính/C1/C5 phụ) — 2 rules mới R-UIUX-112 → R-UIUX-113 (số cao nhất lúc ghi là R-UIUX-111). Tìm qua social.search, xác minh bằng facebook-cli post read trực tiếp (owner_id 61590943691457 khớp profile id, không có transcript — học từ frame đã chụp: video tải bằng yt-dlp 1080×1920, 10 frame 2fps, đã mở xem bằng mắt). Charles Liu không có reel mới (không có Day 8 trong kết quả social.search + browser.search); Ania Kubow không có reel mới. slidePill trong `src/motion.ts` y hệt reel Bakery — dẫn chiếu R-89, không tạo rule mới. Tổng bài học: 134. Vẫn DRAFT, ☐ Not done, chưa LAP-10X, chưa QC độc lập, chưa sync HTML, chưa check-docs (theo lệnh cron). |
| 13/11/2026 | Append mẻ creator-watch-daily (cron sáng): 3 reel mới (tối đa 3/lần) — Charles Liu "Day 1 of Removing AI Slop" (facebook.com/reel/1297190012534063, đăng 02/11/2026, tìm muộn vì các cron trước chỉ tìm từ 04/11: picker chọn tuổi, 13 kỹ thuật, C7 chính/C5/C8 phụ) + Code & Chill "Private credit loan management dashboard" (Oasel — facebook.com/reel/2219238398626596, 12/11/2026 10:13 UTC: Dossier C1 + Stress grid C1) + Code & Chill "Studio management dashboard" (Marlo — facebook.com/reel/1482123367454775, 12/11/2026 17:24 UTC: Overview C1 + Tasks/Projects C6; caption ghi "Private credit…" giống reel Oasel nhưng nội dung là studio — lấy hình ảnh làm chuẩn) — 3 rules mới R-UIUX-114 → R-UIUX-116 (số cao nhất lúc ghi là R-UIUX-113). Charles Liu: xác minh bằng facebook-cli post read trực tiếp (owner_id 61587620532182 khớp profile id, caption đầy đủ 13 kỹ thuật; transcript không trả về trong lần đọc — ghi rõ trong bài học); không có Day 8 (social.search có/không since + browser.search). Code & Chill: xác minh bằng facebook-cli post read trực tiếp (owner_id 61590943691457 khớp profile id, không có transcript — học từ frame đã chụp: video tải bằng yt-dlp 1080×1920, 11/17 frame 2fps, đã mở xem bằng mắt). Ania Kubow không có reel mới (kết quả chỉ là các "Ania" khác). slidePill v2 17 dòng (reel Marlo: param `target`, `host.__st ?? {...host.__e}`, clip `inset(... round 14px)`) + slidePill trượt dọc rail sidebar (reel Oasel frame-09) ghi trong file bài học để đề xuất cập nhật R-UIUX-89 sau — không sửa rule cũ trong mẻ này. Tổng bài học: 141. Vẫn DRAFT, ☐ Not done, chưa LAP-10X, chưa QC độc lập, chưa sync HTML, chưa check-docs (theo lệnh cron). |
