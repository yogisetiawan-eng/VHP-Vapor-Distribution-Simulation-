# VHP chamber study: can the vapour reach everywhere?

**👉 The fix, explained visually: [yogisetiawan-eng.github.io/VHP-Vapor-Distribution-Simulation-/solution/](https://yogisetiawan-eng.github.io/VHP-Vapor-Distribution-Simulation-/solution/)** — before/after in 3D, why each part is there, the parameters to run it with, and what it does not fix.

**🌐 Read it as a web page: [yogisetiawan-eng.github.io/VHP-Vapor-Distribution-Simulation-](https://yogisetiawan-eng.github.io/VHP-Vapor-Distribution-Simulation-/journal/)** (with an interactive 3D dead-zone viewer)

**Today 0 of 13 enclosures reach 300 ppm. With the fix, 11 of 13 do** (the two left are the sealed RX drawers).

![Today vs the fix: every enclosure red or green against 300 ppm](journal/media/hero_today_vs_recommended.png)

A simulation journal for vaporised hydrogen peroxide (VHP) sterilisation of the instrument cabinet, using the Puroxia **IS FLO** cycle.

> **The question:** when the Puroxia runs its IS FLO cycle, does the H₂O₂ vapour actually reach every surface inside the cabinet, including the inside of the closed sub-instrument boxes? If not, where are the dead zones and how do we fix them?

---

## The answer (Milestone 2, revised 17 Dec 2026)

| | What fixes it |
|---|---|
| 🔀 | **Swap the two Puroxia hoses.** Feed the cabinet at the top-right port and return from the bottom-left one. No new part, and it flattens the cabinet more than anything else tested. |
| 🌀 | **Three added fans.** Two ordinary fans standing in the bottom corners blowing up, which carry the lower half once the feed moves to the top, and one 60 mm fan behind the left imager, without which that housing holds 192 ppm instead of 460. |
| 💨 | **Open the blower and the injection together.** 10 → 60 m³/h and 0.7 / 0.5 → 1.7 / 1.4 mL/min. The blower is what makes the extra peroxide possible: at 10 m³/h the feed supersaturates at the nozzle and condenses there. |
| 🎛️ | **No setpoint changes the distribution.** 1.7× the peroxide at the original blower multiplied every single box by ×1.10 and made 2.3× the condensate. Rate sets the level, airflow sets who gets it. |
| 🎯 | **Result: 11 of 13 enclosures over 300 ppm.** Open chamber 216 → 567 ppm, worst non-RX enclosure 26 → 350 ppm. |
| 🚪 | **The RX drawer compartments are sealed and cannot get there.** At 5 mm the CAD gives their 99 L and 78 L — 20% of the cabinet's air — no opening at all. Reaching 300 ppm inside them would need about 4700 and 1500 ppm in the open chamber. |
| 🧪 | **One cycle settles that:** an H₂O₂ indicator strip inside each RX drawer says whether they leak in reality. |

![Relative dose per box](images/m2_boxes.png)

**Revised four times the same day.** The two floor fans leave the imagers exactly where they were (72 → 55 ppm and 131 → 87 ppm). Sealed feed hoses into the imagers fix that but are impractical, and an inlet guide pipe ([chapter 6](docs/06-inlet-pipe.md)) leaves the cabinet top-heavy. What works for *where* the vapour goes is to **swap the two Puroxia hoses** — supply onto the upper port (top right, 1522 mm), return onto the lower one (bottom left, 140 mm) — which needs no new part at all and gives the flattest cabinet of every case tested ([chapter 7](docs/07-swap-the-ports.md)).

Yose then set a floor: **300 ppm everywhere**. The swap alone does not reach it, because it changes the distribution and not the level. The level is set by the wall sink — 27.5 m² of reactive surface consuming about 50 m³/h of vapour — and raising injection had failed earlier only because the Puroxia carries its whole feed in 10 m³/h of air, so the entering stream supersaturates at the nozzle. **Open the blower to 60 m³/h and the injection to 1.7 / 1.4 mL/min together**, add **one 60 mm fan behind the left imager**, and with the swap and the two floor fans the cabinet reaches an open-chamber median of **567 ppm** (216 today), a worst non-RX enclosure of **350 ppm** (26 today), and **11 of its 13 enclosures over 300 ppm**. See [chapter 8](docs/08-three-hundred-ppm.md).

> ⚠️ Three caveats. **The two RX drawers cannot reach 300 ppm** — sealed, at inside/outside ratios of 0.06 and 0.20, they would need about 4700 and 1500 ppm in the open chamber; the options are emptying them, ducting into them or venting them, all cabinet changes. **Condensation margin is thinner**: 12.4 g of film in 15 minutes against 7.8 g today, which 30 °C cuts back to 8.7 g while raising the level further. And **IS FLO is specified with the inlet low**, so the swap is a deviation Puroxia should sign off, with the supply hose kept heated over its longer run.

Full detail: [chapter 4](docs/04-milestone-2.md) · [chapter 5](docs/05-imager-feed.md) · [chapter 6](docs/06-inlet-pipe.md) · [chapter 7](docs/07-swap-the-ports.md) · [chapter 8](docs/08-three-hundred-ppm.md) · [Milestone 2 report](https://claude.ai/artifact/NQKJxp6q7uC1cyFspr43Zn) · [visual walkthrough](https://yogisetiawan-eng.github.io/VHP-Vapor-Distribution-Simulation-/solution/)

---

## What Milestone 1 found (15 Dec 2026)

| | What we found |
|---|---|
| ✅ | **The open cabinet is fine.** The air space between the shelves gets a full dose, with fans on or off. |
| ❌ | **Every dead zone is inside a closed box.** The **RX Supply and RX Waste drawers get under 1%** of the chamber dose. |
| 🌀 | **The top fans decide the imagers.** Fans off: imagers get 0 to 4%. Fans on: 34 to 102%. |
| ⏱️ | **A longer cycle will not help.** The pattern is set in the first 15 minutes and never changes. |
| 💧 | **The chamber is at its condensation limit** (~235 ppm). Extra peroxide becomes liquid film, not more gas. |
| 👁️ | **The Puroxia sensor cannot see the dead zones.** It reads the open chamber, so a "good" cycle can leave a drawer untreated. |

![Dose inside each box](images/boxes.png)

**Correction from Milestone 2:** the imagers and PCs do have real openings — the 10 mm grid closed them, so the assumed vents were justified and these numbers stand. The RX compartments' assumed slot, however, has no counterpart in the CAD.

---

## Read the journal

| # | Chapter | What's in it |
|---|---|---|
| 1 | [**Architecture of the study and simulation**](docs/01-architecture.md) | The cabinet, the Puroxia loop, the two scenarios, and how the simulation pipeline is built |
| 2 | [**Simulation approach and results**](docs/02-approach-and-results.md) | How the model works, step by step, and everything Milestone 1 showed |
| 3 | [**Everything else useful**](docs/03-reference.md) | How VHP works (RH, ppm, condensation), IS FLO parameters, assumptions, open questions, how to reproduce |
| 4 | [**Milestone 2: what actually fixes it**](docs/04-milestone-2.md) | The eight cases, why setpoints cannot help, the sealed RX compartments, and the recommendation |
| 5 | [**Solving the imagers**](docs/05-imager-feed.md) | Why no fan placement reaches them, the height profile that explains it, and the feed hose that does |
| 6 | [**The inlet guide pipe**](docs/06-inlet-pipe.md) | Moving the feed point to the top of the cabinet, in absolute ppm, with the full parameter list |
| 7 | [**Swap the two hoses**](docs/07-swap-the-ports.md) | The same move with no new part — and what it gives up |
| 8 | [**Reaching 300 ppm everywhere**](docs/08-three-hundred-ppm.md) | The blower, the injection rate and the imager fan: the recommended configuration, and the two places that cannot get there |
| 📓 | [**Journal log**](JOURNAL.md) | Dated entries: what was done, decided and learned |

---

## The study in one picture

```mermaid
flowchart LR
    A["Real cabinet CAD<br/>(3,168 parts)"] --> B["Simplify<br/>108 flow-relevant parts"]
    B --> C["Mesh<br/>~1M cells, 10 mm"]
    C --> D["Airflow<br/>OpenFOAM simpleFoam"]
    D --> E["VHP + water transport<br/>custom solver, 150-min IS FLO cycle"]
    E --> F["Dose map<br/>where is it low?"]
    F --> G{"Dead zones?"}
    G -- yes --> H["Milestone 2<br/>test fixes"]
    H --> I["Two added fans<br/>coverage 19% → 8% poorly treated"]
    H --> C
```

## Repository layout

```
README.md            ← you are here (summary)
JOURNAL.md           ← dated log of the study
docs/
  01-architecture.md
  02-approach-and-results.md
  03-reference.md
  04-milestone-2.md
  05-imager-feed.md
  06-inlet-pipe.md
  07-swap-the-ports.md
  08-three-hundred-ppm.md
solution/            ← visual walkthrough of the recommended fix (before/after 3D)
images/              ← figures used in the docs
scripts/geometry/    ← CAD → simplified obstacle geometry
scripts/m1/          ← mesh, case setup, transport solver, analysis
scripts/m2/          ← parameterised solver, fan cases, sealed-pocket and flux diagnostics
results/m1/          ← analysis.json, spot_rel.json (numbers behind the figures)
results/m2/          ← case comparison, sealed pockets, measured box openings
```

Full reports: [Simulation plan](https://claude.ai/artifact/76hwfstjHDXQV6MHeNuLQx) · [Milestone 1 report](https://claude.ai/artifact/4LtvMBJhzwyES13qrJGDMs) · [Milestone 2 report](https://claude.ai/artifact/NQKJxp6q7uC1cyFspr43Zn)
