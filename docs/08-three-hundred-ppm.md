# Chapter 8 · Reaching 300 ppm everywhere

Yose set a target: **at least 300 ppm of H₂O₂ in every part of the cabinet**, with an honest
statement of anything that cannot get there without a major change. This chapter is the answer.

The recommended configuration — case **MAX25** — is:

| | |
|---|---|
| Puroxia hoses | **swapped**: supply on the upper port (top right, z 1522 mm), return on the lower one (bottom left, z 140 mm) |
| Added floor fans | two, ≈150 mm, ≈300 m³/h, front corners, blowing up |
| Added imager fan | one, ≈60 mm, in the rear gap behind the **left** imager, blowing into its rear slot |
| Puroxia blower | **≈ 60 m³/h** (was speed 1, ≈ 10 m³/h) |
| Injection | **1.7 / 1.4 mL/min** conditioning / dwell (was 0.7 / 0.5) |
| Built-in top fans | 100% |
| Chamber | 25 °C, starting 40% RH; 30 °C optional |

Result at t = 900 s: open chamber median **567 ppm**, chamber mean 451 ppm, **eleven of the
thirteen enclosures over 300 ppm**, worst non-RX enclosure 350 ppm (dislodger 1), 5.2% of the
open chamber still under 300 ppm. The two that miss are the sealed RX drawers.

## Why the level had to be raised at all

Chapter 7 fixed *where* the vapour goes. It did not raise *how much* there is: the swapped-port
case runs at an open-chamber median of 264 ppm, so most enclosures sat between 100 and 300 ppm.

Two numbers set the level, and neither is saturation:

* **The wall sink.** 27.5 m² of reactive surface (4.73 m² of cabinet wall plus 22.79 m² of
  obstacle surface) at the assumed k_w = 5 × 10⁻⁴ m/s consumes 0.0138 m³/s ≈ **49.5 m³/h** of
  vapour. At steady state injection balances that sink, and 0.7 mL/min of 35% peroxide against it
  lands the cabinet near 240 ppm — which is where every standard-profile run ends up.
* **Saturation is not the limit.** At 25 °C and 40% RH the air can hold about 711 ppm of H₂O₂
  before condensing (1002 ppm at 30 °C, 1396 at 35 °C). 567 ppm leaves room, though not much.

So to average more, inject more. The reason that failed in chapter 4 is the **nozzle**, not the
chamber: the Puroxia carries the whole feed in 10 m³/h of air, and at 1.2 mL/min that airstream
leaves the nozzle at RS ≈ 1.31 — already supersaturated — so the extra peroxide condenses within
centimetres of the inlet. Opening the blower to 60 m³/h dilutes the entering stream below
saturation, and the same feed stays as vapour.

### Evidence that rate and distribution are independent

Case **INJHI** (1.2 / 1.0 mL/min at the original blower) against A1 at t = 1800 s:

| box | A1 | INJHI | ratio |
|---|---|---|---|
| imager_L | 60.7 | 67.3 | ×1.11 |
| imager_R | 128.7 | 142.7 | ×1.11 |
| pc_L | 104.1 | 115.6 | ×1.11 |
| mid_block | 123.0 | 135.6 | ×1.10 |
| dislodger_1 | 13.0 | 14.3 | ×1.10 |
| condensate | 16.7 g | 37.8 g | ×2.26 |

Every box moves by the same factor; only the condensate changes shape. Rate sets the level,
airflow sets the distribution.

## The sweep

| case | ports | floor fans | imager fan | blower | injection | T |
|---|---|---|---|---|---|---|
| A1 | as built | – | – | 10 m³/h | 0.7 / 0.5 | 25 °C |
| SWAP | swapped | yes | – | 10 | 0.7 / 0.5 | 25 °C |
| SWAPL | supply moved to top-left wall | yes | – | 10 | 0.7 / 0.5 | 25 °C |
| SWAPB | swapped | yes | – | **60** | 0.7 / 0.5 | 25 °C |
| S300 | swapped | yes | – | 40 | 1.2 / 1.0 | 25 °C |
| FINAL | swapped | yes | yes | 40 | 1.2 / 1.0 | 25 °C |
| MAXNF | swapped | yes | **no** | 60 | 1.7 / 1.4 | 25 °C |
| **MAX25** | swapped | yes | yes | 60 | 1.7 / 1.4 | **25 °C** |
| MAX30 | swapped | yes | yes | 60 | 1.7 / 1.4 | 30 °C |

Mean ppm inside each enclosure at t = 900 s:

| box | A1 | SWAP | SWAPB | S300 | FINAL | MAXNF | **MAX25** | MAX30 |
|---|---|---|---|---|---|---|---|---|
| pc_R | 199 | 279 | 370 | 582 | 580 | 716 | **708** | 791 |
| imager_R | 131 | 249 | 308 | 505 | 487 | 631 | **601** | 650 |
| pc_L | 100 | 274 | 350 | 522 | 375 | 664 | **600** | 653 |
| mediawarmer_1 | 93 | 254 | 304 | 432 | 381 | 591 | **552** | 612 |
| mediawarmer_2 | 53 | 306 | 298 | 472 | 440 | 585 | **513** | 568 |
| dislodger_2 | 93 | 177 | 210 | 417 | 302 | 405 | **466** | 511 |
| imager_L | 72 | 106 | 99 | 193 | 221 | 192 | **460** | 512 |
| bot_block_238 | 229 | 207 | 205 | 307 | 344 | 393 | **438** | 489 |
| bot_block_239 | 69 | 173 | 180 | 237 | 295 | 345 | **394** | 439 |
| mid_block | 185 | 161 | 206 | 293 | 308 | 394 | **364** | 405 |
| dislodger_1 | 26 | 158 | 188 | 230 | 286 | 365 | **350** | 386 |
| RX_waste | 1 | 39 | 58 | 79 | 94 | 110 | **109** | 122 |
| RX_supply | 0 | 2 | 31 | 21 | 9 | 57 | **31** | 34 |
| open median | 216 | 264 | 298 | 475 | 473 | 576 | **567** | 628 |
| chamber mean | 184 | 200 | 226 | 351 | 351 | 434 | **451** | 501 |
| open 10th pct | 95 | 179 | 205 | 324 | 312 | 354 | **365** | 404 |
| open % under 300 | 77.7 | 65.6 | 50.0 | 7.4 | 9.0 | 5.8 | **5.2** | 3.2 |
| Puroxia sensor | 228 | 193 | 271 | 368 | 366 | 520 | **518** | 576 |
| condensate at 900 s | 7.8 g | 5.1 g | 1.8 g | 9.5 g | 8.8 g | 13.8 g | **12.4 g** | 8.7 g |

## The left imager, and why its fan is not optional

MAXNF is MAX25 with the small fan removed and nothing else changed. The left imager falls from
**460 ppm to 192 ppm** — the only enclosure outside the RX drawers that then misses the target.

The cause is the ceiling flow, not the housing. Measured in SWAP: the air immediately outside
imager_L is 266 ppm against 106 inside (ratio **0.40**), while imager_R runs 257 outside / 249
inside (**0.97**). Internal air speed is 0.026 m/s on the left against 0.047 on the right. The ceiling
vertical velocity is +0.298 m/s (upward) over the left half and −0.296 m/s (downward) over the
right: the HEPA discharge occupies the right half of the ceiling and the fan return the left, so
the right housing sits under a jet and the left in the return.

Opening size is not the limiter — at 5 mm the CAD gives imager_L a 225 cm² rear opening and
imager_R only 2.5 cm².

**SWAPL** tested the obvious alternative: move the feed to the top-left wall. The air outside
imager_L rose from 266 to 338 ppm and inside only from 106 to 147, so the ratio barely moved,
**0.40 to 0.44**. Moving the feed does not change exchange; only a fan at the housing does.

**SWAPB** settles the last possibility, that the faster blower might do the job on its own. It does not:
with the blower opened and nothing else changed, imager_L goes 106 → 99 ppm while the air around it goes
266 → 318, so its exchange ratio *falls*, 0.40 → 0.31. Measured the same way in every case — the box mean
over the mean of a 120 mm shell of air around it — that ratio is 0.36 today, 0.40 with the hoses swapped,
0.31 with the blower open, 0.32 with the injection raised, and **0.79** with the 60 mm fan. Nothing but the
fan moves it.

> An earlier draft of this chapter and of the walkthrough credited the blower with lifting that ratio from
> 0.27 to 0.68. That was wrong: 0.68 was MAX25, which already has the fan. The isolated run above is what
> settles it, and the numbers here replace the earlier ones.

## Inside/outside ratios at MAX25

Each enclosure's mean divided by the mean of a 120 mm shell of air around it. Below 1 means the box is
exchange-limited; the imager fan is the only change that moves one of these numbers:

```
box             MAX25   MAXNF (no imager fan)
RX_supply        0.06    0.12
RX_waste         0.20    0.20
imager_L         0.79    0.32
dislodger_1      0.58    0.64
bot_block_239    0.81    0.75
dislodger_2      0.82    0.76
bot_block_238    0.91    0.87
mid_block        0.94    1.01
mediawarmer_2    0.95    1.07
imager_R         1.06    1.17
mediawarmer_1    1.07    1.17
pc_L             1.11    1.28
pc_R             1.25    1.22
```

## Open chamber by height

Median ppm in the open chamber (enclosure interiors excluded), 200 mm bands, floor to roof:

| band, mm | A1 | FAN2 | PIPE | SWAP | MAX25 | MAX25 % under 300 |
|---|---|---|---|---|---|---|
| 0–200 | 193 | 199 | 245 | 299 | 623 | 0.1 |
| 200–400 | 174 | 230 | 248 | 286 | 608 | 0.1 |
| 400–600 | 365 | 349 | 165 | 203 | 527 | 0.5 |
| 600–800 | 171 | 256 | 183 | 214 | 521 | 4.0 |
| 800–1000 | 186 | 138 | 320 | 264 | 477 | 7.8 |
| 1000–1200 | 183 | 134 | 233 | 216 | 388 | 23.4 |
| 1200–1400 | 218 | 146 | 382 | 284 | 698 | 10.5 |
| 1400–1600 | 225 | 152 | 424 | 303 | 700 | 0.0 |
| 1600–1800 | 232 | 156 | 458 | 305 | 687 | 0.0 |

The residual 5.2% under 300 ppm is concentrated in the 1.0–1.2 m band, the quietest part of the
cabinet between the two feeds. At 30 °C it falls to 3.2%.

## What cannot reach 300 ppm

**RX Supply (31 ppm) and RX Waste (109 ppm).** At 5 mm resolution the CAD gives both compartments
no opening at all: 99 L and 78 L of sealed volume, together a fifth of the cabinet's free air.
Their inside/outside ratios of 0.06 and 0.20 mean the open chamber would have to reach about
**4700 ppm** and **1500 ppm** respectively — past the condensation limit at any workable
temperature and past the 1000 ppm cut-out. Every RX number in every case already assumes a
125 × 25 mm slot the CAD does not contain; measured as drawn they receive nothing.

The three honest options, all of them cabinet changes:

1. Empty the drawers and treat their contents in the open chamber.
2. Run a feed duct in through a new port.
3. Cut a permanent vent.

The indicator-strip test still decides which is needed: put an H₂O₂ chemical indicator inside each
RX drawer and run one normal IS FLO cycle. If the strips change colour, the compartments breathe
through gaps the CAD leaves out and can be modelled properly.

## Caveats

* **k_w = 5 × 10⁻⁴ m/s is assumed, never calibrated.** Relative comparisons between cases are
  solid; absolute ppm is not. Warming the chamber may raise k_w, which is not modelled.
* **Condensation margin is thin.** 12.4 g of film forms in the first 15 minutes against 7.8 g
  today. 30 °C raises the level *and* cuts the film to 8.7 g.
* **The Puroxia probe reads 518 ppm** against a 451 ppm mean (ratio 1.15 — honest, unlike the
  guide pipe's 2.17), but that is halfway to the 1000 ppm ceiling. If a real unit cuts out early,
  back the conditioning rate off a step; the distribution will not change.
* **The port swap deviates from the written IS FLO profile**, which specifies the inlet low. It
  needs Puroxia's sign-off, and the supply hose must stay heated over its longer run.
* **The imager fan needs power inside the chamber** — the only part of the fix that is not simply
  set down on a shelf.

## Reproducing

```
cd case/MAX
# ports: system/topoSetDict (pin top right, pout bottom left)
# fans:  system/fvOptions (two floor zones + imgzone behind the left imager)
bash ../../scripts/mkmesh.sh MAX ../../out/fluid.npy
python3 ../../scripts/mkfields.py MAX A1 0.1273 0.016667
bash ../../scripts/solve.sh MAX
TC=25 QCOND=1.7 QDWELL=1.4 PPMMAX=1000 TEND=900 SNAPS=... \
  python3 ../../scripts/vhp_transport2.py MAX ../../results/MAX25
SNAP=900 python3 ../../scripts/compare2.py A1 SWAP MAX25
```

`qpur = 0.016667 m³/s` is the 60 m³/h blower. For MAX30, the same with `TC=30`.
