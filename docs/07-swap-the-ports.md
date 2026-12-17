# Chapter 7 — Swap the two hoses

*17 December 2026*

Chapter 6 recommended a guide pipe carrying the Puroxia feed from the inlet nozzle up
to 1626 mm, so that the vapour entered at the top of the cabinet instead of the bottom
front. Yose's question in reply was the obvious one, and nobody had asked it:

> *if we switch IN and OUT, do we still need the pipe?*

**No.** The cabinet already has a port at the top — it is the return port. Swapping the
two hoses puts the feed there for free, and it is a better configuration than the pipe
on almost every measure.

## Case SWAP

Same mesh, same cycle, same two floor fans. Only the two port patches change places:

```
puroxiaIn   (-0.374 -0.390 0.114)(-0.322 -0.378 0.166)  ->  (0.338 -0.390 1.496)(0.390 -0.378 1.548)
puroxiaOut  (0.338 -0.390 1.496)(0.390 -0.378 1.548)    ->  (-0.374 -0.390 0.114)(-0.322 -0.378 0.166)
```

So: vapour in at the top right, 1522 mm; return out at the bottom left, 140 mm.
Flow 0.002778 m³/s unchanged, built-in fans 100% unchanged, injection profile unchanged.
Flow re-solved (`simpleFoam`, 800 iterations), transport at dt = 2 s to t = 900 s.

The transport solver needs no change: the controller reads the flux-weighted
`puroxiaOut` patch, so the Puroxia probe automatically follows the return hose to the
bottom of the cabinet, which is what would happen physically.

## Results at t = 900 s

| Box, ppm | A1 (today) | FAN2 | PIPE | **SWAP** |
|---|---|---|---|---|
| RX Supply | 0 | 3 | 1 | 2 |
| RX Waste | 1 | 93 | 39 | 39 |
| Imager left | 72 | 55 | **179** | 106 |
| Imager right | 131 | 87 | 254 | 249 |
| PC left | 100 | 89 | 269 | 274 |
| PC right | 199 | 137 | 391 | 279 |
| Mid shelf block | 185 | 148 | 165 | 161 |
| Bottom block 238 | 229 | 275 | 150 | 207 |
| Bottom block 239 | 69 | 292 | 121 | 173 |
| Dislodger 1 | 26 | 36 | 98 | 158 |
| Dislodger 2 | 93 | 82 | 131 | 177 |
| Media warmer 1 | 93 | 134 | 202 | 254 |
| Media warmer 2 | 53 | 153 | 217 | 306 |
| **Open chamber median** | 216 | 168 | 263 | **264** |
| Chamber mean | 184 | 172 | 210 | 200 |
| **Worst box excl. RX** | **26** | 36 | 98 | **106** |
| Open chamber below half dose | 13.2% | 2.9% | 5.6% | **2.0%** |
| Puroxia sensor | 228 | 154 | 453 | **193** |
| Sensor ÷ chamber mean | 1.24 | 0.90 | 2.16 | **0.97** |
| Condensate at 15 min | 7.8 g | 9.0 g | 2.3 g | 5.1 g |

## Why the swap beats the pipe

**It makes the cabinet flat, not top-heavy.** Open-chamber median by height band:

| Height, mm | A1 | FAN2 | PIPE | **SWAP** |
|---|---|---|---|---|
| 0–200 | 193 | 199 | 245 | 299 |
| 200–400 | 174 | 230 | 248 | 286 |
| 400–600 | 365 | 349 | 165 | 203 |
| 600–800 | 171 | 256 | 183 | 214 |
| 800–1000 | 186 | 138 | 320 | 264 |
| 1000–1200 | 183 | 134 | 233 | 216 |
| 1200–1400 | 218 | 146 | 382 | 284 |
| 1400–1600 | 225 | 152 | 424 | 303 |
| 1600–1800 | 232 | 156 | 458 | 305 |
| **spread** | 171–365 | 134–349 | 165–458 | **203–305** |

PIPE feeds high and extracts high — both ports end up within 200 mm of the ceiling, so
part of the feed short-circuits straight to the return and the cabinet becomes strongly
top-heavy. SWAP feeds high and extracts low, which is a single draught down through the
whole cabinet. The result is the flattest distribution of any case in this study, and
the lowest fraction of open chamber under half dose: 2.0%.

**The sensor problem disappears.** The probe moves down with the return hose and reads
193 ppm against a 200 ppm chamber mean — a ratio of 0.97, closer to the truth than the
cabinet manages today (1.24). The 1000 ppm and 65% RH cut-outs behave exactly as they do
now, where with the pipe they would have tripped early.

**No DIY part sits in the vapour path.** This matters more than the table shows. The
pipe was modelled as a lossless conduit; a real unheated 1.8 m tube would condense some
vapour on its inner wall and deliver less than simulated. The swap keeps the vapour
inside the Puroxia's own heated hose the whole way, so there is no such gap between the
model and reality.

## What the swap gives up

**The left imager.** The pipe discharged at the top *left*, so imager left reached
179 ppm; the swap feeds the top *right*, and imager left reaches 106 ppm. That is 1.5×
what it gets today, but it is the only box outside the sealed RX drawers still below the
132 ppm half-chamber line, and it is the weakest point of this configuration.

A short duct taking the swapped feed across to the top left ought to recover it — at the
cost of putting a part back in the vapour path. **That case has not been run.**

Everything else moves the other way: dislodger 1 98 → 158, dislodger 2 131 → 177,
bottom block 239 121 → 173, bottom block 238 150 → 207, media warmer 1 202 → 254,
media warmer 2 217 → 306.

## The floor fans are still needed

The swap changes where the vapour enters; it does not sweep the lower half. The
PIPE / PIPE0 pair in chapter 6 is the evidence: with the feed at the top and the floor
fans removed, the upper boxes hold up (imagers 198 and 259 ppm) but bottom block 239
falls to 12 ppm and RX Waste to zero. That test was run with the pipe rather than the
swap, but the mechanism is the feed height, which is the same.

## Before this goes anywhere near a validation run

Two things the simulation cannot answer:

1. **Does the supply hose reach the upper port, and stay heated over that run?** The
   vapour leaves the vaporiser at 125 °C. A longer or colder supply run condenses inside
   the hose, and nothing in the model accounts for that.
2. **IS FLO is specified with the inlet low and the outlet high.** Swapping is a
   deviation from the written profile. Everything above says the cabinet is better the
   other way round, but that is Puroxia's call to sign off, not a change to make quietly.

## Recommended configuration, as it now stands

- **Swap the two Puroxia hoses**: supply onto the upper port (top right, 1522 mm),
  return onto the lower port (bottom left, 140 mm). No new parts.
- **Two added floor fans**, ≈ 150 mm, ≈ 300 m³/h, blowing straight up: fan 1 centred
  124 mm from the left wall, fan 2 centred 744 mm from the left wall, both 159 mm from
  the front panel, hub ≈ 300 mm above the floor.
- **Built-in top fans at 100%.** Not 50%, not reversed.
- **IS FLO profile unchanged**: 35% H₂O₂, vaporiser 125 °C, 0.7 mL/min × 3000 s then
  0.5 mL/min × 6000 s, RH 40 / 65%, 1000 / 1 ppm, blower speed 1. Chamber ≥ 25 °C,
  start RH 40%.

## Still open

The RX drawer indicator-strip test. Both RX compartments are sealed in the CAD at 10 mm
and 5 mm, and every RX figure in every case is conditional on an assumed 125 × 25 mm
slot. No feed point and no fan can treat a sealed volume.

## Reproducing

```bash
source /usr/share/openfoam/etc/bashrc
# scripts/m2/cases/SWAP/topoSetDict has the two port boxes exchanged
bash scripts/mkmesh.sh SWAP out/fluid.npy      # then fix the obstacles patch to type wall
python3 scripts/mkfields.py case/SWAP A1 0.1273 0.002778
bash scripts/solve.sh SWAP
TEND=900 python3 scripts/vhp_transport2.py case/SWAP 800 results/SWAP 5e-4 2
SNAP=900 python3 scripts/compare2.py A1 FAN2 PIPE SWAP
```
