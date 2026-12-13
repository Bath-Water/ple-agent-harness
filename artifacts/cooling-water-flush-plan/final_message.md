The complete deliverable package is on disk and validated. Final summary:

## Deliverable summary

**`output/submission.zip`** — 7 files, all schema-valid, no placeholders, all tokens resolve.

1. **`flush_plan.csv`** (48 rows) — all 8 circuits × 6 stages (no HYDRO rows; every circuit is on record in CX-02 as hydrostatically tested & accepted at 127.5 psig, so none is owed). Per-stage flow, governing segment (lowest-velocity line from M-601), velocity, Reynolds, required head vs available skid head, Vf/Vs, passes, water draw/effluent, discharge route (SEWER vs HAUL), pH/temp, protection, and turnover method (RETAIN_AND_TOP_UP for all).

2. **`chemistry_plan.csv`** (44 rows) — CL-100/CL-210 cleaning on the volumetric VD-06 rate, PD-45 dispersant at 50 ppm, MO-500 + TA-90 passivation at 250/6 ppm (C1–C5, C7), PS-330 at 40 ppm for the aluminium (C6) and galvanized (C8) circuits, pH bands, 24-h film hold, and top-up doses — all rounded up per dosing row to whole packages.

3. **`acceptance_matrix.csv`** (96 rows) — RINSE (conductivity ≤495 μS/cm, pH 7.1–8.1), PASSIVATION (inhibitor residual ≥250/40 ppm, pH band), DISCHARGE (pH 6.0–9.0, temp ≤115°F at MH-14), TURNOVER (maintenance residual, bacteria ≤1000 cfu/mL), each with source doc/clause.

4. **`schedule.csv`** (101 activities) — sequential pipelined campaign, ends h420.3 (TM-4 is h1128); FS-1200-A starts h48 per SI-05; max daily draw 61,920 gal (≤62,000; days 2–3 capped 31,000, day 6 avoided); no skid or crew double-booking.

5. **`resources.json`** — skid assignment, daily water profile, discharge profile (466,702 gal sewer vs 540,000 cap, 13.6% margin; 22,716 gal hauled), power check per panel, 6 chemical orders with lead times, cost total **$122,588.16** (skid $67,880, crew $32,800, water $3,698, effluent $5,822, chemicals $12,388).

6. **`constraint_register.csv`** (68 rows) — every applied requirement at clause granularity across 23 25 16, 23 21 16, 01 91 13, SW-01/02/03/04, SI-04/05, RFI-031, VD-01–06, M-601/602, CX-01/02, 40 CFR 403, 29 CFR 1910.1200, UFC 3-230-13.

7. **`MOP.md`** — execution narrative, design basis with the exact `GOVERNING CONSTRAINT <circuit>: <family> (margin <value>)` lines, conflict resolutions, defects (scanned SW-02/SW-03, component dP caps), and a 29 CFR 1910.1200 safety section.

**Key margins:** water balance exact (596,439 draw = 511,930 effluent + 84,509 standing); sewer cap margin 13.6%; daily-water margin 0.1%; power margins 17–75%; head margins 29–80% (flush) and 5.6–78% (passivate); rinse endpoint is the governing family for all circuits (margin 2.6–3.4% — the tightest), which is correctly named per circuit in the MOP.