# Chapter 6 — Move the feed point: the inlet guide pipe

*17 December 2026*

Chapter 5 solved the imagers with a sealed feed hose per imager, run from low in the
side channel, up and over, and taped into the existing rear slot. It worked — the left
imager went from 0.33 to 1.34 of chamber dose — but Yose's verdict on it was short:
**"I think those are not practical."** Two inline fans, two taped joints inside
instrument housings, and a refit before every cycle is a lot of handling for a
sterilisation run.

This chapter takes the same physical insight and applies it one step further upstream.

## The insight that survives

The hose worked for a reason that has nothing to do with imagers. From chapter 5:

| Height band | Dose with two floor fans |
|---|---|
| 0–200 mm | 2.11 |
| 200–400 mm | 1.86 |
| 400–600 mm | 2.32 |
| 600–800 mm | 1.58 |
| 800–1200 mm | ~0.96 |
| 1200–1732 mm | 0.79–0.86 |

The cabinet is **stratified in dose**, not just in flow. Vapour enters at the bottom
front (x −348 mm, z 140 mm) and the top of the cabinet never gets rich. Every fix tried
inside the cabinet — a fan at the imager opening, a fan in the opening, a fan at the
front face, reversing the built-in top fans — was trying to push lean air into a box.
The best any of them managed was about 0.6 of chamber dose, and the ceiling is set by
`c = c_supply · Q/(Q + k_w·A)` with `c_supply` itself at 0.8.

The hose beat that ceiling only because it fetched its air from 550–780 mm, where the
dose is 1.6–2.3.

So the question becomes: **why not change `c_supply` for the whole upper cabinet
instead of plumbing round it?**

## Case PIPE

A guide pipe from the Puroxia inlet nozzle to the top of the chamber. Modelled by
relocating the `puroxiaIn` patch in `system/topoSetDict`:

```
from (-0.374 -0.390 0.114)(-0.322 -0.378 0.166)   # front wall, bottom left
to   (-0.475 -0.120 1.600)(-0.463 -0.068 1.652)   # left wall, z 1626 mm
```

Flow rate unchanged at 0.002778 m³/s (10 m³/h, blower speed 1). The two floor fans from
chapter 4 (FAN2) stay exactly as they were. No new fan anywhere.

Physically this is a 50 mm hose pushed onto the existing inlet nozzle, run up the left
side gap — clear from 120 mm to the roof — and let out at 1626 mm, about 290 mm back
from the front panel. ~1.8 m of hose with the bends. The Puroxia blower already drives
the whole feed through it, so the pipe is passive.

## What it does to the stratification

| Height band | FAN2 (dose / ppm) | PIPE (dose / ppm) |
|---|---|---|
| 0–200 mm | 2.11 | 0.84 / 221 |
| 200–400 mm | 1.86 | 0.88 / 232 |
| 400–600 mm | 2.32 | 0.73 / 191 |
| 600–800 mm | 1.58 | 0.86 / 225 |
| 800–1000 mm | — | 1.14 / 299 |
| 1000–1200 mm | ~0.96 | 0.96 / 251 |
| 1200–1400 mm | 0.79 | 1.27 / 334 |
| 1400–1600 mm | 0.80 | 1.50 / 393 |
| 1600–1732 mm | 0.79 | 1.73 / 455 |

The cabinet inverts. And note the *spread*: FAN2 runs 0.79–2.32 top to bottom, PIPE runs
0.73–1.73. It is not only better where it matters, it is flatter.

## Results, in absolute ppm

Relative dose is the wrong metric here, because the open-chamber reference itself moves
(216 → 168 with fans → 263 with the pipe). What a validation run cares about is ppm in
the box. At t = 900 s:

| Box | A1 (today) | FAN2 | DUCT (hoses) | **PIPE** |
|---|---|---|---|---|
| RX Supply | 0 | 3 | 2 | 1 |
| RX Waste | 1 | 93 | 89 | 39 |
| Dislodger 1 | 26 | 36 | 63 | **98** |
| Bottom block 239 | 69 | 292 | 305 | 121 |
| Dislodger 2 | 93 | 82 | 75 | 131 |
| Bottom block 238 | 229 | 275 | 272 | 150 |
| Mid shelf block | 185 | 148 | 102 | 165 |
| Imager left | 72 | 55 | 190 | **179** |
| Media warmer 1 | 93 | 134 | 115 | 202 |
| Media warmer 2 | 53 | 153 | 91 | 217 |
| Imager right | 131 | 87 | 140 | **254** |
| PC left | 100 | 89 | 185 | 269 |
| PC right | 199 | 137 | 139 | **391** |
| Open chamber median | 216 | 168 | 142 | **263** |
| Chamber mean | 184 | 172 | 165 | 210 |
| **Worst box excl. RX** | **26** | 36 | 63 | **98** |
| Open chamber below half dose | 13.2% | 2.9% | 4.2% | 5.6% |

PIPE is the only case where the worst non-RX box clears 98 ppm, and the only case where
the open chamber ends up **richer** than it is today instead of poorer. Every earlier
fix bought uniformity by trading peak concentration away (216 → 168 → 142). The pipe
buys uniformity *and* raises the level, because the feed stops entering the region where
the condensation film already sits.

## Does the pipe work alone?

No. Case PIPE0 is the pipe with the floor fans removed (screening run, dt = 5):

| Box | PIPE (ppm) | PIPE0 (ppm) |
|---|---|---|
| Imager left | 179 | 198 |
| Imager right | 254 | 259 |
| PC right | 391 | 416 |
| Bottom block 239 | 121 | **12** |
| Bottom block 238 | 150 | **75** |
| RX Waste | 39 | **0** |

Without the fans the enrichment stays at the top and the bottom shelves starve — the
mirror image of the problem we started with. Both parts are needed: the pipe sets where
the vapour enters, the fans decide where it goes afterwards.

## The sensor caveat

The Puroxia probe sits at x 364, y −370, z **1522 mm** — inside the enriched zone the
pipe creates.

| Case | sensor ppm | chamber mean ppm | ratio |
|---|---|---|---|
| A1 (today) | 229 | 184 | 1.24 |
| FAN2 | 155 | 172 | 0.90 |
| DUCT | 144 | 165 | 0.87 |
| **PIPE** | **455** | **210** | **2.17** |

Sensor relative saturation at t = 900 s is 0.90 in PIPE (near condensation) and sensor RH
reaches 0.50 against the 0.40 target, with injection still on.

So with the pipe fitted the controller sees roughly twice the chamber mean. **The 1000 ppm
and 65% RH cut-outs will trip earlier than they do today.** If that happens, the fix is to
reduce the conditioning injection rate, not to remove the pipe: chapter 4 established that
injection rate does not change distribution at all (INJHI matched baseline to two decimal
places), so a lower rate keeps the pipe's distribution and simply takes longer to reach the
same dose. Moving the probe lower, if it is movable, would read closer to the chamber mean.

## What was rejected along the way

| Case | What it was | Imager L / R (rel. dose) | Verdict |
|---|---|---|---|
| IMGB | 60 mm fan in the rear gap, aimed at the slot | 0.56 / 0.62 | ceiling at 0.6 |
| IMGC | fan mounted in the rear slot | 0.57 / 0.62 | ceiling at 0.6 |
| DUCT | sealed feed hose per imager | 1.34 / 0.99 | works; impractical |
| REV | built-in top fans reversed (pull, not push) | 0.41 / 0.26 | worse than nothing |
| F50 | built-in top fans at 50% | — | worse everywhere |
| INJHI | injection 1.2 / 1.0 mL/min | identical to baseline | 2.4× condensate, no gain |

## Recommended parameters

Unchanged from the Puroxia IS FLO profile:

- 35% H₂O₂, vaporiser 125 °C, blower speed 1 (≈ 10 m³/h)
- conditioning 0.7 mL/min × 3000 s; dwell 0.5 mL/min × 6000 s
- target RH 40%, max RH 65%, max 1000 ppm, safe 1 ppm
- chamber ≥ 25 °C, start RH 40%

New hardware:

- **Inlet guide pipe** — ≥ 50 mm ID (port is 52 × 52 mm), ≈ 1.8 m with bends, from the
  Puroxia inlet nozzle (121 mm from the left wall, 140 mm up) to a discharge at z 1626 mm
  on the left side, ≈ 290 mm back from the front panel, pointing into the chamber. No fan.
- **Floor fan 1** — ≈ 150 mm, ≈ 300 m³/h, blowing straight up; centre 124 mm from the left
  wall, 159 mm from the front panel, hub ≈ 300 mm above the floor.
- **Floor fan 2** — same, centre 744 mm from the left wall, 159 mm from the front panel.
- **Built-in top fans at 100%.** Do not slow them and do not reverse them.

## Still open

The two RX drawer compartments are sealed in the CAD at both 10 mm and 5 mm resolution
(99 L and 78 L, together 20% of the cabinet's free air) and no airflow change can treat a
sealed volume. Every RX number in every case above is conditional on an assumed
125 × 25 mm slot. The indicator-strip test — one strip in each RX drawer, one normal IS
FLO cycle — still decides whether they breathe in reality.

## Reproducing

```bash
source /usr/share/openfoam/etc/bashrc
cd case/PIPE                       # topoSetDict has the relocated puroxiaIn box
scripts/solve.sh PIPE              # simpleFoam, k-omega SST, 800 iterations
TEND=900 SNAPS=... python3 scripts/vhp_transport2.py case/PIPE 800 results/PIPE 5e-4 2
SNAP=900 python3 scripts/compare2.py A1 FAN2 DUCT PIPE
```

Raw fields for PIPE, PIPE0 and REV are archived alongside the earlier cases.
