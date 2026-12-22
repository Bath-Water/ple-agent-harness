The submission is complete and validated. Final package is on disk at:

**`/filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/submission.zip`** (contains `conveyance_study.xlsx` and `conveyance_study_report.md` at the zip root).

## Deliverables

**`conveyance_study.xlsx`** — all 11 template sheets with the exact template headers (verified against `templates/conveyance_study_TEMPLATE.xlsx`):
- **Items** (7), **Segments** (50), **Structures** (20), **Pulls** (19), **Alternatives** (34 = 5 types × 6 site items + 4 types × C05), **Takeoff** (1,360 priced lines), **LaborRates** (9), **EquipmentRates** (10), **Markups** (9), **Register** (214 requirements), **Findings** (19).
- All 374 `Alternatives` cells K–U are live formulas (SUMIFS/SUM/arithmetic referencing Takeoff and Markups); all 9 `LaborRates.loaded_rate_usd` cells are formulas. Formulas were independently recalculated with a formula engine and reconcile to the submitted geometry and to the Items totals.

**`conveyance_study_report.md`** — executive summary, admissibility rationale per type with deciding clause, complete basis of estimate (wage/labor/equipment/material/PPE basis), roll-up and profit computation, superseded-document disposition, per-item recommendation with hard-constraint margins, all-type cost tables, take-off tables, structures, pulling calculations, findings and the register.

## Key results (total $1,672,755)

| Item | Recommended | Cable / sets | Route (ft) | Total project cost | $/LF | Governing margin |
|---|---|---|---|---|---|---|
| C01 | CEDB | 2 × 500 kcmil | 940 | $286,544 | $304.83 | ampacity 663 A vs 640 A (+3.6 %) |
| C02 | CEDB | 2 × 500 kcmil | 1,270 | $400,823 | $315.61 | ampacity 631 A vs 560 A (+12.6 %) |
| C03 | CEDB | 1 × 350 kcmil | 490 | $72,710 | $148.39 | ampacity 410 A vs 400 A (+2.5 %) |
| C04 | CEDB | 1 × 250 kcmil | 1,284 | $327,351 | $254.95 | ampacity 330 A vs 60 A; SC 16.6 vs 14.2 kA (+16.9 %) |
| C05 | RMC | 2 × 250 kcmil | 400 | $229,162 | $572.91 | ampacity 320 A vs 200 A; pull 2,221 lb vs 3,000 lb |
| C06 | OH | 1/0 ACSR | 1,972 | $157,949 | $80.10 | ampacity 196 A vs 40 A |
| C07 | CEDB | 1 × 250 kcmil | 651 | $198,216 | $304.47 | ampacity 330 A vs 120 A; SC 16.6 vs 14.2 kA |

UEDB and DBC are excluded by IEDS Rev 3 4.2, HDD by UFC 3-550-01 3-11.4.1/IEDS 4.3 (crossings only), OH by IEDS 4.1 inside the industrial area (admissible only for C06, whose route lies outside it), EMT by UFGS 26 20 00 3.1.6.7, tray types by UFC 3-520-01 Table 3-1 and the 14-in ceiling space at COR-1D (A-501). All pulls satisfy tension (0.006 lb/circular mil on two conductors) and the approved 600 lb/ft SWBP limit; every ductbank carries ≥ one-third spare ducts; every excavation ≥ 5 ft has a protective system; manholes are ≥ 50 ft from pavement and ≥ 200 ft from FP-1 and outside tree protection zones.

Key findings reported with corrections: PDS Rev D F1 640 A over E-001's 560 A; Mod 5 wage determination with a stale electrician rate (used the newer Mod 2 rate); approved submittal SWBP 600 lb/ft over the 1,000 lb/ft catalogue value; 25 °C earth-ambient correction applied to the 20 °C ductbank tables; SUE W-12 measured at 56 in vs the 72-in record; B-7/B-10 granular/groundwater soils are Type C not Type B; the Government Estimate Template's 1.16 area cost factor not applied per UFS 3-701-01 4-1.1; and superseded Amd 0001, IEDS Rev 2 and PDS Rev C not used.