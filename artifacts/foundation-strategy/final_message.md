The submission is complete. Final package: `/filesystem/dc_structural__foundation_strategy__blind/output/submission.zip` (42.8 kB, six files at archive root).

## Deliverables

| File | Content |
|---|---|
| `foundation_geometry.json` | 6 pads × 6 foundations in the BIM Parameter Standard Rev 2 shape. Project: `frost_depth_in` 42, `afi_100yr_F_days` 556, campus total $441,455. Per pad: bearing depth, FS, occupancy, improved flag, sulfate %, class, exposure classes, f'c, max w/cm, dewatering days, governing constraint. Per foundation: B, L, t (3-in grid), bearing stratum, rebar ratio/bar/spacing, q_net, q_allow_net, settlement, pier data; W1 also carries `sliding_fs`, `eccentricity_in`, `uplift_fs`. |
| `ground_improvement_plan.json` | n_s = 10, 30-in piers, 2 rigs, $80,000 mobilisation, pads improved CR-P1/CR-P2/CR-P4/CR-P6, RIG-1 (P1, P2) · RIG-2 (P4, P6), 1 modulus test per improved pad, k_g 165/140/195/155 pci, treatment depths 8–9 ft, total pier LF 744/761/456/737. |
| `foundation_schedule.xlsx` | 36 rows on the owner's template, exactly matching the geometry JSON. |
| `foundation_feasibility_matrix.md` | Per pad: demands (D+L, 1.2D+1.6L), bearing check (q_net, q_allow, utilisation), settlement, AD to next unit, pier design, W1 sliding/overturning/uplift, governing constraint, and the spread-only vs improved cost decision for both alternatives. |
| `constraint_register.xlsx` | 96 substantive rows first (88 HARD / 8 SOFT) + 21 supplementary, on the template; document + clause/table/equation + value for every family. |
| `design_basis.md` | Opens with the fenced `json` block (frost, per-pad decisions and both costs, campus, rejected criteria), then 8 narrative sections. |

## Key engineering results

- **Frost**: current 1981-2010 AFI at USC00444909 = **556 F-days > 500 → 42 in** minimum bearing depth (superseded 1951-1980 = 416).
- **Bearing**: Terzaghi, Meyerhof and Brinch Hansen from UFC 3-220-20 Eq. 5-15/Tables 5-2, 5-5, 5-6, 5-8; groundwater correction (5-3.2) at P1/P2/P4/P6; the **least of the three** reported. FS 3.5 (P1, P2, P3, P6), 3.0 (P4), 2.5 (P5) per UFC 3-220-01 Table 2-3.
- **Settlement**: RFI-019 layered elastic compression (2V:1H, 0.25 ft layers, to max(4B, 40 ft)); two-layer FHWA GEC 13 (Eq. 5-12/5-13/5-14) for improved pads.
- **Programme**: CR-P1, CR-P2, CR-P4, CR-P6 improved; CR-P3, CR-P5 shallow spread; **2 rigs** (max 2 pads per rig) → $80,000. Total **$441,455**.
- **Margins**: max settlement 0.929 in vs 1.0 in (7 %); max angular-distortion utilisation 0.88 of 1/500; q_net/q_allow ≤ 0.999; min sliding FS 2.94 vs 2.0; e = 6.40 in vs B/6 ≥ 12.5 in; min uplift FS 3.01 vs 1.5; R_a 0.332–0.385 vs ≥ 0.33; top-of-pier stress ≤ 14,030 psf vs 18,000; treatment depth 8–9 ft in [8, 25]; all widths ≥ minimum, all thickness ≥ 12 in, all depths multiple of 3 in and ≥ frost.