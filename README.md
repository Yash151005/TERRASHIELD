# 🛡️ TerraShield — Unified Tactical & Disaster Relief Digital Twin

> **Theme:** Defence (Water Breathing) | **Team:** VibeForge X | **Institution:** Vishwakarma Institute of Technology, Pune, Maharashtra

**TerraShield** is a lightweight, open-data **20 × 20 km regional digital twin** (terrain + road graph + weather) that unifies **observation-post siting**, **covert patrol routing**, **supply-network resilience**, and **flood/landslide relief planning** inside a single reactive engine.

When one condition changes—heavy monsoon rain, a struck bridge, or a newly spotted observer—every operational plan updates automatically across all four modules on a shared **Scenario Timeline**.

---

## 📋 Table of Contents

- [Problem Statement](#-problem-statement)
- [Proposed Solution](#-proposed-solution)
- [The Four Integrated Modules](#-the-four-integrated-modules)
- [Closed-Loop Scenario Chain](#-closed-loop-scenario-chain)
- [Key Innovations](#-key-innovations)
- [System Architecture & Tech Stack](#-system-architecture--tech-stack)
- [Quick Start (Streamlit App)](#-quick-start-streamlit-app)
- [2-Minute Demo Walkthrough](#-2-minute-demo-walkthrough)
- [Social & Market Impact](#-social--market-impact)
- [Roadmap](#-roadmap)
- [Team](#-team)

---

## 🎯 Problem Statement

Terrain governs every defence and disaster-relief decision, yet critical planning tasks remain fragmented across expensive, disconnected GIS suites out of reach for small units, state disaster agencies, and academic teams:

| Operational Gap | Current Challenge |
| :--- | :--- |
| **Blind Spots** | Determining optimal placement for *N* observation towers, cameras, or radars to minimize unseen ground is slow and manual. |
| **Exposed Convoys** | Standard routing optimizes for speed or distance—not stealth or line-of-sight exposure to hostile observers. |
| **Hidden Weak Links** | Losing a single bridge or supply depot can sever logistics chains, yet network fragility is rarely stress-tested in advance. |
| **Slow Relief** | Rain-triggered landslides and floods cut road links; safe relief and evacuation routes must be painstakingly replanned by hand. |

**The Core Gap:** No lightweight, open-source tool links all four workflows so that a single real-world event immediately updates every plan.

---

## 💡 Proposed Solution

TerraShield computes **one shared terrain grid, road graph, and viewshed engine** and switches seamlessly between **War Mode** and **Peace Mode**:

### ⚔️ War Mode (Defence & Covert Operations)
- Observers are treated as hostile; **GhostPath** plans covert routes that minimize line-of-sight exposure.
- Logistics graphs undergo simulated strikes and blockades via **SupplyShield**.
- **WatchPost** optimizes sensor placement to eliminate blind spots across every approach.

### 🕊️ Peace Mode (HADR & Civil Relief)
- The exact same regional twin maps dynamic **landslide and flood susceptibility** as rainfall rises.
- Threatened road segments close automatically based on slope, land-cover, and rainfall thresholds.
- **DisasterNav** computes safe relief and civilian evacuation corridors for military aid to civil authorities.

---

## 🧩 The Four Integrated Modules

All four modules operate on a unified **terrain elevation grid + OpenStreetMap-style road graph + viewshed cost engine**:

### 1. 📡 WatchPost — *Where to Watch*
- **Question:** Where should *N* observation posts go to leave the fewest blind spots?
- **Method:** Computes line-of-sight viewsheds across high-prominence candidate sites and runs **maximum-coverage set-cover optimization**.
- **Output:** Interactive 3D coverage heatmap, blind-spot percentage, and live *N*-post placement slider.

### 2. 🥷 GhostPath — *How to Move Unseen*
- **Question:** What is the least visible route for a patrol or convoy?
- **Method:** Runs an **exposure-weighted shortest path** solver over the viewshed cost surface and terrain slope penalties.
- **Output:** 3D covert trajectory compared directly against an exposed speed-only route, dynamically re-planning as observers move.

### 3. 🚛 SupplyShield — *Keep Supplies Flowing*
- **Question:** Which bridge, road, or depot failure hurts most, and how do we re-route?
- **Method:** Performs **betweenness centrality analysis** and failure simulation on the road network graph.
- **Output:** Critical chokepoint ranking, one-click **"Simulate Strike"** button, network capacity-loss report, and automated backup routing.

### 4. 🌊 DisasterNav — *Rescue & Relief*
- **Question:** Which areas are risky right now, and what are the safest relief routes?
- **Method:** Computes pixel-wise hazard scores from **slope + rainfall intensity + land cover**, then runs risk-avoiding graph routing.
- **Output:** Real-time landslide/flood risk overlay, automatically closed road segments, and safe evacuation corridors.

---

## 🔄 Closed-Loop Scenario Chain

> **One Event, Four Reactions**

Dragging the **Scenario Timeline** rainfall slider—or triggering a bridge strike—sets off a cascading chain reaction across the entire command picture:

```text
[ Heavy Rainfall Event ]
         │
         ▼
1. DisasterNav   ──▶ Marks unstable slope & flood zones; closes compromised roads
         │
         ▼
2. SupplyShield  ──▶ Detects severed logistics links and re-routes convoys via backup roads
         │
         ▼
3. GhostPath     ──▶ Re-evaluates route visibility and adjusts covert paths around closed/exposed corridors
         │
         ▼
4. WatchPost     ──▶ Repositions observation posts to cover newly exposed flanks & degraded visibility ranges
```

---

## ✨ Key Innovations

1. **One Engine, Four Tools:** Terrain grid, road graph, and viewshed are computed once and shared across every operational module.
2. **Closed-Loop Scenario Chain:** Any change in rainfall, infrastructure status, or observer placement automatically propagates to all other modules.
3. **War / Peace Dual-Use Switch:** A single codebase serves both tactical defence planning and civil disaster response.
4. **Attacker & Defender in One View:** Pit **GhostPath** against **WatchPost** inside the same interactive 3D viewport.
5. **Command-Centre Power on Free CPU:** Models a **20 × 20 km** region using public data only—requiring **no GPU and no commercial GIS licence**.

---

## 🏗️ System Architecture & Tech Stack

```text
┌───────────────────┐   ┌────────────────────────┐   ┌──────────────────────┐
│   SRTM Terrain    │   │  OpenStreetMap Roads   │   │  Open-Meteo Rainfall │
└─────────┬─────────┘   └───────────┬────────────┘   └──────────┬───────────┘
          │                         │                           │
          └─────────────────────────┼───────────────────────────┘
                                    ▼
       ┌─────────────────────────────────────────────────────────┐
       │   Region Digital Twin: Terrain Grid + Road Graph        │
       │                     (20 × 20 km)                        │
       └────────────────────────────┬────────────────────────────┘
                                    ▼
       ┌─────────────────────────────────────────────────────────┐
       │   Shared Engine: Viewshed + Cost Map + Graph Analysis   │
       └──────┬──────────────┬──────────────┬──────────────┬─────┘
              ▼              ▼              ▼              ▼
         [WatchPost]    [GhostPath]   [SupplyShield]  [DisasterNav]
              │              │              │              │
              └──────────────┴──────┬───────┴──────────────┘
                                    ▼
       ┌─────────────────────────────────────────────────────────┐
       │      Scenario Timeline + 3D Command UI (Streamlit)      │
       └─────────────────────────────────────────────────────────┘
```

| Layer | Technologies |
| :--- | :--- |
| **Open Data Sources** | SRTM Elevation Grid (or synthetic DEM presets), OpenStreetMap (`OSMnx` / `NetworkX`), Open-Meteo Live Weather API |
| **Compute & Optimization** | `NumPy`, `NetworkX` (centrality & shortest-path routing), Vectorized Line-of-Sight Viewshed, Greedy Set-Cover & Exposure-Weighted Dijkstra |
| **Visualization & UI** | `Streamlit`, `Plotly` (Interactive 3D Terrain Surface, Routes, Towers & Risk Heatmaps), `Pandas` |
| **Runtime Target** | Standard CPU (local workstation, Streamlit Cloud, or Google Colab — no GPU required) |

---

## 🚀 Quick Start (Streamlit App)

### 1. Prerequisites
- Python 3.9+

### 2. Install Dependencies
```bash
pip install streamlit numpy pandas networkx plotly requests
```

### 3. Run TerraShield
```bash
streamlit run app.py
```

The interactive 3D Command Interface will open in your browser at `http://localhost:8501`.

---

## ⏱️ 2-Minute Demo Walkthrough

1. **Load a Hilly Region in 3D:** Select a 20 × 20 km terrain preset (e.g., *Western Ghats Pass* or *Himalayan Border Ridge*) in the sidebar.
2. **Place WatchPosts:** Set the **WatchPost Count (N)** slider to `5` to view optimal tower placement and the live coverage heatmap.
3. **Trace GhostPath:** Enable **GhostPath** to watch a covert convoy route weave through terrain shadows—outperforming the exposed speed-only route.
4. **Strike a Bridge:** Click **Simulate Strike on Critical Bridge** in **SupplyShield** to inspect capacity loss and instant backup re-routing.
5. **Drag the Scenario Timeline:** Push rainfall past `65 mm/hr` (or click **Fetch Live Open-Meteo Rainfall**) to watch **DisasterNav** close flooded/landslide roads and update all four modules together.

---

## 🌍 Social & Market Impact

### Social Impact
- **Safer Patrols & Convoys:** Quantifiably lowers line-of-sight exposure to hostile observers.
- **Faster Monsoon Relief:** Automates landslide/flood road closures and evacuation routing during severe weather.
- **Resilient Logistics:** Identifies single-point-of-failure bridges and depots *before* crises hit.
- **Open Education:** Enables students and researchers to explore terrain analytics without costly commercial licences.

### Target Users
- Defence training units & border-security planners
- State Disaster Response Forces (SDRF) & municipal emergency agencies
- Infrastructure & logistics resilience planners
- Universities & geospatial research labs

---

## 🔭 Roadmap

- Live satellite change-detection ingestion (Sentinel-2 / SAR flood masks)
- Offline edge-deployable field bundle (cached SRTM tiles + local OSM extracts)
- Multi-region federation and custom GeoTIFF / OSM `.pbf` upload support

*Built exclusively on open/public data concepts and simulated tactical & relief scenarios.*

---

## 👥 Team — VibeForge X

**Vishwakarma Institute of Technology, Pune, Maharashtra**

| Role | Participant |
| :--- | :--- |
| **Team Lead & Digital Twin Engine** | Participant 1 |
| **Viewshed & Covert Routing (WatchPost / GhostPath)** | Participant 2 |
| **Network Resilience & Risk Modeling (SupplyShield / DisasterNav)** | Participant 3 |
| **3D Command UI & Scenario Integration** | Participant 4 |
