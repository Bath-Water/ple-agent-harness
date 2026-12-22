The submission is complete and validated at `/filesystem/dc_structural__eor_revision__blind/output/submission.zip` (38 KB, 7 files, all at top level).

## What is in the package

| File | Content |
|---|---|
| `disposition_register.csv` | 34 rows (16 BP‑2, 18 BP‑3). 6 void markups with grounds, 24 incorporated, 2 documented non‑concurrences, 2 closed‑elevated. Every row carries sheets changed and the transitive reference sweep. |
| `sheet_index.csv` | 56 rows (BP‑2 31, BP‑3 25) regenerated in A/E/C CAD Standard Table 2‑3 discipline order with the general‑notes exception; 2 added sheets per package (S‑201A, M‑502A / A‑402, M‑502). |
| `revision_log.csv` | 31 rows. BP‑2: mark 3, `REVISED IN ACCORDANCE WITH AMDT 0003`, `SEP 2026`, row positions 1–9, overflow option 2 set‑wide. BP‑3: `NONE` / `N/A` — no revision entry is made. |
| `issue_plan.csv` | 31 rows in 5 bundles: BP‑2 32.6 / 38.3 / 46.0 MB; BP‑3 45.7 / 43.8 MB; no discipline set broken. |
| `continuation_sheet.md` | Amendment 0003 continuation sheet in the criteria sample form incl. Document 00 01 15 List of Drawings, plus the BP‑3 statement that its corrections are not a change to a solicitation. |
| `constraint_register.xlsx` | 126 rows across FC 1‑300‑09N, A/E/C CAD 6.2, A/E/C Graphics 2.2, SR‑21‑6, ER 1165‑2‑217, ER 415‑1‑11, ER 1110‑1‑8159, 48 CFR 36 / 52.236‑25, the CO memorandum, the rate schedule and the review record. |
| `design_basis.md` | One fenced JSON block plus the narrative (layer conflict, BP‑3 issue state, BP‑2 overflow, sweep, packaging, margins, cost build‑up). |

## Key results

- **Void markups (6):** EOR‑2‑017 & EOR‑3‑022 (author not on the reviewer roster), EOR‑2‑019 & EOR‑3‑020 (no authoring timestamp), EOR‑2‑021 & EOR‑3‑012 (markup on a superseded 90 % / 60 % print).
- **BP‑2 = AMENDMENT, change number 0003** (advertised 6 Jul 2026; two changes already issued; three‑cipher numbering per FC 18‑3). 3 bundles, 15 production days, finishes 14 Sep 2026 against the 28 Sep bid opening → **delay 0**, 46.4 % schedule margin. **Total $56,637.15.**
- **BP‑3 = PRE_ADVERTISEMENT_REISSUE** (no change number, no revision mark, no continuation sheet). 2 bundles, 12 production days, finishes 11 Sep 2026 against the 30‑day window opening 10 Oct 2026 (advertisement 9 Nov per the CO memorandum) → **delay 0**, 70 % margin. **Total $47,808.27.**
- **Windows:** 30 calendar days (ER 415‑1‑11 para 6(g)) for BP‑3; 15 calendar days (para 6(e)(4)) for BP‑2.
- **Revision layers:** `G-ANNO-REVC` + `G-ANNO-REVS`; precedence fixed by FC 1‑300‑09N para 12‑3.3.4, the Z‑ANNO pair in para 12‑3.6.1 being confined to record drawings.
- **Overflow:** 8‑row block capacity; 6 of 13 replaced BP‑2 sheets full; **Option 2** taken set‑wide at 2 × $880 = $1,760 instead of Option 1 at 6 × $520 = $3,120 (saving $1,360).
- **Title block defects:** BP‑2 — E‑501 `SEAL_DISCIPLINE_MISMATCH`, S‑301 `CHK_EQUALS_DRW`; BP‑3 — A‑501 `CHK_EQUALS_DES`, M‑101 `SEAL_DISCIPLINE_MISMATCH`.
- **Hard‑constraint margins:** largest PDF 46.0 MB / 50 MB (8.0 %), 8 sheets / 50 (84 %), schedule margins above, non‑concurrence resolutions 51 and 58 words (min 6), void grounds 22–28 words (min 4).
- **Licensing/citation:** 0 verbatim runs of 16+ words against any shipped standard (longest run 9 words, a document title); every cited clause verified to exist in the shipped documents; the only register rows absent from the governing set are the deliberate rejections recorded in `rejected_standards`.