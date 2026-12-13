The final deliverable is complete, valid, and internally consistent. All seven files are in `output/submission.zip` and in sync with the working directory versions.

## Summary

**Deliverable:** `/filesystem/final_batch4__mechanical_task5_pcw_flush_mop__blind/output/submission.zip` — 7 files, zip integrity OK.

### Files and contents

1. **flush_plan.csv** (48 rows) — 8 circuits × 6 stages (INITIAL_FLUSH, CHEM_CLEAN, DRAIN_RINSE, PASSIVATE, HOLD, FINAL_FILL). No HYDRO rows because all circuits are recorded as tested/accepted in CX-02. Hydraulic values: flows 600–1294 gpm, governing segments 1043–6013, velocities 3.6–13.0 fps, Reynolds 168k–1.06M, required head 39.2–149.3 ft vs available 78.0–171.5 ft. Water/effluent per 23 25 16 cl.3.9 (DRAIN_AND_REFILL turnover).

2. **chemistry_plan.csv** (40 rows) — CL-100/CL-210 cleaning at VD-06 volumetric rates, PD-45 dispersant 10 ppm, MO-500 molybdate passivation 100 ppm (maintenance 50), TA-90 azole 2 ppm for copper circuits, PS-330 polysilicate 150/100 ppm for galvanized C8, all dosed on system volume with correct package rounding.

3. **acceptance_matrix.csv** (64 rows) — RINSE (conductivity ≤500 µS/cm, pH 7.1–8.1), PASSIVATION (inhibitor residual), DISCHARGE (pH ≥5.0, temp ≤104 °F), TURNOVER (maintenance residual, TABC <10,000 CFU/mL) per circuit, with basis doc/clause.

4. **schedule.csv** (49 rows) — two crews, three skids; FS-1200-A delivered hour 48 (SI-05); C1 rinse split around day 6 (no metered water); all activities finish hour 692.5 (day 28.9) < day 47 contractual TM-4. No skid or crew conflicts; cascades C1→C2 and C5→C6 sequenced.

5. **resources.json** — skid assignments, daily water profile (all within caps; peak day 8 = 51,213 gal < 92,000; days 2/3 = 31,055 < 61,000; day 6 = 0), discharge profile, power checks (all margins ≥0.21), chemical orders, and cost breakdown totaling **$145,674.64** (skid $42,480, crew $67,240, water $4,610, effluent $22,228 incl. $19,960 haul of 118,807 gal over the 540,000-gal sewer cap, chemicals $9,117).

6. **constraint_register.csv** (91 rows) — every requirement applied with document and clause: 23 25 16 (44), UFC 3-230-13 (8), SW-01 (7), 23 21 16 (5), VD-06 (5), VD-05 (4), CX-01 (3), SI-04/05, 40 CFR 403, 29 CFR 1910.1200, DOE-HDBK, M-601/602/603, CX-02, VD-01/02, SW-04. No superseded documents cited.

7. **MOP.md** — design basis with the required `GOVERNING CONSTRAINT <circuit>: <constraint family> (margin <value>)` lines: **RINSE governs every circuit** (margin 0.0439 for C1–C3/C7, 0.0251 for C4–C6, 0.0176 for C8 — the tightest in conductivity form), execution narrative, conflict resolutions, defects found (FS-1200-A delivery, day-6 water, sewer-cap overage, C1 rinse split), and a safety section per 29 CFR 1910.1200.

**Key margins:** rinse conductivity 0.018–0.044; head 0.053 (C5, tightest) to 0.62; water 0.443; power ≥0.21; schedule 0.385 (finish 28.9 vs 47 days).