# PHẦN 2 — 100 LỖI NGỮ NGHĨA THÔNG TIN (Information Semantics)

> **Checklist chuẩn repo instructions — Phần 2/5 (tổng 500 lỗi).** Phạm vi phần này: CHỈ ngữ nghĩa của từ ngữ, nhãn, thuật ngữ, trạng thái, định dạng — tức là *chữ viết gì và người dùng hiểu thành gì*. Không bao gồm lỗi layout/visual (Phần 1) và lỗi thiếu thông tin để ra quyết định (Phần khác).
> Cách dùng: mỗi mục là một lỗi độc lập, kiểm chứng được bằng cách đọc UI. Format: **Tên lỗi** — vì sao sai + tác hại. Ví dụ cụ thể. Cần: điều phải có để đúng.

---

## A. Nhãn nút & hành động (1–15)

1. **Nút "OK" không nói sẽ làm gì** — user bấm mà không biết hệ thống sẽ thực hiện hành động gì, gây lo lắng hoặc bấm nhầm. Ví dụ: dialog xóa tour chỉ có nút "OK" / "Hủy". Cần: nhãn nêu hành động cụ thể, ví dụ "Xóa tour".

2. **Nút "Xác nhận" chung chung ở bước thanh toán** — user không phân biệt được đang xác nhận thông tin, xác nhận đặt hàng hay xác nhận trừ tiền. Ví dụ: trang checkout 3 nút "Xác nhận" ở 3 bước khác nhau. Cần: nhãn theo bước, ví dụ "Xác nhận thông tin" → "Đặt hàng & thanh toán".

3. **Nhãn nút không nêu hậu quả không thể hoàn tác** — user bấm "Xóa" tưởng xóa khỏi danh sách, hóa ra xóa vĩnh viễn kèm toàn bộ dữ liệu. Ví dụ: nút "Xóa" trong quản lý booking xóa luôn lịch sử giao dịch. Cần: "Xóa vĩnh viễn" + dialog xác nhận nêu rõ mất những gì.

4. **Hai nút cùng tên "Lưu" làm hai việc khác nhau** — user không biết nút nào lưu nháp, nút nào xuất bản. Ví dụ: form đăng tour có "Lưu" ở đầu trang (lưu nháp) và "Lưu" ở cuối trang (đăng công khai). Cần: phân biệt rõ "Lưu nháp" và "Đăng tour".

5. **Động từ mơ hồ "Xử lý", "Tiến hành", "Thực hiện"** — user không hình dung được bước tiếp theo là gì. Ví dụ: nút "Tiến hành" sau khi chọn phương thức thanh toán. Cần: động từ cụ thể "Thanh toán 2.450.000đ".

6. **Nút "Quay lại" không nói về đâu** — user sợ mất dữ liệu đã nhập nên không dám bấm. Ví dụ: bước 3/5 của form đặt tour chỉ ghi "Quay lại". Cần: "Quay lại: chọn ngày đi" hoặc giữ nguyên dữ liệu và ghi chú "thông tin đã nhập được giữ lại".

7. **Dialog hỏi "Bạn có chắc không?" mà không nhắc lại đối tượng** — user phải nhớ mình vừa bấm gì. Ví dụ: dialog "Bạn có chắc chắn không?" khi hủy booking đã thanh toán. Cần: "Hủy booking #BK-1024 và hoàn tiền 1.800.000đ?".

8. **Nút bị disabled mà không giải thích vì sao** — user bấm mãi không được, tưởng web hỏng. Ví dụ: nút "Đặt ngay" xám đi vì chưa chọn ngày nhưng không có chữ nào báo. Cần: text/hint ngay cạnh nút nêu điều kiện còn thiếu.

9. **Nhãn "Tải lên" / "Tải về" dùng lộn** — user bấm "Tải lên" mong tải file về máy. Ví dụ: nút "Tải lên hóa đơn" trong trang chi tiết đơn hàng (thực chất là download PDF). Cần: "Tải hóa đơn (PDF)".

10. **CTA nói tính năng thay vì hành động của user** — "Khám phá ngay", "Trải nghiệm" không cho biết bấm vào thì được gì. Ví dụ: banner tour hè chỉ có nút "Khám phá ngay" dẫn đến form đặt cọc. Cần: nhãn nêu kết quả "Xem 12 tour hè — đặt cọc 500k".

11. **Nút "Thử lại" không nói thử lại cái gì** — user không biết bấm thì hệ thống làm lại bước nào, có mất phí lại không. Ví dụ: thanh toán lỗi hiện nút "Thử lại". Cần: "Thử thanh toán lại (không trừ tiền 2 lần)".

12. **"Hoàn tất" xuất hiện ở bước 1/5** — user tưởng đã xong quy trình, thoát ra giữa chừng. Ví dụ: nút "Hoàn tất" sau bước nhập thông tin liên hệ trong flow 5 bước. Cần: "Tiếp tục: chọn thanh toán (bước 2/5)".

13. **Nhãn "click here / bấm vào đây"** — không mô tả đích đến, gây khó cho cả SEO lẫn screen reader. Ví dụ: "Để xem chính sách hoàn tiền, bấm vào đây". Cần: link mang tên đích đến "Chính sách hoàn tiền".

14. **Nút icon không có nhãn text đi kèm ở hành động quan trọng** — user đoán mò icon nghĩa gì. Ví dụ: icon thùng rác duy nhất để "hủy toàn bộ booking đã thanh toán". Cần: icon + text "Hủy booking", hoặc tooltip + confirm dialog nêu hậu quả.

15. **"Lưu nháp" và "Lưu" không giải thích khác nhau chỗ nào** — user lưu nháp rồi tưởng đã gửi cho admin duyệt. Ví dụ: form đăng tour, user bấm "Lưu nháp" rồi chờ duyệt mãi. Cần: ghi chú "Lưu nháp: chỉ mình bạn thấy. Muốn đăng công khai, bấm Đăng tour".

---

## B. Tiêu đề & heading (16–24)

16. **Tiêu đề mục không phản ánh nội dung bên trong** — user vào nhầm chỗ, mất thời gian quay ra. Ví dụ: mục "Khuyến mãi" chứa toàn tin tuyển dụng cộng tác viên. Cần: tiêu đề mô tả đúng nội dung, hoặc di chuyển nội dung về đúng mục.

17. **Tiêu đề tab/modal chỉ ghi "Thông báo", "Chi tiết", "Tab 1"** — user mở 3 tab "Chi tiết" không phân biệt được tab nào của tour nào. Ví dụ: modal xem booking nào cũng tên "Chi tiết". Cần: tiêu đề mang định danh "Chi tiết booking #BK-1024 — Tour Hạ Long 2N1Đ".

18. **Heading trùng y hệt breadcrumb** — user đọc 2 lần cùng một thông tin, không thêm nghĩa. Ví dụ: breadcrumb "Trang chủ / Tour / Hạ Long" rồi H1 cũng "Hạ Long". Cần: H1 bổ sung góc nhìn khác, ví dụ "Tour Hạ Long 2N1Đ — khởi hành hằng ngày".

19. **Card hiển thị tiêu đề bị cắt nghĩa** — user không hiểu card nói về cái gì. Ví dụ: card tour chỉ hiện "Tour Hạ Long..." rồi hết, không biết 2N1Đ hay 3N2Đ, giá bao nhiêu. Cần: tiêu đề đầy đủ + 2 dòng mô tả mang thông tin quyết định (ngày đi, giá).

20. **Section gom 80% nội dung vào mục "Khác"** — "Khác" không có nghĩa phân loại, user phải mở ra mới biết trong đó có gì. Ví dụ: trang cài đặt gom 14 mục vào "Khác". Cần: đặt tên nhóm theo bản chất (Thông báo, Bảo mật, Thanh toán...) hoặc chia nhỏ.

21. **Heading đặt câu hỏi nhưng nội dung không trả lời** — user kỳ vọng được giải đáp. Ví dụ: mục "Làm sao để được hoàn tiền?" rồi nội dung chỉ liệt kê điều khoản chung. Cần: câu trả lời trực tiếp trong 2 câu đầu, rồi mới đến chi tiết.

22. **Tiêu đề email chung chung "Cập nhật", "Thông tin đơn hàng"** — user không biết email có cần hành động gì không. Ví dụ: email "Cập nhật" báo tour bị đổi giờ khởi hành. Cần: tiêu đề nêu hành động "Tour Hạ Long 15/10 đổi giờ khởi hành: 7h30 → 6h30".

23. **Tiêu đề dùng từ viết tắt không giải thích lần đầu** — user mới không hiểu. Ví dụ: "Chính sách FOC cho đoàn MICE" ngay trang chủ. Cần: lần đầu xuất hiện viết đầy đủ "miễn phí (FOC)", sau đó mới dùng tắt.

24. **Hai mục khác nhau nhưng tiêu đề gần như giống hệt** — user bấm nhầm liên tục. Ví dụ: "Quản lý tour" và "Quản trị tour" là hai trang khác nhau (một xem, một duyệt). Cần: đặt tên phân biệt theo hành động "Danh sách tour" vs "Duyệt tour mới".

---

## C. Thuật ngữ không nhất quán (25–34)

25. **Cùng một khái niệm gọi 3 tên: "đơn hàng", "booking", "giao dịch"** — user tưởng là 3 thứ khác nhau, tra cứu không ra. Ví dụ: menu "Đơn hàng của tôi" nhưng email xác nhận ghi "booking", trang thanh toán ghi "giao dịch". Cần: chọn 1 từ duy nhất cho cả hệ thống, lập bảng thuật ngữ (glossary) bắt dev/tester tuân theo.

26. **"Giỏ hàng" chỗ này, "giỏ đồ" chỗ khác** — user lo giỏ hàng bị mất khi thấy tên lạ. Ví dụ: header ghi "Giỏ hàng (2)" nhưng trang thanh toán ghi "Giỏ đồ của bạn". Cần: thống nhất một tên trên mọi màn hình.

27. **"Đăng nhập" / "Sign in" / "Log in" lẫn lộn** — user tưởng là 3 cổng khác nhau. Ví dụ: nút header "Đăng nhập", trang form title "Sign in", email chào "Log in thành công". Cần: một ngôn ngữ chính cho toàn app; nếu song ngữ thì cặp cố định.

28. **"Xóa", "Gỡ bỏ", "Remove" cho cùng hành động** — user không chắc 3 từ có cùng hậu quả không. Ví dụ: "Xóa khỏi giỏ", "Gỡ bỏ tour yêu thích", "Remove voucher". Cần: một động từ chuẩn cho xóa ("Xóa") + nêu rõ phạm vi ảnh hưởng.

29. **"Phí vận chuyển", "phí ship", "phí giao hàng" trong cùng một đơn** — user cộng 3 lần tưởng bị thu 3 khoản. Ví dụ: trang giỏ ghi "phí ship", trang thanh toán ghi "phí vận chuyển", hóa đơn ghi "phí giao hàng". Cần: một tên phí duy nhất xuyên suốt.

30. **"Tài khoản", "hồ sơ", "profile" chỉ cùng một trang** — user tìm "đổi mật khẩu" không biết vào mục nào. Ví dụ: menu "Tài khoản", trong đó tab "Hồ sơ", breadcrumb "Profile". Cần: một tên cho trang quản lý thông tin cá nhân.

31. **"Tìm kiếm" và "Lọc" bị dùng thay nhau** — user gõ từ khóa vào ô "Lọc" mong tìm theo tên tour. Ví dụ: ô "Lọc theo điểm đến" thực chất là search text. Cần: "Tìm kiếm" = gõ từ khóa; "Lọc" = chọn tiêu chí có sẵn. Không đảo nghĩa.

32. **Thuật ngữ nội bộ lộ ra ngoài UI** — user không hiểu "SKU", "webhook", "đồng bộ CRM". Ví dụ: lỗi hiện "Đồng bộ CRM thất bại (mã SKU-882)". Cần: dịch sang ngôn ngữ user "Không lưu được thông tin tour, vui lòng thử lại".

33. **"Thành viên" vs "khách hàng" không phân biệt được ai** — user không biết mình thuộc nhóm nào để hưởng ưu đãi. Ví dụ: banner "Ưu đãi thành viên 10%" nhưng trang giá ghi "khách hàng thân thiết". Cần: định nghĩa một lần, dùng một tên cho một nhóm đối tượng.

34. **Số ít/số nhiều lẫn lộn gây hiểu sai số lượng** — "1 tour đã chọn" nhưng thực tế chọn 3. Ví dụ: text đếm cứng "tour đã chọn" không chia theo số lượng. Cần: xử lý plural đúng ("3 tour đã chọn") hoặc viết trung tính ("Đã chọn: 3 tour").

---

## D. Nhóm / gộp sai logic (35–46)

35. **Filter "Giá rẻ" nhưng sắp xếp giá cao trước** — user tưởng đã xem hết tour rẻ, bỏ lỡ lựa chọn thật. Ví dụ: filter "Giá rẻ" sort mặc định theo "Nổi bật" (tour đắt lên đầu). Cần: filter giá phải đi kèm sort giá tăng dần, hoặc đổi tên filter cho đúng bản chất.

36. **Danh mục "Đồ điện tử" chứa quần áo** — user không tin tưởng hệ thống phân loại, bỏ đi. Ví dụ: sàn TMĐT gán nhầm 200 sản phẩm thời trang vào "Đồ điện tử". Cần: kiểm tra mapping danh mục-sản phẩm trước khi publish; danh mục trống thì ẩn.

37. **Tab "Đã giao" chứa đơn đang giao** — user tưởng hàng đã nhận, không ra lấy. Ví dụ: tab "Đã giao" hiển thị cả đơn "đang vận chuyển". Cần: trạng thái đơn phải khớp tuyệt đối với tên tab; đơn chưa xong thì ở tab "Đang giao".

38. **Tag "Mới" gắn cho sản phẩm 2 năm tuổi** — user mất niềm tin vào mọi tag khác. Ví dụ: tour mở bán 2024 vẫn gắn "Mới" đến 2026. Cần: tag "Mới" tự hết hạn theo quy tắc (ví dụ 30 ngày từ ngày tạo).

39. **"Bán chạy" sắp xếp theo tên A–Z** — user tưởng top đầu là bán chạy nhất, chọn sai. Ví dụ: mục "Tour bán chạy" sort alphabet. Cần: "Bán chạy" phải sort theo số booking thực tế, có ghi chú "xếp theo lượt đặt 30 ngày qua".

40. **Nhóm "Cài đặt" chứa nút "Đăng xuất"** — user tìm đăng xuất trong menu tài khoản, không nghĩ vào cài đặt. Ví dụ: nút Đăng xuất nằm cuối trang Cài đặt. Cần: Đăng xuất đặt ở menu tài khoản/header, tách khỏi cài đặt hệ thống.

41. **FAQ "Thanh toán" trả lời về vận chuyển** — user không tìm được câu trả lời đúng chỗ. Ví dụ: câu "Phí ship tính thế nào?" nằm trong mục "Thanh toán". Cần: mỗi câu hỏi nằm đúng chủ đề; có tìm kiếm trong FAQ.

42. **Breadcrumb không khớp vị trí thật** — user bấm breadcrumb quay lại thì lạc trang khác. Ví dụ: breadcrumb "Tour / Hạ Long" nhưng trang thực tế nằm trong "Combo / Miền Bắc". Cần: breadcrumb phản ánh đúng cây điều hướng thật.

43. **"Xem thêm" mở trang mới mà không báo trước** — user mất vị trí đang đọc. Ví dụ: "Xem thêm đánh giá" mở tab mới, user tưởng trang bị lỗi. Cần: báo trước bằng icon external-link hoặc mở rộng inline.

44. **Filter cho chọn nhiều nhưng hoạt động như chọn một** — user tick 3 mức giá, kết quả chỉ theo mức cuối. Ví dụ: filter giá cho tick nhiều ô nhưng logic là single-select. Cần: UI phải khớp logic — multi thì checkbox + cộng dồn, single thì radio.

45. **Mục "Tất cả" bao gồm cả mục đã ẩn/xóa** — user thấy tour đã ngừng bán trong danh sách "Tất cả tour". Ví dụ: filter "Tất cả" hiện cả tour hết hạn. Cần: "Tất cả" = tất cả mục đang hoạt động; mục ẩn/xóa chỉ hiện ở trang quản trị.

46. **Nhóm "Ưu đãi hôm nay" chứa ưu đãi đã hết hạn** — user bấm vào mới biết hết, cảm giác bị lừa. Ví dụ: voucher hết hạn 30/9 vẫn nằm trong "Ưu đãi hôm nay" ngày 9/10. Cần: ưu đãi hết hạn tự rớt khỏi nhóm theo giờ hệ thống.

---

## E. Đơn vị & định dạng gây hiểu lầm (47–61)

47. **Giá chưa VAT nhưng không ghi chú** — user đến bước thanh toán mới thấy cộng thêm 8%, cảm giác bị "úp sọt". Ví dụ: tour ghi "2.000.000đ" nhưng checkout thành 2.160.000đ. Cần: ghi rõ "Đã gồm VAT" hoặc "Chưa gồm VAT (+8%)" ngay cạnh giá.

48. **"Còn 3 phòng" không nói loại phòng nào** — user tưởng còn 3 phòng đúng loại mình cần. Ví dụ: khách sạn báo "còn 3 phòng" nhưng là 3 phòng dorm, phòng đôi đã hết. Cần: số lượng theo từng loại phòng "Phòng đôi: hết — Phòng dorm: còn 3".

49. **Thời gian không ghi múi giờ** — user ở nước khác tính sai giờ khởi hành. Ví dụ: "Khởi hành 7:30" không ghi GMT+7. Cần: luôn kèm múi giờ với giờ có tính quốc tế "7:30 (GMT+7)".

50. **"Giao trong 3 ngày" không nói ngày làm việc hay ngày thường** — user đặt thứ 6, chờ đến thứ 2 vẫn chưa thấy. Ví dụ: shop ghi "giao 2–3 ngày". Cần: "2–3 ngày làm việc (không tính T7, CN)" hoặc ghi ngày dự kiến cụ thể "dự kiến 12/10".

51. **"Miễn phí" có điều kiện ẩn trong điều khoản** — user đến bước cuối mới biết phải mua kèm. Ví dụ: "Miễn phí vé cáp treo" nhưng chỉ khi đặt combo 3N2Đ. Cần: điều kiện ghi ngay cạnh chữ miễn phí, không giấu ở trang điều khoản.

52. **Giảm "−50%" không nói so với giá nào** — user không biết có rẻ thật không. Ví dụ: "−50% hôm nay" nhưng giá gốc bị đội lên gấp đôi trước đó. Cần: ghi giá gốc + giá sau giảm + thời gian áp dụng.

53. **"Từ 100k" nhưng không có món nào giá đó** — user vào mới biết giá thật từ 500k. Ví dụ: landing "Tour từ 99.000đ" nhưng tour rẻ nhất 499.000đ. Cần: giá "từ" phải là giá của sản phẩm thật đang bán.

54. **Phí "tính sau" không có ước lượng** — user không dám đặt vì sợ phí cao. Ví dụ: "Phí dịch vụ tính sau khi xác nhận". Cần: khoảng ước lượng "khoảng 50.000–80.000đ" hoặc công thức tính công khai.

55. **"Không giới hạn" nhưng có điều khoản fair-use** — user dùng nhiều bị khóa mới biết. Ví dụ: "Data không giới hạn" nhưng quá 4GB/ngày bị bóp băng thông. Cần: ghi rõ ngưỡng fair-use ngay cạnh tuyên bố "không giới hạn".

56. **"Trọn đời" là đời sản phẩm, không phải đời user** — user mua gói "trọn đời", 2 năm sau sản phẩm đóng cửa. Ví dụ: "Mua một lần, dùng trọn đời" cho app sau đó ngừng hỗ trợ. Cần: định nghĩa "trọn đời" = vòng đời sản phẩm, hoặc ghi thời hạn cam kết cụ thể.

57. **Dấu phẩy/chấm thập phân lẫn lộn** — user đọc "1.500" không biết là một nghìn năm trăm hay một phẩy năm. Ví dụ: web Việt hiện giá "1.500" (nghĩa 1500đ) nhưng user nước ngoài hiểu 1,5. Cần: theo chuẩn locale của user, nhất quán toàn trang.

58. **Đơn vị tiền tệ thiếu hoặc khó hiểu** — user không biết giá tính bằng VND hay USD. Ví dụ: tour cho khách quốc tế ghi "2.000.000" không kèm đơn vị. Cần: luôn kèm mã tiền tệ "2.000.000đ" / "US$85".

59. **"Còn hàng" nhưng số lượng thực tế = 0** — user đặt xong mới báo hết. Ví dụ: nút "Còn hàng" sáng đèn nhưng kho = 0 do chưa đồng bộ. Cần: trạng thái tồn kho phải theo số liệu thật theo thời gian thực.

60. **Cân nặng tịnh/tổng lẫn lộn** — user so sánh giá theo kg bị lệch. Ví dụ: "1kg" là cân cả hộp, ruột chỉ 800g. Cần: ghi rõ "khối lượng tịnh 800g (cả bao bì 1kg)".

61. **"Tốc độ cao", "siêu nhanh" không có con số** — user không có cơ sở so sánh. Ví dụ: gói mạng "tốc độ cao" nhưng chỉ 30Mbps. Cần: con số cụ thể "tốc độ tải xuống đến 100Mbps".

---

## F. Trạng thái mơ hồ (62–71)

62. **"Đang xử lý" không biết xử lý gì và bao lâu** — user chờ trong lo lắng, F5 liên tục gây lỗi trùng. Ví dụ: sau khi bấm thanh toán chỉ hiện "Đang xử lý...". Cần: nêu việc đang làm + thời gian ước tính "Đang xác nhận thanh toán với ngân hàng (khoảng 30 giây), vui lòng không tắt trang".

63. **"Sắp hết" không có con số** — user không biết gấp đến mức nào. Ví dụ: "Vé sắp hết!" cho tour còn 40 chỗ. Cần: ngưỡng cụ thể "Chỉ còn 3 chỗ" hoặc bỏ chữ "sắp hết" nếu còn nhiều.

64. **"Sắp ra mắt" không có ngày** — user quay lại hoài không thấy, rồi quên luôn. Ví dụ: landing "Tính năng mới sắp ra mắt" treo 6 tháng. Cần: ngày dự kiến "Ra mắt tháng 12/2026" hoặc ẩn đi cho đến khi có ngày.

65. **"Đang giao hàng" 3 ngày không cập nhật** — user tưởng hàng bị mất. Ví dụ: trạng thái đơn đứng yên "Đang giao hàng" từ 6/10 đến 9/10. Cần: mốc thời gian mới nhất "6/10 14:00: hàng rời kho Hà Nội" + ngày dự kiến.

66. **"Thành công" không nói thành công cái gì** — user không chắc tiền đã trừ hay mới đặt chỗ. Ví dụ: sau thanh toán chỉ hiện "Thành công!". Cần: "Đặt tour thành công! Mã booking BK-1024. Tiền đã trừ 2.450.000đ".

67. **"Đã gửi" không nói gửi đi đâu** — user kiểm tra email không thấy, tưởng hệ thống lỗi. Ví dụ: "Mã xác nhận đã được gửi!" nhưng gửi qua SMS. Cần: "Mã xác nhận đã gửi qua SMS đến số 09xxx123".

68. **"Hoàn tất 80%" nhưng không nói 80% của cái gì** — user không biết còn thiếu bước nào. Ví dụ: hồ sơ đối tác hiện "Hoàn tất 80%". Cần: liệt kê việc còn thiếu "Còn thiếu: giấy phép kinh doanh, ảnh đại diện".

69. **"Đang chờ" không nói chờ ai** — user không biết mình cần làm gì hay chỉ ngồi đợi. Ví dụ: booking hiện "Đang chờ". Cần: "Đang chờ admin xác nhận (dự kiến trong 2 giờ). Bạn không cần làm gì thêm".

70. **"Tạm ngưng" không nói đến khi nào và vì sao** — user tưởng dịch vụ đóng cửa vĩnh viễn. Ví dụ: tour hiện "Tạm ngưng". Cần: lý do + thời gian "Tạm ngưng đến 30/11 để bảo trì tàu. Các booking hiện có vẫn giữ nguyên".

71. **Trạng thái dùng màu sắc mà không có chữ** — user mù màu hoặc đọc nhanh không hiểu. Ví dụ: chấm xanh/vàng/đỏ cạnh booking không có chú thích. Cần: màu luôn đi kèm nhãn chữ "Đã xác nhận", "Chờ thanh toán", "Đã hủy".

---

## G. Ngôn ngữ pha trộn vô nghĩa (72–79)

72. **Nửa Việt nửa Anh trong cùng một nhãn không có lý do** — user phải dịch 2 lần. Ví dụ: nút "Xác nhận booking ngay". Cần: một ngôn ngữ cho một nhãn "Xác nhận đặt chỗ ngay".

73. **"Đăng nhập" chỗ này, "Sign in" chỗ khác** — user tưởng hai hệ thống tài khoản riêng. Ví dụ: app mobile "Đăng nhập", bản web "Sign in". Cần: thống nhất một ngôn ngữ chính trên mọi nền tảng.

74. **"Giỏ hàng (Cart)" — ngoặc đơn dịch thừa** — nếu đã Việt thì Việt hẳn, đã Anh thì Anh hẳn. Ví dụ: menu "Giỏ hàng (Cart)", "Thanh toán (Checkout)". Cần: chọn một ngôn ngữ, bỏ ngoặc dịch thừa.

75. **Câu tiếng Việt xen từ tiếng Anh không cần thiết** — user lớn tuổi không hiểu. Ví dụ: "Bạn có muốn proceed thanh toán không?". Cần: dùng từ tiếng Việt có sẵn "Bạn có muốn tiếp tục thanh toán không?".

76. **Thông báo nửa nạc nửa mỡ** — user không chắc mình hiểu đúng. Ví dụ: "Booking của bạn đã được confirm, vui lòng check email để verify". Cần: viết lại thuần Việt "Đã xác nhận đặt chỗ. Vui lòng kiểm tra email để xác minh".

77. **Đơn vị đo lường hai ngôn ngữ** — "3 ngày (3 days)", "2 người/lượt (pax)". Ví dụ: "Giá: 500k/người/day". Cần: một ngôn ngữ cho đơn vị, theo locale của user.

78. **"Miễn phí shipping cho đơn trên 500k"** — từ "shipping" không có lý do tồn tại trong câu Việt. Ví dụ: banner "Freeship mọi đơn". Cần: "Miễn phí giao hàng cho đơn từ 500.000đ".

79. **"và/or", "hoặc/and" trong điều khoản** — user không biết điều kiện là "và" hay "hoặc", ảnh hưởng quyền lợi. Ví dụ: "Áp dụng cho thành viên vàng và/or đặt từ 2 tour". Cần: chọn một liên từ duy nhất, viết rõ điều kiện.

---

## H. Placeholder, lorem & i18n sót (80–87)

80. **Placeholder thay cho nhãn thật của input** — user bấm vào gõ thì chữ hướng dẫn biến mất, quên mình đang nhập gì. Ví dụ: ô nhập chỉ có placeholder "Nhập tên..." không có label "Họ và tên". Cần: label thật phía trên input; placeholder chỉ là ví dụ "VD: Nguyễn Văn A".

81. **Text lorem ipsum còn sót trên trang production** — user thấy ngay là web làm ẩu, mất niềm tin. Ví dụ: mục "Giới thiệu công ty" toàn chữ "Lorem ipsum dolor sit amet...". Cần: không deploy trang nào còn lorem; checklist pre-release quét toàn bộ text.

82. **Key i18n chưa dịch hiện nguyên mã** — user thấy `checkout.title` thay vì tiêu đề thật. Ví dụ: sau khi đổi ngôn ngữ, nút hiện "booking.confirm". Cần: CI chặn build khi còn key chưa có bản dịch; fallback về ngôn ngữ mặc định thay vì hiện key.

83. **"undefined", "null", "NaN" hiện ra UI** — user tưởng web bị hack. Ví dụ: tên khách hiện "undefined", tổng tiền hiện "NaN đ". Cần: validate dữ liệu trước render; giá trị thiếu thì hiện "—" hoặc ẩn trường đó.

84. **"[object Object]" hiện thay cho nội dung** — lỗi render object thô ra UI. Ví dụ: địa chỉ tour hiện "[object Object]". Cần: truy cập đúng trường dữ liệu (address.street), không render trực tiếp object.

85. **Ngày hiện "Invalid Date"** — user không biết tour khởi hành khi nào. Ví dụ: "Ngày đi: Invalid Date" do parse sai định dạng. Cần: validate + format ngày trước khi hiển thị, theo locale "15/10/2026".

86. **Text "TODO", "viết sau", "đang cập nhật" treo hàng tháng** — user đánh giá sản phẩm dở dang. Ví dụ: trang "Chính sách đổi trả" ghi "Đang cập nhật..." suốt 4 tháng. Cần: hoặc viết xong mới publish, hoặc ẩn trang cho đến khi có nội dung.

87. **Placeholder ảnh ghi "Image 300x200"** — user tưởng web lỗi không load được ảnh. Ví dụ: card tour hiện khung xám chữ "Image 300x200". Cần: ảnh thật hoặc skeleton loading đúng chuẩn, không để khung chữ thay ảnh trên production.

---

## I. Thông báo lỗi chung chung (88–100)

88. **"Đã xảy ra lỗi" không nói lỗi gì** — user không biết mình làm sai hay hệ thống hỏng. Ví dụ: bấm đặt tour chỉ hiện "Đã xảy ra lỗi!". Cần: nêu nguyên nhân cụ thể "Không kết nối được máy chủ. Kiểm tra mạng và thử lại".

89. **"Lỗi hệ thống, vui lòng thử lại sau" mà không có mã lỗi** — user báo cho CSKH cũng không tra được. Ví dụ: thanh toán fail chỉ hiện câu chung chung. Cần: mô tả lỗi + mã tra cứu "Lỗi thanh toán (mã PAY-204). Liên hệ hotline đọc mã này để được hỗ trợ".

90. **Lỗi validate không chỉ ra field nào** — user rà từng ô một cách mù mờ. Ví dụ: form 12 ô báo "Thông tin chưa hợp lệ". Cần: highlight đúng ô lỗi + message tại chỗ "Số điện thoại phải có 10 chữ số".

91. **"Thông tin không hợp lệ" không nói sai chỗ nào, sai thế nào** — user sửa mò. Ví dụ: nhập ngày sinh bị báo "không hợp lệ" nhưng không biết sai định dạng hay sai tuổi. Cần: "Ngày sinh phải theo định dạng DD/MM/YYYY và bạn phải từ 18 tuổi trở lên".

92. **Lỗi trùng email không gợi ý hướng giải quyết** — user tạo tài khoản mới hoài không được. Ví dụ: "Email đã tồn tại" khi đăng ký. Cần: "Email này đã đăng ký. Bạn quên mật khẩu? [Lấy lại mật khẩu] hoặc [Đăng nhập]".

93. **Lỗi thanh toán không nói nên thử lại hay đổi thẻ** — user thử lại 5 lần, bị trừ tiền giữ 5 lần. Ví dụ: "Giao dịch thất bại" chung chung. Cần: phân loại "Thẻ bị từ chối — vui lòng dùng thẻ khác" vs "Lỗi mạng — bấm thử lại sau 1 phút".

94. **Mã lỗi kỹ thuật hiện nguyên cho user** — user không hiểu `ERR_5003` nghĩa gì. Ví dụ: popup "ERR_PAYMENT_5003: null reference". Cần: message thân thiện cho user + mã lỗi thu gọn ở dòng nhỏ cho CSKH tra cứu.

95. **Toast lỗi tự biến mất sau 2 giây** — user chưa đọc kịp đã mất, không biết vừa xảy ra gì. Ví dụ: toast "Lỗi!" hiện 2s rồi tắt. Cần: lỗi quan trọng giữ lại đến khi user đóng; toast thường tối thiểu 5 giây + nút xem chi tiết.

96. **Lỗi hiện bằng tiếng Anh trong app tiếng Việt** — user phổ thông không hiểu. Ví dụ: "Network request failed" trong app Việt. Cần: mọi message lỗi phải qua i18n đúng locale của user.

97. **"Phiên hết hạn" không nói đăng nhập lại ở đâu** — user loay hoay tìm nút đăng nhập. Ví dụ: đang đặt tour bị văng ra với chữ "Session expired". Cần: "Phiên đăng nhập đã hết hạn. [Đăng nhập lại] — thông tin tour đã chọn được giữ lại".

98. **Lỗi upload không nói giới hạn dung lượng/định dạng** — user thử đi thử lại với file quá nặng. Ví dụ: "Tải ảnh thất bại" khi up ảnh 20MB. Cần: "Ảnh tối đa 5MB, định dạng JPG/PNG. Ảnh của bạn 20MB — vui lòng nén lại".

99. **"Không tìm thấy" không gợi ý tìm khác** — user bí đường. Ví dụ: tìm tour "Hạ Long 1 ngày" ra trang trắng chữ "Không tìm thấy". Cần: gợi ý cụ thể "Thử: bỏ bộ lọc ngày, xem tour Hạ Long 2N1Đ, hoặc tìm 'vịnh Hạ Long'".

100. **Lỗi hiện 2 lần với 2 nội dung khác nhau** — user không biết tin cái nào. Ví dụ: vừa toast "Đặt tour thành công" vừa popup "Đã xảy ra lỗi". Cần: một nguồn sự thật duy nhất cho trạng thái của một hành động; thành công và lỗi không bao giờ xuất hiện cùng lúc.

---

*Hết Phần 2 — 100 lỗi ngữ nghĩa thông tin. Phần 1: trình bày (người khác). Phần 3+: thiếu thông tin quyết định, luồng & logic, v.v. (người khác).*
