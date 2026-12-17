# VHP chamber study: can the vapour reach everywhere?

**👉 The fix, explained visually: [yogisetiawan-eng.github.io/VHP-Vapor-Distribution-Simulation-/solution/](https://yogisetiawan-eng.github.io/VHP-Vapor-Distribution-Simulation-/solution/)** — before/after in 3D, where the pipe and fans go, the parameters to run it with, and what it does not fix.

**🌐 Read it as a web page: [yogisetiawan-eng.github.io/VHP-Vapor-Distribution-Simulation-](https://yogisetiawan-eng.github.io/VHP-Vapor-Distribution-Simulation-/journal/)** (with an interactive 3D dead-zone viewer)

A simulation journal for vaporised hydrogen peroxide (VHP) sterilisation of the instrument cabinet, using the Puroxia **IS FLO** cycle.

> **The question:** when the Puroxia runs its IS FLO cycle, does the H₂O₂ vapour actually reach every surface inside the cabinet, including the inside of the closed sub-instrument boxes? If not, where are the dead zones and how do we fix them?

---

## The answer (Milestone 2, revised 17 Dec 2026)

| | What fixes it |
|---|---|
| 🌀 | **Two ordinary fans standing in the bottom corners, blowing up.** The only change tested that improves coverage: the badly treated share of the open chamber falls from 19% to 8%, and the worst box outside the RX drawers goes from 0.09 to 0.17 of chamber dose. |
| 🎛️ | **No setpoint helps.** Injecting 1.7× more peroxide left the distribution identical and made 2.4× the condensate. Distribution is a property of the airflow alone. |
| 📍 | **Placement beats power.** One fan treats what its jet reaches and starves what it draws from; mid-height fixes the middle and kills the bottom, low fixes the bottom. Two fans cover both. |
| 🚪 | **The RX drawer compartments are sealed.** At 5 mm the CAD gives their 99 L and 78 L — 20% of the cabinet's air — no opening at all. No airflow change can treat a sealed volume. |
| 🧪 | **One cycle settles it:** an H₂O₂ indicator strip inside each RX drawer says whether they leak in reality. |
| ⚖️ | **Trade-off:** stirring harder lowers peak concentration, 206 → 156 ppm, because more vapour meets more wall. |

![Relative dose per box](images/m2_boxes.png)

**Revised twice the same day.** The two floor fans leave the imagers exactly where they were (72 → 55 ppm and 131 → 87 ppm). Sealed feed hoses into the imagers fix that but are impractical. What finally works is **moving the feed point**: a ≥ 50 mm guide pipe from the Puroxia inlet nozzle up to z 1626 mm, so the vapour enters at the top of the cabinet instead of the bottom front. The cabinet inverts — 221–232 ppm at the floor, 334–455 ppm above 1.2 m — and with the two floor fans still carrying it back down, **every box outside the sealed RX drawers reaches at least 98 ppm**, against 26 ppm today, while the open chamber goes *up* from 216 to 263 ppm. No extra fan on the pipe; the Puroxia blower drives it. See [chapter 6](docs/06-inlet-pipe.md).

> ⚠️ The Puroxia probe sits at z 1522 mm, inside the zone the pipe enriches: it reads 455 ppm against a 210 ppm chamber mean (today 229 against 184). The 1000 ppm and 65% RH cut-outs may trip earlier. If they do, lower the conditioning rate rather than removing the pipe.

Full detail: [chapter 4](docs/04-milestone-2.md) · [chapter 5](docs/05-imager-feed.md) · [chapter 6](docs/06-inlet-pipe.md) · [Milestone 2 report](https://claude.ai/artifact/NQKJxp6q7uC1cyFspr43Zn) · [visual walkthrough](https://yogisetiawan-eng.github.io/VHP-Vapor-Distribution-Simulation-/solution/)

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
| 6 | [**The inlet guide pipe**](docs/06-inlet-pipe.md) | Moving the feed point to the top of the cabinet: the recommended fix, in absolute ppm, with the full parameter list |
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
solution/            ← visual walkthrough of the recommended fix (before/after 3D)
images/              ← figures used in the docs
scripts/geometry/    ← CAD → simplified obstacle geometry
scripts/m1/          ← mesh, case setup, transport solver, analysis
scripts/m2/          ← parameterised solver, fan cases, sealed-pocket and flux diagnostics
results/m1/          ← analysis.json, spot_rel.json (numbers behind the figures)
results/m2/          ← case comparison, sealed pockets, measured box openings
```

Full reports: [Simulation plan](https://claude.ai/artifact/76hwfstjHDXQV6MHeNuLQx) · [Milestone 1 report](https://claude.ai/artifact/4LtvMBJhzwyES13qrJGDMs) · [Milestone 2 report](https://claude.ai/artifact/NQKJxp6q7uC1cyFspr43Zn)
