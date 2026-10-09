# BA — Mẫu kế hoạch thông tin trước thiết kế giao diện

Áp dụng khi thêm hoặc thay đổi nội dung, tác vụ hay cách trình bày trên giao diện. BA chủ trì xác định nhu cầu và giá trị thông tin; FE, Data và QC xác nhận phần chuyên môn liên quan. Thay đổi nhỏ dẫn chiếu kế hoạch còn hiệu lực và bổ sung phần bị ảnh hưởng, không cần lập lại toàn bộ.

Tài liệu này là hướng dẫn và mẫu chuẩn. **Bản điền của dự án nằm trong đặc tả hoặc `roundXX.md` hiện hành tại `docs/plan/BAData/`**, cùng phiên bản BAData; các Agent dẫn chiếu cùng bản. Không lưu một kế hoạch dự án cạnh tranh trong thư mục skills. Cổng và quyền thực thi theo [chu trình xây dựng](../../../../framework/CHU-TRINH-XAY-DUNG.html).

## Từ input đến quyết định thông tin

1. Ghi input, nguồn và phiên bản: yêu cầu trực tiếp, tài liệu nghiệp vụ, dữ liệu sản phẩm hoặc quan sát thực tế. Tách lời người yêu cầu khỏi suy luận của Agent; ghi giới hạn của nguồn. Danh sách tính năng là đầu vào để phân tích, chưa giải thích đầy đủ nhu cầu.
2. Xác định ai dùng, trong bối cảnh nào, đang làm tác vụ gì và cần trả lời câu hỏi hoặc ra quyết định nào. Gắn `NEED-ID` với input/nguồn và `REQ-ID` hiện có; nhu cầu chưa chốt giữ trạng thái đề xuất, không tự tạo yêu cầu mới.
3. Khảo sát thông tin **có thể cần** theo luồng chính, ngoại lệ, điều kiện xuất hiện và phụ thuộc. Xét những gì người dùng cần biết trước, trong và sau tác vụ, gồm dữ liệu thiếu/cũ hoặc kết quả chưa xác nhận khi có liên quan. Ghi các phương án có ảnh hưởng tới quyết định; không biến mọi ý tưởng thành nội dung phải hiển thị.
4. Với từng `INFO-ID`, chỉ rõ giá trị và hậu quả nếu thiếu; đánh giá mức cần và độ chắc trên hai trục độc lập. Chọn giữ, loại hoặc hoãn với lý do, người chốt và điều kiện xem lại. Thiếu căn cứ chưa đồng nghĩa với non-goal.
5. Chốt ý nghĩa/phạm vi dữ liệu rồi đề xuất vị trí, thứ bậc và hình thức phù hợp tác vụ. FE khảo sát component/token của Design System đang dùng trước khi đề xuất mới; lựa chọn media phải có lý do về hiểu, so sánh hoặc thao tác.
6. BA, FE, Data và QC xác nhận phần áp dụng trước G1: quyết định thông tin đã chốt, acceptance có thể kiểm chứng, uncertainty có owner và cách xác minh. Chỉ triển khai phần đã sẵn sàng; thiếu thông tin thiết yếu chặn phần phụ thuộc và tiếp tục việc độc lập. Dùng thẩm quyền đã giao, không yêu cầu người dùng duyệt lại mặc định.

## Hai trục đánh giá độc lập

| Trục | Mức | Cách dùng |
|---|---|---|
| Mức cần cho tác vụ | **Bắt buộc** | Thiếu thông tin thì không thể hoàn thành tác vụ hoặc quyết định đúng trong tình huống đã nêu. |
| Mức cần cho tác vụ | **Có điều kiện** | Cần khi một vai trò, trạng thái, ngoại lệ hoặc ngưỡng cụ thể xuất hiện; phải ghi điều kiện. |
| Mức cần cho tác vụ | **Hữu ích** | Giúp hiểu hoặc thao tác nhanh hơn nhưng tác vụ vẫn hoàn thành khi thiếu; cân nhắc chi phí và mật độ giao diện. |
| Độ chắc của nhận định | **Có căn cứ** | Có nguồn phù hợp hỗ trợ nhận định; dẫn nguồn/phiên bản và giới hạn. Yêu cầu của người giao chưa tự chứng minh hành vi của người dùng cuối. |
| Độ chắc của nhận định | **Suy luận** | Có cơ sở suy ra từ nguồn hoặc nghiệp vụ; ghi lập luận và cách kiểm chứng. |
| Độ chắc của nhận định | **Giả thuyết** | Chưa đủ căn cứ; ghi owner, phương pháp và thời điểm/điều kiện xác minh. Không tự chuyển thành requirement. |

Một nội dung có thể được đánh giá là bắt buộc cho tác vụ nhưng nhận định đó còn là giả thuyết. Đánh giá mức cần không thay thế việc chốt phạm vi hay kiểm chứng độ chắc. Quyết định giữ một giả thuyết ở bước khảo sát chưa cấp phép triển khai; nếu quyết định thử nghiệm trong phạm vi đã giao, ghi rõ giả định, giới hạn và cách đánh giá kết quả.

## Bảng kế hoạch thông tin

Điền các bảng liên kết dưới đây trong BAData; chỉ dùng trường áp dụng, ghi lý do khi không áp dụng. Có thể đổi cách trình bày để phù hợp dự án nhưng phải giữ truy vết và các quyết định. Các ô mẫu chưa điền không phải bằng chứng đã phân tích hoặc nghiệm thu.

**Đầu vào và phiên bản kế hoạch:** `CYCLE-ID`, phạm vi thay đổi, phiên bản BAData, nguồn/input và phiên bản hoặc ngày thu thập, owner BA, quyết định/thẩm quyền đã có, phần cần chốt thêm. Dẫn chiếu metadata đã có thay vì chép lại.

### A. Nhu cầu và tác vụ

| NEED-ID / REQ-ID liên quan | Input, nguồn và phiên bản | Vai trò và bối cảnh | Tác vụ / câu hỏi người dùng | Mục tiêu / quyết định cần hỗ trợ | Nhánh, điều kiện và phụ thuộc |
|---|---|---|---|---|---|
| _(mã; REQ đã chốt hoặc đề xuất)_ | _(dẫn chứng; phân biệt input với suy luận)_ | _(ai; lúc nào; ràng buộc thực tế)_ | _(cần biết/làm gì)_ | _(kết quả có thể quan sát)_ | _(luồng chính; ngoại lệ; điều kiện; dữ liệu/quyết định phụ thuộc)_ |

### B. Giá trị và quyết định nội dung

| INFO-ID → NEED-ID | Nội dung, giá trị và hậu quả nếu thiếu | Nhánh / điều kiện xuất hiện | Mức cần | Độ chắc và căn cứ / cách xác minh | Giữ / loại / hoãn, lý do và người chốt |
|---|---|---|---|---|---|
| _(mã thông tin → mã nhu cầu)_ | _(thông tin gì; giúp quyết định nào; thiếu sẽ xảy ra gì)_ | _(khi nào cần; phụ thuộc nếu có)_ | _(bắt buộc / có điều kiện / hữu ích)_ | _(có căn cứ / suy luận / giả thuyết; nguồn hoặc owner + phương pháp + thời điểm xác minh)_ | _(quyết định; lý do; owner; trạng thái chốt; điều kiện xem lại)_ |

Thông tin bị loại hoặc hoãn vẫn giữ mã và lý do nếu có ảnh hưởng tới phạm vi/quyết định. Với thông tin giữ lại, điền bảng C; với thông tin loại/hoãn, ghi điều kiện quay lại đánh giá hoặc blocker tương ứng. Không dùng “không rõ” làm lý do duy nhất để loại.

### C. Dữ liệu, trình bày và kiểm chứng

| INFO-ID | Phạm vi và định nghĩa dữ liệu | Vị trí, thứ bậc, hình thức và lý do | Component / token SSOT | Acceptance và evidence | Owner / reviewer phần áp dụng |
|---|---|---|---|---|---|
| _(mã được giữ ở bảng B)_ | _(nguồn; đơn vị; bộ lọc/kỳ; cách tính; độ mới; trạng thái thiếu/cũ)_ | _(màn hình/bước; chính/phụ; text/bảng/biểu đồ/ảnh/map/video/audio…; lý do phục vụ tác vụ)_ | _(tham chiếu component/token và phiên bản; reuse hoặc lý do cần bổ sung)_ | _(tình huống, kết quả/ngưỡng; TEST-ID; bằng chứng cần thu hoặc link bằng chứng đã có)_ | _(người thực thi; BA/FE/Data/QC xác nhận phần liên quan; trạng thái)_ |

Nguồn chưa có hoặc chưa đủ tin cậy phải ghi rõ trạng thái thiếu/chưa xác minh và owner/cách bổ sung; không thay bằng số 0 hoặc nội dung giả để lấp giao diện.

**Khi có KPI, thống kê hoặc xếp hạng:** chốt đối tượng được đếm, trạng thái bao gồm/loại trừ, event/ngày làm mốc, kỳ và múi giờ, công thức/đơn vị, tổng thể dữ liệu và giới hạn lấy dữ liệu. Nếu so sánh hoặc có tỷ lệ, chốt kỳ so sánh và mẫu số; phân biệt 0 với thiếu/chưa đo được. Top 5/10 phải có tiêu chí, phạm vi, lý do chọn số lượng và cách xem phần còn lại khi cần; chỉ dùng xếp hạng khi hỗ trợ quyết định đã nêu. Ghi định nghĩa tại contract dữ liệu/metric hiện hành rồi dẫn chiếu, không tạo định nghĩa thứ hai trong bảng.

**Khi chọn hình thức:** text cho nội dung cần đọc chính xác; bảng để so sánh thuộc tính; biểu đồ khi quan hệ/xu hướng giúp ra quyết định; ảnh, map, video hoặc audio khi giúp nhận biết, định vị hoặc hiểu điều khó diễn đạt bằng text. Đây là gợi ý lựa chọn theo tác vụ, không phải danh sách media bắt buộc. Thông tin thiết yếu phải còn truy cập được khi media không tải hoặc người dùng không sử dụng được hình thức đó; FE/QC chốt fallback phù hợp.

**Acceptance về giá trị sử dụng:** từ tình huống thực tế hoặc fixture có ghi nguồn/giả định, kiểm tra người dùng có thể tìm thông tin cần thiết, hiểu đúng và hoàn thành quyết định/thao tác. QC kiểm chứng cùng định nghĩa dữ liệu, trạng thái và bằng chứng giao diện. Screenshot không tự chứng minh người dùng hiểu đúng; kiểm tra trên fixture không được ghi là nghiên cứu người dùng thật.

## Bàn giao tại G1 cho phần có giao diện

- ☐ Not done — Input/nguồn nối tới NEED-ID và INFO-ID; đã khảo sát nhánh liên quan và ghi lý do giữ/loại/hoãn.
- ☐ Not done — BA xác nhận nhu cầu, giá trị, mức cần và phạm vi chốt; nhận định còn bất định có nguồn hoặc owner/cách xác minh.
- ☐ Not done — Data xác nhận định nghĩa/phạm vi và khả năng cung cấp dữ liệu khi áp dụng; FE xác nhận thứ bậc, hình thức, điều kiện hiển thị và reuse SSOT.
- ☐ Not done — QC xác nhận acceptance/test/evidence cho tác vụ và thông tin thiết yếu. Ghi rõ bằng chứng đã có và kiểm tra dự kiến, không đánh dấu PASS cho việc chưa chạy.
- ☐ Not done — Quyết định thiết yếu và phụ thuộc đã chốt cho phần triển khai; blocker chỉ rõ phần bị chặn. Phần không áp dụng có lý do; owner/reviewer và phiên bản được ghi tại BAData.

## Ví dụ minh họa — giả định điều hành tour

**Đây là ví dụ giả định để hiểu cách điền, không phải đặc tả hay kết quả nghiên cứu của dự án nào.** Giả sử người điều hành cần chuẩn bị lịch khởi hành trong 24 giờ tới (`NEED-EX-01`); vai trò, cửa sổ thời gian và nghiệp vụ phân công cần được xác minh khi áp dụng. Các dòng dưới chỉ minh họa bảng B; định nghĩa dữ liệu, hình thức và acceptance phải chốt ở bảng C trước triển khai.

| INFO-ID → NEED-ID | Nội dung, giá trị và hậu quả nếu thiếu | Nhánh / điều kiện xuất hiện | Mức cần | Độ chắc và căn cứ / cách xác minh | Giữ / loại / hoãn, lý do và người chốt |
|---|---|---|---|---|---|
| INFO-EX-01 → NEED-EX-01 | Giờ khởi hành, điểm đón, số khách của lịch đã xác nhận; giúp chuẩn bị phục vụ, thiếu có thể đón sai hoặc bố trí sai sức chứa. | Luồng chuẩn bị khởi hành; phụ thuộc nguồn lịch. | Bắt buộc theo tác vụ giả định. | Suy luận từ tình huống; BA kiểm tra với quy trình điều hành thực tế trước chốt. | Đề xuất giữ; BA chốt sau xác minh; FE/Data/QC xác nhận phần áp dụng. |
| INFO-EX-02 → NEED-EX-01 | Lịch còn thiếu nguồn lực theo quy tắc phân công; giúp biết việc phải xử lý. | Có lịch thỏa điều kiện thiếu nguồn lực; phụ thuộc quy tắc BAData. | Có điều kiện. | Giả thuyết về điều kiện đủ nguồn lực; BA/Data xác minh quy tắc và dữ liệu trước triển khai. | Hoãn phần cảnh báo phụ thuộc quy tắc; tiếp tục phần lịch đã đủ định nghĩa. |
| INFO-EX-03 → NEED-EX-01 | Video giới thiệu điểm đến; có thể giúp hiểu trải nghiệm nhưng chưa chứng minh hỗ trợ chuẩn bị đón khách. | Phương án nội dung phụ. | Hữu ích, cần kiểm chứng giá trị. | Giả thuyết; BA đối chiếu tác vụ và phản hồi thực tế nếu phạm vi yêu cầu. | Đề xuất loại khỏi màn chuẩn bị do chưa giúp quyết định đã nêu; xem lại nếu có nhu cầu đào tạo được chốt. |
