**Deliverable:** `/filesystem/CFDME-2025-041_transient_solve_disposition_revA.docx` — Word technical note, 23 pages, on The CFD ME letterhead, dated **10/10/2025**, with Reviewing Engineer and PE stamp blocks and the stamp boundary language “CFD thermal analysis only. Fire-resistance rating certified separately by others.” SI units throughout; no placeholders.

**Disposition**
- Attempt 3 is **rejected as a steady solve**. **No fourth steady attempt is authorized.**
- A transient `fireFoam` LES run of SOW Case 3.1-B (240°, 8 m/s at 20 ft) is authorized, subject to closure of the note’s non-conforming items.

**Residual plateau / frequency**
- Plateau: Ux initial residual 3 × 10⁻⁴ to 8 × 10⁻⁴ [-]; p 2 × 10⁻⁵ to 3 × 10⁻⁵ [-], exceeding the loosened tolerances by 3–8× and 2–3×.
- Physical plume: **f = 0.87 Hz, T = 1.15 s** (Cetegen–Ahmed, D = 3.0 m).
- Operator’s reading: ~1.15 s / ~0.87 Hz, i.e. **0.41 % difference (99.6 % agreement)**.
- Audit: 1,150 iterations at the delivered 0.01 s step would be 11.50 s (0.09 Hz, **896 % difference**); a fit of the printed Ux residual series gives ~1.45 s (0.69 Hz, **25.6 % difference**). The 0.41 % reading is not traceable to the printed data. The record does not fix the run’s time base.
- **No steady solution exists** (Modeling Standard rev 4 §4; §3.6). No time-invariant field exists for a plume that puffs at 0.87 Hz, and the steady HVAC/RANS family is not a permissible starting point.

**Delivered setup conformance**
29 items assessed: **7 conforming, 21 non-conforming, 1 pending**. Principal failures:
- Steady `rhoSimpleFoam`/SIMPLE and k-ε RANS route instead of `fireFoam` LES; the DWA aerospace case is carried forward contrary to §7.
- fvDOM 32 rays instead of the reference 4 angular directions / 2 bands at 2.5 µm.
- No temperature-dependent solid properties and no multi-region CHT (outer leaf, cavity, inner leaf, ties); tie–concrete refinement is 2×, not the required 4×.
- Entire controlDict steady/step-based; `adjustTimeStep no`, no `maxCo` or `maxDeltaT`, `writeControl timeStep`, `writeInterval 100` steps, and an 8.00 s run window.
- Validation: D = 118 min, S = 131 min, **E = +13 min**, u_val = ±9 min; |E| exceeds both the 11.8 min criterion and 9 min uncertainty. The client-revised D = 129 min is inadmissible under Validation Procedure rev 2 §6.

**Authorized time-control block (key values)**
`fireFoam`; `startFrom startTime`; `startTime 0 s`; `endTime 31.10 s` (23.09 s usable window + 8.00 s startup = 20.01 periods); `deltaT 0.001 s`; `adjustTimeStep yes`; `maxCo 0.9 [-]`; `maxDeltaT 0.01 s`; `writeControl adjustableRunTime`; `writeInterval 0.0461 s` (25.05 samples per 1.15 s period; exact max 0.046188 s); `writePrecision 8`.
- Differences vs Mulshi’s block: `endTime` 2000 iterations vs 31.10 s; `deltaT` 0.01 s vs 0.001 s; `adjustTimeStep` no vs yes; `maxCo` absent vs 0.9; `maxDeltaT` absent vs 0.01 s; `writeControl` `timeStep` vs `adjustableRunTime`; `writeInterval` 100 steps vs 0.0461 s; `writePrecision` 6 vs 8. All other entries unchanged.

**Margins**
- `maxCo`: 0.90 vs 0.9 → **0.0 % margin** (at the limit).
- `maxDeltaT`: 2.2 × 10⁻³ s vs 0.01 s → **78.0 %**.
- Write interval: 0.0461 s vs 0.046188 s → **0.19 %**.
- End time: 31.10 s vs 31.094 s → **0.02 %**.
- D*/dx = **7.52 [-]** within 5–10: 50.4 % to lower, 24.8 % to upper limit.
- Pope = **84 %** vs 80 % → **5.0 %** — on the study grid only.

**Mesh / verification / carry-forward**
- Attempt 3 ran on the **production fine mesh: 11,214,862 cells, 5 cell zones, domain top 40 m**, not the fluid-only study grid (11,196,000 cells, 60 m top).
- Verification covers D*/dx = 7.52 [-] and Pope = 84 % on the fluid-only study grid only. It does not cover the production conjugate mesh, tie regions, a post-solve Pope check, production time-step/Courant behaviour, or any GCI (GCI is invalid for LES).
- Carry-forward: geometry OAS-WUI-01_revC and production mesh topology; probe layout. Inlet values: `atmBoundaryLayerInletVelocity`, Uref = 8.0 m/s, Zref = 6.1 m, z0 = 0.03 m, d = 0.0 m, flowDir 240°, with matching `atmBoundaryLayerInletK` and `atmBoundaryLayerInletEpsilon`.

**Runtime projection**
- On the only recorded fine rate (40.00 s / 5 h 45 min = 1.9324 × 10⁻³ s/s): **4 h 28 min for one case; 26 h 49 min for the six-case matrix**. At the 23.09 s statistical-window variant: 3 h 19 min / 19 h 55 min.
- **Basis cannot be met**: condition 2 fails (rate from a different, fluid-only mesh, not the production grid); condition 4 cannot be demonstrated (solver time not separated from queue/cloud-burst provisioning; core count unrecorded). Conditions 3 and 5 are met; condition 1 is assumption only.
- Time step/Courant: mean dt 2.2 × 10⁻³ s, mean Co 0.47 [-], max Co 0.90 [-] vs 0.9 = **0.0 % margin**; 31.10 s needs ~14,136 steps. The production mesh can only reduce dt, so the figure is optimistic.
- **Value if the basis is not met:** worth nothing as a projection — a planning ceiling only; not usable to commit schedule or price the matrix.
- Attempt 3 consumed **6 h 41 min (24,060 s)** = **1.50×** one authorized case at 4 h 28 min (2.01× the 3 h 19 min variant); 424.3 CPU-hours on 64 cores. Only geometry, mesh, probe layout and inlet values are usable; the steady flow field is not.