The deliverable package is complete and verified at `/filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/submission.zip`.

## Deliverables

**`output/submission.zip`** (55,054 bytes) contains, at the zip root:
- **`conveyance_study.xlsx`** — 11 sheets, exactly the template sheet names and row-1 headers: Items (7), Segments (27), Structures (25), Pulls (17), Alternatives (34 = every conveyance type for every item, each with admissible Y/N and governing clause), Takeoff (766 priced lines), LaborRates (9), EquipmentRates (10), Markups (9), Register (50 requirement rows at clause granularity), Findings (5).
- **`conveyance_study_report.md`** — 11 sections: recommendation summary, all alternatives priced, per-item designed routes, labor/equipment/markup tables, requirements register, findings, route segments, structures, and the pulling plan.

## Key results (recommended design per item, lowest total project cost among permitted types)

| Item | Type | Cable | Sets | Length | Total cost | $/LF |
|---|---|---|---|---|---|---|
| C01 | CEDB | 350 kcmil | 2 | 868.7 ft | $391,865 | 451.1 |
| C02 | CEDB | 350 kcmil | 2 | 847.0 ft | $385,179 | 454.7 |
| C03 | CEDB | 350 kcmil | 1 | 312.0 ft | $94,825 | 303.9 |
| C04 | OH | 1/0 ACSR | 1 | 1,293.9 ft | $197,945 | 153.0 |
| C06 | OH | 1/0 ACSR | 1 | 1,658.7 ft | $190,990 | 115.1 |
| C07 | OH | 1/0 ACSR | 1 | 575.2 ft | $102,904 | 178.9 |
| C05 | EMT | 2/0 | 2 | 359.1 ft | $131,785 | 367.0 |

**Hard-gate margins:** ampacity: C01 +1.6% (650 vs 640 A), C02 +16.1%, C03 +2.5%, C04/C06/C07 +63–390%, C05 +10%; every pull tension ≥84% below the 0.006 lb/CM (4,200 lb) limit and SWBP 400–600 lb/ft ≤ 600 lb/ft limit; jam ratios 3.51/3.52 outside the 2.8–3.2 band; fill 24–25% ≤ 40%.

**Basis:** CE ductbank with HDD bore at the Mission Drive crossing (C01/C02, bus A/B corridors ≥20 ft apart); OH outside the industrial/crane areas with underground risers (C04/C06/C07); EMT above the MB-1 suspended ceilings with firestopping (C05, since enclosed tray fails the 14-in COR-1D headroom). Roll-up per RFP 3.6: JOOH 9.5%, HOOH 4.5%, weighted-guideline profit 7.949%, bond 1.2758% effective, escalation 1.0190 (UFS 3-701-01 Table 4-2, midpoint/study), contingency 5%, SIOH 5.7%; labor loaded per 29 CFR 1.6 Mod 5 with 7.65/0.6/3.4 + WC burden; material = quote × (1+waste) × PPI 1.0238 × 1.095 tax. Alternatives K–U and LaborRates loaded rates are live formulas referencing the Takeoff and Markups cells; the workbook was fully re-parsed and all sums, formulas, enums, and header schemas verified against the template.