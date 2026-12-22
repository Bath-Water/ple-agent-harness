The deliverable is complete and has been verified end-to-end. Final summary:

## Deliverable location
`/filesystem/final_batch4__structural_task7_roof_deck_design__blind/output/submission.zip` (all four files at the archive root, zip integrity OK)

## 1. `deck_design.xlsx`
| Sheet | Content |
|---|---|
| **Zones** | 11 rectangles, 2 zones: **Z1** 18 gage / 36/9 / SCREW-10 / 4 per span (31,248 sf), **Z2** 22 gage / 36/9 / SCREW-10 / 3 per span (10,944 sf). All boundaries on the 6 ft module, no overlap, full coverage |
| **DesignBasis** | 17 keys: PG 63, CE 0.90, CT 1.00, IS 1.10, PF 43.66 psf, γ 22.19 pcf, LR 20 psf, qh 29.93 psf, A_ZONE 42,192 sf, SDS 0.44, IE 1.25, R 3.25, W_seismic 26.73 psf, Fpx 195.4 kip, Wind 118/152 kip, **semi-rigid** |
| **Drifts** | MEP-PH-1 W 104.28 psf (x 41.2–60.0); SCR-N S 89.46 psf (y 147.5–163.7); PARAPET N 34.01 psf (y 167.7–180); RTU-1 E 98.17 psf (x 36.0–53.7) |
| **CalcSummary** | Z1 governs on S02 (gravity, MEP drift), Z2 on S09 (uplift) |
| **Diaphragm** | S05–S08, S10 with shear, diaphragm deflection, chord and collector forces |
| **BOM** | deck area 18/22 gage, 21,096 support fasteners, 8,768 sidelap connectors |

## 2. `roof_deck_plan.dxf`
Feet, grid coordinates: 11 closed `LWPOLYLINE` on `S-DECK-ZONE`, 2 `TEXT` labels on `S-DECK-TEXT` (each inside its zone), joists/girders/edge angle/braced bays on `S-FRAMING`, 3 framed openings on `S-OPENING`.

## 3. `constraint_register.xlsx`
150 rows, one document per row, ≤3 clauses and ≤8 numbers per row, 19 adopted documents (EOR-DC-RD-01 Rev 2, NORDECK 2026, LAT-2026-003, UFC 3-301-01, UFC 1-200-01, 29 CFR 1926/1910, SNOW-2026-014, CP-RD-2026, stock sheet, OBD, model note, S-101/S-501/A-201/M-401, schedules, T-118). Superseded Rev 1, A-201 Rev B and the 2019 Butte archive design are recorded as rejected in the narrative only.

## 4. `design_basis.md`
Document hierarchy and conflict resolutions, snow/seismic/wind bases, the in-plane FE model (panels, bars, springs, load path check), classification, zoning rationale, verification and cost.

## Key results and margins (limit − achieved)/limit
| Requirement | Achieved | Limit | Margin |
|---|---|---|---|
| Gravity strength Z1 (S02) | 160.9 psf | 177 psf | **9.1 %** |
| Gravity deflection (snow) | 0.27 in | 0.30 in | **9.1 %** |
| End reaction / bearing | 386 lb/ft | 2,310 lb/ft | 83 % |
| Diaphragm shear (S08) | 893 plf | 1,040 plf | **14.1 %** |
| In-plane deflection | 0.82 in | 1.60 in | **48.6 %** |
| Chord force | 26.5 kip | 38.0 kip | 30 % |
| Collector force (Ω₀, S10) | 53.1 kip | 58.0 kip | **8.5 %** |
| Uplift zone 3 corner | 101.2 psf | 126.1 psf | 19.7 % |
| Uplift zone 2 (22 ga) | 74.2 psf | 80.0 psf | **7.3 %** |
| Zoning rules | 2 gages, 2 patterns, 2 zones, 11 rects | 2 / 3 / 12 / 14 | ✔ |
| Attachment rule 10.4 | 0 violations | – | ✔ |
| Procurement | 18 & 22 gage only (4 & 2 wk) | 9 wk | ✔ (16 gage excluded, 14 wk) |

Installed cost at the CP-RD-2026 rates: **≈ $227,100** (vs ≈ $232,900 for a uniform 18 gage alternative); the load-path regularisation springs carry 0.02–0.04 % of the applied force in every scenario.