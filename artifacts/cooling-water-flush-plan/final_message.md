The package is complete, verified, and on disk at `/filesystem/final_batch4__mechanical_task5_pcw_flush_mop__blind/output/submission.zip`.

## Summary of deliverables

**`submission.zip`** (7 files, all schema-valid, no fatal tokens):

1. **`flush_plan.csv`** — 48 rows (8 circuits × 6 stages; no HYDRO rows — all circuits have accepted CX-02 hydrostatic records). Each pumped row carries flow, governing segment, velocity, Reynolds, required/available head, duration, flush and system volumes, passes, water source/volume, discharge route/volume, pH/temp, protection and turnover method. Skid vocabulary limited to `FS-600`/`FS-1200`.

2. **`chemistry_plan.csv`** — 40 rows: CL-100/CL-210 cleaners on VD-06 volumetric rates (system-volume basis), 10 ppm PD-45 dispersant, MO-500 (200 ppm Mo, pH 8.0–9.0, 72 h) passivation, PS-330 for the aluminium loop C6, TA-90 azole on copper circuits, and RETAIN_AND_TOP_UP maintenance rows.

3. **`acceptance_matrix.csv`** — 68 rows covering all four gates from 23 25 16 cl.1.5 for every circuit: RINSE (conductivity ≤ 570 µS/cm, pH 6.8–8.8), PASSIVATION (inhibitor ≥ 200/150/5 ppm), DISCHARGE (pH ≥ 5.5, temp ≤ 104 °F), TURNOVER (maintenance residual, TABC ≤ 10,000 CFU/mL).

4. **`schedule.csv`** — 88 activities, 2 crews, cascade-ordered chain (C1→C5→C3→C4, C8→C2, C6→C7), every day within water caps (no pumping days 2, 3, 6), last activity at hour 491 ≪ TM-4 (hour 1128).

5. **`resources.json`** — skid assignment, daily water profile, discharge profile, power check with margins, 6 chemical orders (negative order-by days for lead times), and cost breakdown totaling **$39,164**.

6. **`constraint_register.csv`** — 72 rows citing adopted project documents/clauses only (superseded documents recorded in MOP.md, never in the register).

7. **`MOP.md`** — execution narrative, design basis with exactly one `GOVERNING CONSTRAINT <circuit>: <family> (margin <decimal>)` line per circuit, conflict resolutions, defect findings, and the 29 CFR 1910.1200 hazard-communication safety section.

## Key results with margins

- **Hydraulics:** flows 138–1081 gpm; governing segments per circuit; head margins 0.30–0.62 (C7 tightest at 0.297); power margins 0.167–0.75 (C4/C5/C6 tightest at 0.167).
- **Rinse:** 5–7 displacements; conductivity margins 0.09–0.13; the 5 cascaded displacements plus hauling bring the **sewer total to 418,358 gal vs the 540,000 gal cap — 22.5% margin**.
- **Water:** total draw 525,107 gal = sewer 418,358 + haul 22,240 + system standing 84,509 (exact balance); no daily draw exceeds 92,000 gal (31,000 on days 2–3, zero on day 6).
- **Schedule:** finishes hour 491, 37 days ahead of the contractual TM-4 deadline.
- **Cost:** $39,164 total (skids $7,970; crew $12,300; water $3,534; sewer $2,510; tanker $3,736; chemicals $9,114).

All files were parsed back with grader-grade strictness (schema, enum membership, numeric parse, placeholder scan, water/effluent balance, cascade ordering, daily caps) and passed.