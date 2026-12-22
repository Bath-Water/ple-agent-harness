The package is complete and verified. Final deliverable is at `/filesystem/electrical__lv_cable_sizing__blind/output/submission.zip` (5 files, 62 kB).

## Deliverables

| File | Content |
|---|---|
| `wire_schedule.csv` | 32 circuits, exactly the 27 required columns, no placeholders |
| `E-621_wire_schedule.dxf` | Title block (PROJECT NO. P-4210 / SHEET NO. E-621), header row, 32 TEXT lines each starting with the circuit designation and carrying the 27 columns in order, abbreviation list, 6 notes |
| `calc_book.xlsx` | `front_sheet` (57 parameters incl. all 17 required), `duct_assignment` (11 set/duct rows), `cost_ledger` (57 lines, material + labour, adjustment line, `Total`) |
| `design_basis.md` | ```json block (codes_of_record / environment / sources / voltage_drop / cost / duct_assignment / mutual_heating_rise_k) + 8 narrative sections |
| `constraint_register.xlsx` | 190 rows (153 HARD / 37 SOFT), one requirement and one clause per row |

## Design of record

- **Codes:** NFPA 70 **2023**, IBC **2024**, adopted by **UFC 1-200-01**; precedence = most restrictive governs; EDS-26 Rev 2, E-601 Rev A and the Meridian datasheet registered as non-governing.
- **Environment:** 42 °C outdoor (106.8 °F max normal, rounded up), 46 °C roof (+4 K), 27.45 °C earth (mean 76.0036 °F + 3 K), backfill **0.60** K·m/W (native 0.95 rejected, registered), concrete 0.55, S = 1030 W/m².
- **Voltage drop:** starts at T-1 secondary lugs; **no reset at K-13** (3-2.7.4.5.3); 3 %/3 %/5 % cumulative. Feeder chains spend 1.407–2.748 %; 10 LP-1 branches inherit 2.748 %.
- **Service entrance:** sized on the **2000 A main bus** (not the 1600 A device): 6 sets × 500 kcmil Cu, EGC 300 kcmil each. VD load 1600 A (reading stated).
- **Ducts:** DB-1 has **10 of 12 ducts available** (D11/D12 reserved) — SE-1 in D2·D3·D4·D5·D9·D10, F-10 in D1·D8; DB-2 3 of 4, F-05 in E1·E2·E3. Mutual heating **26.13 K** (SE-1), 24.42 K (F-10), 1.54 K (F-05) — this is what forces six service sets.
- **Standardisation:** 5 large sizes — 4/0, 300, 350, 500, 600 kcmil.

## Key margins (all hard constraints met)

| Check | Achieved | Limit | Margin |
|---|---|---|---|
| Ampacity vs design current (worst, F-02) | 403 A | 400 A | 0.74 % |
| Own voltage drop (worst) | 2.347 % (B-17) | 3 % | 21.8 % |
| Feeder cumulative (worst, F-07) | 2.748 % | 3 % | 8.4 % |
| Branch cumulative (worst, B-17) | 4.928 % | 5 % | 1.4 % |
| Fire pump FLA / locked rotor | 1.339 % / 2.713 % | 5 % / 15 % | 73 % / 82 % |
| Conduit fill (worst) | 19.2 % | 40 % | 52 % |
| Jam ratio | 4.25–5.94 | outside 2.8–3.2 | clear |
| Tray OD sum | 12.206 in | 16.20 in | 24.7 % |
| Distinct large sizes | 5 | 5 | 0 % |
| Duct-bank ampacity (SE-1) | 2247 A | 2000 A | 11.0 % |

## Cost

**$160,726.39** installed = material $104,877.36 + labour $55,849.03 (conductor $99,117.28 net of the 6 % campus break, terminations $13,893.50, raceway $47,715.60). Total conductor **40,888 ft** ≥ 38,000 ft, so the 6 % deduction (−$6,326) is taken as its own ledger line. The package is the global optimum of an exhaustive search over duct-bank assignments, tray grouping, the shared voltage-drop budget, aluminium/copper per circuit and all five-size standardisation subsets.