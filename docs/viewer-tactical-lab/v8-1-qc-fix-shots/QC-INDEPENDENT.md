# QC độc lập — v8.1 (fix F1/F2/F3 trên v8)

**Verdict: PASS — không finding chặn trong phạm vi đo. Không claim `green_bug_free` cho toàn cycle.**

Tôi không build v8.1. Đo bằng script Playwright tự viết (`~/tools/pw/qc-v81-indep.mjs`, không copy script builder), `file://`, SwiftShader, 3 viewport 390 / 900 / 1440. Số đo thô: `qc-indep/qc-indep-measure.json`. Ảnh tự chụp và đã mở ra xem bằng mắt: `qc-indep/qc-indep-{390,900,1440}-{viewport,after-seek,gol-crop}.png`.

## Xác minh file

| File | md5 đo lại | Khớp builder claim |
|---|---|---|
| v8.1 `tactical-lab-matchviewer-real-v8-1-qc-fix.html` | `6bc9fc948e6be57c8b583e91c8f8cb3f` | ✓ |
| v8 `tactical-lab-matchviewer-real-v8-rebuild.html` | `ade98061d3e0d163008af6771c7c3876` | ✓ |
| v7.4 `tactical-lab-matchviewer-real-v7-4-topbar.html` | `3de383a79d054032cc5535bf72e9a8fb` | ✓ (không đổi) |

Không sửa file, không đụng engine.

## F1 — GOL pill: PASS ở cả 3 viewport

GOL marker đo từ computed style (không dùng số builder):

| Viewport | Chữ | Nền | Tỉ lệ tương phản | Ngưỡng |
|---|---|---|---|---|
| 390 | `rgb(255,255,255)` | `rgb(220,38,38)` | **4.83:1** | ≥ 4.5:1 ✓ |
| 900 | `rgb(255,255,255)` | `rgb(220,38,38)` | **4.83:1** | ✓ |
| 1440 | `rgb(255,255,255)` | `rgb(220,38,38)` | **4.83:1** | ✓ |

Mắt thấy trong ảnh crop (`qc-indep-390-gol-crop.png`, `qc-indep-1440-gol-crop.png`): chữ "GOL" trắng đọc rõ trên pill đỏ, cạnh câu "VÀO! Benjamin Šeško đánh đầu từ phạt góc." với khoảng cách rõ. Pill 40×18px, row có class `ev-goal`. Lưu ý: inline `style="color:#dc2626"` vẫn còn trong HTML, nhưng rule `!important` của v8.1 thắng — computed color là trắng, đo thật chứ không đọc code.

SHT (ghi chú N1 của QC v8, 2.62:1 trước đây): **4.57:1** ở cả 3 viewport (`rgb(248,113,113)` trên `rgb(50,51,53)`), row có class `ev-shot`. Vừa đủ ngưỡng 4.5:1 — PASS nhưng sát ngưỡng (xem ghi chú N1 dưới).

## F2 — FT summary: PASS ở cả 2 trạng thái, cả 3 viewport

| Trạng thái | `#ft-score` | `#ft-scorer` | Mâu thuẫn? |
|---|---|---|---|
| Load (21:12) | `MU 1 – 0 ARS` | `Bàn thắng duy nhất: Benjamin Šeško · 21:41 · đánh đầu từ phạt góc` | Không |
| Sau seek tới 30 (21:41) | `MU 1 – 0 ARS` | như trên | Không |

Hero score vẫn live và đúng vai trò bảng tỉ số trực tiếp: `0 – 0` lúc load → `1 – 0` sau seek. Footnote `.ft-scope` đã ghi rõ tỉ số là tỉ số cuối cửa sổ 60 s. Không còn tình trạng "0–0" nằm trên dòng "Bàn thắng duy nhất" như v8.

## F3 — Nhãn goalcount: PASS

- Nhãn đọc được: `Bàn thắng đến thời điểm xem` (đúng chữ yêu cầu) ở cả 3 viewport.
- Giá trị: `0 · 21:41` lúc load → `1 · 21:41` sau seek — đúng nghĩa live counter.

## Hồi quy: PASS toàn bộ

| Mục | 390 | 900 | 1440 |
|---|---|---|---|
| pageerror | 0 | 0 | 0 |
| MAIN / FULL | 3 / 50 | 3 / 50 | 3 / 50 |
| Seek 30 → clock / score | 21:41 / 1:0 | 21:41 / 1:0 | 21:41 / 1:0 |
| Squad header | 22 PLAYERS SHOWN | 22 | 22 |
| Marker → copy gap | 12px | 12px | 12px |
| Topbar full-bleed (bar / x) | 390 / 0 | 900 / 0 | 1440 / 0 (inner 1280, x=80) |
| docScrollW (không tràn ngang) | 390 | 900 | 1440 |

**Tabs — cả 5 tab tới được:** `match`, `events`, `squads`, `stats`, `analysis` đều có mặt; click JS-dispatched từng tab đều chuyển trạng thái active (`aria-selected: true`). Tab **Analysis ở 390 nằm trọn trong viewport**: rect x=306, right=374, rộng 68px — còn 16px lề tới mép phải 390, không bị cắt. Mắt thấy trong `qc-indep-390-viewport.png`: cả 5 tab hiện đủ chữ, nút "Next goal →" ở thanh dưới cũng đầy đủ.

## Ghi chú không chặn

- **N1 — SHT 4.57:1 sát ngưỡng.** PASS (≥ 4.5:1) nhưng chỉ hơn ngưỡng 0.07. Nếu sau này đổi nền pill tối hơn hoặc chữ nhạt hơn thì sẽ rớt ngưỡng. Không chặn vòng này.
- **N2 — Nhãn 3D "Tzolis" vẫn bị cắt nửa ở mép trên sân** trong khung mở đầu (thấy trong ảnh 1440 viewport). Có từ trước, builder đã ghi out of scope ở F1/F2/F3, QC v8 cũng đã ghi — không chặn, không phải hồi quy của v8.1.
- **N3 — Đồng hồ trong ảnh chụp hiện 21:13** (playback chạy tiếp sau load); đo ngay sau seek là 21:41 — đã biết từ các vòng trước, không phải lỗi dữ liệu.

## Giới hạn (nói thẳng)

- Safe-area / notch trên máy thật và khoảng đen thừa trên thiết bị thật **không chứng minh được bằng headless** (headless báo `safe-area-inset-top = 0`); chỉ máy thật của Ba xác nhận được.
- Click/seek trong QC là JS-dispatched, không phải click chuột thật (click chuột thật hay timeout trên SwiftShader — pattern đã biết).
- QC này chỉ bao phủ F1, F2, F3 và các mục hồi quy đã liệt kê — **không claim `green_bug_free` cho toàn bộ cycle**.
