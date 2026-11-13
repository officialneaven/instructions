# Bản gói instruction cho chat AI — log tạo (2026-11-13)

## Bối cảnh

Ba hỏi có `Soul.md`/`Persona.md` không, rồi hỏi đưa bộ instruction qua "chat NhatrangtourCRM".

Kết quả kiểm tra thực tế trước khi làm:

| Nơi kiểm | Kết quả |
|---|---|
| Repo (toàn cây file) + toàn bộ lịch sử Git | Không có file `soul`/`persona` nào từng tồn tại |
| Google Drive (tên + fullText) | 0 file định nghĩa tính cách/phản biện; "persona" chỉ là user persona UI/UX |
| GitHub `officialneaven` | Chỉ có `instructions` (private) + `DesGPT` (public); không có repo NhatrangtourCRM |
| Vercel | 0 project |
| Kích thước bộ instruction | 81 file `.md`, 869 KB, ~128k token → **không dán được** vào ô system prompt |

## Quyết định

Tạo [bản gói portable](../../framework/INSTRUCTION-PORTABLE.html) (12 KB, ~1.9k từ) để dán trực tiếp vào chat, giữ nguyên:

- 10 luật bất biến (L1–L10) — rút từ AGENTS.md, chu trình, gating;
- chuẩn 5W + 3Q và tư duy xuôi–ngược;
- 3 bước tiếp nhận prompt của ba + 3 bài học hành vi C7/C8/C15, reconcile GOV-03;
- bảng 8 vai trò (sở hữu / không được làm) và mốc vòng `5/5/2/2/2/10`;
- 6 giai đoạn + cổng G1–G3, QC audit A–E, phân biệt `green_bug_free` và `production_release_approved`;
- mẫu báo cáo tối thiểu, luật "chat không có repo thì không hạ chuẩn", bảng tra chi tiết.

**Không** đưa vào bản gói: toàn bộ skills chuyên môn chi tiết (`docs/*/skills/`), archive `-old/`, dữ liệu dự án. Bản gói dẫn link thay vì chép — theo rule "một nơi định nghĩa".

## Trạng thái

- ☑ Done — tạo `framework/INSTRUCTION-PORTABLE.md` + render `.html` bằng `scripts/sync-md-html.py`, `check-docs.py` PASS cho cặp file mới (không phát sinh lỗi mới; 9 lỗi còn lại là baseline có từ trước: 8 cặp thiếu render trong `viewer-tactical-lab`/`KY-NANG-UI-UX-20-VIDEO` và 1 broken link trong `QCAgent/skills/README.md`).
- ☐ Not done — chưa có nội dung riêng cho dự án NhatrangtourCRM (chưa thấy repo/sản phẩm); bản gói này là phần luật chung, khi có dự án thật phải chốt thêm task contract, lệnh build/test/deploy và quyền vận hành theo AGENTS.md.
- ☐ Not done — chưa deploy lên Vercel và chưa tạo repo public; chờ ba quyết vì nội dung instruction sẽ công khai.

## Bảo trì

Sửa luật gốc ở file nguồn trước, rồi mới cập nhật bản gói. Mỗi lần cập nhật: ghi log tại đây, chạy `python scripts/sync-md-html.py` và `python scripts/check-docs.py`.
