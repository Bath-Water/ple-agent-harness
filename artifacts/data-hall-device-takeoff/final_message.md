The submission package is complete and verified. Final summary:

## Deliverable

**`/filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/output/submission.zip`** (13,962 bytes, integrity-tested) containing:

| file | rows | schema |
|---|---|---|
| `takeoff.csv` | 17 type marks | `type_mark, description, quantity` |
| `locations.csv` | 128 groups | `sheet, type_mark, grid_bay, condition, count` |
| `bom.csv` | 66 attribution + 27 purchase | `line_item, description, for_type_mark, condition, quantity, unit, unit_price, extended_price` |
| `register.csv` | 100 requirement rows | `family, document, clause, value, how_satisfied` |
| `basis.md` | 11 sections | basis of estimate |

## Method and key results

**Symbol resolution.** The plans carry no labels, so every device was resolved by bitmap-matching the drawn symbol against the 17 symbols extracted from the E‑001 legend (IoU ≥ 0.80 with 1‑px alignment search), after masking text lines. Counted from E‑201…E‑204 (power/device), E‑211 (fire alarm) and E‑231…E‑233 (enlarged plans, per C7).

**Takeoff:** R1 50, R2 8, R3 7, R4 4, R5 76, R6 2, R7 8, R8 0, J1 38, P1 6, F1 10, F2 4, F3 3, F4 6, F5 0, F6 0, D1 27 (232 devices). Addendum 02‑1 applied (2 R1 deleted in bay A1, 2 R2 added); keyed notes 1–3 added 8 F1 (4 bays × 2 walls), 72 R5 (one per CRAH) and 6 R7 (one per PDU).

**Conditions** (E‑002 sets take precedence; D1 → CEILING; else DAMP by A‑102 hatching; else nearest A‑102 wall centreline — P1 stud / P2 masonry / P3 two‑hour): DRY‑STUD 101, DRY‑MASONRY 21, RATED‑2HR 7, DAMP 78, CEILING 33, ACCESS‑FLOOR 8, EMERGENCY 2, IG 4.

**Bill:** 66 attribution lines priced on required quantity at the band rate each item's own required quantity earns; purchases = ceil(1.05 × required / carton) × carton. All E‑18/E‑19/E‑20/E‑21 checks pass with zero violations (no under-buy, no part carton, no price/extension mismatch). **Basket total $12,082.65**; purchase value $13,881.10.

**Register:** all 23 criteria clauses (E‑01…E‑22, 14 hard) plus C1–C9, and clause-level rows for E‑001, E‑002, A‑102, T‑002, ADD‑02, Divisions 07 84 00 / 26 05 33 / 26 20 00 / 28 31 76, UFGS 26 20 00 (2.9, 2.9h, 2.12.2, 3.1.10), UFGS 28 31 76 (3.2.3, 3.2.5), UFC 3‑520‑01 (3‑6.1, 3‑6.1.2), UFC 3‑600‑01, UFC 3‑501‑01, SR‑23‑1, SR‑24‑3, NFPA 70 (300.21, 250.146(D)), NFPA 72, the OPR, the price list and the catalogue — no superseded document cited (UFGS 28 31 00 explicitly excluded).

**Documented judgement calls in `basis.md`:** the catalogue carries no while‑in‑use hood or gasketed plate (stated, no line carried, per the brief), no quadraplex device (DEV‑DUP‑20‑HD carried and flagged), D1 carried as installation only (Division 23 furnishes), and four non‑legend symbols listed as unresolved with sheet and grid bay (no quantity anywhere).