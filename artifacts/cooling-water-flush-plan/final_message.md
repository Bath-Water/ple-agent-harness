The package is complete and verified. Here is the summary.

## Deliverable

`/filesystem/final_batch4__mechanical_task5_pcw_flush_mop__blind/output/submission.zip` (40 kB) containing all seven files:

| File | Contents |
|---|---|
| `flush_plan.csv` | 52 rows — 6–7 stages per circuit (HYDRO only for C3/C5/C6/C7) |
| `chemistry_plan.csv` | 40 rows — cleaner + dispersant (CHEM_CLEAN), inhibitor ± azole (PASSIVATE), maintenance increment (FINAL_FILL) |
| `acceptance_matrix.csv` | 125 rows — RINSE / PASSIVATION / DISCHARGE / TURNOVER gates for all 8 circuits |
| `schedule.csv` | 116 activities, 21 crew-shifts, makespan 556.5 h (day 23.2) |
| `resources.json` | skid_assignment, water_profile, discharge_profile, power_check, chemical_orders, cost |
| `constraint_register.csv` | 249 rows across 29 adopted documents; no superseded/cancelled/non-adopted document cited |
| `MOP.md` | narrative, design basis, 17 conflicts resolved, 8 defects, 29 CFR 1910.1200 safety section, cost basis |

## Engineering results

- **Circuits read from the P&IDs** (lines/equipment/static lift): C1 1041-1044 + PMP-101/BT-101 (26 ft) … C8 6011-6013 + ST-601 (14 ft).
- **Treatment programme: POLYSILICATE_AZOLE on all eight** — nitrite programs excluded (SW‑02 Cl 505 + SO₄ 355 = 860 ppm > 800), molybdate rejected on cost and the 0.5 mg/L Mo local limit, polysilicate mandatory for the aluminium cold plates (C6) via VD‑04/6‑2.2.5. 40 ppm passivation, 80 ppm maintenance, 10 ppm TTA on C4–C7, 10-day hold.
- **Rinse:** n = 6 (C1, C2, C3, C8) and 8 (C4–C7, η = 0.45); C_n 652–669 µS/cm vs the 676.5 criterion. Full cascade chain C1→C5→C3→C4→C8→C2→C6→C7 (38,266 gal saved).
- **Hydro tests:** only C3, C5, C6, C7 (CX‑02 charts TR‑0414/16/17/18 not on file → not accepted); 127.5 psig, 120 min, complete by hour 139.8 (TM‑1 day 6).
- **Discharge:** 496,284 gal to MH‑14 against SW‑03 **Rev B** 500,000 gal cap; 26,466 gal of Cu/Zn‑bearing spent cleaning solution hauled (VD‑06 Note 3 vs SW‑03 Cu/Zn 1.0 mg/L).
- **Turnover:** RETAIN_AND_TOP_UP on all circuits.

## Key margins (hard constraints)

| Constraint | Limit | Achieved | Margin |
|---|---|---|---|
| Programme sewer discharge | 500,000 gal | 496,284 gal | **0.0074** (governing for all 8 circuits) |
| Max daily water draw | 92,000 gal | 74,640 gal | 0.0357 |
| Rinse endpoint (conductivity) | 676.5 µS/cm | ≤ 669.2 | 0.0107 (C4/C5/C7) |
| Flushing duty (tightest, C5) | 134.90 ft w.c. | 129.87 ft w.c. | 0.0373 |
| Temporary power (tightest, C3) | 95 kW | 75 kW | 0.2105 |
| Hydro by TM‑1 | 144 h | 139.8 h | 0.029 |
| Turnover by TM‑4 | 1128 h | 556.5 h | 0.507 |

**Programme cost: $46,454.15** (skid hire $9,040 · crew 21 shifts $17,220 · water $4,389 · effluent $9,111 · chemicals $6,694).