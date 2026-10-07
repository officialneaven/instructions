# Quy trình Lặp 10X — check holes/gaps với ref

> Chuẩn của Danny (2026-10-06): **mọi tác vụ làm lặp lại 10 lần**. Mỗi lần đối chiếu với ref để bắt holes/gaps, ghi `.md` rồi sửa cải thiện liên tục. Không có chuyện "xong ngay lần đầu".

## 1. Định nghĩa

- **Tác vụ**: mọi deliverable — tính năng, tài liệu, bản build, ảnh chụp, báo cáo, nội dung... Không áp cho thao tác vặt nội bộ (đọc file, chạy lệnh kiểm tra nhanh).
- **ref** (tham chiếu): chuẩn dùng để đối chiếu — yêu cầu, checklist audit, mẫu chuẩn, ảnh/mẫu tham chiếu, spec, bảng QA Lab. **Mỗi tác vụ phải chốt ref trước vòng 1. Không có ref = không bắt đầu vòng lặp.**
- **hole**: thứ ref yêu cầu mà kết quả chưa có (thiếu).
- **gap**: thứ đã có nhưng lệch khỏi ref (sai / chưa đạt).

## 2. Vòng lặp 10X

```text
Vòng 1:    làm (hoặc rà soát) → đối chiếu ref → liệt kê holes/gaps
           → sửa → ghi .md (vòng N: phát hiện gì, sửa gì, còn gì)
Vòng 2–9:  lặp lại y hệt
Vòng 10:   xác nhận 0 hole/gap mở → chốt
```

### Nhịp gợi ý cho 10 vòng (10 vòng là bắt buộc, nhịp chỉ là gợi ý)

| Vòng | Trọng tâm |
|------|-----------|
| 1–2 | Dựng bản đầu, đối chiếu ref lần đầu — bắt holes lớn |
| 3–6 | Sửa từng nhóm holes/gaps, mỗi vòng xử lý một nhóm |
| 7–8 | Đổi góc nhìn: người dùng cuối, reviewer độc lập, edge cases |
| 9 | Vòng "ác ý": cố tình tìm cách phá kết quả của mình |
| 10 | Chốt: kiểm kê 0 hole/gap mở, đóng file log |

### Quy tắc bắt buộc

1. **Đủ 10 vòng.** Không rút ngắn vì "thấy ổn rồi" — vòng 7–10 là nơi bắt lỗi tinh vi mà vòng đầu không thấy.
2. **Mỗi vòng đều ghi .md.** Dùng mẫu `docs/plan/architect/skills/MAU-LAP-10X.md`. Vòng nào không ghi = vòng đó không tính.
3. **Holes/gaps phải viết cụ thể** theo dạng: "ref yêu cầu X — hiện tại Y — thiếu/lệch Z". Không viết chung chung kiểu "chưa tốt".
4. **Mỗi hole/gap có chủ và hẹn vòng sửa.** Không để hole "treo" quá 2 vòng mà không có lý do ghi rõ.
5. **Vòng 10 phải trả lời được**: còn hole/gap mở nào không? Nếu còn → chạy tiếp vòng 11, 12... đến khi sạch. Không chốt ẩu.

## 3. Cách triển khai (gắn vào workflow hiện có)

1. **Bắt đầu tác vụ** → chốt ref (ghi vào đầu file log) → chạy 10 vòng.
2. **Kết hợp QA Lab**: mỗi hole/gap là một dòng trong bảng Lý thuyết vs Bằng chứng — lý thuyết = ref yêu cầu, bằng chứng = kết quả quan sát ở vòng đó, đánh dấu Đúng/Sai/Lẫn lộn.
3. **Kết hợp các cổng hiện có**: ref của tác vụ build bao gồm CONSOLE_CLEAN, screenshot gate, checklist audit, static APK kit... Vòng lặp 10X không thay thế các cổng này — nó là cách đi qua chúng 10 lần thay vì 1 lần.
4. **File log đặt cạnh deliverable**: `<ten-task>/LAP-10X.md` hoặc trong thư mục dự án. Khi giao hàng, nộp kèm file log — không có log 10 vòng = chưa xong.
5. **Reviewer** (người hoặc AI khác) đọc file log 10 vòng, không chỉ đọc kết quả cuối.
6. **Từ 2026-10-06**, mọi tác vụ Muse làm cho Danny mặc định chạy theo quy trình này.

## 4. Khi nào được kéo dài (không được rút ngắn)

- **Không dừng sớm** dù vòng 3 đã "thấy ổn".
- **Kéo dài** khi vòng 10 vẫn còn hole/gap mở: chạy tiếp vòng 11+ đến khi sạch mới chốt.
- **Tác vụ nhỏ** (sửa chính tả, đổi tên file...): vẫn đủ 10 vòng, nhưng mỗi vòng có thể chỉ là một dòng check nhanh — làm nhanh, không được bỏ.

## 5. Mẫu file log

Dùng `docs/plan/architect/skills/MAU-LAP-10X.md` — copy ra cạnh deliverable, điền 10 vòng.
