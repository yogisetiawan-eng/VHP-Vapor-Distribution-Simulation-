# 2. Simulation approach and results

[← 1. Architecture](01-architecture.md) · [Summary](../README.md) · Next: [3. Reference →](03-reference.md)

---

## 2.1 The approach in five steps

```mermaid
flowchart LR
    S1["1. Geometry<br/>CAD → 108 parts"] --> S2["2. Mesh<br/>10 mm grid,<br/>997k cells"]
    S2 --> S3["3. Airflow<br/>fans off / on"]
    S3 --> S4["4. Run the cycle<br/>150 min IS FLO<br/>on the frozen flow"]
    S4 --> S5["5. Score every cell<br/>dose ÷ chamber median"]
```

| Step | What happens | Output |
|---|---|---|
| **1. Geometry** | Real cabinet STEP simplified with the rules in [chapter 1](01-architecture.md#15-rules-for-simplifying-the-real-cabinet) | 1.0 m³ of connected air in 938 × 768 × 1732 mm |
| **2. Mesh** | 10 mm cut-cell grid; obstacles become walls; box interiors are meshed | 996,635 cells, `checkMesh` passed, one connected region |
| **3. Airflow** | `simpleFoam`, k-ω SST, 25 °C. Puroxia 10 m³/h in at bottom-left, out at top-right | A0 fans off (1500 iterations), A1 fans at 458 m³/h (800 iterations) |
| **4. Transport** | H₂O₂ + water vapour carried by the flow, turbulent mixing, wall decomposition 0.5 mm/s, condensation when saturated, IS FLO controller with 65% RH and 1000 ppm limits | Full 150-min cycle, ~90 min compute per case |
| **5. Analysis** | Dose, peak saturation, liquid film and time-to-250 ppm in every cell; 78 probe points | Figures and tables below |

### How we score "treated"

- **Dose** = H₂O₂ concentration × time, summed over the cycle (ppm·min).
- Every spot is compared with the **median dose of the open chamber**. 1.00 means "as good as a typical open spot".
- **Below 0.50 = dead zone.** **Below 0.10 = effectively untreated.**

We compare ratios, not absolute ppm, because the model is not yet calibrated against a real cycle. Ratios are robust; absolute numbers are not.

---

## 2.2 Result 1: every dead zone is inside a box

![Dose inside each box](../images/boxes.png)

| Sub-instrument box | Fans off | Fans on | Verdict |
|---|---:|---:|---|
| RX Supply drawer | 0.00 | 0.00 | 🔴 Untreated in both cases |
| RX Waste drawer | 0.01 | 0.00 | 🔴 Untreated in both cases |
| Dislodger 1 enclosure | 0.24 | 0.13 | 🟠 Dead zone, fans do not help |
| Media warmer 2 | 0.33 | 0.22 | 🟠 Dead zone, fans do not help |
| Media warmer 1 | 0.17 | 0.32 | 🟠 Dead zone |
| Imager left | 0.00 | 0.34 | 🟡 Fans: untreated → marginal |
| Dislodger 2 enclosure | 0.31 | 0.39 | 🟠 Dead zone |
| Imager PC left | 0.00 | 0.48 | 🟡 Fans: untreated → marginal |
| Imager right | 0.04 | 0.68 | 🟢 OK with fans on |
| Imager PC right | 0.35 | 1.02 | 🟢 Full dose with fans on |

*Each value is the mean of 5 points in the box (centre + 4 corners), divided by the open-chamber median.*

**Why the RX drawers fail:** their only opening is one 125 × 25 mm slot in the side wall. With no flow path through the drawer, vapour can only creep in by diffusion, and the walls destroy it faster than it arrives. 100% of each drawer's volume stays below 10% of the chamber dose.

**Why left is worse than right:** the HEPA outlet in the ceiling only covers x = −22 to 395 mm, so the fan downflow lands on the right half. The left imager and PC sit outside it.

## 2.3 Result 2: the dose maps

![Dose maps](../images/maps.png)

*Top row: fans off. Bottom row: fans on. Left: vertical slice at mid depth. Middle and right: horizontal slices at 0.57 m and 1.39 m. Bright = full dose, dark = untreated.*

How to read it:
- The **bright background between the shelves** is the point: the open chamber is well treated.
- **Every dark patch is the inside of a box.**
- Fans off, the imagers at the top are solid dark. Fans on, they fill in (right more than left).
- The **RX drawer** (large dark square in the 0.57 m plan view) stays dark in both rows.

The open space is not perfectly uniform either: 29% of it is below half the median with fans off, 21% with fans on. Those spots are corners behind shelves, and none is as bad as a box interior.

## 2.4 Result 3: what the chamber does over time

![Sensor curves](../images/curves.png)

*Left: H₂O₂ at the Puroxia return. Middle: relative humidity. Right: liquid deposited on surfaces.*

| Observation | Number |
|---|---|
| Time to plateau | ~10 min |
| Plateau, conditioning (0.7 mL/min) | ~235 ppm fans on, ~222 ppm fans off |
| Plateau, dwell (0.5 mL/min) | ~190 ppm fans on, ~180 ppm fans off |
| Peak RH | ~50% (limit 65% never reached) |
| 1000 ppm limit | never approached |
| Liquid deposited | ~66 g out of 96 g of 35% solution injected |
| Where the liquid lands | 75–80% in the bottom 450 mm, near the inlet; ~none above 900 mm |

**Why it plateaus:** the air is **saturated**. At 25 °C the air can only hold so much peroxide + water vapour. Every extra drop beyond that leaves the gas as a thin liquid film on surfaces. So turning up the injection rate mostly makes more film, not more ppm.

**Why the film lands low:** at the assumed blower flow (10 m³/h), the incoming air carries ~3400 ppm, about three times what the air can hold. It condenses within tens of centimetres of the bottom-left inlet. This is the result most sensitive to the unknown Puroxia blower flow (see [open questions](03-reference.md#36-open-questions)).

## 2.5 Result 4: time does not fix it

The box-to-chamber ratios are **set within 15 minutes** of starting and then stay put. With fans on, the left imager is at 0.37 at 15 min and 0.38 at 150 min; the RX Supply drawer is 0.000 throughout. Longer dwell adds dose everywhere in proportion, so it cannot close the gap.

## 2.6 Result 5: the sensor is blind to the problem

The Puroxia sensor reads **0.96 to 1.18×** the open-chamber dose. It reports a healthy cycle even while the inside of a drawer is at zero. **A successful cycle on the Puroxia screen is not proof that the boxes were treated.** Biological or chemical indicators inside the boxes are needed for that.

---

## 2.7 What this means

```mermaid
flowchart TD
    Q["Problem: closed boxes are not treated"] --> W1["RX drawers<br/>0.00 — worst"]
    Q --> W2["Imagers / PCs<br/>depend on fans"]
    Q --> W3["Dislodgers / media warmers<br/>0.1–0.4"]
    W1 --> F1["Open or vent the drawers<br/>during the cycle"]
    W2 --> F2["Keep fans ON,<br/>add vents, widen HEPA coverage"]
    W3 --> F3["Vent openings / opened covers"]
    X["❌ Longer cycle<br/>❌ More injection"] -.->|won't help| Q
```

The fix is about **giving vapour a path into the boxes**, not about more peroxide or more time. Those cases are the Milestone 2 plan in [chapter 3](03-reference.md#38-next-steps-milestone-2).

## 2.8 How far to trust it

The pattern is driven by geometry, not by the uncertain coefficients. A box at 0.00 versus 0.68 is a real difference; 0.6 versus 0.8 is not. The full list of assumptions is in [chapter 3](03-reference.md#35-assumptions).

---

[← 1. Architecture](01-architecture.md) · [Summary](../README.md) · Next: [3. Reference →](03-reference.md)
