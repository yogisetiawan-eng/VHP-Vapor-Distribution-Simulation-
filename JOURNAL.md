# Study journal

A dated log of what was done, decided and learned. Newest at the top.

[← Back to summary](README.md)

---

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
- Milestone 2, case 1: open/vent the RX drawers. See [chapter 3.8](docs/03-reference.md#38-next-steps-milestone-2).
