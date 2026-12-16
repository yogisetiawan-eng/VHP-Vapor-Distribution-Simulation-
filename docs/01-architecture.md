# 1. Architecture of the study and simulation

[← Back to summary](../README.md) · Next: [2. Approach and results →](02-approach-and-results.md)

---

## 1.1 What we are studying

The instrument cabinet is sterilised with VHP from a **Puroxia** generator running the **IS FLO** profile. The Puroxia pushes hot peroxide vapour into the cabinet through a port at the **bottom left**, pulls air back out through a port at the **top right**, and recirculates it in a closed loop.

Inside the cabinet are shelves carrying sub-instruments: RX drawers, imagers, imager PCs, dislodgers, media warmers. Some of these are closed boxes. **The study asks whether vapour gets inside them.**

![Cabinet with ports](../images/cabinet_simplified_views.png)

*Left: front view with the front panel removed. Right: 3/4 view. Blue = Puroxia inlet (IN), red = Puroxia return (OUT), green = HEPA outlet of the top fan box.*

## 1.2 The cabinet in numbers

| Item | Value |
|---|---|
| Interior | 938 W × 768 D × 1732 H mm |
| Free air volume | ~1.0 m³ (one connected region) |
| Puroxia IN port | Bottom-left front, x = −348 mm, z = 140 mm |
| Puroxia OUT port | Top-right front, x = 364 mm, z = 1522 mm |
| Top fan box | 4 × 150 mm fans, HEPA outlet 417 × 578 mm in the ceiling (x = −22 to 395 mm, i.e. the right half) |
| Temperature | ~25 °C |
| Walls / shelves | Powder-coated aluminium |

## 1.3 The physical system as a loop

```mermaid
flowchart LR
    subgraph PUR["Puroxia generator"]
        INJ["Inject 35% H₂O₂<br/>0.7 → 0.5 mL/min"] --> VAP["Vaporiser<br/>125 °C"]
        SEN["Sensor<br/>ppm + RH"] --> CTRL{"RH > 65%<br/>or ppm > 1000?"}
        CTRL -- "yes: pause" --> INJ
    end
    VAP -- "IN port<br/>bottom-left" --> CAB
    subgraph CAB["Cabinet ~1.0 m³"]
        OPEN["Open space<br/>between shelves"]
        BOX["Closed boxes<br/>RX drawers, imagers, PCs…"]
        FAN["Top fans + HEPA<br/>recirculate inside<br/>(on or off)"]
        OPEN <-. "small slots<br/>only" .-> BOX
        FAN --> OPEN
    end
    CAB -- "OUT port<br/>top-right" --> SEN
```

Key idea: the Puroxia only "sees" the air that comes back through the OUT port. Anything that happens inside a closed box is invisible to it.

## 1.4 The two scenarios (Milestone 1)

| Case | Top fans | Why |
|---|---|---|
| **A0** | Off | The worst case: only the Puroxia's own small flow moves the air |
| **A1** | On, recirculating ~458 m³/h through the HEPA outlet | The top is closed and the fans stir the air inside; their real behaviour during the cycle is uncertain, so fan mode is a variable |

## 1.5 Rules for simplifying the real cabinet

The real CAD (`INS0000BV … CCS11.step`, 209 MB, 3,168 parts) is far too detailed for airflow. These rules, agreed with Yose, turn it into a flow model:

- **Drawers closed**, **front openings sealed** (as during a real cycle)
- Keep only the **shelving frame, sub-instruments and real obstacles**
- Drop fasteners, washers, seals, cables, sensors, boards and anything smaller than 40 mm
- **Every sub-instrument box is treated as hollow**, because the goal is to reach inside them
  - RX boxes: use their real openings from the CAD (one 125 × 25 mm side slot each)
  - Imagers and PCs are solid in the CAD, so they are modelled as **hollow shells with two vent slots** (20 × 100 mm), an assumption to be checked

Result: **108 flow-relevant parts**, ~400k triangles.

## 1.6 The simulation pipeline

```mermaid
flowchart TB
    subgraph G["Geometry  (scripts/geometry)"]
        G1["tree.py<br/>read the STEP assembly tree"] --> G2["simplify.py<br/>keep 108 parts → STL"]
        G2 --> G3["render.py<br/>check views"]
    end
    subgraph M["Mesh  (scripts/m1)"]
        M1["fluid.py<br/>voxelise at 10 mm, carve vents,<br/>keep the one connected air region"] --> M2["mkcase.py<br/>blockMesh + subsetMesh,<br/>create IN / OUT / HEPA / fan-return patches"]
    end
    subgraph F["Airflow  (OpenFOAM v1912)"]
        F1["mkfields.py<br/>boundary conditions for A0 / A1"] --> F2["simpleFoam, k-ω SST<br/>steady flow field"]
    end
    subgraph T["VHP transport  (custom Python)"]
        T1["vhp_transport.py<br/>H₂O₂ + water vapour on the frozen flow,<br/>IS FLO controller, wall sink, condensation"]
    end
    subgraph A["Analysis"]
        A1["analyse.py<br/>dose maps, box table, sensor curves"]
    end
    G --> M --> F --> T --> A
```

### Why this split ("frozen flow")?

The airflow pattern is set by the fans, ports and shelves, and it barely changes during the cycle (the peroxide is a trace gas). So we:

1. **Solve the airflow once** with OpenFOAM (the expensive, standard CFD part).
2. **Replay it for 150 minutes** in a light custom solver that only moves H₂O₂ and water vapour around, applies the Puroxia's injection and limits, removes H₂O₂ at the walls, and condenses vapour when the air is saturated.

This is what keeps one full cycle to about 90 minutes of compute instead of days.

## 1.7 Tools

| Part | Tool |
|---|---|
| CAD reading | OpenCascade (OCP) in Python, trimesh |
| Mesh | Voxel occupancy → OpenFOAM `blockMesh` + `subsetMesh` (~997k cells) |
| Flow | OpenFOAM v1912 `simpleFoam`, k-ω SST turbulence |
| Transport | Python, SciPy sparse + PyAMG (implicit, 10 s steps) |
| Plots | matplotlib |

---

[← Back to summary](../README.md) · Next: [2. Approach and results →](02-approach-and-results.md)
