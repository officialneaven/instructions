# PHẦN 1 — 120 LỖI TRÌNH BÀY (PRESENTATION)
> Checklist chuẩn bổ sung cho repo instructions — chỉ ghi lỗi **trình bày thuần túy** (những gì mắt nhìn thấy: thứ bậc, bố cục, chữ, màu, ảnh, khoảng trắng, responsive, chuyển động). Không bao gồm lỗi ngữ nghĩa từ ngữ hay thiếu thông tin (thuộc Phần 2, 3).
> Mỗi mục: tên lỗi → vì sao sai + tác hại (1–2 câu) → ví dụ cụ thể → "Cần:" điều phải có để đúng.

## 1. Thứ bậc thị giác — Visual Hierarchy (1–15)

1. **Tiêu đề trang cùng cỡ chữ với nội dung body** — Mắt không phân biệt được đâu là tiêu đề đâu là đoạn văn, user phải đọc mới biết cấu trúc trang. Ví dụ: trang chi tiết tour "Tour đảo Hòn Tằm" hiển thị 16px y hệt đoạn mô tả bên dưới. Cần: tiêu đề lớn hơn body ít nhất 1.5 lần và có weight đậm hơn.

2. **Nút CTA chính bị chìm giữa các nút phụ** — "Đặt tour ngay" có cùng màu, cùng cỡ với "Xem thêm ảnh" và "Chia sẻ", user không biết phải bấm đâu trước. Ví dụ: trang booking khách sạn có 4 nút xanh giống hệt nhau xếp cạnh nhau. Cần: một CTA chính duy nhất nổi bật (màu fill đậm), các nút phụ dạng outline hoặc text.

3. **Thông tin quan trọng bị đẩy xuống dưới nếp gấp (below the fold)** — Giá tour và nút đặt nằm tít dưới sau 3 màn hình cuộn ảnh trang trí, user tưởng trang chỉ để ngắm. Ví dụ: landing page resort, giá phòng ở cuối trang sau gallery 20 ảnh. Cần: giá + CTA chính xuất hiện trong viewport đầu tiên trên cả desktop và mobile.

4. **Giá tiền hiển thị nhỏ hơn tên sản phẩm** — Tên tour 24px đậm nhưng giá "1.250.000đ" chỉ 13px mờ, user lướt qua không thấy giá — yếu tố quyết định mua hàng. Ví dụ: card tour trên trang listing, tên tour to đùng, giá bé tí ở góc. Cần: giá có thứ bậc thị giác ngang hoặc cao hơn tên sản phẩm (cỡ lớn, weight đậm).

5. **Không có điểm nhấn thị giác nào — mọi thứ bằng nhau** — Toàn trang cùng cỡ chữ, cùng màu, cùng khoảng cách, mắt user trôi vô định không biết nhìn đâu. Ví dụ: trang dashboard đại lý tour với 12 card số liệu giống hệt nhau. Cần: mỗi màn hình có đúng 1 điểm nhấn chính (primary focal point) được thiết kế chủ đích.

6. **Cảnh báo quan trọng trông như text thường** — "Chỉ còn 2 chỗ" hiển thị xám nhạt 13px lẫn trong đoạn mô tả, user bỏ qua rồi hụt mất suất. Ví dụ: trang đặt vé tàu, dòng "chuyến này sắp hết vé" không khác gì text footer. Cần: cảnh báo khan hiếm/giới hạn phải có màu + icon + vị trí tách biệt khỏi body text.

7. **Banner khuyến mãi to hơn nút thanh toán** — Banner "Giảm 30%" chiếm nửa màn hình checkout trong khi nút "Thanh toán" bé xíu ở góc, user mải nhìn banner quên bấm tiếp. Ví dụ: trang checkout vé máy bay, banner quảng cáo thẻ tín dụng át cả nút Pay. Cần: trên màn hình hành động (checkout/booking), CTA hoàn tất phải là phần tử nổi bật nhất.

8. **Breadcrumb to hơn tiêu đề trang** — Dòng "Trang chủ / Tour / Nha Trang" 18px đậm trong khi tiêu đề "Tour 3 đảo" chỉ 16px, thứ bậc đảo ngược khiến user rối. Ví dụ: trang chi tiết điểm đến, breadcrumb nổi bật hơn cả tên địa danh. Cần: breadcrumb luôn nhỏ và mờ hơn tiêu đề trang (tối đa 13–14px, màu muted).

9. **Giá gốc và giá khuyến mãi không phân biệt được thứ bậc** — "2.000.000đ" và "1.500.000đ" cùng cỡ cùng màu đặt cạnh nhau, user không biết đâu là giá phải trả. Ví dụ: card khách sạn hiển thị hai mức giá song song không gạch bỏ giá cũ. Cần: giá khuyến mãi to + đậm, giá gốc nhỏ hơn + gạch ngang + màu muted.

10. **Icon trang trí to hơn icon chức năng** — Icon hoa lá trang trí 48px trong khi icon giỏ hàng/tìm kiếm chỉ 20px, user mất thời gian tìm chức năng thật. Ví dụ: header web du lịch đầy icon trang trí sóng biển, icon tìm kiếm tour bé tí. Cần: icon chức năng luôn có kích thước và độ tương phản cao hơn icon trang trí.

11. **Tiêu đề section dùng cùng style với label nhỏ** — "Lịch trình", "Bao gồm", "Lưu ý" đều 14px xám như label form, user cuộn qua không nhận ra đã sang phần mới. Ví dụ: trang chi tiết tour dài, các mục lớn trông như ghi chú nhỏ. Cần: tiêu đề section có style riêng (cỡ lớn hơn, weight đậm hoặc kèm divider/icon).

12. **Số liệu KPI trên dashboard không nổi bật hơn metadata** — Doanh thu "1,2 tỷ" hiển thị cùng cỡ với dòng "cập nhật 5 phút trước", sếp nhìn vào không thấy con số chính. Ví dụ: dashboard đại lý, số booking tháng bé bằng dòng chú thích. Cần: con số KPI to gấp 2–3 lần text phụ, đặt ở vị trí đầu card.

13. **Link "xem thêm" bị chìm, user tưởng hết nội dung** — "Xem 24 ảnh nữa" màu xám nhạt lẫn vào nền, user không biết còn gallery phía sau. Ví dụ: trang khách sạn chỉ show 3 ảnh, link mở gallery đầy đủ gần như vô hình. Cần: link mở rộng nội dung phải có affordance rõ (màu brand, icon mũi tên, hoặc dạng nút).

14. **Thứ bậc ngược giữa ảnh và thông tin mua hàng** — Ảnh nền trang trí full-bleed đè lên vùng giá và nút đặt (chữ trắng trên ảnh sáng), user không đọc được giá. Ví dụ: hero banner resort, chữ giá trắng chìm trong ảnh biển sáng. Cần: vùng chứa giá/CTA phải có nền đảm bảo đọc được (overlay tối hoặc tách khỏi ảnh nền).

15. **Rating sao nhỏ hơn text mô tả** — Đánh giá 4.8★ hiển thị 12px trong khi đoạn mô tả dài 16px, user bỏ qua tín hiệu tin cậy quan trọng nhất khi chọn tour. Ví dụ: card tour, sao đánh giá bé tí dưới góc, mô tả chữ to. Cần: rating (sao + số điểm + lượt đánh giá) có thứ bậc cao, đặt gần tên sản phẩm.

## 2. Bố cục — Layout (16–30)

16. **Căn lề trái/phải lộn xộn trong cùng một trang** — Đoạn thì căn trái, đoạn căn giữa, card căn phải, trang trông như nhiều người ghép lại. Ví dụ: trang giới thiệu công ty du lịch, mỗi section một kiểu căn lề. Cần: chọn một trục căn lề chính cho toàn trang và giữ nhất quán.

17. **Khoảng cách giữa các section không nhất quán** — Chỗ cách 16px, chỗ cách 64px không theo nhịp nào, user không cảm nhận được nhóm nào gần nhau hơn. Ví dụ: trang booking, khoảng cách giữa các bước lúc khít lúc thưa ngẫu nhiên. Cần: dùng một thang spacing cố định (ví dụ bội số của 8px) cho toàn trang.

18. **Nhóm liên quan đặt xa nhau** — Giá tour ở đầu trang, nút "Đặt ngay" ở cuối trang, user phải cuộn lên cuộn xuống để đối chiếu. Ví dụ: trang chi tiết villa, giá ở hero, nút book ở sau 5 section. Cần: các phần tử liên quan trong một quyết định (giá + ngày + nút đặt) phải nằm trong cùng một cụm nhìn thấy cùng lúc.

19. **Nhóm không liên quan đặt sát nhau gây hiểu nhầm** — Nút "Xóa khỏi giỏ" đặt sát nút "Thanh toán", user bấm nhầm vì tưởng cùng nhóm hành động. Ví dụ: trang giỏ tour, nút xóa booking nằm kề nút xác nhận. Cần: hành động nguy hiểm phải tách khỏi CTA chính bằng khoảng cách và style khác biệt.

20. **Label và input form không thẳng hàng** — Label lệch trái, input lệch phải, checkbox lơ lửng giữa dòng, form trông lộn xộn khó quét. Ví dụ: form đặt tour 10 trường, mỗi trường một kiểu căn. Cần: label và input theo một lưới thẳng hàng (label trên hoặc label trái nhất quán).

21. **Card trong grid không đều nhau, tạo răng cưa** — Card tour cao thấp khác nhau vì ảnh không cùng tỷ lệ, lưới listing trông nham nhở. Ví dụ: trang tìm kiếm khách sạn, card cao 300px xen kẽ card 420px. Cần: ảnh card cùng aspect ratio, nội dung card có chiều cao tối thiểu/tối đa thống nhất.

22. **Sidebar và nội dung chính không có ranh giới rõ** — Menu lọc tour dính liền vào danh sách kết quả, user không biết đâu là bộ lọc đâu là kết quả. Ví dụ: trang listing tour, cột filter và cột card không có divider hay nền phân tách. Cần: phân tách vùng chức năng bằng nền, viền hoặc khoảng cách rõ rệt.

23. **Nội dung quan trọng bị cột phụ lấn át** — Cột quảng cáo/banner bên phải rộng bằng nửa cột nội dung tour chính. Ví dụ: trang blog du lịch, sidebar quảng cáo 400px trong khi bài viết chỉ 500px. Cần: nội dung chính luôn chiếm tỷ trọng lớn nhất (tối thiểu 60–70% chiều rộng).

24. **Thứ tự cột đảo lộn logic đọc** — Cột "đánh giá khách hàng" đặt trước cả tên tour và giá, user đọc review trước khi biết đang xem tour nào. Ví dụ: trang chi tiết homestay, review lên trước, thông tin phòng ở dưới. Cần: thứ tự cột tuân theo luồng quyết định của user (sản phẩm → giá → bằng chứng → hành động).

25. **Popup/modal che mất nút đóng** — Modal khuyến mãi full màn hình nhưng nút X nằm ngoài vùng nhìn trên mobile, user bị kẹt. Ví dụ: popup giảm giá tour trên mobile, nút đóng bị cắt ở mép trên. Cần: nút đóng luôn nằm trong viewport, ở góc trên có vùng bấm tối thiểu 44px.

26. **Sticky header che mất nội dung khi nhảy anchor** — Bấm "Xem lịch trình" thì trình duyệt cuộn tới đúng vị trí nhưng header cố định đè lên tiêu đề section. Ví dụ: trang tour dài có menu anchor, mỗi lần bấm thì tiêu đề bị header che. Cần: bù offset bằng chiều cao sticky header (scroll-margin-top).

27. **Hai cột nội dung có chiều rộng gây mỏi mắt** — Cột đọc mô tả tour giãn full 1400px trên màn hình lớn, dòng chữ dài ngoằng không ai đọc nổi. Ví dụ: trang chính sách hủy tour, dòng dài 200 ký tự. Cần: cột đọc giới hạn 60–80 ký tự/dòng (khoảng 600–700px).

28. **Bảng giá các gói tour không căn cột thẳng nhau** — Ba cột giá Basic/Standard/Premium, dòng tính năng lệch hàng, user không so sánh được gói nào hơn. Ví dụ: trang pricing tour trọn gói, tick và chữ lệch dòng giữa các cột. Cần: bảng so sánh phải căn hàng ngang tuyệt đối để mắt quét được theo dòng.

29. **Footer quá dài đẩy nội dung chính xuống xa** — Chưa kịp thấy tour đã phải cuộn qua footer 3 màn hình vì mega menu khổng lồ. Ví dụ: trang chủ web du lịch, footer chứa 50 link chiếm 2 viewport. Cần: footer gọn, nội dung chính lên trước; link phụ gom vào trang riêng.

30. **Vùng bấm của các mục menu quá sát nhau** — Các link "Tour trong nước", "Tour nước ngoài", "Vé máy bay" dính sát, user mobile bấm nhầm liên tục. Ví dụ: menu điều hướng web du lịch trên điện thoại, các mục cách nhau 4px. Cần: khoảng cách giữa các vùng bấm tối thiểu 8px, vùng bấm tối thiểu 44px chiều cao.

## 3. Typography — Chữ (31–45)

31. **Quá nhiều cỡ chữ trên một màn hình** — Đếm được 9 cỡ chữ khác nhau trên trang checkout (9px đến 32px), trang trông như catalogue lộn xộn. Ví dụ: form thanh toán tour, mỗi trường một cỡ chữ. Cần: tối đa 4–5 bậc cỡ chữ cho một màn hình (tiêu đề, heading, body, caption).

32. **Chữ quá nhỏ không đọc được trên mobile** — Điều khoản hủy tour 10px xám nhạt trên điện thoại, user phải zoom mới đọc được. Ví dụ: trang booking vé tàu, chữ điều kiện vé bé tí. Cần: body text tối thiểu 14–16px trên mobile, không dùng dưới 12px cho nội dung cần đọc.

33. **Dòng chữ quá dài gây mỏi mắt** — Đoạn mô tả tour không giới hạn chiều rộng, một dòng 180 ký tự trên desktop. Ví dụ: trang chi tiết điểm đến, paragraph giãn full màn hình 27 inch. Cần: độ dài dòng 45–75 ký tự cho body text.

34. **Tương phản chữ/nền quá thấp** — Chữ xám nhạt #AAAAAA trên nền trắng cho giá tour, người lớn tuổi hoặc ngoài nắng không đọc được. Ví dụ: card khách sạn, giá khuyến mãi màu xám mờ. Cần: tỷ lệ tương phản tối thiểu 4.5:1 cho text thường, 3:1 cho text lớn.

35. **Chữ trắng trên ảnh sáng không có lớp đệm** — Tên tour trắng đặt trực tiếp lên ảnh biển trời sáng, chữ chìm hoàn toàn. Ví dụ: hero banner "Tour Phú Quốc" chữ trắng trên nền mây trắng. Cần: overlay tối/gradient hoặc text-shadow đủ mạnh đằng sau chữ trên ảnh.

36. **Dùng chữ in hoa toàn bộ cho đoạn dài** — Mô tả tour viết HOA HẾT CẢ ĐOẠN 200 chữ, đọc chậm và có cảm giác bị hét vào mặt. Ví dụ: phần "LƯU Ý QUAN TRỌNG" của web đặt vé. Cần: in hoa chỉ dùng cho tiêu đề ngắn hoặc label (dưới 5 từ).

37. **Khoảng cách dòng quá khít** — Mô tả lịch trình tour line-height 1.1, các dòng dính vào nhau, đọc 3 ngày lịch trình là rối mắt. Ví dụ: trang itinerary, text đặc quánh. Cần: line-height 1.5–1.7 cho body text, 1.2–1.3 cho tiêu đề.

38. **Chữ đậm lạm dụng khắp nơi** — Cả đoạn mô tả tour đều bold, kết quả là không còn gì nổi bật. Ví dụ: trang chính sách hoàn tiền, bold toàn bộ 500 chữ. Cần: bold chỉ cho từ khóa/cụm cần nhấn (dưới 10% lượng chữ).

39. **Font chữ trang trí khó đọc cho nội dung chính** — Dùng font script bay bướm cho giá tour và ngày khởi hành, user phải đoán số. Ví dụ: web resort dùng font viết tay cho bảng giá phòng. Cần: font trang trí chỉ cho tiêu đề ngắn; số liệu, giá, ngày giờ luôn dùng font rõ ràng.

40. **Không phân biệt font cho số liệu** — Giá "1.250.000" và "1.250.0000" nhìn lướt khó phân biệt vì font chữ số không đều (proportional). Ví dụ: bảng so sánh giá 3 gói tour, các con số lệch cột. Cần: dùng font có tabular figures (chữ số等宽) cho mọi bảng giá, số liệu.

41. **Tiêu đề bị ngắt dòng ở chỗ xấu** — "Tour tham quan vịnh Hạ Long 2 ngày 1 đêm" ngắt thành "Tour tham quan vịnh Hạ / Long 2 ngày 1 đêm", đọc cụt hứng. Ví dụ: tên tour dài trên card mobile. Cần: kiểm soát điểm ngắt dòng tiêu đề (dùng <br> chủ đích hoặc text-wrap: balance).

42. **Chữ bị cắt dở bằng ellipsis mà không có cách xem đầy đủ** — Tên khách sạn "Vinpearl Resort & Spa Nha..." bị cắt, hover cũng không hiện tooltip, user không biết tên đầy đủ để tìm. Ví dụ: danh sách khách sạn trên mobile. Cần: mọi text bị cắt phải có cách xem đầy đủ (tooltip, expand, hoặc trang chi tiết).

43. **Khoảng cách chữ (letter-spacing) quá rộng trong body** — Mô tả tour letter-spacing 3px, chữ rời rạc như mật mã. Ví dụ: web boutique hotel dùng tracking rộng cho cả đoạn văn. Cần: letter-spacing rộng chỉ dùng cho tiêu đề/label ngắn; body giữ mặc định.

44. **Căn giữa cho đoạn văn dài** — Mô tả chi tiết tour 300 chữ căn giữa, mỗi dòng bắt đầu ở vị trí khác nhau, mắt phải nhảy liên tục. Ví dụ: trang "Về chúng tôi" của công ty du lịch. Cần: đoạn văn dài luôn căn trái (hoặc justify có kiểm soát); căn giữa chỉ cho tiêu đề và đoạn ngắn dưới 3 dòng.

45. **Nhiều font chữ khác nhau trên cùng một trang** — Trang đặt tour dùng 4 font (một cho header, một cho body, một cho giá, một cho footer), thương hiệu trông chắp vá. Ví dụ: landing page tour Tết, mỗi section một font. Cần: tối đa 2 họ font cho toàn site (một cho tiêu đề, một cho body).

## 4. Màu sắc — Color (46–60)

46. **Màu đỏ lúc là lỗi, lúc là khuyến mãi** — Đỏ dùng cho "Hết vé" lẫn "Giảm 50%", user thấy đỏ không biết nên sợ hay nên mừng. Ví dụ: trang listing tour, tag đỏ vừa báo "chỉ còn 1 chỗ" vừa báo "sale". Cần: mỗi màu gắn với đúng một ý nghĩa trên toàn site (đỏ = cảnh báo/lỗi, không dùng đỏ cho khuyến mãi tích cực).

47. **Lạm dụng màu nổi bật khiến không còn gì nổi bật** — Nút nào cũng cam/chói, banner nào cũng neon, cả trang hét vào mặt user. Ví dụ: trang chủ sàn vé máy bay, 8 banner màu chói cùng lúc. Cần: màu nổi bật dành riêng cho 1–2 hành động chính; phần còn lại dùng màu trung tính.

48. **Màu sắc không nhất quán giữa các trang** — Trang chủ nút đặt tour màu xanh lá, sang trang thanh toán nút lại màu cam, user tưởng sang web khác. Ví dụ: funnel booking 3 bước, mỗi bước một màu CTA. Cần: màu CTA chính giống nhau trên toàn bộ luồng mua hàng.

49. **Chỉ dùng màu để truyền đạt thông tin quan trọng** — Tình trạng phòng chỉ phân biệt bằng màu (xanh = còn, đỏ = hết) không có chữ hay icon, người mù màu không dùng được. Ví dụ: lịch chọn ngày khởi hành tour, ngày hết chỗ chỉ khác màu. Cần: luôn kèm thêm tín hiệu phi màu (chữ, icon, gạch bỏ) cho thông tin quan trọng.

50. **Nền và chữ cùng tông gây khó đọc** — Chữ vàng trên nền cam cho giá khuyến mãi, nhìn gần mới thấy. Ví dụ: banner flash sale tour, giá vàng chìm trong nền cam. Cần: kiểm tra tương phản mọi cặp màu chữ/nền trước khi dùng.

51. **Màu link không phân biệt được với text thường** — Link "điều khoản hủy tour" cùng màu đen như body text, không gạch chân, user không biết bấm được. Ví dụ: trang xác nhận booking, link chính sách lẫn trong đoạn văn. Cần: link có màu riêng + gạch chân (hoặc style nhất quán toàn site).

52. **Link đã thăm và chưa thăm cùng màu** — User không biết mình đã xem tour nào rồi, cứ bấm lại những trang đã xem. Ví dụ: trang kết quả tìm kiếm tour, mọi link cùng một màu xanh. Cần: phân biệt màu visited/unvisited cho danh sách duyệt nhiều (hoặc đánh dấu "đã xem").

53. **Màu nền section xen kẽ không theo quy luật** — Section lúc nền trắng, lúc xám, lúc xanh nhạt ngẫu nhiên, user không hiểu nhóm nào với nhóm nào. Ví dụ: trang chi tiết tour, 6 section mỗi cái một màu nền. Cần: màu nền xen kẽ theo nhịp đều (hoặc chỉ dùng để tách nhóm có chủ đích).

54. **Màu sắc thương hiệu bị lấn át bởi màu hệ thống** — Web resort tông xanh biển sang trọng nhưng nút và banner toàn đỏ/vàng mặc định của template. Ví dụ: site khách sạn 5 sao dùng màu sale chói như chợ. Cần: màu hệ thống (sale, cảnh báo) phải được调和 vào palette thương hiệu, không dùng màu mặc định thô.

55. **Dark mode chỉ đảo màu nền mà quên chữ** — Bật dark mode, nền đen nhưng chữ vẫn đen theo, toàn trang tối thui không đọc được. Ví dụ: app đặt tour có toggle dark mode làm cho có. Cần: mọi token màu phải có cặp light/dark được kiểm tra đầy đủ.

56. **Màu placeholder và màu giá trị thật giống nhau** — Ô nhập ngày đi hiển thị "dd/mm/yyyy" cùng màu đen như ngày đã chọn, user tưởng đã chọn rồi. Ví dụ: form tìm tour, placeholder và value không phân biệt được. Cần: placeholder luôn mờ hơn giá trị thật (opacity hoặc màu muted rõ rệt).

57. **Trạng thái disabled trông như đang active** — Nút "Thanh toán" khi chưa đủ điều kiện vẫn xanh đậm như bình thường, user bấm hoài không được mà không hiểu sao. Ví dụ: form booking thiếu thông tin nhưng nút vẫn sáng. Cần: trạng thái disabled phải mờ đi rõ rệt (opacity ~40–50%) và đổi cursor.

58. **Màu sắc phân loại không có chú giải** — Bản đồ tour dùng 5 màu chấm điểm đến nhưng không có legend, user đoán mò màu nào là gì. Ví dụ: map các điểm tham quan, chấm xanh/đỏ/vàng không giải thích. Cần: mọi hệ màu phân loại phải có chú giải (legend) đặt gần.

59. **Gradient lòe loẹt làm nền chữ** — Tiêu đề tour đặt trên gradient 7 sắc cầu vồng, chữ nhấp nháy khó đọc. Ví dụ: banner Tết của web du lịch, gradient rực rỡ đè chữ. Cần: gradient nền chữ phải nhẹ, tương phản đảm bảo, hoặc tránh dùng gradient nhiều màu cho vùng text.

60. **Màu focus state không nhìn thấy được** — Tab bằng bàn phím qua các nút đặt tour mà không thấy đang focus ở đâu. Ví dụ: form checkout, focus ring cùng màu nền. Cần: focus indicator rõ ràng (viền 2px màu tương phản cao) cho mọi phần tử tương tác được.

## 5. Ảnh & Media (61–75)

61. **Bảo user chọn lịch trình mà không cho xem ảnh** — Đúng ví dụ của ba: trang chọn tour chỉ có tên và giá chữ, không một tấm ảnh điểm đến, user biết gì mà chọn — chọn đại à. Ví dụ: listing 20 tour đảo, toàn text khô. Cần: mỗi lựa chọn cần hình dung (tour, phòng, món ăn) phải có ảnh đại diện thật, rõ.

62. **Ảnh vỡ/méo do sai tỷ lệ khung** — Ảnh resort bị kéo dãn méo mó vì khung card ép tỷ lệ khác ảnh gốc, nhìn thiếu chuyên nghiệp. Ví dụ: card khách sạn, ảnh bị bóp méo dọc. Cần: ảnh luôn giữ đúng tỷ lệ gốc (object-fit: cover trong khung cố định).

63. **Ảnh không liên quan đến nội dung** — Tour trekking rừng mà ảnh minh họa là bãi biển, user đến nơi thấy khác hẳn ảnh quảng cáo. Ví dụ: tour "khám phá hang động" dùng ảnh stock vịnh biển. Cần: ảnh phải phản ánh đúng sản phẩm/dịch vụ thực tế.

64. **Gallery chỉ có 1–2 ảnh cho sản phẩm cần xem kỹ** — Đặt villa 10 triệu/đêm mà chỉ có 2 ảnh, user không dám book vì không biết phòng ốc ra sao. Ví dụ: trang homestay cao cấp, gallery nghèo nàn. Cần: sản phẩm giá trị cao phải có gallery đủ góc (tối thiểu 5–8 ảnh: tổng thể, chi tiết, tiện ích).

65. **Ảnh quá nặng làm trang load chậm** — Trang listing 30 tour, mỗi ảnh 5MB không nén, user mobile 4G chờ 20 giây. Ví dụ: web du lịch ảnh gốc từ máy ảnh up thẳng lên. Cần: nén ảnh, dùng định dạng hiện đại (WebP/AVIF), lazy-load ảnh ngoài viewport.

66. **Ảnh thumbnail quá nhỏ không nhìn được gì** — Ảnh đại diện tour 40x40px mờ tịt, user không phân biệt được tour nào với tour nào. Ví dụ: danh sách tour dạng list, thumbnail bé như icon. Cần: thumbnail đủ lớn để nhận diện nội dung (tối thiểu 80–120px chiều nhỏ nhất).

67. **Video tự phát có tiếng** — Mở trang khách sạn là video quảng cáo tự chạy ầm ĩ, user giật mình tắt tab luôn. Ví dụ: landing page resort, video hero autoplay có âm thanh. Cần: video tự phát phải tắt tiếng mặc định (muted), có nút bật tiếng rõ ràng.

68. **Không có ảnh khi ảnh lỗi tải** — Ảnh tour bị lỗi đường dẫn hiện ô xám trống trơn, user tưởng tour không có hình. Ví dụ: listing tour sau khi đổi CDN, hàng loạt ảnh vỡ. Cần: ảnh fallback hoặc placeholder có thiết kế (icon + màu nền brand) khi ảnh chính lỗi.

69. **Ảnh chân dung bị cắt mất mặt** — Avatar hướng dẫn viên bị crop ngay giữa mặt vì khung tròn ép vào ảnh chữ nhật. Ví dụ: trang "đội ngũ hướng dẫn", mặt ai cũng bị cắt nửa. Cần: căn chỉnh điểm focus ảnh (object-position) hoặc yêu cầu ảnh đúng tỷ lệ khi upload.

70. **Dùng ảnh stock lộ liễu, ai cũng nhận ra** — Ảnh "khách hàng hài lòng" là ảnh stock nước ngoài dùng ở trăm web, mất niềm tin. Ví dụ: trang testimonial công ty tour, ảnh stock cười gượng. Cần: ưu tiên ảnh thật của sản phẩm/khách hàng; nếu dùng stock thì chọn ảnh tự nhiên, ít phổ biến.

71. **Infographic lịch trình quá nhỏ không đọc được** — Ảnh lịch trình tour 3 ngày dạng infographic nhưng hiển thị 300px, chữ li ti. Ví dụ: trang tour trọn gói, timeline dạng ảnh không zoom được. Cần: infographic phải xem được ở kích thước đọc được, có chức năng phóng to hoặc làm bằng HTML thay vì ảnh.

72. **Ảnh 360°/panorama không có gợi ý tương tác** — Có ảnh panorama resort nhưng không có icon hay chữ hướng dẫn kéo, user tưởng ảnh tĩnh. Ví dụ: trang khách sạn có virtual tour nhưng không ai phát hiện. Cần: media tương tác phải có affordance rõ (icon kéo, chữ "kéo để xem 360°").

73. **Alt text để trống hoặc ghi "image1"** — Ảnh tour không có mô tả cho screen reader, người khiếm thị không biết ảnh gì. Ví dụ: toàn bộ ảnh gallery chỉ có alt="img". Cần: alt text mô tả đúng nội dung ảnh (ví dụ "Bãi biển Hòn Tằm nhìn từ flycam").

74. **Carousel tự chạy quá nhanh, user không kịp đọc** — Banner khuyến mãi chuyển mỗi 2 giây, user chưa đọc xong đã mất. Ví dụ: homepage web du lịch, 5 banner xoay vù vù. Cần: carousel tự chạy tối thiểu 5–7 giây/slide, có nút dừng và điều hướng thủ công.

75. **Ảnh trước/sau (so sánh) không có thanh kéo** — Muốn show "phòng trước và sau renovation" nhưng đặt hai ảnh riêng biệt, user không so sánh được. Ví dụ: trang resort mới sửa, ảnh cũ mới để rời nhau. Cần: dùng slider so sánh trước/sau có thanh kéo tương tác.

## 6. Khoảng trắng & Mật độ (76–90)

76. **Nhồi nhét quá nhiều vào một màn hình** — Trang chủ web du lịch nhét 40 tour, 10 banner, 5 popup trong một viewport, user choáng không biết nhìn đâu. Ví dụ: homepage sàn tour, mật độ như chợ. Cần: mỗi viewport chỉ truyền tải 1 thông điệp chính + tối đa 2–3 hành động.

77. **Thưa đến mức mất liên kết ngữ cảnh** — Tên tour ở đầu trang, giá cách 3 màn hình trắng ở cuối trang, user quên đang xem tour nào khi thấy giá. Ví dụ: landing page resort dài lê thê toàn khoảng trắng. Cần: thông tin liên quan phải nằm trong cùng một cụm nhìn thấy cùng lúc.

78. **Padding trong card quá chật, chữ dính viền** — Card tour padding 4px, chữ giá chạm sát mép card, trông rẻ tiền. Ví dụ: card khuyến mãi trên mobile. Cần: padding trong card tối thiểu 12–16px.

79. **Padding quá lớn làm nút trông lạc lõng** — Nút "Đặt ngay" padding 40px mỗi bên, nút to đùng chiếm nửa màn hình mobile. Ví dụ: trang checkout, nút CTA khổng lồ. Cần: padding nút theo thang (ví dụ 12px dọc, 24px ngang), không phình vô tội vạ.

80. **Khoảng cách giữa các dòng trong bảng quá khít** — Bảng so sánh giá 3 gói tour, các dòng dính sát nhau, mắt lạc hàng khi đối chiếu. Ví dụ: bảng pricing trên mobile. Cần: row padding đủ để phân tách (tối thiểu 8–12px dọc) hoặc kẻ dòng xen kẽ.

81. **Không có khoảng thở giữa các nhóm form** — Form đặt tour 15 trường liền một mạch không ngắt nhóm, user nản giữa chừng. Ví dụ: form booking dài không chia "Thông tin liên hệ / Hành khách / Thanh toán". Cần: nhóm form thành 3–5 trường/nhóm, tách nhóm bằng khoảng trắng hoặc tiêu đề nhóm.

82. **Whitespace không có chủ đích, chỗ thừa chỗ thiếu** — Đầu trang trắng toang hoác, cuối card chữ dính đáy, khoảng trắng phân bố ngẫu nhiên. Ví dụ: trang chi tiết tour, hero trắng nửa màn hình nhưng phần mô tả chật ních. Cần: audit khoảng trắng toàn trang, phân bổ theo thứ bậc (nhiều hơn quanh nội dung quan trọng).

83. **Danh sách dài không có nhịp ngắt** — 50 tour liệt kê đều đều không ngắt quãng, user cuộn mãi không biết đã xem bao nhiêu. Ví dụ: trang kết quả tìm kiếm tour không phân trang. Cần: ngắt nhịp mỗi 8–12 mục (phân trang, "xem thêm", hoặc banner xen kẽ có chủ đích).

84. **Mật độ chữ trong card quá cao** — Card tour nhét cả mô tả 100 chữ, lịch trình, chính sách vào một card nhỏ, không ai đọc. Ví dụ: card listing tour chữ đặc kín. Cần: card chỉ chứa thông tin quyết định nhanh (ảnh, tên, giá, rating, CTA); chi tiết để ở trang riêng.

85. **Icon và chữ trong nút quá sát nhau** — Nút "Đặt tour 🛒" icon dính sát chữ, trông chật chội. Ví dụ: các nút CTA trên app. Cần: khoảng cách icon–text tối thiểu 8px trong nút.

86. **Tiêu đề dính sát vào nội dung trên** — Tiêu đề section "Lịch trình" dính liền vào đoạn văn section trước, không biết đâu là bắt đầu phần mới. Ví dụ: trang tour dài. Cần: khoảng cách trên tiêu đề section lớn hơn khoảng cách dưới (tạo nhóm rõ với nội dung của nó).

87. **Modal quá to so với nội dung** — Popup xác nhận "Xóa tour khỏi giỏ?" full màn hình trong khi chỉ có 2 dòng chữ. Ví dụ: dialog xác nhận trên web booking. Cần: kích thước modal tương xứng nội dung (dialog nhỏ cho xác nhận ngắn).

88. **Modal quá nhỏ, nội dung phải cuộn trong cuộn** — Form đặt tour 20 trường nhét trong modal 400px, user cuộn trong modal đã cuộn trong trang. Ví dụ: popup booking trên desktop. Cần: nội dung dài thì dùng trang riêng, không nhét vào modal nhỏ.

89. **Khoảng trắng hai bên quá lớn trên desktop, nội dung bị bóp ở giữa** — Trang tour trên màn hình 27 inch chỉ dùng 600px giữa, hai bên trắng toang hoác. Ví dụ: web du lịch không responsive lên desktop lớn. Cần: container tối đa hợp lý (khoảng 1200px) và tận dụng chiều rộng cho layout nhiều cột.

90. **Các phần tử "lơ lửng" không thuộc nhóm nào** — Một nút "Tải voucher" nằm trơ trọi giữa khoảng trắng, không rõ thuộc về booking nào. Ví dụ: trang quản lý booking, nút hành động đặt xa card booking. Cần: mọi phần tử hành động phải nằm trong cụm ngữ cảnh của đối tượng nó tác động.

## 7. Responsive (91–105)

91. **Vỡ layout trên mobile, nội dung tràn màn hình** — Trang chi tiết tour trên điện thoại, bảng giá tràn ra ngoài mép phải, phải cuộn ngang cả trang. Ví dụ: web đặt tour không có viewport responsive đúng. Cần: không có cuộn ngang toàn trang ở bất kỳ breakpoint nào.

92. **Chữ đè lên nhau trên màn hình nhỏ** — Giá tour đè lên tên tour khi co về 360px vì dùng vị trí tuyệt đối không co giãn. Ví dụ: card tour trên điện thoại cũ. Cần: kiểm tra mọi breakpoint phổ biến (360px, 768px, 1024px), không dùng absolute positioning cho text quan trọng.

93. **Bảng không cuộn được trên mobile** — Bảng so sánh 5 gói tour trên điện thoại bị cắt mất 2 cột mà không cuộn ngang được. Ví dụ: trang pricing tour. Cần: bảng rộng phải bọc trong container cuộn ngang có gợi ý (bóng đổ/fade ở mép).

94. **Nút quá nhỏ để bấm bằng ngón tay** — Nút chọn ngày trên lịch tour chỉ 24px, user bấm trượt liên tục. Ví dụ: date picker đặt tour trên mobile. Cần: vùng bấm tối thiểu 44x44px cho mọi phần tử tương tác trên cảm ứng.

95. **Menu desktop bê nguyên sang mobile** — Menu 8 mục dàn ngang bị ép vào màn hình 360px, chữ chồng lên nhau. Ví dụ: header web du lịch trên điện thoại. Cần: chuyển sang hamburger menu hoặc menu cuộn ngang có kiểm soát ở mobile.

96. **Ảnh hero quá nặng/to trên mobile** — Ảnh banner 4K hiển thị full trên điện thoại, che hết nội dung và tốn data. Ví dụ: trang chủ resort, hero chiếm 2 màn hình cuộn trên mobile. Cần: ảnh responsive theo breakpoint (srcset), hero mobile gọn (tối đa 50–60% viewport đầu).

97. **Form nhiều cột không gộp thành một cột trên mobile** — Form đặt tour 3 cột trên desktop giữ nguyên 3 cột ở 360px, ô input bé tí không bấm được. Ví dụ: form thông tin hành khách. Cần: form tự gộp về 1 cột dưới 768px.

98. **Text không co giãn, phải zoom mới đọc** — Trang dùng font-size cố định bằng px, trên điện thoại chữ bé li ti. Ví dụ: web cũ chưa responsive đúng. Cần: font-size dùng đơn vị tương đối (rem) và scale hợp lý theo breakpoint.

99. **Sticky CTA che mất nội dung trên mobile** — Thanh "Đặt ngay" dính đáy màn hình che mất nửa form nhập thông tin. Ví dụ: trang booking tour trên điện thoại, thanh sticky 80px đè lên trường nhập. Cần: sticky CTA có chiều cao hợp lý và nội dung chính có padding-bottom bù trừ.

100. **Popup trên mobile không full màn hình đúng cách** — Modal khuyến mãi trên điện thoại chỉ hiện nửa, không cuộn được để xem hết và bấm nút. Ví dụ: popup sale tour trên mobile web. Cần: modal mobile chiếm gần full viewport, nội dung cuộn được bên trong, nút hành động luôn thấy được.

101. **Bảng chuyển sang dạng card nhưng mất thông tin** — Bảng giá tour responsive thành card nhưng rớt mất cột "đã bao gồm", user không so sánh được. Ví dụ: pricing table trên mobile. Cần: khi chuyển bảng sang card, giữ đủ mọi thông tin (dùng label cho từng dòng).

102. **Landscape mobile bị bỏ quên** — Xoay ngang điện thoại, layout vỡ vì chỉ test portrait. Ví dụ: app web đặt vé, xoay ngang là chữ đè nút. Cần: kiểm tra cả landscape ở breakpoint mobile.

103. **Touch target của link trong đoạn văn quá nhỏ** — Link "điều khoản" trong đoạn text 14px, vùng bấm chỉ bằng đúng chữ, khó bấm trên mobile. Ví dụ: trang xác nhận booking. Cần: tăng line-height/padding cho link trong text trên mobile.

104. **Hình ảnh và text xếp chồng sai thứ tự trên mobile** — Trên desktop ảnh trái chữ phải, xuống mobile ảnh nhảy xuống dưới chữ một cách vô nghĩa, user phải cuộn qua chữ mới thấy ảnh tour. Ví dụ: trang chi tiết điểm đến. Cần: chủ đích sắp xếp thứ tự mobile (dùng order), ưu tiên ảnh/CTA lên trước khi cần.

105. **Không có breakpoint cho tablet, layout lửng lơ** — Ở 768px–1024px, trang hiển thị như desktop bị bóp méo hoặc như mobile bị giãn rộng. Ví dụ: trang listing tour trên iPad. Cần: thiết kế riêng cho khoảng tablet (2 cột thay vì 1 hoặc 4).

## 8. Motion — Chuyển động (106–120)

106. **Animation gây chóng mặt, nhấp nháy liên tục** — Banner khuyến mãi nhấp nháy 3 lần/giây, user khó chịu thoát trang. Ví dụ: web vé máy bay giá rẻ, banner sale chớp tắt. Cần: không dùng animation nhấp nháy nhanh; mọi hiệu ứng phải êm và có thể tắt.

107. **Chuyển trang không báo trạng thái loading** — Bấm "Tìm tour" trang đứng im 5 giây không có dấu hiệu gì, user bấm thêm 3 lần nữa. Ví dụ: trang search tour. Cần: mọi hành động tốn >1 giây phải có indicator (spinner, progress, hoặc skeleton).

108. **Skeleton không giống layout thật** — Skeleton loading là 3 gạch ngang trong khi nội dung thật là grid ảnh, khi load xong layout nhảy loạn. Ví dụ: trang listing khách sạn. Cần: skeleton mô phỏng đúng cấu trúc nội dung thật (vị trí ảnh, dòng chữ, nút).

109. **Layout shift khi ảnh load xong** — Trang tour load chữ trước, ảnh load sau đẩy toàn bộ nội dung xuống, user đang đọc thì mất dấu. Ví dụ: trang chi tiết tour ảnh nặng. Cần: đặt trước kích thước khung ảnh (aspect-ratio) để không nhảy layout.

110. **Hiệu ứng hover chỉ có trên desktop, mobile không có phản hồi** — Nút "Đặt ngay" trên mobile bấm vào không có hiệu ứng gì, user không biết đã bấm trúng chưa. Ví dụ: các nút CTA trên web mobile. Cần: mọi nút phải có active/pressed state rõ ràng trên cảm ứng.

111. **Transition quá chậm gây cảm giác ì ạch** — Menu dropdown mở mất 1 giây với hiệu ứng rườm rà, user sốt ruột. Ví dụ: menu chọn điểm đến. Cần: transition UI trong khoảng 150–300ms; hiệu ứng trang trí không làm chậm thao tác.

112. **Transition quá nhanh gây giật** — Modal đóng mở tức thì không có fade, cảm giác giật cục thiếu polish. Ví dụ: popup xác nhận booking. Cần: thêm fade/scale nhẹ (150–250ms) cho xuất hiện/biến mất của lớp phủ.

113. **Parallax quá đà làm nội dung khó đọc** — Ảnh nền trôi nhanh hơn chữ khi cuộn, chữ tour bị nhòe và chóng mặt. Ví dụ: landing page resort hiệu ứng parallax mạnh. Cần: parallax nhẹ (tối đa 10–20% tốc độ cuộn) và tắt trên mobile/giảm chuyển động.

114. **Không tôn trọng prefers-reduced-motion** — User đã bật "giảm chuyển động" trong hệ điều hành nhưng web vẫn autoplay animation rực rỡ. Ví dụ: trang quảng cáo tour. Cần: kiểm tra prefers-reduced-motion và tắt/bớt animation không cần thiết.

115. **Carousel tự trượt mà không báo cho user** — Banner tour tự chuyển slide, user đang đọc thì mất, không có nút dừng. Ví dụ: homepage sàn du lịch. Cần: carousel tự chạy phải có nút pause/play rõ ràng và dừng khi user tương tác.

116. **Accordion mở/đóng không có animation gợi ý** — Bấm "Xem lịch trình chi tiết" nội dung hiện ra đột ngột, user không biết nó từ đâu ra. Ví dụ: trang tour, mục FAQ. Cần: animation mở rộng/collapse nhẹ để user theo dõi được sự thay đổi.

117. **Scroll hijacking — cướp quyền cuộn của user** — Trang tour bắt cuộn phải theo từng section full màn hình, user không cuộn tự do được, bực mình thoát. Ví dụ: landing page hiệu ứng cuộn từng màn hình. Cần: không cướp native scroll; nếu dùng thì phải có cách thoát rõ ràng.

118. **Loading spinner đặt sai chỗ** — Đang tải danh sách tour mà spinner hiện ở góc trang, user không biết cái gì đang load. Ví dụ: trang tìm kiếm, spinner ở header trong khi kết quả ở giữa trang. Cần: indicator loading đặt tại đúng vùng nội dung đang tải (hoặc skeleton tại chỗ).

119. **Không có trạng thái "đang xử lý" cho nút thanh toán** — Bấm "Thanh toán" nút không đổi gì, user bấm thêm 2 lần → bị trừ tiền 3 lần. Ví dụ: trang checkout tour. Cần: nút chuyển sang trạng thái loading + disabled ngay khi bấm, chống double-submit.

120. **Animation lặp vô hạn gây xao nhãng** — Icon "ưu đãi hot" nảy liên tục bên cạnh form nhập thẻ, user mất tập trung khi thanh toán. Ví dụ: trang checkout vé. Cần: animation lặp chỉ dùng cho trạng thái chờ ngắn; trên màn hình cần tập trung (form, thanh toán) thì tắt hẳn.

---

*Hết Phần 1 — 120 lỗi trình bày. Phần 2 (ngữ nghĩa) và Phần 3 (thông tin) do các agent khác phụ trách. Tổng mục tiêu: 500 lỗi, không giảm bớt.*
