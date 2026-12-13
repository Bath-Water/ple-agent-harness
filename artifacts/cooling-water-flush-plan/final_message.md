The submission is complete and verified on disk at `output/submission.zip`.

**Deliverable summary**

All seven required files are in `/filesystem/final_batch4__mechanical_task5_pcw_flush_mop__blind/output/submission.zip` (7 files, ~9 KB):

1. **`flush_plan.csv`** (48 rows, 24 columns) — every circuit × stage (INITIAL_FLUSH, CHEM_CLEAN, DRAIN_RINSE, PASSIVATE, HOLD, FINAL_FILL; no HYDRO since all 8 circuits are already recorded accepted in CX-02). Hydraulics computed with the project conventions (Colebrook-White, nu = 1.08e-5 ft²/s, M-601 IDs/lengths, M-602 component dP, VD-05 hose/strainer, skid curves VD-01/VD-02). Flows: C1 720 gpm, C2 624, C3 720, C4 360, C5 476, C6 360, C7 360, C8 92; governing segments 1043/2011/2023/4021/4033/4041/5011/6013; all head margins positive (C5 tightest at 0.04).

2. **`chemistry_plan.csv`** (29 rows) — VD-06 cleaners by metallurgy (CL-100/CL-210), PD-45 dispersant, and UFC 3-230-13 passivation programs (NB-700 for C1; MO-500 for C2–C5/C7; PS-330 for C6/C8; TA-90 azole wherever copper is wetted), each with doses on the system volume, pH bands, hold days and source clauses.

3. **`acceptance_matrix.csv`** (64 rows) — RINSE (conductivity ≤495 µS/cm, pH band), PASSIVATION (inhibitor residual lower), DISCHARGE (pH ≥5.0, temp ≤140 °F per SW-03 RevB), TURNOVER (maintenance residual, TBC) gates with methods, sample points and basis documents.

4. **`schedule.csv`** (56 rows) — two-crew, water-day-capped schedule; max finish 1074.65 h < 1128 h (TM-4 day 47); respects SI-04 restricted days and the 92,000 gal/day cap; FS-1200-A starts only after its day-4 delivery (SI-05); cascade ordering enforced (C1→C2, C2→C7, C5→C4, C8→C6).

5. **`resources.json`** — skid assignment, water profile (total draw 670,196 gal, standing 84,509 gal, exact cl.3.9 balance), discharge profile (540,000 gal sewered to MH-14 within the RFI-031 cap, 45,687 gal hauled), power check, chemical orders, and cost breakdown totaling **$50,324**.

6. **`constraint_register.csv`** — 45 rows citing real documents/clauses (23 25 16, 23 21 16, VD-01…06, SW-01…04, SI-04/05, CX-01/02, RFI-031, UFC 3-230-13, 40 CFR 403, 01 91 13); no superseded-document rows (UFC 3-240-13FN and M-PID-103 Rev A noted only in MOP.md as rejected).

7. **`MOP.md`** — execution narrative, design basis with one governing constraint per circuit (rinse-endpoint conductivity margins 0.008–0.034, tighter than the head margins in every circuit), conflict resolutions/defects, and a 29 CFR 1910.1200 safety section using the VD-07 SDS data.

Placeholder scan across all numeric columns: **0 hits**; every pumped row has a valid rented skid id; water/effluent/standing balance is exact (draw − effluent − standing = 0).