# Study journal

A dated log of what was done, decided and learned. Newest at the top.

[← Back to summary](README.md)

---

### 2026-12-17 · Milestone 2 complete: two added fans are the fix
- Tested six changes against the Milestone 1 baselines, parameter changes first, on Yose's constraint that the cabinet and sub-modules already exist.
- **Found:** no setpoint change moves vapour anywhere new. Injection at 1.2/1.0 mL/min against 0.7/0.5 left the distribution identical to two decimals, raised the open-chamber level 11% and the condensate 2.4x.
- **Found:** the built-in fans matter because they change the airflow, not the dose. At 50% they gained nothing and cost several boxes; run them at 100%.
- **Found:** one ordinary fan standing inside the chamber cuts the open-chamber volume below half dose from 19% to 8%, but treats only the region its jet reaches and starves the region it draws from.
- **Found:** two fans in opposite bottom corners, blowing up, treat everything outside the RX drawers: worst box 0.17 of chamber dose against 0.09, and four boxes below 0.30 in the baseline reduced to none below 0.17.
- **Found:** re-checking the CAD at 5 mm, the RX Supply (99 L) and RX Waste (78 L) compartments have no air path at all, together 20% of the cabinet's free air. No airflow change can treat a sealed volume.
- **Correction to Milestone 1:** the imagers and PCs do have real openings; at 10 mm the grid closed them, so the assumed vents were justified. The RX compartments' assumed 125 x 25 mm slot has no counterpart in the CAD.
- **Open:** a hydrogen peroxide indicator strip inside each RX drawer, run through one normal cycle, settles whether those compartments leak in reality.
- **Trade-off:** stirring harder lowers peak concentration, 206 to 156 ppm at the open-chamber median, because more vapour meets more wall.
- Report: [Milestone 2](https://claude.ai/artifact/NQKJxp6q7uC1cyFspr43Zn). Details: [chapter 4](docs/04-milestone-2.md). Visual walkthrough: [solution page](https://yogisetiawan-eng.github.io/VHP-Vapor-Distribution-Simulation-/solution/).

### 2026-12-16 · Journal published
- This repository created to keep the study in one readable place.

### 2026-12-15 · Milestone 1 complete: dead zones found
- Ran both scenarios (A0 fans off, A1 fans recirculating) through the full 150-min IS FLO cycle.
- **Found:** open cabinet well treated; all dead zones are inside closed boxes. RX Supply/Waste drawers < 1% of chamber dose in both cases.
- **Found:** fans lift the imagers from 0–4% to 34–102%.
- **Found:** pattern set within 15 min; longer dwell does not help.
- **Found:** chamber saturates at ~235 ppm; ~66 g of film, 75–80% in the bottom 450 mm.
- **Found:** the Puroxia sensor reads the open chamber and cannot see the dead zones.
- Report: [Milestone 1](https://claude.ai/artifact/4LtvMBJhzwyES13qrJGDMs). Details: [chapter 2](docs/02-approach-and-results.md).

### 2026-12-15 · Real cabinet geometry adopted
- Dummy box replaced by the real cabinet CAD (`INS0000BV … CCS11.step`, 3,168 parts).
- **Decided (Yose):** drawers closed, front sealed, keep only frame + sub-instruments + obstacles.
- **Decided (Yose):** vapour must reach inside every sub-instrument box; imagers/PCs modelled as hollow shells with vents.
- **Decided (Yose):** top fans recirculate inside a closed top, but their behaviour is uncertain, so fan mode is a variable.
- Simplified to 108 parts; meshed at 10 mm (~1M cells).

### 2026-12-15 · Plan agreed
- Tool: OpenFOAM, kept fast and light.
- Approach: solve airflow once, then a custom "frozen flow" H₂O₂ + water transport with the Puroxia controller, wall sink and condensation.
- Milestones: **M1** find the dead zones, **M2** test fixes.
- Plan: [Simulation plan](https://claude.ai/artifact/76hwfstjHDXQV6MHeNuLQx).

---

### Next entry
- Waiting on the RX drawer indicator-strip test. After that: model the RX compartments with their real leakage, or decide between venting them and emptying them for the cycle.
