All deliverables are complete, verified, and zipped. Final summary:

## Deliverable — `output/submission.zip` (13,758 bytes, 7 files)

**1. `flush_plan.csv`** — 48 rows (6 stages × 8 circuits; no `HYDRO` rows since all circuits are recorded accepted in CX-02 at 127.5 psig). Flows: C1 1200 gpm (FS-1200-A), C2 650, C3 750, C5 500 (two FS-600s in parallel), C4/C6/C7 400, C8 200 gpm. Governing-segment velocities 3.33–4.44 ft/s ≥ max(3.28 ft/s UFC, 4.0/2.0 ft/s class minima). Head duty vs available all on published curves with margins 10–62%. DRAIN_AND_REFILL turnover declared per circuit; HAUL routes for metal-limit and molybdenum-bearing streams plus cap overflow.

**2. `chemistry_plan.csv`** — 40 rows: CL-100/CL-210 volumetric cleaner (VD-06 Note 4a on system volume) + PD-45 4.5 ppm dispersant; MO-500 50 ppm Mo or PS-330 50 ppm SiO2 passivation with 10 ppm TA-90 on copper-wetted circuits (UFC Table 5-11); 10-day film hold; maintenance doses at turnover. pH bands 8.5–9.5 (Mo) and 7.5–8.5 (polysilicate + aluminium intersection).

**3. `acceptance_matrix.csv`** — 96 rows: RINSE (conductivity ≤363 µS/cm, pH 7.5–8.5), PASSIVATION (inhibitor residual ≥40 ppm, pH), DISCHARGE (pH ≥5.0, temp ≤120°F at MH-14), TURNOVER (maintenance residual, bacteria ≤1000 CFU/mL) — each with document + clause.

**4. `schedule.csv`** — 50 activities, verified conflict-free across 2 crews and 3 skids (FS-1200-A starts hour 48 per SI-05); chem complete by day 22, passivation charges by h816, 240-h holds end by day 44, fills/strainer removal by day 47; daily water ≤92,000 (≤61,000 days 2–3, ≤30,000 day 6 — verified per calendar day).

**5. `resources.json`** — skid assignment, water profile (771,188 gal draw: 763,298 metered + 7,890 trucked), discharge profile (686,679 effluent; 538,616 sewer ≤540,000 cap, margin 0.003; 148,063 hauled), power check (all panels OK), chemical orders by lead time, cost total **$191,991.62** (skid $38,440; crew 136 shifts $111,520; water $4,889; sewer $4,524; hauling $24,875; chemicals $7,744).

**6. `constraint_register.csv`** — 97 rows covering all applied requirements at clause granularity (23 25 16, 23 21 16, SW-01/03 Rev B/04, SI-04/05, RFI-031, VD-01/02/05/06, UFC 3-230-13, DOE-HDBK, 40 CFR 403, 29 CFR 1910.1200, CX-01/02); no superseded/cancelled citations (M-PID-103 Rev A, UFC 3-240-13FN, old SW-03 recorded as rejected only in MOP.md).

**7. `MOP.md`** — design basis with the required `GOVERNING CONSTRAINT <circuit>: rinse (margin …)` lines (margins 0.004–0.026, the tightest permitted form — rinse conductivity endpoint), conflict resolutions (RETAIN vs DRAIN, UFC criterion dual reading, Table 5-11 vs paragraph pH, local-limit defects, sewer-cap overflow policy, FS-1200 delivery), and a 29 CFR 1910.1200 hazard-communication section.

**Verification performed:** zip integrity OK; schema/enum/numeric parse on all CSVs; zero fatal placeholder cells; all stage tokens and skid IDs valid; schedule water sum 771,188 matches flush_plan and the cl.3.9 accounting (draw − ΣVs = effluent = sewer + haul); no crew/skid overlaps; all milestone deadlines met with margin; register recall 97 rows with no bad document citations.