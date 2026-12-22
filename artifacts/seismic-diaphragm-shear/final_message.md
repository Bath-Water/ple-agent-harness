All five deliverables are written, validated and zipped at `output/submission.zip` (no enclosing folder).

## Deliverables

| File | Content |
|---|---|
| `design_record.json` | Every template key populated (no placeholders): `sfrs = intermediate_precast`, `LRFD`, full seismic basis, as‑built piers, 12 deck zones, 20 collector lines, 4 wall‑line connection sets, conflicts, and all `reported` quantities |
| `diaphragm_plan.dxf` | E‑W and N‑S roof plans in feet on all seven required layers (audit: 0 errors): `w_px` arrows/labels, zone design shear + φSn per zone, `F_x` on all four wall lines, chord/collector/drag‑strut runs with axial forces, 12 zone boundaries with patterns, revision block and LRFD statement |
| `seismic_calculations.xlsx` | `WEIGHTS`, `BASE_SHEAR`, `DIAPHRAGM_FORCES`, `WALL_FORCES`, `PARAPET_ANCHORAGE`, `CHORD_FORCES` (exact template headers) + `DECK_ZONES`, `WALL_CONNECTIONS`, `COST` |
| `constraint_register.xlsx` | 182 rows, clause granularity, 26 adopted documents; no superseded document cited |
| `design_basis.md` | 10 sections: SFRS selection with clause, 9 conflicts resolved, analysis, per‑case forces, anchorage, governing check per wall line, cost, rejected alternatives |

## Key results

**Seismic basis** – RC III, Ie = 1.25, Site Class D (GEO‑2026‑071), SDS 0.44 / SD1 0.24, SDC D, Ta = 0.243 s, Cs = 0.1375, W = 2,270.5 kip, **V = 312.2 kip**, Fpx = 198.9 (E‑W) / 227.3 kip (N‑S); ρ = 1.0, Ax = 1.0.

**SFRS** – intermediate precast shear walls, R = 4, Ω0 = 2.5→2.0, Cd = 4 (UFC 3‑301‑01 Table 3‑1 row A.6); hn = 28 ft vs the 40 ft SDC D limit (margin 30 %). Ordinary precast is NP in SDC D; special precast costs ≈ USD 220 k more and cannot fit the cap.

**Analysis** – DAP‑2 Stage A verified exactly against Appendix A (kseg 1,279.4 vs 1,279.4; joint shears 0.2630/0.2527; axial 0.2630; isolated piers 769.2). Stage B plane‑stress FE (475 nodes, 392 elements, A′ = 1,740 kip/in, 2×2 Gauss) plus the flexible and rigid idealisations, 12 cases with accidental torsion and 100/30 combinations.

**Design margins** – deck: P4 in Z1/Z4/Z5/Z8/Z9/Z12, P3 elsewhere; worst D/C = 0.90 (763 vs 852 plf). Chords/collectors C1 (48.7 kip vs 92.7). Joint connectors JC1 × 1 (6.2 kip vs 18). Base tie‑downs BA2 (S, N) and BA3 (W, E) — D/C ≤ 0.85. Wall anchors WA2 @ 8 ft (1,284 plf vs 1,744). Subdiaphragm L/D = 50/20 = 2.5. Diaphragm deflection Cdδ/Ie = 3.3 in vs 4.0 in; drift 0.13 in vs 6.72 in; erection braces 12 kip @ 20 ft.

**Cost** – **USD 384,223** against the PROC‑114 cap of USD 395,000 (2.7 % under); premium 149,850 + tie‑downs 99,890 + deck 68,243 + chords 25,080 + joints 23,100 + anchors 18,060.