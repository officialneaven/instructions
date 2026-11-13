# v8.1 — FIX NOTE (QC findings on v8)

Source: `tactical-lab-matchviewer-real-v8-rebuild.html`
(md5 `ade98061d3e0d163008af6771c7c3876`, re-checked unchanged after build)
Deliverable: `tactical-lab-matchviewer-real-v8-1-qc-fix.html`
(md5 `6bc9fc948e6be57c8b583e91c8f8cb3f`, 12,240,798 bytes)
Builder: `~/workspace/build_v81.py` (all replacements asserted count==1;
source md5 asserted before patching). No engine changes, no data changes.
Registry: `tokens-v7.json` 7.4.0 → 8.1.0, +`color.marker-shot` `#f87171`.
Status: **☐ Not done** — no green_bug_free until independent QC.

## F1 — GOL pill text invisible (BLOCKING, v8 regression) — FIXED

Root cause (confirmed in source): v8 CSS intends white-on-red
(`.event.ev-goal .event-marker{...color:var(--color-white)}`, 4.83:1), but
the reused app JS renders the marker with inline `style="color:#dc2626"`
(MU team colour), and an inline style beats a plain stylesheet rule — so
the text stayed red on the new red background (1.00:1). In v7.4 the marker
background was dark, so the same red text was legible.

Fix:
- Additive `<style id="v81-fix">` (last in cascade):
  `.event.ev-goal .event-marker{color:var(--color-white)!important}` — the
  intended white now wins over the inline colour.
- SHT (QC note N1, 2.62:1, pre-existing): `tagGoals()` now also tags shot
  rows with `ev-shot`, and `.event.ev-shot .event-marker` uses the new token
  `--color-marker-shot:#f87171` with `!important`. Dark pill look kept
  (background still `var(--color-raised)`); only the text is brightened.
  `#f87171` on `#323335` = 4.57:1.

Measured (own Playwright run, 390 / 900 / 1440, file://, SwiftShader):
- GOL: computed color `rgb(255,255,255)` on `rgb(220,38,38)` = **4.83:1**,
  40×18 px pill, `ev-goal` class present, at all 3 widths.
- SHT: computed color `rgb(248,113,113)` on `rgb(50,51,53)` = **4.57:1**
  (was 2.62:1), `ev-shot` class present, at all 3 widths.
- Screenshot crops (goal row scrolled into view): `v81-390-gol-crop.png`,
  `v81-1440-gol-crop.png` — white "GOL" clearly readable on the red pill
  at both widths. Looked at by eye.

## F2 — FT summary contradiction (BLOCKING) — FIXED

Mechanism (confirmed in source): v8 `mirror()` set `#ft-score` from the
live scoreboard on every change, while `#ft-scorer` is a static window-end
fact from DATA — so at load (21:12) the card titled "Full-time summary /
END OF MATCH · WINDOW 60 S" read "MU 0 – 0 ARS" directly above
"Bàn thắng duy nhất: Benjamin Šeško · 21:41".

Fix (QC's first direction — freeze at window-end, since scorer/xG/best
lines are already window-end facts):
- `mirror()` no longer touches `#ft-score` (line removed; hero-score live
  mirroring untouched).
- Fill script sets `#ft-score` once from DATA: counts `goal` events by
  team via `teamOf()` → "MU 1 – 0 ARS" (fallback derives from `goalEv`,
  never a hardcoded scoreline).
- Footnote `.ft-scope` reworded: "Tỉ số là tỉ số cuối cửa sổ 60 s (sau
  bàn 21:41), tính từ event bàn thắng trong DATA; …" (was: "Tỉ số hiển thị
  là tỉ số thật từ engine tại thời điểm xem").
- Hero (same tension, milder): hero score stays live (correct as a live
  scoreboard: 0–0 at load → 1–0 after seek), but the scorer line is now
  framed as a window fact: "Bàn thắng trong cửa sổ · 21:41 ·
  Benjamin Šeško — …" (was: "Bàn thắng 21:41 · …").

Measured: `#ft-score` = **"MU 1 – 0 ARS" at load (21:12) AND after seek
to 30**, at all 3 widths; scorer line unchanged; no contradiction in
either state. Hero score at load "0 – 0" (live, correct).

## F3 — goalcount label (minor) — FIXED

Metric label was "Bàn thắng trong cửa sổ" but the value is live
goals-so-far (`0 · 21:41` at load → `1 · 21:41` after seek). Relabelled
to **"Bàn thắng đến thời điểm xem"**. Value logic untouched.

## Regression (own Playwright run, 390 / 900 / 1440)

| Check | 390 | 900 | 1440 |
|---|---|---|---|
| pageerror | 0 | 0 | 0 |
| MAIN / FULL rows | 3 / 50 | 3 / 50 | 3 / 50 |
| Seek 30 → clock / score | 21:41 / 1 : 0 | 21:41 / 1 : 0 | 21:41 / 1 : 0 |
| Squad header | 22 PLAYERS SHOWN | 22 | 22 |
| Marker → copy gap | 12 px | 12 px | 12 px |
| Topbar full-bleed (bar / x) | 390 / 0 | 900 / 0 | 1440 / 0 |
| FT headline | 1 – 0 at load + after seek | same | same |

Raw numbers: `probe-v81.json` (probe script `~/tools/pw/probe-v81.mjs`;
GOL crops `~/tools/pw/probe-v81-crop.mjs`).

## What I saw in the screenshots myself

- `v81-390-gol-crop.png`, `v81-1440-gol-crop.png`: white "GOL" readable
  on the red pill; copy "VÀO! Benjamin Šeško đánh đầu từ phạt góc." with
  a clear gap.
- `v81-1440-viewport.png`: hero "MU 1 – 0 ARS", scorer line "Bàn thắng
  trong cửa sổ · 21:41 · Benjamin Šeško", insight metric "1 · 21:41 /
  Bàn thắng đến thời điểm xem", topbar full-bleed.
- `v81-390-viewport.png`, `v81-900-viewport.png`: tabs fit, hero + scorer
  line clean, bottom bar present at 390/900.

## Honest limits / out of scope

- Clock reads 21:42 in screenshots: playback keeps running after
  load/seek (known from earlier rounds); probe measured 21:41 immediately
  after seek — not a data error.
- Pre-existing nit, NOT fixed (out of scope: F1/F2/F3 only): at 390 the
  3D labels "Tzolis / Rashford" are half-cut at the stage top edge in the
  opening frame (QC v8 §6 / F4-adjacent; labels are frame-dependent).
- Safe-area / notch behaviour and the real-phone void cannot be proven
  headless; only Ba's real phone confirms them.
- Clicks/seeks in the probe were JS-dispatched, not real pointer taps.
- **Status: ☐ Not done, no green_bug_free — independent QC for v8.1
  has not run.**
