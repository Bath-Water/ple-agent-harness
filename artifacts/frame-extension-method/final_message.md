The method package is issued and archived. Final summary:

## Deliverables — `/filesystem/field_eng__constructability_4d__blind/output/submission.zip`

| file | content |
|---|---|
| `construction_sequence.csv` | **294 rows** — every issued activity, one per row, `activity_id` preserved, issued durations/crane hours/crew/logic, whole days from 0, `finish = start + duration` |
| `stability_check.csv` | **42 rows**, one per zone-lift, keyed by (level, zone), `temporary_bracing`, verdict `pass` |
| `occupancy_report.csv` | **42 rows**, days and totals replay exactly from my own sequence |
| `temporary_works.json` | designer, drawing ref, **42 zone-lifts** × (shoring, reshore, scaffold, bracing, crane), every verifier-read field populated |
| `constraint_register.csv` | **182 requirements** across TWP-09 rev C (66), 29 CFR 1926.451/703/250/34/1408/450, plus the catalogues and design basis, each with document, clause, value, unit, items bound |
| `method_note.md` | **1 730 words** — governing-document hierarchy, striking/reshoring method, per-zone governing constraint, margins, CC BY 4.0 attribution |

## Engineering result

- **Programme**: 42 zone-lifts / 294 activities, completion **day 201** vs TWP-09 3.3's day 250 → **19.6 % margin**; live logic plus an added clause-7.2 dependency (nothing of a zone-lift starts before the one below is finished, SCST included).
- **Striking/reshoring**: every slab reshored to RS-16 @ 8 ft and struck at the mix age (7 d M40-PUMP, 4 d M50-HE); reshore out at pour + 28 d. Without reshoring the yard would need ≈346 days.
- **Shoring**: SP-16 throughout (SP-13's 13 ft can't make the 13.84 ft extension), 3.5 ft grid at 387.6/397.6 psf, **4.0 ft at 372.6 psf → 5 961.6 lb vs 6 000 lb rated (0.6 % margin)**.
- **Scaffold**: SF-3, planks 3 / 3 / 5 by light / medium / heavy duty (4 × MIL plus self-weight), platforms 28.5 / 47.5 in (≥ 18 in), 42 in guardrail, 12 in front gap, ties at 13 ft (L3), 13/32.5/45.5 ft (L4) — worst height:base 17.36 with the top tie inside the 4:1 height.
- **Bracing**: XB-1, 2–3 braced bays chosen at ≥ 1.1 × the 2 % notional demand (worst 85 % utilisation).
- **Plant**: crane on CP-W/CP-C/CP-E, radii 43–82 ft, worst pick 13,665 lb against 16,114 lb (85 %), option 3, 10 ft Table A clearance, demarcated radius 140 ft ≤ 145 ft.
- **Shared limits** (all met every day): crane 9.66/10 h, gangs 6/8, soffit incl. 25 % reshore **3 586/3 600 sf**, scaffold face 108/120 ft, laydown 15/16 units, stair cores shored 1/1, one zone-lift at a time per zone.
- **Price**: mean 980 units per zone-lift (temp works 602 + 4 units/day × mean finish day 95).