The deliverable is complete and validated. Final summary:

## Deliverable

**`/filesystem/final_batch4__mechanical_task5_pcw_flush_mop__blind/output/submission.zip`** — 7 files, all schema-valid, all numeric cells populated (no placeholders), all stage tokens from the closed vocabulary, all skid ids from the hired fleet, water/effluent/schedule balances internally consistent.

## Key engineering results

**Circuits & hydraulics** (flows chosen to meet the 23 25 16 cl.3.3 velocity class in every leg, with the skid duty verified against the published curves including static lift + main-path Darcy loss + hose/strainer):
| Circuit | Skid | Flow gpm | Governing segment | vel ft/s | Head req/avail ft | Margin |
|---|---|---|---|---|---|---|
| C1 | FS-1200-A | 1200 | 6" 1043 (4 legs) | 3.33 (>2.0) | 44.4/117 | 0.62 |
| C2 | FS-1200-A | 624 | 4" 2013 (3 legs) | 5.24 | 48.8/186 | 0.74 |
| C3 | FS-1200-A | 720 | 6" 2023 (2 legs) | 4.00 | 56.6/176 | 0.68 |
| C4 | FS-600-A | 360 | 3" 4024 (4 legs) | 4.24 | 98.9/154 | 0.36 |
| C5 | FS-600-A | 476 | 4" 4033 (3 legs) | 4.00 | 129.8/135 | 0.04 |
| C6 | FS-600-A | 360 | 6" 4041 | 4.00 | 101.9/154 | 0.34 |
| C7 | FS-600-A | 360 | 6" 5011 | 4.00 | 123.6/154 | 0.20 |
| C8 | FS-600-A | 170 | 3" 6013 (2 legs) | 3.69 (>2.0) | 98.1/174.3 | 0.44 |

**Hydro**: C3/C5/C6/C7 tested at 127.5 psig / 120 min (their CX-02 entries lack chart evidence per 01 91 13 cl.1.3); C1/C2/C4/C8 accepted (TR-0412/0413/0415/0419).

**Rinse**: n=5 (η 0.62) and n=7 (η 0.45) displacements to 535 µS/cm (1.25×makeup, SW-02 428); cascades C1→C2, C4→C6, C5→C7; rinse is the binding constraint everywhere (conductivity margin 0.017–0.062).

**Water/effluent**: draw 381,790 gal (377,849 metered + 3,941 trucked on SI-04-reduced days; day-6 pause built into the schedule) = effluent 310,461 gal sewer + 1,741 gal tanker-hauled (C8 spent CL-210 zinc 5.5 > SW-03 5.0 mg/L) + 69,588 gal standing; discharge cap 540,000 gal margin 0.427.

**Schedule**: all chemical cleaning complete by hour 144 (day 6) vs TM-2 day 22; all work done by hour 577 (day 24) vs contractual TM-4 day 47; 2 crews, 68 crew-shifts.

**Cost**: $89,444.36 (skids $21,740 · crews $55,760 · water $2,420.69 · effluent $2,434.67 · chemicals $7,089) — lowest-cost program within all five constraint families, with governing margins stated per circuit in MOP.md.