The deliverable is complete. Here is the summary:

## Deliverable
**`/filesystem/final_batch4__mechanical_task5_pcw_flush_mop__blind/output/submission.zip`** — 7 files, zip integrity OK.

| File | Rows | Contents |
|---|---|---|
| `flush_plan.csv` | 48 (6 stages × 8 circuits) | Full hydraulic & water/effluent plan per circuit/stage; no HYDRO rows (all 8 circuits recorded PASS in CX-02) |
| `chemistry_plan.csv` | 36 | Cleaner (CL-100/CL-210), dispersant (PD-45), inhibitor (MO-500/PS-330), azole (TA-90) doses per circuit/stage |
| `acceptance_matrix.csv` | 80 | RINSE, PASSIVATION, DISCHARGE, TURNOVER gates with thresholds and basis docs |
| `schedule.csv` | 48 | 2-crew, 3-skid schedule; all milestones met |
| `resources.json` | — | skid_assignment, water_profile, discharge_profile, power_check, chemical_orders, cost |
| `constraint_register.csv` | 84 | Every requirement applied, cited at document+clause granularity |
| `MOP.md` | — | Execution narrative, design basis with governing-constraint lines, conflict resolutions, defects, safety section |

## Key results
- **Hydraulics (all pass with margin):** C1 1080 gpm (2×FS-600), C2 1000 gpm (FS-1200), C3 980 gpm, C4 420, C5 800, C6 420, C7 380, C8 220 gpm — every duty inside the published curves; governing velocities 3.0–6.7 ft/s against the 2.0/4.0 ft/s classes; head margins 0.096–0.385.
- **Rinse:** n=6 displacements (η=0.62 circuits), n=7 (η=0.45 circuits); endpoint C_n ≤ 312 µS/cm (makeup 208) — margins 0.067–0.182. Three cascades (C4→C8, C3→C6, C5→C7) reduce draw/effluent.
- **Water & discharge:** total draw 528,593 gal; effluent 501,229 gal ≤ 540,000 gal cap (margin **0.0718**); max daily draw 39,070 gal vs 92,000 limit (no draw on SI-04 day 6); draw = effluent + standing volume exactly.
- **Power:** peaks 30–135 kW vs panel limits 45–150 kW (margin ≥0.10).
- **Schedule:** chemical cleaning complete day 7.5 (≤22), film formation day 33.6 (≤44), turnover day 33.8 (≤47).
- **Cost:** **$127,023.27** (skids $32,050; crew 95 shifts $77,900; water $3,277; sewer effluent $3,258; chemicals $10,538).

**Governing constraints (per MOP.md):** C4, C5, C6 — rinse endpoint (margin 0.067); C1, C2, C3, C7, C8 — programme discharge volume (margin 0.0718), which is the tightest of the five families for those circuits.

No placeholders, all stage tokens valid, all closed-vocabulary skid IDs on hire, and every numeric figure recomputed from the plan's own flows/passes/routes/schedule.