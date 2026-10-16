# Kỹ năng FE — Async States (trạng thái bất đồng bộ)

> **Vấn đề gốc (distill từ ChatGPT 2026-10-16):** đây là standard **tốn kém nhất khi thiếu**. Một trang có thể đạt chuẩn token (A) và căn chỉnh (B) nhưng vẫn **không dùng được** khi request fail, race, hoặc trả dữ liệu cũ — dashboard đẹp với mock data nhưng vỡ khi loading/error thật.
> **Nguyên tắc:** Mọi vùng dữ liệu bất đồng bộ phải thiết kế đủ 8 trạng thái. Không có trạng thái nào là "tính sau".

---

## 1. Tám trạng thái bắt buộc

| # | Trạng thái | Yêu cầu |
|---|---|---|
| 1 | Initial loading | Skeleton **khớp hình học** nội dung thật (anti-pattern: skeleton 40px thay bằng chart 400px → CLS) |
| 2 | Empty | Giải thích + hành động tiếp theo (không phải trang trắng) |
| 3 | Ready | Nội dung đầy đủ |
| 4 | Error | Thông báo **actionable** + nút retry |
| 5 | Partial data | Hiển thị phần có được, đánh dấu phần thiếu |
| 6 | Refreshing | Giữ nội dung cũ trong khi refresh, không chớp trắng |
| 7 | Offline | Trạng thái offline hiển thị rõ nơi cần thiết |
| 8 | Reconnecting | Đang kết nối lại, dữ liệu có thể cũ — nói rõ |

Test ở 320 / 768 / 1440px **và** container hẹp/rộng. Anti-pattern: test responsive bằng mock data, vỡ khi loading/error thật.

## 2. Race condition — response cũ không được ghi đè response mới

User gõ `q=a` (600ms) rồi `q=alex` (120ms); nếu response cũ về sau mà ghi đè thì UI hiển thị kết quả sai:

```js
let activeController = null;
let requestVersion = 0;
async function searchCustomers(query) {
  activeController?.abort();
  const version = ++requestVersion;
  activeController = new AbortController();
  const result = await fetch(`/api/customers?q=${query}`, { signal: activeController.signal });
  if (version !== requestVersion) return; // stale → bỏ
  render(result);
}
```

Lưu ý: abort chỉ hủy phía client — server có thể đã xử lý xong; cancellation không undo được side effect.

## 3. Mutation — chính sách đồng bộ rõ ràng

Với mỗi mutation ghi rõ:

| Mục | Ví dụ |
|---|---|
| Operation | Xóa đơn hàng |
| Authority | Backend nào validate/commit |
| Optimistic UI | Cho phép / cấm |
| Conflict | reject / merge / retry khi xung đột |
| Idempotency | Bắt buộc? key phạm vi nào? |
| Cache update | invalidate / reconcile query nào |
| Failure | rollback / giữ draft / recovery thế nào |
| Audit | Có cần event bền vững? |

Chính sách: action rủi ro thấp + đảo ngược được → optimistic UI được; action destructive → confirm + recovery; **tài chính chỉ hiển thị thành công sau khi backend xác nhận**; disable phía client không bao giờ thay thế idempotency phía server; retry không được lặp mù side effect non-idempotent.

## 4. Realtime — quy tắc hòa giải

Đừng assume "message mới nhất nhận được" = "state mới nhất có thẩm quyền":

```json
{ "eventId": "evt-9021", "entityType": "order", "entityId": "ord-102",
  "entityVersion": 18, "eventType": "status_changed" }
```

Quy tắc consumer: bỏ qua eventId trùng; từ chối state regression (version cũ hơn đã áp); version gap → refetch snapshot có thẩm quyền; reconnect → cursor/resubscribe + reconcile; không assume thứ tự transport = thứ tự nghiệp vụ; thay đổi quyền → invalidate cache; test disconnect, duplicate, stale event, reconnect.

Anti-pattern: `setOrder(event.payload)` cho mọi WebSocket message.

## 5. Quy tắc

- ☐ Not done — **BT-AS-01:** Mọi vùng dữ liệu async đều có thiết kế cho đủ 8 trạng thái (mục 1), test ở 3 viewport + container hẹp/rộng.
- ☐ Not done — **BT-AS-02:** Mọi search/filter async đều có chống race (version/abort) — response stale không được render.
- ☐ Not done — **BT-AS-03:** Mọi mutation đều có bảng chính sách (mục 3); mutation tài chính/tiền bạc bắt buộc idempotency key + xác nhận backend.
- ☐ Not done — **BT-AS-04:** Realtime có quy tắc hòa giải (mục 4): dedupe eventId, version check, reconnect reconcile.
- ☐ Not done — **BT-AS-05:** Skeleton khớp hình học nội dung thật; error state có retry; empty state có hành động tiếp theo.

## 6. Bằng chứng bàn giao

- Screenshot/video 8 trạng thái của mỗi vùng dữ liệu chính.
- Test: refresh giữ state, back/forward khôi phục filter, stale response không ghi đè, mutation fail không báo thành công giả, retry không duplicate side effect.
- Bảng chính sách mutation cho mọi action ghi dữ liệu.

**Nguồn:** distill từ ChatGPT 2026-10-16 (follow-up prompt 2 + follow-up prompt 3) — "frontend data architecture", omission có tác động kỹ thuật lớn nhất.
