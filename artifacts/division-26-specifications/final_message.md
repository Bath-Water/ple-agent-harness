The package is complete and validated. Final summary:

## Deliverable
`/filesystem/final_batch4__electrical_task8_electrical_specs__blind/output/submission.zip` (199 KB) containing:

**`specs/` — six Division 26 sections** (each a UFGS master rendered to literal-text paragraphs: `SECTION nn nn nn`, title, date line, `PART 1   GENERAL` / `PART 2   PRODUCTS` / `PART 3   EXECUTION`, typed article/paragraph numbers, specifier notes and foreign-agency text stripped, every bracket resolved, Army options only, `-- End of Section --` last):

| file | paras | key project content |
|---|---|---|
| `26_05_73.docx` | 113 | SKM PowerTools + native model files (IES‑26 9.2); PE with 5 years who seals (SOW 3.5); scope = 11 buses, normal + generator source, UP‑4410 Rev 2; G‑AE reviewer codes |
| `26_20_00.docx` | 853 | copper only, XHHW‑2/THHN; raceways per IES‑26 4.5; 40 % fill; VD 3 %/2 %; 22 kA (480 V) / 10 kA (208 V) panelboards; transformer efficiencies 98.99/98.95/98.72 %, T‑C1 K‑13 low‑sound; 10 Ω + ground ring; SPD at MSB & LC1; seismic delegated design; transformer and panelboard schedules |
| `26_24_13.docx` | 469 | 480Y/277 V, 2000 A bus / 1600 A main, **22 kA** (calc 20.59 kA), energy‑reducing maintenance switch, Form 9S / C12.20‑0.2 meter on Modbus TCP, service SPD, 4 h training |
| `26_32_15.docx` | 1098 | 150 kW / 187.5 kVA, ISO 8528 **G2**, 15 % dip / 3 s / 5 % frequency, 96 h UL 142 double‑wall tank, NFPA 110 Class 96 Type 10 Level 1, 72 dBA @ 23 ft, 40 CFR 60 IIII, 4 h load bank, 5‑yr warranty, 8 h training, annunciator Room 101 |
| `26_36_23.docx` | 264 | ATS‑L Article 700 bypass‑isolation 100 A; ATS‑E Article 702 260 A, 30 s later; 4‑pole open transition with in‑phase monitor; 22 kA; 5‑yr, 4 h |
| `26_51_00.docx` | 467 | 3500 K / CRI 80, 120‑120‑90 lm/W, 0‑10 V, stand‑alone controls only, 90 min, LLF 0.81 + 10 % margin, 13 application criteria, LPD 0.285 limit, 10‑yr warranty, luminaire schedule (393 luminaires) — **no Contractor photometric plan** |

**`design_basis.xlsx`** — 9 sheets (7 required): Sections 6, Feeders 17, ShortCircuit 11, Photometric 36, StepLoad 2, Register 128 clause-level rows, Findings 14; plus WholeBuilding and Narrative (documents read and rejected).

## Key results with margins
- **Feeders** (FDB‑01): all 17 meet ampacity, VD and 40 % fill. Worst VD 1.57 % (MSB vs 3 %); worst emergency feeder 1.45 % (GEN‑ATSL vs 2 %); worst fill 37.7 % (LE1 vs 40 %). MSB 3 sets 600 kcmil (1260 A ≥ 1250 A), HM1 350 kcmil (310 ≥ 310), etc.
- **Model error found**: LE1's modelled 1.25 in EMT admits no compliant conductor (51.3 % fill) → 1.5 in EMT required and recorded (F‑01).
- **Short circuit** (SCB‑01 method, UP‑4410 Rev 2): MSB 20.59 kA → **22 kA** specified (6.4 % margin, and > 14 kA UFC minimum); 480 V buses 19.55–20.27 kA → 22 kA; 208 V buses 3.24–6.42 kA → **10 kA** (UFC floor).
- **Photometry** (PCB‑01): all 36 spaces pass 0.9 × Minimum Average and 1.1 × uniformity; whole‑building LPD **0.268 W/ft²** vs 0.285 (6.0 % margin); 10 290 W / 38 400 ft².
- **Step load** (GSB‑01): **2 steps** (1 step infeasible at 19.0 % dip); max dip 10.25 % vs 15 % (31.7 % margin), recovery 1.42 s vs 3 s, 115.2 kW vs 150 kW (23.2 % margin).
- **Findings**: superseded UP‑4410 Rev 1 / SCB‑01 Table 2 / OPR Rev A / E‑601 Rev B, non‑compliant 35 % feeder sizes, one‑line motor list with non‑existent CT‑1/RTU‑1, E‑701 "fed from" errors, under‑lit rooms 102/116, LPD exceedance (0.294), IES‑26 vs OPR fuel conflict, 2 % vs 3 % VD conflict, and out‑of‑manual cross‑references — each with the correction applied.