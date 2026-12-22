The deliverable package is complete and verified. Final summary:

## Deliverable

`/filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/output/submission.zip` (136 kB, 8 files at the archive root):

| file | contents |
|---|---|
| `CT_SCHEDULE_{CUP,ANNEX,LAB}.dxf` | Layer `M-CTWR-SCHD`: 60/60/49 `TEXT` entities in `<TAG> <KEY> <VALUE>` form (11 keys per cell row + 14 `PLANT` keys); layer `M-CTWR-PLAN`: exactly 4/4/3 closed `LWPOLYLINE` support-frame outlines in M-401 Rev C plan coordinates; layer `G-TBLK`: title block with `REVISION 0` |
| `CT_CALC_{CUP,ANNEX,LAB}.xlsx` | `DesignPoint`, `OffDesign` (180 bins, all 17 columns numeric, hours = 8760.0), `WaterBalance`, `Energy`, `LifeCycleCost` — all schema keys present, no text-in-numeric cells |
| `constraint_register.csv` | 200 rows, columns `id,document,clause,requirement,value,items_bound`, 31 adopted documents, each row at clause/table granularity; no superseded, cancelled or non-adopted document cited as authority |
| `design_basis.md` | Governing documents, the three `CONFLICT n:` lines, the three `GOVERNING CONSTRAINT` lines, method, margins and judgement calls |

## Selected plants (achieved, not scheduled, values)

| | cells | model | gpm | floor/offset °F | COC | peak kW | annual makeup kgal | LCC $ | net savings $ |
|---|---|---|---|---|---|---|---|---|---|
| CUP | 4 | CTX-0600-S | 1800 | 60 / 12.25 | 4.14 | 518.5 | 8,402 | 5,647,716 | **+243,351** |
| ANNEX | 4 | CTX-0900-S | 2850 | 75 / 9.00 | 4.72 | 586.6 | 12,599 | 8,095,486 | −195,727 |
| LAB | 3 | CTX-0900-H | 2025 | 55 / 8.50 | 3.87 | 633.1 | 14,495 | 7,770,692 | **+293,044** |

## Key results and margins

- **Weather basis:** 1.0 % annual WB = 75.0 °F → design 80.0 °F (UFC 3-410-01 2-4.2.4); 0.4 % WB = 76.0 °F → failure case 81.0 °F (PBS-P100 5.1.3); 99.6 % DB = 41.0 °F > 32 °F → `BASINHEATER NO`.
- **Governing constraints:** CUP `electrical capacity` 0.0179 (vs structural 0.0250); ANNEX `water allocation` 0.0001 (vs electrical 0.0058); LAB `electrical capacity` 0.0125 (vs structural 0.0162, a tie).
- **Envelope verified at every bin:** WFR 0.750–0.792, range 5.5–20.1 °F, approach 8.5–46 °F, L/G ≤ 3.8; entering CW always inside the machines' 60/75/55–95 °F limits; design point and redundancy (ECT 87.9/86.2/90.2 °F, capacity 918/969/1234 tons ≥ design load) both met.
- **Siting:** every support frame inside one framing zone (min psf 117.0 vs 120/124/126 allowable), ≥ 6 ft from the equipment-zone boundary and adjacent cells, > 25 ft from both OAIs, 4.0 ft roof-to-basin.
- **Evaporation formulation:** `LOSS-FACTOR` declared and used throughout the water balance and allocation checks (SATURATED-EXIT would put ANNEX over its firm allocation); the LCC prices SATURATED-EXIT as EC-01 ¶6 directs, and those quantities are reported alongside.
- **LCC basis:** 3.0 % real discount rate, 26-yr study period (1 + 25), UPV*elec 15.3352, UPV*water 21.7770, UPVnonfuel 16.9060; LCC = investment + PVs − salvage and NS = basic-design LCC − LCC both recomputed and exact.
- **Residual risk recorded in the basis:** the ANNEX water margin and the CUP/LAB electrical margins are small by construction — the plants are sized to the document limits, which is what the highest-net-savings objective produces; ANNEX has no net savings because the redundancy and allocation requirements force a fourth cell and a high design flow the in-kind basic design does not carry.