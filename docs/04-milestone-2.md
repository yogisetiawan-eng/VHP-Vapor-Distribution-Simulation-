# 4. Milestone 2 — what actually fixes the dead zones

[← Back to summary](../README.md) · [Journal](../JOURNAL.md) · [Report](https://claude.ai/artifact/NQKJxp6q7uC1cyFspr43Zn)

Milestone 1 found the dead zones. Milestone 2 tested fixes under one constraint from Yose: the cabinet and
its sub-modules already exist, so parameter changes and an added fan come before any change to the design.

## 4.1 Cases

| Case | Change | Hardware change | Flow dir |
| --- | --- | --- | --- |
| A0 | Puroxia flow only, built-in fans idle | none | `case/A0` |
| A1 | Built-in top fans at 458 m³/h (M1 baseline) | none | `case/A1` |
| F50 | Same fans at 229 m³/h | setpoint only | `case/F50` |
| INJHI | 1.2 mL/min conditioning, 1.0 mL/min dwell | profile only | reuses A1 |
| FANM | One 150 mm fan, mid height on the left, 4 m/s up | a fan placed inside | `case/FANM` |
| FANX | Same fan, aimed across the chamber | a fan placed inside | `case/FANX` |
| FANLO | One fan, low on the left, 4 m/s up | a fan placed inside | `case/FANLO` |
| FAN2 | Two fans, both bottom corners, 4 m/s up | two fans placed inside | `case/FAN2` |

Added fans are modelled as an `fvOptions` `vectorFixedValueConstraint` on a 150 × 150 × 100 mm cell zone,
holding the air there at 4 m/s — roughly a 150 mm fan moving 320 m³/h. The pressure solve keeps mass
conserved, so the zone acts as a jet source fed by entrainment, like a free-standing fan.

## 4.2 Results

Relative dose = mean ppm inside the box ÷ median ppm over the open chamber, at 15 minutes.

| Box | A0 | A1 | F50 | FANM | FANX | FANLO | FAN2 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Bottom block 238 | 0.75 | 0.96 | 0.99 | 0.43 | 0.74 | 1.96 | 1.76 |
| Bottom block 239 | 0.04 | 0.09 | 0.04 | 0.03 | 0.09 | 1.91 | 1.72 |
| Mid shelf block | 0.90 | 0.83 | 0.69 | 1.03 | 1.71 | 0.90 | 0.88 |
| PC, right | 0.36 | 0.97 | 0.78 | 0.95 | 0.84 | 0.90 | 0.88 |
| Media warmer 2 | 0.61 | 0.19 | 0.84 | 0.77 | 0.82 | 1.15 | 0.88 |
| Media warmer 1 | 0.23 | 0.29 | 0.25 | 0.67 | 0.68 | 0.73 | 0.69 |
| PC, left | 0.00 | 0.48 | 0.39 | 0.75 | 0.68 | 0.55 | 0.57 |
| Imager, right | 0.08 | 0.64 | 0.39 | 0.69 | 0.53 | 0.58 | 0.56 |
| Dislodger 2 | 0.24 | 0.42 | 0.22 | 0.51 | 0.39 | 0.29 | 0.48 |
| Imager, left | 0.00 | 0.36 | 0.28 | 0.15 | 0.28 | 0.27 | 0.36 |
| Dislodger 1 | 0.17 | 0.09 | 0.14 | 0.46 | 0.25 | 0.09 | 0.17 |
| RX Waste drawer | 0.03 | 0.00 | 0.05 | 0.00 | 0.12 | 0.27 | 0.60 |
| RX Supply drawer | 0.00 | 0.00 | 0.00 | 0.37 | 0.11 | 0.00 | 0.02 |
| **Open chamber below half dose** | 27% | 19% | 19% | 8% | 9% | 10% | 8% |
| **Worst box, RX excluded** | 0.00 | 0.09 | 0.04 | 0.03 | 0.09 | 0.09 | 0.17 |
| **Open-chamber median (ppm)** | 273 | 206 | 191 | 187 | 149 | 157 | 156 |

![Relative dose per box](../images/m2_boxes.png)

![Vapour on two vertical slices](../images/m2_maps.png)

## 4.3 Why setpoints cannot help

The IS FLO cycle injects roughly 60× more peroxide and water than 1 m³ of air at 25 °C holds, so the
chamber runs against the condensation limit from the first minutes. Transport is linear in the source and
capped by saturation, so the *relative* pattern of who gets vapour is a property of the flow field alone.
INJHI confirms it numerically: every box matched A1 to two decimal places while the condensate went from
11 g to 26 g at 20 minutes.

The same reasoning rules out longer dwell, which M1 had already shown adds no reach after the first
15 minutes.

## 4.4 The sealed RX compartments

Re-voxelising the CAD at 5 mm and labelling every disconnected air pocket:

| Pocket | Volume | Location (mm) |
| --- | --- | --- |
| RX Supply compartment | 99.2 L | x 20…404, y −384…175, z 712…1209 |
| RX Waste compartment | 77.6 L | x 20…404, y −384…−15, z 65…652 |
| base plinth void | 25.1 L | z 0…60, full footprint |
| remaining 11 pockets | < 8 L each | frame and panel voids |

Nothing else above 1 L is isolated. The imagers and PCs become fully connected at 5 mm, which means their
openings are real but narrower than the 10 mm grid used in M1 could resolve — so M1's assumed vents were a
reasonable stand-in, and its imager and PC numbers stand.

Flux measured through the assumed 125 × 25 mm RX slot, summing `phi` over the faces crossing the
compartment boundary:

| Case | RX Supply gross inflow | air changes/h | RX Waste gross inflow | air changes/h |
| --- | --- | --- | --- | --- |
| A0 | 0.004 m³/h | 0.04 | 0.033 m³/h | 0.45 |
| A1 | 0.000 m³/h | 0.00 | 0.018 m³/h | 0.25 |
| FANM | 1.945 m³/h | 21.05 | 0.012 m³/h | 0.16 |
| FANX | 0.306 m³/h | 3.31 | 0.058 m³/h | 0.78 |
| FANLO | 0.030 m³/h | 0.32 | 0.160 m³/h | 2.17 |

A dead-end cavity with one opening has no through-flow, only diffusion — which is why A0 and A1 deliver
nothing. An added fan can drive a jet-fed exchange through that single opening, which is a real mechanism,
but the opening itself is assumed. **Everything in the RX rows of §4.2 is conditional on it.**

The decisive experiment is cheap: a hydrogen peroxide chemical indicator strip inside each RX drawer, one
normal IS FLO cycle, cabinet closed.

## 4.5 Recommendation

1. Two ordinary ~150 mm fans standing on the chamber floor, one in each front bottom corner, blowing up.
   Placed before the cycle, removed after; nothing on the cabinet changes.
2. Built-in top fans at 100%.
3. No change to injection rate, RH target or dwell.
4. Run the RX indicator-strip test before deciding anything about those compartments.

Trade-off worth stating: stirring harder improves coverage but lowers peak concentration, from 206 ppm to
156 ppm at the open-chamber median, because more vapour meets more wall. If an acceptance criterion sets an
absolute ppm floor as well as uniformity, check that trade against it.

## 4.6 Reproducing

```bash
source /usr/share/openfoam/etc/bashrc
# flow: copy case/A1's constant/polyMesh and system, write 0/ with scripts/m1/mkfields.py,
# add constant/fvOptions + system/topoSetDictFan for an added fan, then:
bash scripts/m2/solve.sh FAN2
# dose, on the frozen flow field:
TEND=1800 SNAPS=900,1800 python3 scripts/m2/vhp_transport2.py case/FAN2 800 results/FAN2 5e-4 2
# comparison table and figures:
SNAP=900 python3 scripts/m2/compare.py A0 A1 F50 FANM FANX FANLO FAN2
python3 scripts/m2/figs_m2.py
```

`scripts/m2/pockets.py` lists the sealed air pockets, `scripts/m2/throat.py` measures the flux through a
compartment boundary, and `scripts/m2/openings.py` measures each box's open area at 5 mm.
