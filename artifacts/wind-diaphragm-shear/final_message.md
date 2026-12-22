**Deliverable:** `/filesystem/final_batch4__structural_task5_wind_diaphragm_shear__blind/output/submission.zip` (5 files, verified parseable).

## What each file contains

**1. `lateral_schedule.xlsx`** — nine worksheets, headings exactly as the template, every row complete (no blanks/placeholders):
- `DeckZones` 12 rows · `ChordSchedule` 12 · `Piers` 73 · `ShearWalls` 72 · `Diaphragm` 216 · `Chords` 144 · `Drift` 24 · `Convergence` 3 · `Cost` 4 (summing to $293,357.15).

**2. `diaphragm_plan.dxf`** — building grid in feet, all seven required layers populated (S-DIAP-SHEAR envelope diagrams + station values, S-DIAP-ZONE with deck codes, S-WALL-REAC reactions for TRANSVERSE and LONGITUDINAL, S-CHRD/S-COLL, S-GRID, S-ANNO-TEXT stating the loads are ASD).

**3. `constraint_register.xlsx`** — `Register`, 147 rows, 21 adopted documents (Criteria Rev 2 at clause granularity, WT-2026-07, TS-2026-02, AHJ, ALTA, SR-2026-118, IFC, A-101/A-301/S-201/SJ-201, PC-S02, CDS-B36, KRS-CH, KRS-CN, OBD, Spec 01 33 00, UFC 3-301-01 Tables 2-1/2-2, 29 CFR 1926.704/757, T-204); superseded revisions and the Building A1 study appear only as rejected, never as a basis.

**4. `calculations.pdf`** — 6 pages, letter portrait: wind pressures, parapet cantilever transfer, line loads, DIAPH-MT + VE-1, unit shears, reactions, chord forces, drift, deck, connections, convergence, cost, margins, design basis.

**5. `design_basis.md`** — the two Spec 01 33 00 tables (9 items incl. Kzt 1.19, Ke 0.86708, q_h 28.746 psf, screen wall 36.00 ft, as-built opening S14, 0.6W, ω_d 2.35, DIAPH-MT, L2; governing scenario per line) plus 12 documented conflicts and resolutions.

## Key results (ASD = 0.6W, level L2, H = 5 ft)

| check | achieved | limit | margin |
|---|---|---|---|
| Diaphragm deflection | 0.322 in | 0.55 in | **41.5 %** |
| Pier drift | 0.0367 in | 0.840 in | **95.6 %** |
| Deck unit shear / ASD capacity | 0.46 | 1.00 | **54.0 %** |
| Chord/collector / allowable | 0.51 | 1.00 | **49.1 %** |
| Embed demand / E1 capacity | 0.83 | 1.00 | **16.9 %** |
| Panel base connection (E201) | 12.30 kip | 14.00 kip | **12.1 %** |
| Mesh convergence L2→L3 | 0.42 % | 5 % | **99.6 %** |
| Deck types | 4 | ≤ 4 | at limit |
| Installed cost | $293,357 | $310,000 | **5.4 % under** |

VE-1 reproduced within 0.6 % on every published quantity (240/273, 20.00 kip, 10.00/10.00, 185.26 plf, 2.563 kip, 0.1679 in); an independent re-analysis reading only the submitted schedules reproduces every reported reaction, station shear, chord force, deflection and the cost to <0.1 % of the acceptance tolerance.