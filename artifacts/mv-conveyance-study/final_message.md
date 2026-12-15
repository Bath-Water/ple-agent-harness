The package is complete and validated. Final state:

**Deliverable:** `/filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/submission.zip` — contains `conveyance_study.xlsx` (11 sheets, 34 alternatives, 418 takeoff lines) and `conveyance_study_report.md`.

**Key results (recommended per item):**

| Item | Rec | Cable | Sets | Ampacity margin | Route (ft) | Total cost | $/LF |
|---|---|---|---|---|---|---|---|
| C01 | CEDB | 2×350 kcmil | 2 | 678 A vs 640 A (+5.9 %) | 811 | $300,422 | 370 |
| C02 | CEDB | 2×350 kcmil | 2 | 631 A vs 560 A (+12.7 %) | 1,056 | $400,276 | 379 |
| C03 | CEDB | 1×350 kcmil | 1 | 400.3 vs 400 A | 341 | $57,782 | 169 |
| C04 | CEDB | 1×1/0 | 1 | 215 vs 60 A | 1,161 | $312,341 | 269 |
| C05 | RMC | 1×500 kcmil | 1 | 245 vs 200 A (+22.5 %) | 383 | $102,105 | 267 |
| C06 | CEDB | 1×1/0 | 1 | 201 vs 40 A | 1,656 | $365,933 | 221 |
| C07 | CEDB | 1×1/0 | 1 | 201 vs 120 A | 571 | $131,114 | 230 |

All site items are concrete-encased ductbank per PCSFA-IEDS 4.2 / UFC 3-550-01 3-11.2.1; UEDB/DBC/HDD-as-entire-run not permitted (IEDS 4.2, 4.3), OH not permitted (IEDS 4.1), each still priced per RFP 1.4. C05 is RMC because EMT 4-in cannot hold 500 kcmil within 40 % fill and no larger EMT exists.

**Verification completed:** template headers match exactly; every item has exactly one recommended row; live formulas in Alternatives (K–U reference Markups) and LaborRates `loaded_rate`; no placeholder tokens; pulls computed per TD-15AL-133 Rev 3 / approved submittal (tension ≤ 6,000 lb, sidewall 600 lb/ft, fill ≤ 40 %, jam outside 2.8–3.2); roll-up per RFP 3.6 with ACF 1.16, JOOH 9.5 %, HOOH 4.5 %, profit 7.9494 %, bond 1.05 %, escalation 1.0194, contingency 5 %, SIOH 5.7 %. Register (33 rows) cites each governing document/clause; Findings (4 rows) report the W-12 depth discrepancy (SUE vs C-101), F1 pickup (E-001 vs PDS Rev D), B-7/B-10 soil classification, and sidewall catalogue-vs-submittal conflict.