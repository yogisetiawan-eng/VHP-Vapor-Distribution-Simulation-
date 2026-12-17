# Chapter 5 — Solving the imagers

*17 December 2026. Follows [Chapter 4](04-milestone-2.md), which recommended two fans on the chamber floor.*

## Why this chapter exists

Yose looked at the Milestone 2 walkthrough and said the imagers still looked untreated, and asked
whether they are really hollow. Both parts of that were right, and the second one matters.

## Are the imagers hollow?

Yes. The CAD supplies them as solid blocks, so each is modelled as a thin-walled shell. Measured
off the simulation mesh:

| | air inside | total opening |
|---|---|---|
| Imager left | 77 L | 366 cm² |
| Imager right | 78 L | 380 cm² |

The openings are not the small vents originally assumed. Each imager has one slot of roughly
230 cm² in its rear face (about 270 × 80 mm), 75 cm² of scattered gaps over its front face, and
55–66 cm² at the top. That is a lot of hole for a 77 L box — and it still did not help.

## Three fan placements, all of which plateau

Relative dose inside each imager at 15 minutes (1.00 = parity with the open chamber):

| case | what it is | imager L | imager R |
|---|---|---|---|
| A1 | built-in fans only | 0.33 | 0.60 |
| FAN2 | two floor fans (the Chapter 4 recommendation) | 0.33 | 0.52 |
| IMGB | 60 mm fan in the rear gap, aimed at the rear slot | 0.56 | 0.62 |
| IMGC | the same fan mounted *in* the rear slot | 0.57 | 0.62 |

The floor fans do nothing at all for the imagers. A dedicated fan helps, then stops at about 0.6
however it is placed.

## The two measurements that explain it

**A free fan at an opening mostly moves the box's own air.** With a duct fan moving 51 m³/h into
one imager, only **5.5 m³/h** was reaching the far end — the rest short-circuited straight back out
the slot it came in by. A box fed with Q of fresh air sits at `Q / (Q + k_w·A)`; with A ≈ 1.2 m² of
internal wall and k_w = 5×10⁻⁴ m/s, 6 m³/h of fresh air gives 0.74, which is what was measured.

**The air near the imagers is poor to begin with.** With the floor fans running, dose by height:

| height above the floor | relative dose |
|---|---|
| 0–200 mm | 2.11 |
| 200–400 mm | 1.86 |
| 400–600 mm | 2.32 |
| 600–800 mm | 1.58 |
| 800–1200 mm | ~0.96 |
| 1200–1600 mm | 0.79 |
| 1600–1732 mm | 0.80 |

Vapour is injected low and the top of the cabinet never gets rich. No fan near the imagers can push
them past about 0.8, because 0.8 is all there is to push.

A third finding fell out of the same work: the rear channel the imagers vent into is itself a
near-dead space, open from z ≈ 1259 mm to 1657 mm and capped at both ends. The imagers' biggest
opening does not face the open chamber.

## The fix: a feed hose per imager

Each imager gets a small inline duct fan and about 1.5 m of 50–60 mm flexible hose:

- pickup clipped low in the side channel — **780 mm** on the left, **550 mm** on the right (the
  Puroxia inlet is at the bottom left, so the right channel is leaner at the same height);
- up the side gap (clear from 120 mm to the roof), across the top gap above the imagers, down the
  rear gap;
- in through the imager's existing rear slot, discharging about half-way into the box, taped round
  where it crosses the slot so the air cannot turn straight back out;
- the rest of the slot is the return path.

Delivered flow is about 25 m³/h per imager.

## Result (case DUCT, full time step)

| box | no added fans | floor fans | floor fans + hoses |
|---|---|---|---|
| Imager left | 0.33 | 0.33 | **1.34** |
| Imager right | 0.60 | 0.52 | **0.99** |
| PC left | 0.46 | 0.53 | 1.30 |
| PC right | 0.92 | 0.82 | 0.98 |
| Media warmer 1 | 0.43 | 0.80 | 0.81 |
| Mid shelf block | 0.86 | 0.88 | 0.72 |
| Media warmer 2 | 0.24 | 0.91 | 0.64 |
| Dislodger 2 | 0.43 | 0.49 | 0.53 |
| Dislodger 1 | 0.12 | 0.22 | 0.44 |
| Bottom block 238 | 1.06 | 1.64 | 1.92 |
| Bottom block 239 | 0.32 | 1.75 | 2.15 |
| RX Waste drawer* | 0.01 | 0.56 | 0.63 |
| RX Supply drawer* | 0.00 | 0.02 | 0.02 |
| open chamber below half dose | 13% | 3% | 4% |
| open-chamber level | 216 ppm | 168 ppm | 142 ppm |

\* Both RX rows are conditional on an assumed 125 × 25 mm slot that the CAD does not contain.

Everything outside the sealed RX drawers is now above half dose. The cost is concentration: the
open chamber falls to 142 ppm, because more mixing means more wall contact. If validation needs an
absolute ppm floor as well as uniformity, that is the trade to weigh.

## What is still open

- The **RX drawers** are unchanged: sealed in the CAD, and a hose can only help them if there is a
  slot to put it through. The indicator-strip test still decides this.
- **Dislodger 1 (0.44) and Dislodger 2 (0.53)** are the lowest of the rest. Above the half-dose
  line, better than any earlier case, but not at parity.

## How it was modelled

The hose is cut into the voxel geometry as solid duct walls (`scripts/m2/duct.py`), the mesh is
rebuilt around it (`scripts/m2/mkmesh.sh`), and the fan is an `fvOptions`
`vectorFixedValueConstraint` in the riser. Duct seals were verified by counting fluid–fluid faces
between the lumen and the rest of the chamber: after the final cut the only openings are the two
pickups and the two discharges. Because the mesh differs from the other cases, comparisons use
`scripts/m2/compare2.py`, which resolves each enclosure geometrically from cell centres instead of
reusing stored cell indices.
