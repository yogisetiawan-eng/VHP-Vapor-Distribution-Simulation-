# 3. Everything else useful

[← 2. Approach and results](02-approach-and-results.md) · [Summary](../README.md)

---

**Contents:** [3.1 How VHP works](#31-how-vhp-works-in-plain-words) · [3.2 RH, ppm and condensation](#32-rh-ppm-and-condensation) · [3.3 The IS FLO cycle](#33-the-puroxia-is-flo-cycle) · [3.4 Glossary](#34-glossary) · [3.5 Assumptions](#35-assumptions) · [3.6 Open questions](#36-open-questions) · [3.7 How to reproduce](#37-how-to-reproduce) · [3.8 Milestone 2](#38-next-steps-milestone-2)

---

## 3.1 How VHP works, in plain words

1. **Liquid 35% hydrogen peroxide** is dripped onto a hot plate (125 °C) inside the Puroxia and flashes into vapour.
2. The vapour is blown into the cabinet. It spreads with the air and kills microbes on any surface it **touches**.
3. The kill is driven by **dose**: how much peroxide, for how long. Gas helps; a microscopic liquid film on the surface (micro-condensation) helps even more.
4. Peroxide is also **destroyed by surfaces**, slowly turning into water and oxygen. So a spot that is reached only by slow diffusion through a tiny gap may never build up a useful dose.
5. At the end, the peroxide is removed (aeration) until the air is safe (< 1 ppm).

**The catch:** vapour only goes where air goes. A box with no airflow through it is a dead zone, no matter how strong the cycle is.

## 3.2 RH, ppm and condensation

| Term | Meaning | Why it matters |
|---|---|---|
| **ppm** | Parts per million of H₂O₂ vapour in the air (by volume). 1 ppm ≈ 1.39 mg/m³ at 25 °C | The "strength" of the gas. The Puroxia caps it at 1000 ppm |
| **RH** | Relative humidity: how full the air is of water vapour (100% = saturated) | 35% solution is mostly water, so every injection raises RH. Capped at 65% |
| **Saturation** | Air can only hold so much water + peroxide vapour at a given temperature. Peroxide "uses up" this capacity much faster than water | Once saturated, extra vapour **condenses** as a thin film |
| **Condensation** | Vapour turning into liquid on surfaces | Good in moderation (the film sterilises), bad in excess (puddles, corrosion, wet electronics, longer aeration) |
| **Dose** (ppm·min) | Concentration × time, summed over the cycle | What we map to find dead zones |

```mermaid
flowchart LR
    I["Inject more H₂O₂"] --> P{"Air saturated?"}
    P -- no --> G["ppm rises"]
    P -- yes --> L["Liquid film forms<br/>ppm stays flat"]
```

**In this cabinet, the air is saturated within ~10 minutes** at about 235 ppm (25 °C). From then on, extra peroxide becomes film, mostly near the inlet. Temperature is the big lever here: colder surfaces condense sooner, warmer air holds more.

## 3.3 The Puroxia IS FLO cycle

From *Puroxia – Operational Checklist and Instructions*, section "Profiles for re-VHP" → IS FLO.

| Parameter | Value |
|---|---|
| Conditioning | 0.7 mL/min for 3000 s (50 min) |
| Dwell | 0.5 mL/min for 6000 s (100 min) |
| Total injection time | 150 min |
| Target RH | 40% |
| Max RH | 65% (injection pauses above it) |
| Max H₂O₂ | 1000 ppm (injection pauses above it) |
| Safe level (end of aeration) | 1 ppm |
| Blower speed | "1" (units unknown, see open questions) |
| Solution | 35% H₂O₂ |
| Vaporiser | 125 °C |
| Chamber temperature | > 18 °C |
| Ports (Instrument Shelf FLO) | Inlet low, outlet high |

```
Injection |██ Conditioning 0.7 mL/min ██|████████ Dwell 0.5 mL/min ████████|  then aeration to < 1 ppm
          0 min                        50 min                            150 min
```

Total liquid injected: 0.7 × 50 + 0.5 × 100 = **85 mL ≈ 96 g** of 35% solution.

## 3.4 Glossary

| Term | Meaning |
|---|---|
| **Dead zone** | A spot getting < 0.5 of the open-chamber median dose |
| **Frozen flow** | Solve the airflow once, then carry the vapour along that fixed flow for the whole cycle |
| **A0 / A1** | Fans off / fans recirculating |
| **HEPA outlet** | Ceiling opening of the top fan box, where fan air enters the cabinet |
| **Wall sink (k_w)** | Rate at which surfaces destroy H₂O₂ (0.5 mm/s assumed) |
| **Relative saturation (RS)** | Combined "fullness" of the air with water + peroxide; condensation when RS > 1 |
| **CFD** | Computational fluid dynamics |
| **OpenFOAM** | Open-source CFD software used for the airflow |

## 3.5 Assumptions

| # | Assumption | Effect if wrong | Risk |
|---|---|---|---|
| A1 | Puroxia blower flow **10 m³/h** | Changes where the film lands (bottom vs higher). Dead-zone ranking unaffected | 🟠 Medium |
| A2 | Fans at rated **458 m³/h**, no pressure-drop curve | Half the flow → smaller fan benefit, same direction | 🟢 Low |
| A3 | Imagers/PCs are **hollow with two 20 × 100 mm vents** (CAD has them solid) | Tighter boxes → closer to RX drawers; more open → better | 🔴 Largest |
| A4 | RX drawers' only opening is the **125 × 25 mm side slot** from CAD | As reliable as the CAD | 🟢 Low |
| A5 | Wall decomposition **0.5 mm/s** (guess, not measured) | Shifts absolute ppm, all spots in the same direction | 🟢 Low for ranking |
| A6 | Condensation removes vapour above saturation, **no re-evaporation** | Fine for dwell; understates vapour during aeration | 🟢 Low |
| A7 | Uniform **25 °C**, no heat sources | Warm electronics would reduce local condensation | 🟠 Medium |
| A8 | Front sealed, drawers closed, as during a real cycle | — | — |

**Bottom line:** none of these turns an untreated drawer into a treated one. The pattern comes from geometry.

## 3.6 Open questions

- [ ] **Puroxia blower flow** behind "Blower speed 1" (m³/h). Changes the film location.
- [ ] **Port size and exact heights** of the Puroxia IN/OUT connections.
- [ ] **Top fan design and behaviour during a cycle**: are they on, and at what speed?
- [ ] **Real venting of imagers and PCs**: how open are they really?
- [ ] **Calibration data** from a real cycle (sensor log, indicator results) to set the wall-sink rate.
- [ ] **Where to run Milestone 2**: user PC (Docker) or cloud.

## 3.7 How to reproduce

**Software:** Ubuntu with OpenFOAM v1912 (`apt`), Python 3 with numpy, scipy, pyamg, matplotlib, trimesh, OCP (cadquery-ocp).

```bash
source /usr/share/openfoam/etc/bashrc
```

**Steps** (scripts expect a work folder `/home/user/vhp/` with `out/`, `results/`, `scripts/`; edit paths if yours differ):

| # | Command | Does |
|---|---|---|
| 1 | `python scripts/geometry/tree.py` | Exports the STEP assembly tree and parts |
| 2 | `python scripts/geometry/simplify.py` | Keeps the 108 flow-relevant parts → `obstacles_mm2m.stl` |
| 3 | *(voxelise the STL into `out/occ_raw.npy` at 10 mm)* | Occupancy grid |
| 4 | `python scripts/m1/fluid.py` | Carves vents, keeps the connected air region → `out/fluid.npy` |
| 5 | `python scripts/m1/mkcase.py <case>` | Writes blockMesh, topoSet, createPatch, solver settings |
| 6 | `blockMesh`, `topoSet`, `subsetMesh fluid -overwrite`, `createPatch -overwrite` | Builds the mesh and the IN/OUT/HEPA/fan patches |
| 7 | `python scripts/m1/mkfields.py <case> A0\|A1 <Qfan m³/s> <Qpuroxia m³/s>` | Boundary conditions |
| 8 | `simpleFoam` (parallel with `decomposePar`, method `simple`) | Steady airflow |
| 9 | `python scripts/m1/vhp_transport.py <case> <timeDir> <outDir> 5e-4 10` | 150-min IS FLO cycle (~90 min) |
| 10 | `python scripts/m1/analyse.py` | Figures and `analysis.json` |

**Practical notes**
- `scotch` was missing from the apt build, use `method simple` in `decomposeParDict`.
- After `subsetMesh`, set the `obstacles` patch `inGroups` to `wall`.
- The cabinet CAD and the full STL are not stored here (size and confidentiality); they are in the project folder `vhp-geometry/`.

## 3.8 Next steps: Milestone 2

> The full Milestone 2 plan (parameter effects incl. RH setpoint, fix per dead zone, autotune, success criteria) is in the [web journal, section 9](https://yogisetiawan-eng.github.io/VHP-Vapor-Distribution-Simulation-/journal/#m2). Summary below.

**Autotune:** maximise the worst box's dose subject to RH ≤ 65 %, ppm ≤ 1000 and a condensation limit. Outer loop over design choices (vents, drawers, HEPA, fans, ports; new airflow each), inner loop over cycle settings (start RH, injection rates, temperature) with Bayesian optimisation. Real-world idea: control on relative saturation (85–95 %) with a Vaisala probe instead of RH. *(Hypothesis)*

Each case = one flow solve + one transport run (~3 h). Run in order; stop when the worst box clears **0.5**.

| Priority | Case | Why |
|---|---|---|
| 1 | **Open or vent the RX drawers** (vented front or pulled out 50 mm) | Only change that can reach the two worst spots; may be a procedure change, no hardware |
| 2 | **Vent slots on imagers/PCs**: sweep 0, 2, 4 per box | How much venting the imagers need; tests assumption A3 |
| 3 | **Widen or move the HEPA outlet** to cover the left half | Lifts the left imager and PC |
| 4 | **Fan flow sweep** at 25 / 50 / 100% | Minimum fan setting that keeps imagers > 0.5 |
| 5 | **Swap Puroxia ports** (inlet high, outlet low) | Spread the film higher instead of the bottom 450 mm |
| 6 | **Calibration** against a real cycle with indicators in the boxes | Turns ratios into trustworthy absolute numbers |
| ✗ | Longer dwell | Not tested: ratios do not move after 15 min |

---

[← 2. Approach and results](02-approach-and-results.md) · [Summary](../README.md)

## 3.9 References

1. Puroxia — Operational Checklist and Instructions, "Profiles for re-VHP" → IS FLO (internal document)
2. Vaisala — [vH₂O₂ vapor concentration and condensation point](https://vaisala.com/en/blog/2022-02/vh2o2-vapor-concentration-condensation-point)
3. Vaisala — [Understanding dew point in vaporized hydrogen peroxide applications](https://www.vaisala.com/en/application-note/understanding-dew-point-vaporized-hydrogen-peroxide-applications)
4. Vaisala — [Humidity, condensation point and maximum achievable vH₂O₂](https://www.vaisala.com/en/blog/2022-01/humidity-condensation-point-and-maximum-achievable-vh2o2)
5. Vaisala — [Hydrogen peroxide vapor relative saturation (white paper)](https://www.vaisala.com/sites/default/files/2018-11/Hydrogen-Peroxide-Vapor-Relative-Saturation-H2O2-Biodecontamination_0.pdf)
6. [NIOSH Pocket Guide: Hydrogen peroxide](https://www.cdc.gov/niosh/npg/npgd0335.html)
7. [Unger-Bimczok et al. 2008, J Pharm Innov 3:123–133](https://link.springer.com/content/pdf/10.1007/s12247-008-9027-1.pdf)
8. [Radl et al. 2011, Quantifying absorption effects during hydrogen peroxide decontamination, J Pharm Innov 6:202–216](https://link.springer.com/article/10.1007/s12247-011-9114-6)
9. [Mesa Labs, VH₂O₂ modern day field guide](https://mesalabs.com/hubfs/21-Spore%20News%20Reference%20Review%20VH2O2%20Modern%20Day%20Field%20Guide.pdf)
10. [Tanaka et al. 2014, wall surface decomposition model for hydrogen peroxide CFD, J Environ Eng AIJ 79(702)](https://www.jstage.jst.go.jp/article/aije/79/702/79_671/_article/-char/en)
11. [ISO 22441:2022, low temperature vaporized hydrogen peroxide sterilization](https://www.iso.org/standard/73214.html)
12. [Pflug et al. 2008, PDA J Pharm Sci Technol 62(2):85–96](https://journal.pda.org/content/62/2/85.full.pdf)

See the [web journal](https://yogisetiawan-eng.github.io/VHP-Vapor-Distribution-Simulation-/journal/#behaves) for the physics table that ties each source to a model choice.
