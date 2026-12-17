# Study journal

A dated log of what was done, decided and learned. Newest at the top.

[← Back to summary](README.md)

---

### 2026-12-17 · One picture: today vs the fix
- Yose: *"I feel no different or see clear comparisson between original or milestone 1 result to new proposal solution"*.
- Added one hero figure at the top of journal section 9, the /solution/ page and this README: every enclosure drawn as a tile, red or green against 300 ppm, today (case A1, the Milestone 1 run with built-in fans) beside the recommendation (MAX25), both at t = 900 s.
- **Today 0 of 13 enclosures reach 300 ppm; with the fix 11 of 13.** Checked at every saved A1 snapshot (900, 3000, 6000, 9000 s): 0 of 13 throughout, so a longer cycle does not change the verdict.
- Generator: `scripts/m2/mkhero.py <results_dir> <geom_meta.json> <out.png>`; box membership is the same geometric test as `compare2.py`.
- Not done: a time-lapse of the dose building up. MAX25 was saved only at 900 s; it needs a rerun with more snapshots (~50 min).

### 2026-12-17 · Real cabinet pictures for every step
- Yose: *"you only show the graph which not intuitive enough rather than show visualization and intuitive image and ilustration"*.
- Every step in journal section 9 now leads with a **before/after picture of the cabinet itself**: a vertical cut through the run's H₂O₂ field 100 mm behind the centre line, same view and same 0–800 ppm scale in every figure, with a dashed contour at 300 ppm, the enclosures outlined, the ports and the vapour direction marked, and the added part drawn in place. Step 5 adds a horizontal cut at 1.40 m through both imager housings, which shows the left one filling up when its fan is added.
- Step headlines now say what happens and to which box (e.g. *"swap the hoses: vapour now enters at the top, so the imagers and PCs meet it first"*). The bar charts stay, folded under each step as the box-by-box numbers.
- Pictures are generated from the run fields by `scripts/m2/mkmaps.py`; the ports sit on the front face and are drawn beside the cut at their true side and height.

### 2026-12-17 · The solution presented one change at a time, and two numbers corrected
- Yose: *"update proposed solution include visualization in journal ... make sure it easy to understand apple to apple before and after"*.
- Ran the one case that was missing to make the chain strictly one-change-at-a-time: **SWAPB** = swapped ports + floor fans + blower 60 m³/h with the injection left at 0.7 / 0.5 mL/min. The chain is now A1 → FAN2 → SWAP → SWAPB → MAXNF → MAX25 → MAX30, each case differing from the one before it in exactly one thing.
- **Found (SWAPB):** opening the blower alone lifts the open chamber 264 → 298 ppm and cuts the condensate from 5.1 g to **1.8 g** — the clearest evidence that the old failure was the nozzle supersaturating, not the chamber filling.
- **Correction.** An earlier draft credited the blower with lifting the left imager's exchange ratio from 0.27 to 0.68. That was wrong: 0.68 was MAX25, which already has the small fan. Measured consistently (box mean over a 120 mm shell of air around the box), the left imager sits at 0.36 today, 0.40 with the hoses swapped, 0.31 with the blower open, 0.32 with the injection raised — and **0.79** with the fan. Nothing but the fan moves it. SWAPB shows the blower actually leaves that box flat, 106 → 99 ppm.
- **Correction.** The RX drawer figures are now quoted on the same 120 mm shell: ratios **0.06 and 0.20**, so reaching 300 ppm inside them needs about **4700** and **1500 ppm** in the open chamber, not the 6100 and 2000 quoted earlier. The conclusion is unchanged — both are past the condensation limit and past the 1000 ppm cut-out.
- Journal section 9 rewritten as "The solution, step by step": a schematic, a chain chart, and one apples-to-apples panel per improvement, all thirteen enclosures on the same 0–800 ppm scale. The old Milestone 2 plan is kept, collapsed, as a record of what was predicted.
- Chart generators: `scripts/m2/mkjournal.py` (SVGs), `scripts/m2/mkjournal_html.py` (section HTML from the run outputs), `scripts/m2/splice_journal.py`.

### 2026-12-17 · 300 ppm everywhere: open the blower, raise the peroxide, add one more fan
- Yose set a target: *"lets set the minimum ppm become 300 ppm for entire area ... be honest and say if any location is not solvable without crazy changes"*.
- **The swap alone does not reach it.** With the ports swapped the open chamber sits at 264 ppm and most enclosures between 100 and 300. The fix for *where* the vapour goes does nothing for *how much* there is.
- **What sets the level:** 27.5 m² of reactive surface at the assumed k_w consumes about 50 m³/h of vapour. Injection balances that sink, and 0.7 mL/min lands the cabinet near 240 ppm. Saturation is not the limit — at 25 °C / 40% RH the air holds about 711 ppm.
- **Why raising injection failed before:** the nozzle, not the chamber. The Puroxia carries the whole feed in 10 m³/h, so at 1.2 mL/min the entering stream is already 1.3× saturated and the extra peroxide condenses at the inlet. Opening the blower to 60 m³/h dilutes it below saturation.
- **Case MAX25 (recommended):** hoses swapped, two floor fans, **one 60 mm fan behind the left imager**, blower **60 m³/h**, injection **1.7 / 1.4 mL/min**, top fans 100%, 25 °C.
- **Found:** open chamber median 216 → **567 ppm**, chamber mean 451, worst non-RX enclosure 26 → **350 ppm**, **11 of 13 enclosures over 300 ppm**, 5.2% of the open chamber still under 300 (concentrated at 1.0–1.2 m).
- **Found (MAXNF):** the imager fan is not optional. Without it the left imager holds **192 ppm** instead of 460.
- **Found (SWAPL):** moving the feed to the top-left wall does not help the left imager. Outside rose 291 → 409 ppm, inside only 106 → 147, and the ratio stayed at exactly **0.36**. The housing is exchange-limited by the ceiling flow (left half +0.30 m/s up, right half −0.30 m/s down), not by its opening — at 5 mm the left imager has a 225 cm² rear slot against the right one's 2.5 cm².
- **Surprise:** opening the blower lifted the left imager's inside/outside ratio from 0.27 to 0.68 — more than any fan *placement* achieved in chapters 5 and 6.
- **Cannot be reached:** RX Supply (31 ppm) and RX Waste (109 ppm). Their ratios of 0.06 and 0.17 would need 6100 and 2000 ppm outside. Empty the drawers, duct into them, or vent them — all cabinet changes. The indicator-strip test still decides.
- **Watch:** condensate 7.8 → 12.4 g in 15 minutes (30 °C cuts it to 8.7 g and raises the level to 628 ppm); the Puroxia probe now reads 518 ppm against a 451 ppm mean, halfway to the 1000 ppm cut-out.
- Walkthrough rebuilt around MAX25 with a per-enclosure chart against the 300 ppm line. Details: [chapter 8](docs/08-three-hundred-ppm.md).

### 2026-12-17 · Yose's question kills the pipe: swap the hoses instead
- Yose: *"if we switch IN and Out DO WE STILL NEED THE pipe?"* Nobody had asked it. The answer is no, and the swap is better than the pipe.
- **Case SWAP:** the two port patches exchanged — vapour IN at the top right (1522 mm), return OUT at the bottom left (140 mm) — with the two floor fans and the cycle unchanged. Flow re-solved, transport at dt = 2 s.
- **Found:** the flattest cabinet of any case. 203–305 ppm floor to ceiling, against 165–458 with the pipe and 134–349 with the fans alone. Open chamber below half dose **2.0%**, the lowest of every case (pipe 5.6%, fans alone 2.9%, today 13.2%).
- **Found:** worst box outside the RX drawers 26 → **106 ppm** (pipe reached 98). Dislodger 1 98 → 158, dislodger 2 131 → 177, bottom block 239 121 → 173, media warmer 2 217 → 306, PC left 269 → 274.
- **Found:** the sensor problem disappears. The controller reads the `puroxiaOut` patch, so the probe follows the return hose to the bottom: 193 ppm against a 200 ppm chamber mean, ratio 0.97, against the pipe's 2.16. The cut-outs behave as they do today.
- **Why it beats the pipe:** the pipe fed high *and* extracted high, so part of the feed short-circuits to the return and the cabinet goes top-heavy. Feeding high and extracting low gives one draught down through the whole cabinet.
- **And no DIY part in the vapour path.** The pipe was modelled as lossless; a real unheated 1.8 m tube would condense vapour inside itself and under-deliver. The swap keeps the vapour in the Puroxia's own heated hose.
- **What it gives up:** the left imager, 179 ppm with the pipe against 106 with the swap, because the supply port is on the right. It is the only box outside the RX drawers still under the 132 ppm half-chamber line. A short duct across to the top left should recover it; not run.
- **Still to check on the real unit:** that the supply hose reaches the upper port and stays heated, and that Puroxia will sign off a deviation from the written IS FLO profile (inlet low, outlet high).
- Walkthrough, parameter table and README rebuilt around the swap. Details: [chapter 7](docs/07-swap-the-ports.md).

### 2026-12-17 · Each part of the fix explained on the page
- Yose asked for the reasoning behind each proposed part, in scientific but plain words, with a simple visual beside each one.
- Added a "Why each part is there" section to the walkthrough, one block per part, each with its own chart drawn from the runs:
  - **The pipe** — open-chamber ppm against height for all three cases, showing the gradient the feed point creates, plus a labelled schematic of the move. The box-dose relation c_box = c_outside · Q/(Q + k_w·A) explains why no fan could ever beat c_outside at imager height.
  - **The floor fans** — PIPE against PIPE0, box by box: the upper half agrees to within 10%, the lower half collapses.
  - **The settings** — INJHI against the cabinet as built at 30 min: every box ×1.10, condensate ×2.26. Rate sets the amount, flow sets the distribution; they are independent.
- Chart generator: `scripts/m2/mkviz.py`. Height profiles are medians per 200 mm band with box interiors excluded.

### 2026-12-17 · The fix that is actually practical: move the feed point
- Yose on the feed hoses: *"I think those are not practical"* — and asked for a better way, plus the parameters stated clearly.
- **Insight:** the hoses worked not because of anything about imagers, but because they fetched air from 550–780 mm, where dose is 1.6–2.3, instead of from above 1200 mm, where it is 0.79–0.86. The cabinet is stratified in *dose*, because the vapour enters at the bottom front.
- **Case PIPE:** keep the two floor fans; move the Puroxia inlet to the top. A ≥ 50 mm hose on the existing nozzle, up the left side gap, discharging at z 1626 mm. Passive — the blower already drives it.
- **Found:** the stratification inverts. 221–232 ppm at the floor, 299 ppm at 800–1000, 334 ppm at 1200–1400, 455 ppm at 1600–1732. The spread also narrows: 0.73–1.73 of chamber dose against 0.79–2.32 with the fans alone.
- **Found:** worst box outside the RX drawers 26 → **98 ppm**; imager left 72 → **179**, imager right 131 → **254**, PC left 100 → 269, PC right 199 → 391.
- **Found:** this is the only case where the open chamber ends up *richer* than today — 216 → **263 ppm** — instead of poorer. Every earlier fix bought uniformity by trading peak concentration away (216 → 168 → 142).
- **Found (PIPE0):** the pipe alone, without the floor fans, starves the bottom instead — bottom block 239 at 12 ppm, RX Waste at 0. Both parts are needed.
- **Found (REV):** reversing the built-in top fans is worse than doing nothing (imagers 0.41 / 0.26).
- **Caveat:** the Puroxia probe at z 1522 mm sits in the enriched zone and reads 455 ppm against a 210 ppm chamber mean, ratio 2.17 (today 1.24). The 1000 ppm and 65% RH cut-outs may trip earlier; the answer is a lower conditioning rate, not removing the pipe, since injection rate does not change distribution at all.
- Walkthrough rewritten around this case, now in absolute ppm throughout, with a full parameter table. Details: [chapter 6](docs/06-inlet-pipe.md).

### 2026-12-17 · The imagers needed more than the floor fans
- Yose pointed at the walkthrough: the imagers still looked untreated, and asked whether they are really hollow. Both were right.
- **Confirmed:** each imager is a thin-walled shell holding 77–78 L of air, with 366–380 cm² of opening — far more than the vents originally assumed, mostly one ~230 cm² slot in the rear face.
- **Found:** the two floor fans do nothing for them. Left imager 0.33 before and after; right 0.60 to 0.52.
- **Found:** a dedicated fan in or behind the rear slot plateaus at about 0.6 whatever the placement, because a free fan at an opening mostly recirculates the box's own air — of 51 m³/h moved, only 5.5 m³/h was fresh.
- **Found:** the deeper reason. Dose by height with the floor fans running is 2.32 at 400–600 mm, 1.58 at 600–800 mm, and only 0.79–0.86 above 1200 mm. Vapour is injected low and the top of the cabinet never gets rich, so nothing placed near the imagers can beat ~0.8.
- **Found:** the rear channel the imagers vent into is itself near-dead, open from z 1259 to 1657 mm and capped at both ends.
- **Fix:** one feed hose per imager — small inline fan, pickup low in the side channel (780 mm left, 550 mm right), up the side gap, across the top, in through the existing rear slot, discharging half-way inside. About 25 m³/h delivered.
- **Result:** imager left 0.33 → 1.34, imager right 0.60 → 0.99, PC left 0.46 → 1.30, worst remaining box outside the RX drawers 0.12 → 0.44. Everything outside the sealed drawers is now above half dose.
- **Trade-off:** the open chamber falls further, 216 → 142 ppm, because more mixing means more wall contact.
- **Still open:** the RX drawers (a hose needs a slot, and the CAD has none) and the two dislodgers at 0.44 and 0.53.
- Details: [chapter 5](docs/05-imager-feed.md). Updated [solution page](https://yogisetiawan-eng.github.io/VHP-Vapor-Distribution-Simulation-/solution/).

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
- Waiting on the RX drawer indicator-strip test. After that: model the RX compartments with their real leakage, or decide between venting them, ducting into them and emptying them for the cycle.
- Also open: calibrating k_w against a real cycle, which is what would turn the absolute ppm figures from relative comparisons into predictions.
