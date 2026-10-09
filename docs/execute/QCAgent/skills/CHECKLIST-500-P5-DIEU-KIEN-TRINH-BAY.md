# PHẦN 5 — ĐIỀU KIỆN ĐỂ TRÌNH BÀY TỐT HƠN (Better-presentation requirements)

> Checklist 80 lỗi thuộc nhóm: **thiếu ĐIỀU KIỆN để trình bày tốt** — tức là "muốn trình bày tốt thì phải có X, mà đang thiếu X".
> Không bao gồm lỗi thiếu thông tin quyết định (thuộc Phần 4 — người khác phụ trách).
> Format mỗi mục: tên lỗi → mô tả điều kiện còn thiếu → tình huống ví dụ cụ thể → cơ chế cần có để trình bày tốt.

---

## 5.1. Progressive disclosure — Tiết lộ dần (1–10)

1. **Bảng 50 cột đổ ra một lúc** — danh sách đơn hàng hiện toàn bộ cột (mã, tên, SĐT, địa chỉ, SKU, ghi chú, lịch sử...) khiến user phải cuộn ngang mù mịt mới tìm được trường cần. Ví dụ: trang quản lý đơn của shop hiện 40+ cột, cột "Trạng thái" bị đẩy tuốt cuối bảng. Cần: chỉ hiện cột chính theo vai trò người dùng, phần còn lại cho vào nút mở rộng từng dòng hoặc tuỳ chọn bật/tắt cột.

2. **Form 30 trường nhồi vào một trang** — form đăng ký đối tác dài dằng dặc, user không biết còn bao nhiêu mục nên bỏ giữa chừng. Ví dụ: form onboarding nhà cung cấp 28 trường trên một màn hình, không nhóm, không chia bước. Cần: chia thành bước theo nhóm logic (thông tin chung → pháp lý → thanh toán), có thanh tiến trình và cho lưu nháp.

3. **Chi tiết sản phẩm hiện hết mọi thông số cùng lúc** — trang điện thoại đổ toàn bộ 120 thông số kỹ thuật thành một bảng dài, thông số quan trọng (pin, chip) lẫn với thông số ít ai đọc (SAR, mã FCC). Ví dụ: user so sánh 2 máy phải cuộn qua 3 màn hình mới tới được mục camera. Cần: nhóm thông số theo tab/accordion (Tổng quan, Màn hình, Camera, Pin...), mở rộng từng nhóm khi cần.

4. **Menu xổ ra toàn bộ cây thư mục** — sidebar admin mở ra là thấy hết 200+ mục mọi cấp, không thu gọn, không tìm kiếm. Ví dụ: nhân viên kho chỉ cần 5 mục nhưng phải lướt qua cả menu kế toán, marketing. Cần: thu gọn theo vai trò/quyền, có ô tìm kiếm menu, mục hay dùng đưa lên đầu.

5. **Dashboard nhồi 20 widget lên một màn hình** — trang tổng quan hiện cùng lúc biểu đồ doanh thu, tồn kho, nhân sự, marketing... khiến user không biết nhìn vào đâu trước. Ví dụ: CEO mở dashboard thấy 24 thẻ số liệu chen chúc, chỉ số quan trọng (doanh thu hôm nay) nằm dưới nếp gấp màn hình. Cần: phân tầng — 4-6 chỉ số chính lên đầu, còn lại cho vào tab hoặc để user tự chọn widget hiển thị.

6. **Bình luận/đánh giá đổ hết không phân trang** — trang sản phẩm có 2.000 đánh giá đổ ra một cột dài vô tận, đánh giá hữu ích nhất chìm không biết ở đâu. Ví dụ: user muốn đọc đánh giá 1 sao để biết lỗi sản phẩm phải cuộn hàng chục màn hình. Cần: hiện 5-10 đánh giá đầu theo mức hữu ích, nút "xem thêm", kèm bộ lọc theo số sao và sắp xếp.

7. **Thông báo đổ dồn không nhóm** — trung tâm thông báo liệt kê 300+ thông báo trộn lẫn (đơn mới, khuyến mãi, cảnh báo hệ thống) theo đúng thứ tự thời gian. Ví dụ: cảnh báo "tồn kho sắp hết" bị chôn giữa 50 thông báo marketing. Cần: nhóm theo loại (đơn hàng, kho, hệ thống), badge số chưa đọc từng nhóm, cho đánh dấu đã đọc hàng loạt.

8. **Lịch sử giao dịch hiện toàn bộ không tóm tắt** — trang sao kê ví điện tử hiện 500 dòng giao dịch thô, không tổng hợp theo tháng/loại. Ví dụ: user muốn biết tháng này tiêu bao nhiêu cho ăn uống phải tự cộng tay. Cần: tóm tắt đầu trang (tổng thu/chi theo tháng, top danh mục), chi tiết cho mở rộng hoặc lọc.

9. **Cài đặt bày hết 60 tuỳ chọn một trang** — màn hình cài đặt liệt kê mọi tuỳ chọn từ thông báo, quyền riêng tư, hiển thị... không phân cấp. Ví dụ: user muốn tắt mỗi thông báo khuyến mãi phải mò qua 40 mục. Cần: nhóm theo chủ đề, tuỳ chọn phổ biến đưa lên đầu, có ô tìm kiếm cài đặt.

10. **Kết quả tìm kiếm hiện tất cả không phân loại** — tìm "áo khoác" trả về 5.000 kết quả trộn lẫn áo nam, áo nữ, áo trẻ em, phụ kiện. Ví dụ: user tìm áo khoác nam size L phải lật 20 trang mới thấy. Cần: nhóm kết quả theo danh mục ngay dưới ô tìm kiếm, kèm gợi ý lọc nhanh (giới tính, size, khoảng giá).

---

## 5.2. Trạng thái rỗng — Empty states (11–20)

11. **Danh sách trống hiện trang trắng** — mục "Đơn hàng của tôi" khi chưa có đơn nào chỉ hiện nền trắng trơn, user tưởng trang bị lỗi. Ví dụ: khách mới đăng ký mở lịch sử mua hàng thấy trang trắng tinh, thoát luôn. Cần: empty-state có minh hoạ + câu giải thích + nút hành động ("Khám phá sản phẩm").

12. **Giỏ hàng trống không gợi ý gì** — giỏ hàng trống chỉ hiện dòng chữ "Giỏ hàng trống", bỏ phí cơ hội bán hàng. Ví dụ: user vào giỏ sau khi xoá hết sản phẩm, không có gì để bấm tiếp. Cần: gợi ý sản phẩm bán chạy / đã xem gần đây + nút "Tiếp tục mua sắm".

13. **Tìm kiếm 0 kết quả không có hướng thoát** — tìm từ khoá không có kết quả chỉ hiện "Không tìm thấy", user bế tắc. Ví dụ: tìm "máy xay sinh tố mini" ra 0 kết quả, không gợi ý gì thêm. Cần: gợi ý từ khoá gần đúng, danh mục liên quan hoặc sản phẩm thay thế + nút xoá bộ lọc.

14. **Danh sách yêu thích trống không hướng dẫn** — trang wishlist trống không nói cho user biết wishlist dùng để làm gì và thêm bằng cách nào. Ví dụ: user mới không biết bấm tim ở đâu để lưu sản phẩm. Cần: giải thích ngắn + minh hoạ vị trí nút "thêm vào yêu thích" + gợi ý vài sản phẩm để thử.

15. **Thông báo trống hiện khung rỗng** — trung tâm thông báo chưa có gì chỉ hiện khung trắng, user không biết sau này thông báo sẽ hiện ở đây. Ví dụ: tài khoản mới mở chuông thông báo thấy trống trơn, tưởng tính năng hỏng. Cần: empty-state giải thích loại thông báo sẽ nhận + nút bật/tuỳ chỉnh thông báo.

16. **Lịch trống không gợi ý đặt lịch** — trang lịch hẹn trống cả tuần mà không có nút đặt hay gợi ý khung giờ trống. Ví dụ: bệnh nhân mở app đặt khám thấy lịch trắng, không biết bấm vào đâu để đặt. Cần: nút "Đặt lịch hẹn" nổi bật + gợi ý khung giờ còn trống gần nhất.

17. **Bộ lọc ra 0 kết quả không cho đường lui** — lọc tour theo giá + ngày + đánh giá ra 0 kết quả, trang đứng im không hướng dẫn nới lọc. Ví dụ: user lọc khách sạn 5 sao giá dưới 500k ở Đà Lạt ra 0 kết quả, không biết bỏ bớt điều kiện nào. Cần: thông báo rõ + nút "nới lỏng bộ lọc" / "xoá bộ lọc" + gợi ý kết quả gần nhất.

18. **Tab/danh mục con trống không giải thích** — tab "Đang giao" trong đơn hàng trống nhưng không nói đơn sẽ hiện ở đây khi nào. Ví dụ: user vừa đặt hàng xong mở tab "Đang giao" thấy trống, lo đơn bị mất. Cần: giải thích trạng thái ("đơn của bạn đang chuẩn bị, sẽ hiện ở đây khi giao") + thời gian dự kiến.

19. **Mục tài liệu trống không hướng dẫn tải lên** — mục hồ sơ trống trơn, không nút tải lên, không nói cần loại file gì. Ví dụ: ứng viên mở hồ sơ xin việc thấy mục "Bằng cấp" trống, không biết định dạng nào được chấp nhận. Cần: nút tải lên rõ ràng + định dạng/dung lượng cho phép + ví dụ minh hoạ.

20. **Khung chat trống không có câu mở đầu** — mở chat hỗ trợ thấy ô trống, user ngại gõ câu đầu tiên. Ví dụ: khách vào chat shop không biết hỏi gì, thoát ra. Cần: 2-3 câu hỏi gợi ý bấm là gửi ("Shop còn size M không?", "Khi nào có hàng lại?").

---

## 5.3. Trạng thái lỗi & tải — Error/loading states (21–30)

21. **Lỗi mạng hiện trang trắng** — mất mạng khi đang xem danh sách sản phẩm thì trang trắng tinh, user không biết chuyện gì xảy ra. Ví dụ: user trên tàu điện ngầm mở app thương mại điện tử thấy màn hình trắng, tưởng app hỏng. Cần: màn hình lỗi mạng có minh hoạ + nút "Thử lại" + chế độ xem offline dữ liệu đã tải (nếu có).

22. **Loading không có skeleton, chỉ spinner quay vô định** — mở trang chi tiết sản phẩm chỉ thấy vòng xoay, không biết đang tải cái gì và còn bao lâu. Ví dụ: mạng chậm, user đợi 10 giây nhìn spinner, tưởng treo máy nên tắt app. Cần: skeleton phản ánh bố cục thật (khung ảnh, dòng chữ) để user hình dung nội dung sắp hiện.

23. **Timeout không cho thử lại** — gọi API thanh toán quá 30 giây thì đứng im, không báo timeout, không nút thử lại. Ví dụ: user bấm "Thanh toán" rồi màn hình đơ, không biết tiền đã trừ chưa, bấm lại sợ trừ 2 lần. Cần: thông báo timeout rõ ràng + nút thử lại + trạng thái giao dịch ("chưa trừ tiền" / "đang xử lý, đừng bấm lại").

24. **Lỗi form chỉ báo chung chung "Có lỗi xảy ra"** — submit form đăng ký thất bại, chỉ hiện banner đỏ chung chung, không chỉ trường nào sai. Ví dụ: user nhập sai định dạng CMND nhưng không biết trường nào, phải dò từng ô. Cần: đánh dấu đỏ từng trường lỗi + thông điệp cụ thể ngay dưới trường + tự cuộn tới lỗi đầu tiên.

25. **Lỗi 404 hiện trang mặc định khô khan** — vào link sản phẩm đã gỡ chỉ thấy "404 Not Found" chữ đen trên nền trắng. Ví dụ: user bấm link quảng cáo cũ từ Facebook ra trang 404 cụt lủn, thoát luôn. Cần: trang 404 thân thiện + gợi ý sản phẩm tương tự / link về trang chủ + ô tìm kiếm.

26. **Tải ảnh thất bại hiện ô vỡ không có thay thế** — ảnh sản phẩm lỗi hiện biểu tượng ảnh vỡ xấu xí, không có ảnh dự phòng. Ví dụ: trang flash sale 10 sản phẩm thì 3 ô hiện ảnh vỡ, user mất niềm tin. Cần: ảnh placeholder theo danh mục + tự thử tải lại + alt text mô tả để user vẫn hiểu nội dung.

27. **Không báo tiến trình khi tải file lớn** — tải lên video 500MB chỉ thấy nút quay, không biết đã được bao nhiêu phần trăm, có nên chờ không. Ví dụ: user tải video lên drive, đợi 5 phút không biết tiến triển, tắt tab giữa chừng. Cần: thanh tiến trình % + tốc độ + thời gian còn lại + cho tạm dừng/tiếp tục.

28. **Hết phiên đăng nhập đá ra không báo trước** — đang điền form dài thì hết session, bấm submit bị đá về trang đăng nhập, mất hết dữ liệu đã nhập. Ví dụ: nhân viên nhập báo cáo 20 phút, bấm lưu thì bị logout, phải làm lại từ đầu. Cần: cảnh báo trước khi hết phiên ("còn 5 phút") + cho gia hạn 1 chạm + tự lưu nháp.

29. **Lỗi không phân biệt lỗi user và lỗi hệ thống** — nhập sai mã giảm giá và sập server đều hiện chung một thông báo "Lỗi, vui lòng thử lại". Ví dụ: user nhập mã hết hạn, thử lại 5 lần vẫn lỗi vì tưởng lỗi mạng. Cần: lỗi do user → hướng dẫn sửa cụ thể ("mã đã hết hạn ngày..."); lỗi hệ thống → xin lỗi + mã lỗi để liên hệ hỗ trợ.

30. **Thao tác dài không cho huỷ giữa chừng** — đang đồng bộ 1.000 danh bạ lên cloud thì không có nút huỷ, muốn dừng phải tắt app. Ví dụ: user bấm nhầm "đồng bộ toàn bộ" rồi đứng nhìn 10 phút không dừng được. Cần: nút huỷ rõ ràng + xác nhận trạng thái khi huỷ ("đã đồng bộ 300/1000, dừng tại đây?").

---

## 5.4. So sánh & lọc — Sort/filter/search (31–40)

31. **Danh sách dài không có sort/filter** — trang 2.000 sản phẩm chỉ có cuộn vô tận, không sắp xếp theo giá, không lọc theo thương hiệu. Ví dụ: user muốn tìm laptop dưới 15 triệu phải lật từng trang. Cần: tối thiểu sort (giá tăng/giảm, mới nhất, bán chạy) + filter theo thuộc tính chính của danh mục.

32. **Filter xong không hiện số kết quả** — chọn lọc "giá dưới 500k + 4 sao trở lên" mà không biết còn bao nhiêu sản phẩm, phải cuộn mới biết. Ví dụ: user lọc xong tưởng còn nhiều, cuộn 2 cái đã hết. Cần: hiện số lượng kết quả ngay ("Tìm thấy 23 sản phẩm") trước/dưới bộ lọc.

33. **Không lưu được bộ lọc hay dùng** — mỗi lần vào trang vé máy bay lại phải chọn lại "bay thẳng + hành lý 20kg + giờ bay sáng". Ví dụ: user đặt vé công tác hàng tuần, lần nào cũng set lại 5 điều kiện. Cần: cho lưu bộ lọc thành preset có tên ("Vé công tác") + áp dụng 1 chạm.

34. **Không có tìm kiếm trong danh sách chọn dài** — dropdown chọn tỉnh/thành 63 mục bắt cuộn tay, không gõ để tìm. Ví dụ: user chọn "Bà Rịa - Vũng Tàu" phải cuộn qua 40 tỉnh. Cần: ô tìm kiếm trong mọi danh sách chọn trên 10 mục.

35. **So sánh sản phẩm không có bảng so sánh** — muốn so 3 điện thoại phải mở 3 tab qua lại ghi nhớ thông số. Ví dụ: user so sánh pin/camera/giá của 3 máy, cứ phải chuyển tab liên tục. Cần: chọn tối đa 3-4 sản phẩm → bảng so sánh cạnh nhau, highlight điểm khác biệt.

36. **Filter nhiều điều kiện không cho xoá từng cái** — đã chọn 5 bộ lọc mà muốn bỏ 1 cái phải "xoá tất cả" rồi chọn lại 4 cái. Ví dụ: user lọc tour (Đà Lạt + 3 ngày + dưới 3 triệu + 4 sao + khởi hành cuối tuần), muốn bỏ điều kiện giá phải làm lại từ đầu. Cần: chip hiển thị từng điều kiện đang áp dụng, bấm X để bỏ từng cái.

37. **Không sắp xếp theo mức độ liên quan khi tìm kiếm** — tìm "giày chạy bộ" trả kết quả theo thứ tự ngẫu nhiên, giày đá bóng lẫn vào. Ví dụ: 3 kết quả đầu là mũ, tất, quần — giày cần tìm ở trang 2. Cần: sắp xếp mặc định theo độ liên quan + cho đổi sang giá/bán chạy/đánh giá.

38. **Phân trang không hiện tổng số trang** — danh sách chỉ có nút "Tiếp" mà không biết còn bao nhiêu trang nữa. Ví dụ: user tìm tài liệu, bấm "Tiếp" 15 lần vẫn chưa hết, không biết khi nào xong. Cần: hiện "Trang 3/27" hoặc chuyển sang tải thêm (load more) có đếm số lượng.

39. **Không lọc được theo trạng thái công việc** — bảng 500 task trộn lẫn "chưa làm / đang làm / xong / quá hạn", không lọc riêng việc quá hạn. Ví dụ: quản lý muốn xem task trễ của team phải dò mắt từng dòng. Cần: filter theo trạng thái + badge đếm từng trạng thái ("Quá hạn: 12").

40. **Tìm kiếm không gợi ý khi gõ sai chính tả** — gõ "dien thoai sam sung" (không dấu, sai) ra 0 kết quả, không gợi ý "điện thoại Samsung". Ví dụ: user lớn tuổi gõ không dấu, tưởng shop không bán. Cần: tự sửa lỗi chính tả + chuẩn hoá không dấu + gợi ý "ý bạn là...".

---

## 5.5. Bối cảnh & định hướng — Context & orientation (41–50)

41. **Trang sâu không có breadcrumb** — từ trang chủ bấm 4 cấp vào chi tiết tour, không có đường dẫn quay lại từng cấp. Ví dụ: user đang xem tour Phú Quốc, muốn quay lại danh sách tour miền Nam phải bấm back 3 lần. Cần: breadcrumb đầy đủ (Trang chủ / Tour / Miền Nam / Phú Quốc) ở mọi trang sâu hơn 2 cấp.

42. **Menu không highlight vị trí hiện tại** — sidebar admin 20 mục nhưng không mục nào sáng lên khi đang ở trang đó. Ví dụ: user mở 5 tab báo cáo, nhìn sidebar không biết tab nào đang ở mục nào. Cần: highlight + mở rộng đúng nhánh menu của trang hiện tại.

43. **Modal nhiều bước không nói đang ở bước mấy** — form đặt vé 4 bước trong modal mà không hiện "Bước 2/4", user không biết còn bao nhiêu. Ví dụ: user điền tới bước 3 tưởng xong, hoá ra còn bước thanh toán. Cần: chỉ báo bước hiện tại/tổng số bước + tên bước + cho quay lại bước trước.

44. **Không có tiêu đề trang rõ ràng** — vào trang quản lý mà chỉ thấy bảng số liệu, không biết đây là "Báo cáo doanh thu tháng 10" hay "tồn kho". Ví dụ: user mở link từ đồng nghiệp gửi, nhìn bảng không biết đang xem báo cáo gì. Cần: tiêu đề trang + mô tả ngắn + khoảng thời gian/kỳ báo cáo (nếu có).

45. **Tab trình duyệt không đổi theo nội dung** — mở 10 tab sản phẩm, tab nào cũng hiện tên shop "ABC Store", không biết tab nào là sản phẩm nào. Ví dụ: user so sánh 5 sản phẩm qua tab, phải bấm từng tab mới biết. Cần: title tab = tên sản phẩm/trang hiện tại (+ số lượng chưa đọc nếu là inbox).

46. **Không có sơ đồ tổng quan quy trình** — quy trình hoàn thuế 7 bước rải rác 7 trang khác nhau, không có sơ đồ tổng quan. Ví dụ: user làm tới bước 4 không biết còn mấy bước và bước tiếp là gì. Cần: sơ đồ quy trình tổng quan ngay trang đầu, đánh dấu bước hiện tại.

47. **Nút back của app không về đúng chỗ** — đang xem ảnh thứ 5 trong album sản phẩm, bấm back thì văng về trang chủ thay vì về trang sản phẩm. Ví dụ: user xem ảnh xong muốn đọc tiếp mô tả, bấm back lại mất luôn trang sản phẩm. Cần: back phải về đúng màn hình trước đó trong luồng (album → chi tiết sản phẩm).

48. **Không phân biệt môi trường dev/staging/production** — giao diện admin staging giống hệt production, nhân viên tưởng đang ở production mà thao tác nhầm dữ liệu thật. Ví dụ: kế toán xoá nhầm đơn thật vì tưởng đang ở môi trường test. Cần: banner/nhãn môi trường rõ ràng (màu sắc + chữ "STAGING") trên mọi trang không phải production.

49. **Deep link mở ra trang chung chung** — bấm link "xem đơn hàng #12345" từ email, app mở ra trang chủ thay vì đúng đơn hàng. Ví dụ: user nhận email "đơn của bạn đang giao", bấm vào lại phải tự tìm đơn. Cần: deep link dẫn đúng tới màn hình/mục liên quan, đăng nhập xong tự chuyển tiếp.

50. **Onboarding nhiều bước không cho biết tổng số bước** — app ngân hàng bắt xác thực 5 bước (giấy tờ, khuôn mặt, OTP, chữ ký, câu hỏi bảo mật) mà không nói tổng cộng mấy bước. Ví dụ: user tới bước 4 tưởng xong, thấy còn bước 5 thì bỏ cuộc. Cần: checklist các bước onboarding ngay từ đầu, tick dần từng bước đã xong.

---

## 5.6. Trợ giúp theo ngữ cảnh — Contextual help (51–60)

51. **Icon khó hiểu không có tooltip** — toolbar có icon hình phễu, bánh răng, 3 chấm mà không có tooltip, user không dám bấm. Ví dụ: user lớn tuổi nhìn icon "phễu" không biết đó là lọc, bỏ qua luôn tính năng. Cần: tooltip hiện khi hover/giữ (mobile: bấm giữ) cho mọi icon không mang nghĩa hiển nhiên.

52. **Placeholder biến mất khi gõ khiến user quên yêu cầu** — ô "CMND/CCCD" chỉ có placeholder "VD: 001234567890" mờ bên trong, gõ vào là mất, user quên mất cần đủ 12 số. Ví dụ: user nhập 9 số rồi submit mới biết thiếu. Cần: label cố định phía trên + ví dụ định dạng nằm ngoài ô nhập (không mất khi gõ).

53. **Không có ví dụ định dạng nhập liệu** — ô nhập ngày sinh không nói rõ định dạng dd/mm/yyyy hay mm/dd/yyyy. Ví dụ: user nhập 05/06/1990, hệ thống hiểu thành 6/5 hay 5/6 không ai biết. Cần: ví dụ định dạng ngay dưới ô nhập + tự định dạng khi gõ (mask input).

54. **Thuật ngữ chuyên ngành không có giải thích** — form bảo hiểm dùng từ "miễn thường", "đồng chi trả" mà không giải thích, user không hiểu để điền. Ví dụ: user mua bảo hiểm xe, thấy "mức miễn thường 2 triệu" không biết nghĩa là gì. Cần: icon "?" cạnh thuật ngữ, bấm hiện giải thích bằng tiếng phổ thông + ví dụ số.

55. **Không có hướng dẫn khi dùng tính năng phức tạp lần đầu** — lần đầu mở công cụ cắt video với 30 nút chức năng, không có tour hướng dẫn, user đóng luôn. Ví dụ: chủ shop mở trình chỉnh sửa ảnh sản phẩm, thấy đầy nút lạ, bỏ không dùng. Cần: coach marks / tour ngắn 3-4 bước cho tính năng phức tạp ở lần dùng đầu.

56. **Lỗi nhập liệu không gợi ý cách sửa** — nhập số điện thoại thiếu số 0 ở đầu, chỉ báo "Số điện thoại không hợp lệ" mà không nói thiếu gì. Ví dụ: user nhập 912345678, không biết phải thêm 0 thành 0912345678. Cần: thông báo lỗi kèm gợi ý sửa cụ thể ("số điện thoại Việt Nam bắt đầu bằng 0 và đủ 10 số").

57. **Không có trợ giúp theo ngữ cảnh ở bước khó** — form khai thuế tới mục "khấu trừ gia cảnh" không có nút trợ giúp, user phải google riêng. Ví dụ: người khai thuế lần đầu không biết con 18 tuổi còn được tính người phụ thuộc không. Cần: link/hộp trợ giúp ngay tại trường khó, nội dung liên quan đúng trường đó.

58. **Không cảnh báo trước hành động có hệ quả** — nút "Huỷ đơn" bấm là huỷ luôn, không nói huỷ rồi có được đặt lại giá cũ không. Ví dụ: user huỷ đơn flash sale rồi mới biết giá đã về giá gốc, tiếc. Cần: dialog xác nhận nêu rõ hệ quả ("huỷ đơn này sẽ mất giá flash sale, bạn chắc chứ?").

59. **Không có câu hỏi thường gặp đúng chỗ** — trang thanh toán không có mục FAQ, user thắc mắc "có được trả góp không" phải thoát ra tìm. Ví dụ: user đang thanh toán đơn 20 triệu, muốn biết có trả góp 0% không mà không thấy chỗ hỏi. Cần: FAQ thu gọn ngay tại trang thanh toán với 3-5 câu hỏi phổ biến nhất của bước đó.

60. **Không có ví dụ nội dung mẫu** — ô "Mô tả sản phẩm" để trống trơn, người bán mới không biết viết gì, viết 1 dòng cụt lủn. Ví dụ: shop mới đăng áo thun chỉ ghi "áo đẹp", không ai mua. Cần: nút "xem ví dụ mẫu" hiện mô tả chuẩn + gợi ý các ý cần có (chất liệu, size, cách giặt).

---

## 5.7. Phản hồi hành động — Action feedback (61–70)

61. **Bấm nút không có phản hồi** — bấm "Đặt hàng" không thấy nút đổi trạng thái, user bấm thêm 3 lần vì tưởng chưa nhận. Ví dụ: mạng chậm, user bấm đặt hàng 4 lần, hệ thống tạo 4 đơn trùng. Cần: ngay khi bấm → nút chuyển trạng thái loading/disabled + chặn bấm đúp.

62. **Xoá không có xác nhận** — bấm icon thùng rác là mất luôn album 200 ảnh, không hỏi lại. Ví dụ: user định bấm sửa mà bấm nhầm xoá, mất hết ảnh chuyến đi. Cần: dialog xác nhận với tên mục sắp xoá ("Xoá album 'Đà Lạt 2026'?") + nút hoàn tác trong vài giây sau khi xoá.

63. **Thao tác thành công không có thông báo** — đổi mật khẩu xong trang đứng im, user không biết đã đổi thành công hay chưa. Ví dụ: user đổi mật khẩu rồi đăng nhập lại bằng mật khẩu cũ vì tưởng chưa đổi. Cần: thông báo thành công rõ ràng (toast/banner) + ghi nhận thời gian thay đổi.

64. **Không báo đã lưu nháp tự động** — soạn bài đăng dài trong 30 phút, không biết hệ thống có tự lưu không, tắt tab trong lo sợ. Ví dụ: user viết bài review 1.000 chữ, sợ mất nên copy ra notepad. Cần: chỉ báo "Đã tự lưu lúc 14:32" + cho khôi phục bản nháp khi quay lại.

65. **Tải lên xong không hiện kết quả** — tải 5 ảnh sản phẩm lên, không thấy thumbnail, không biết đã lên đủ chưa. Ví dụ: chủ shop tải 5 ảnh, thấy im lặng, tải lại lần nữa thành 10 ảnh trùng. Cần: hiện thumbnail từng ảnh ngay khi tải xong + đếm "5/5 ảnh đã tải" + cho xoá từng ảnh.

66. **Không có phản hồi khi copy** — bấm nút copy mã đơn hàng, không có gì xảy ra, user không biết đã copy chưa. Ví dụ: user bấm copy mã vận đơn 3 lần vì không thấy phản hồi, dán ra 3 lần. Cần: đổi nút thành "Đã sao chép ✓" trong 2 giây.

67. **Gửi form không báo đang xử lý** — bấm "Gửi đăng ký" rồi trang im lặng 8 giây (đang gọi API), user tưởng treo nên tải lại trang. Ví dụ: user đăng ký khoá học, thấy im lặng bấm F5, thành ra gửi 2 lần. Cần: trạng thái "Đang gửi..." + progress + chặn tương tác gây gửi trùng.

68. **Thao tác hàng loạt không báo tiến độ từng mục** — xoá 100 email cùng lúc, chỉ thấy spinner, không biết xoá được bao nhiêu, lỗi cái nào. Ví dụ: user xoá 100 mail rác, đợi xong mới biết 3 cái lỗi không xoá được. Cần: đếm tiến độ ("đang xoá 45/100") + báo cáo cuối ("xoá thành công 97, lỗi 3") + cho thử lại mục lỗi.

69. **Đăng xuất không xác nhận đã thoát hẳn** — bấm đăng xuất trên máy tính công cộng, không có xác nhận đã đăng xuất hết phiên chưa. Ví dụ: user đăng xuất ở quán net mà không chắc tài khoản đã thoát thật. Cần: thông báo "Đã đăng xuất khỏi thiết bị này" + tuỳ chọn "đăng xuất mọi thiết bị".

70. **Thay đổi cài đặt không cho xem trước** — đổi theme/giao diện là áp dụng luôn, không thích thì phải mò đổi lại. Ví dụ: user đổi font chữ app đọc báo, xong thấy khó đọc, phải vào lại 3 màn hình để đổi về. Cần: xem trước thay đổi trước khi áp dụng + nút "khôi phục mặc định".

---

## 5.8. Cá nhân hoá & ghi nhớ — Personalization & memory (71–80)

71. **Không nhớ bộ lọc giữa các lần vào** — hôm qua lọc "khách sạn Đà Lạt 4 sao", hôm nay vào lại phải lọc từ đầu. Ví dụ: user so sánh khách sạn 3 ngày liên tiếp, mỗi ngày set lại 6 điều kiện lọc. Cần: tự nhớ bộ lọc gần nhất theo danh mục + nút "dùng lại tìm kiếm trước".

72. **Form bắt nhập lại thông tin đã có** — đặt vé lần 2 vẫn bắt nhập lại họ tên, SĐT, CMND dù tài khoản đã lưu. Ví dụ: khách quen đặt tour lần thứ 5 vẫn phải gõ lại CMND 12 số. Cần: tự điền thông tin từ hồ sơ + cho sửa nếu đổi.

73. **Không nhớ địa chỉ giao hàng đã dùng** — mỗi đơn đều bắt nhập lại địa chỉ dù đã giao 10 lần về cùng một nhà. Ví dụ: user đặt đồ ăn mỗi tối, lần nào cũng gõ lại địa chỉ dài. Cần: sổ địa chỉ (nhà, công ty) + chọn 1 chạm + đặt mặc định.

74. **Không gợi ý theo lịch sử xem** — user xem 20 sản phẩm máy ảnh mà trang chủ vẫn hiện quảng cáo chung chung. Ví dụ: user đang tìm máy ảnh, trang chủ lại gợi ý nồi cơm điện. Cần: mục "dựa trên lịch sử xem" + gợi ý danh mục liên quan.

75. **Không nhớ phương thức thanh toán ưa thích** — lần nào thanh toán cũng phải chọn lại ví điện tử dù 10 lần trước đều dùng cùng một ví. Ví dụ: user thanh toán 20 đơn, lần nào cũng bấm chọn lại MoMo. Cần: nhớ phương thức dùng gần nhất + đặt mặc định + đổi nhanh.

76. **Không nhớ ngôn ngữ/đơn vị đã chọn** — đã chọn tiếng Việt + tiền VND mà lần sau vào lại về tiếng Anh + USD. Ví dụ: user Việt Nam xem giá tour, lần nào cũng phải đổi lại VND. Cần: lưu tuỳ chọn ngôn ngữ/đơn vị vào tài khoản hoặc thiết bị.

77. **Giỏ hàng không đồng bộ giữa các thiết bị** — thêm 5 món vào giỏ trên điện thoại, mở máy tính thì giỏ trống. Ví dụ: user chọn đồ trên điện thoại lúc đi đường, về nhà mở laptop đặt thì phải chọn lại. Cần: đồng bộ giỏ hàng theo tài khoản real-time giữa các thiết bị.

78. **Không nhắc việc đang làm dở** — điền form đăng ký được nửa thì thoát, hôm sau vào không ai nhắc còn form dở. Ví dụ: user khai hồ sơ vay vốn dở 70%, quên luôn, hồ sơ treo. Cần: nhắc "bạn còn hồ sơ đang làm dở" + nút tiếp tục + tự lưu nháp.

79. **Không cá nhân hoá theo vai trò** — kế toán và nhân viên kho thấy cùng một dashboard với cùng 20 menu dù nhu cầu khác nhau. Ví dụ: nhân viên kho phải lướt qua cả báo cáo tài chính mới tới được mục nhập kho. Cần: giao diện/menu theo vai trò + cho user tự sắp xếp mục hay dùng.

80. **Chatbot hỏi lại thông tin đã cho** — user vừa nói "tôi ở Đà Nẵng" mà chatbot 2 câu sau lại hỏi "bạn ở tỉnh nào?". Ví dụ: khách đặt tour đã cho ngày đi, chatbot cuối lại hỏi lại ngày đi lần nữa. Cần: chatbot ghi nhớ ngữ cảnh hội thoại + tóm tắt thông tin đã thu thập trước khi hỏi tiếp.

---

*Hết Phần 5 — 80 lỗi về điều kiện để trình bày tốt hơn. File: `~/workspace/instruction-draft/part5-dieu-kien.md`.*
