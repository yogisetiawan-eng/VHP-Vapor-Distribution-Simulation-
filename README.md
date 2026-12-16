# VHP chamber study: can the vapour reach everywhere?

**🌐 Read it as a web page: [yogisetiawan-eng.github.io/VHP-Vapor-Distribution-Simulation-](https://yogisetiawan-eng.github.io/VHP-Vapor-Distribution-Simulation-/journal/)** (with an interactive 3D dead-zone viewer)

A simulation journal for vaporised hydrogen peroxide (VHP) sterilisation of the instrument cabinet, using the Puroxia **IS FLO** cycle.

> **The question:** when the Puroxia runs its IS FLO cycle, does the H₂O₂ vapour actually reach every surface inside the cabinet, including the inside of the closed sub-instrument boxes? If not, where are the dead zones and how do we fix them?

---

## The answer so far (Milestone 1, 15 Dec 2026)

| | What we found |
|---|---|
| ✅ | **The open cabinet is fine.** The air space between the shelves gets a full dose, with fans on or off. |
| ❌ | **Every dead zone is inside a closed box.** The **RX Supply and RX Waste drawers get under 1%** of the chamber dose. |
| 🌀 | **The top fans decide the imagers.** Fans off: imagers get 0 to 4%. Fans on: 34 to 102%. |
| ⏱️ | **A longer cycle will not help.** The pattern is set in the first 15 minutes and never changes. |
| 💧 | **The chamber is at its condensation limit** (~235 ppm). Extra peroxide becomes liquid film, not more gas. |
| 👁️ | **The Puroxia sensor cannot see the dead zones.** It reads the open chamber, so a "good" cycle can leave a drawer untreated. |

![Dose inside each box](images/boxes.png)

**Next (Milestone 2):** test fixes, starting with opening or venting the RX drawers during the cycle.

---

## Read the journal

| # | Chapter | What's in it |
|---|---|---|
| 1 | [**Architecture of the study and simulation**](docs/01-architecture.md) | The cabinet, the Puroxia loop, the two scenarios, and how the simulation pipeline is built |
| 2 | [**Simulation approach and results**](docs/02-approach-and-results.md) | How the model works, step by step, and everything Milestone 1 showed |
| 3 | [**Everything else useful**](docs/03-reference.md) | How VHP works (RH, ppm, condensation), IS FLO parameters, assumptions, open questions, how to reproduce, Milestone 2 plan |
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
images/              ← figures used in the docs
scripts/geometry/    ← CAD → simplified obstacle geometry
scripts/m1/          ← mesh, case setup, transport solver, analysis
results/m1/          ← analysis.json, spot_rel.json (numbers behind the figures)
```

Full reports: [Simulation plan](https://claude.ai/artifact/76hwfstjHDXQV6MHeNuLQx) · [Milestone 1 report](https://claude.ai/artifact/4LtvMBJhzwyES13qrJGDMs)
