"""
TerraShield — Unified Tactical & Disaster Relief Digital Twin
Team: VibeForge X | Vishwakarma Institute of Technology, Pune, Maharashtra
Theme: Defence (Water Breathing)

Run:
    pip install streamlit numpy pandas networkx plotly requests
    streamlit run app.py
"""

from __future__ import annotations

import heapq
import json
import math
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Dict, List, Optional, Tuple

import networkx as nx
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import requests
import streamlit as st

# ---------------------------------------------------------------------------
# Page Configuration & Command-Centre Theme
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="TerraShield C2 | 3D Tactical & Relief Digital Twin",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    .stApp {
        background-color: #060b14;
        color: #e2e8f0;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1480px;
    }

    /* Sidebar polish */
    section[data-testid="stSidebar"] {
        background-color: #0a111f;
        border-right: 1px solid rgba(148, 163, 184, 0.14);
    }

    /* Top Command Header */
    .c2-header {
        display: flex;
        flex-wrap: wrap;
        gap: 0.75rem 1rem;
        align-items: center;
        justify-content: space-between;
        padding: 0.9rem 1.2rem;
        background: linear-gradient(135deg, #0d1628 0%, #111d33 100%);
        border: 1px solid rgba(56, 189, 248, 0.18);
        border-radius: 12px;
        margin-bottom: 0.85rem;
    }
    .c2-header > div:first-child {
        flex: 1 1 32rem;
        min-width: 0;
    }
    .c2-title {
        font-size: 1.35rem;
        font-weight: 700;
        line-height: 1.35;
        letter-spacing: -0.02em;
        color: #f8fafc;
        margin: 0;
        overflow-wrap: anywhere;
    }
    .c2-subtitle {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.76rem;
        color: #94a3b8;
        margin-top: 0.22rem;
    }

    .mode-pill-war {
        display: inline-flex;
        align-items: center;
        gap: 0.45rem;
        padding: 0.35rem 0.85rem;
        border-radius: 8px;
        background: rgba(239, 68, 68, 0.14);
        border: 1px solid rgba(248, 113, 113, 0.45);
        color: #fca5a5;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.78rem;
        font-weight: 600;
        letter-spacing: 0.04em;
    }
    .mode-pill-peace {
        display: inline-flex;
        align-items: center;
        gap: 0.45rem;
        padding: 0.35rem 0.85rem;
        border-radius: 8px;
        background: rgba(16, 185, 129, 0.14);
        border: 1px solid rgba(52, 211, 153, 0.45);
        color: #6ee7b7;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.78rem;
        font-weight: 600;
        letter-spacing: 0.04em;
    }

    /* Closed-Loop 4-Stage Reaction Cards */
    .chain-card {
        background: #0c1424;
        border: 1px solid rgba(148, 163, 184, 0.14);
        border-top: 3px solid var(--accent, #38bdf8);
        border-radius: 10px;
        padding: 0.7rem 0.85rem;
        height: 100%;
    }
    .chain-step {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.68rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        color: var(--accent, #38bdf8);
        margin-bottom: 0.25rem;
    }
    .chain-title {
        font-size: 0.88rem;
        font-weight: 600;
        color: #f1f5f9;
        margin-bottom: 0.2rem;
    }
    .chain-detail {
        font-size: 0.78rem;
        color: #94a3b8;
        line-height: 1.38;
    }

    /* Metric styling */
    div[data-testid="stMetric"] {
        background: #0c1424;
        border: 1px solid rgba(148, 163, 184, 0.14);
        border-radius: 10px;
        padding: 0.75rem 0.95rem;
    }
    div[data-testid="stMetricLabel"] {
        font-size: 0.76rem;
        color: #94a3b8;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.04em;
    }
    div[data-testid="stMetricValue"] {
        font-family: 'JetBrains Mono', monospace;
        font-size: 1.45rem;
        font-weight: 700;
        color: #f8fafc;
    }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 6px;
        background-color: #0a111f;
        padding: 5px;
        border-radius: 10px;
        border: 1px solid rgba(148, 163, 184, 0.14);
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 7px;
        padding: 8px 16px;
        font-weight: 600;
        font-size: 0.85rem;
        color: #94a3b8;
    }
    .stTabs [aria-selected="true"] {
        background-color: #172542 !important;
        color: #f8fafc !important;
        border: 1px solid rgba(56, 189, 248, 0.35);
    }

    /* Subtle section divider */
    .section-label {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.72rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: #64748b;
        margin: 0.35rem 0 0.45rem 0;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Region Presets (20 x 20 km Digital Twin Sectors)
# ---------------------------------------------------------------------------
REGION_PRESETS = {
    "Western Ghats Pass (Sahyadri Sector)": {
        "lat": 18.52,
        "lon": 73.50,
        "seed": 42,
        "relief_m": 1180.0,
        "base_elev": 480.0,
        "desc": "Steep basalt escarpments, monsoon-prone ghat roads, and winding river valleys.",
    },
    "Himalayan Border Ridge (Ladakh Sector)": {
        "lat": 34.15,
        "lon": 77.58,
        "seed": 108,
        "relief_m": 1920.0,
        "base_elev": 3050.0,
        "desc": "High-altitude ridgelines, glacial defiles, and critical bridge chokepoints.",
    },
    "Northeast Foothill Corridor (Subansiri Valley)": {
        "lat": 27.10,
        "lon": 93.62,
        "seed": 77,
        "relief_m": 940.0,
        "base_elev": 210.0,
        "desc": "Dense forest ridges flanking a wide flood-prone braided river basin.",
    },
}

GRID_SIZE = 84  # 84 x 84 cells over 20 x 20 km (~241 m/cell) on free CPU
DOMAIN_KM = 20.0
CELL_METERS = (DOMAIN_KM * 1000.0) / (GRID_SIZE - 1)


@dataclass
class TerrainTwin:
    name: str
    lat: float
    lon: float
    elev: np.ndarray
    slope_deg: np.ndarray
    land_cover: np.ndarray     # 0=River, 1=Open/Alluvial, 2=Forest, 3=Rocky Ridge
    river_dist: np.ndarray     # 0..1 proximity to river basin
    x_km: np.ndarray
    y_km: np.ndarray


def _km_to_idx(x_km: float, y_km: float) -> Tuple[int, int]:
    c = int(np.clip(round(x_km / DOMAIN_KM * (GRID_SIZE - 1)), 0, GRID_SIZE - 1))
    r = int(np.clip(round(y_km / DOMAIN_KM * (GRID_SIZE - 1)), 0, GRID_SIZE - 1))
    return r, c


# ---------------------------------------------------------------------------
# 1. Shared Digital Twin Engine (Terrain Grid + Road Graph)
# ---------------------------------------------------------------------------
@st.cache_data(show_spinner=False)
def build_terrain_twin(region_name: str) -> TerrainTwin:
    cfg = REGION_PRESETS[region_name]
    rng = np.random.default_rng(cfg["seed"])

    coords = np.linspace(0.0, DOMAIN_KM, GRID_SIZE)
    x_grid, y_grid = np.meshgrid(coords, coords)
    nx_norm = x_grid / DOMAIN_KM
    ny_norm = y_grid / DOMAIN_KM

    elev = np.zeros((GRID_SIZE, GRID_SIZE), dtype=np.float64)

    ridges = [
        (0.24, 0.74, 0.14, 0.24, 0.94, 0.35),
        (0.77, 0.27, 0.15, 0.22, 0.89, -0.45),
        (0.51, 0.53, 0.17, 0.12, 0.67, 0.70),
        (0.17, 0.22, 0.11, 0.14, 0.56, 0.10),
        (0.83, 0.79, 0.13, 0.15, 0.75, -0.25),
        (0.45, 0.18, 0.14, 0.10, 0.42, 0.20),
    ]
    for cx, cy, sx, sy, amp, theta in ridges:
        dx = nx_norm - cx
        dy = ny_norm - cy
        rx = dx * math.cos(theta) - dy * math.sin(theta)
        ry = dx * math.sin(theta) + dy * math.cos(theta)
        elev += amp * np.exp(-((rx / sx) ** 2 + (ry / sy) ** 2))

    for freq, amp in [(3.2, 0.20), (6.8, 0.095), (13.0, 0.04)]:
        ph1, ph2 = rng.uniform(0, 2 * math.pi, size=2)
        elev += amp * (
            np.sin(freq * np.pi * nx_norm + ph1) * np.cos(freq * np.pi * ny_norm + ph2)
        )

    river_center_y = 0.19 + 0.63 * nx_norm + 0.07 * np.sin(2.5 * np.pi * nx_norm)
    dist_to_river = np.abs(ny_norm - river_center_y)
    gorge_carve = 0.54 * np.exp(-((dist_to_river / 0.072) ** 2))
    elev = elev - gorge_carve

    elev = (elev - elev.min()) / (elev.max() - elev.min() + 1e-9)
    elev = cfg["base_elev"] + elev * cfg["relief_m"]

    gy, gx = np.gradient(elev, CELL_METERS, CELL_METERS)
    slope_deg = np.degrees(np.arctan(np.sqrt(gx**2 + gy**2)))

    elev_norm = (elev - elev.min()) / (elev.max() - elev.min() + 1e-9)
    land_cover = np.ones((GRID_SIZE, GRID_SIZE), dtype=np.int32)
    land_cover[(elev_norm >= 0.28) & (elev_norm < 0.72) & (slope_deg < 27)] = 2
    land_cover[(elev_norm >= 0.72) | (slope_deg >= 27)] = 3
    land_cover[dist_to_river < 0.026] = 0

    river_prox = np.exp(-((dist_to_river / 0.078) ** 2))

    return TerrainTwin(
        name=region_name,
        lat=cfg["lat"],
        lon=cfg["lon"],
        elev=elev,
        slope_deg=slope_deg,
        land_cover=land_cover,
        river_dist=river_prox,
        x_km=coords,
        y_km=coords,
    )


@st.cache_data(show_spinner=False)
def build_road_graph(region_name: str) -> nx.Graph:
    twin = build_terrain_twin(region_name)
    G = nx.Graph()

    nodes_spec = [
        ("Depot Alpha", 2.0, 2.2, "Depot"),
        ("Civil Town West", 2.4, 9.2, "Settlement"),
        ("North Pass Outpost", 3.6, 17.4, "Outpost"),
        ("Bridge Bravo", 6.2, 7.6, "Bridge"),
        ("Central Saddle", 9.6, 10.6, "Junction"),
        ("Relief Camp Echo", 8.8, 17.2, "Relief Camp"),
        ("Bridge Charlie", 11.8, 11.8, "Bridge"),
        ("Forward Base Delta", 15.2, 16.8, "Outpost"),
        ("South Valley Depot", 12.4, 3.6, "Depot"),
        ("East Ridge Relay", 17.6, 9.4, "Outpost"),
        ("Civil Relief East", 17.4, 3.2, "Relief Camp"),
    ]

    for name, xk, yk, ntype in nodes_spec:
        r, c = _km_to_idx(xk, yk)
        G.add_node(
            name,
            x_km=xk,
            y_km=yk,
            row=r,
            col=c,
            elev=float(twin.elev[r, c]),
            node_type=ntype,
        )

    edges_spec = [
        ("Depot Alpha", "Civil Town West", 180, False),
        ("Depot Alpha", "Bridge Bravo", 220, True),
        ("Depot Alpha", "South Valley Depot", 200, False),
        ("Civil Town West", "North Pass Outpost", 140, False),
        ("Civil Town West", "Bridge Bravo", 160, True),
        ("North Pass Outpost", "Relief Camp Echo", 130, False),
        ("Bridge Bravo", "Central Saddle", 210, True),
        ("Central Saddle", "Relief Camp Echo", 150, False),
        ("Central Saddle", "Bridge Charlie", 240, True),
        ("Central Saddle", "South Valley Depot", 145, False),
        ("Bridge Charlie", "Forward Base Delta", 200, True),
        ("Bridge Charlie", "East Ridge Relay", 175, True),
        ("Relief Camp Echo", "Forward Base Delta", 135, False),
        ("South Valley Depot", "Civil Relief East", 190, False),
        ("East Ridge Relay", "Civil Relief East", 155, False),
        ("East Ridge Relay", "Forward Base Delta", 150, False),
    ]

    for u, v, cap, is_bridge in edges_spec:
        nu, nv = G.nodes[u], G.nodes[v]
        dist_km = math.hypot(nu["x_km"] - nv["x_km"], nu["y_km"] - nv["y_km"])
        ts = np.linspace(0.0, 1.0, 18)
        xs = nu["x_km"] + ts * (nv["x_km"] - nu["x_km"])
        ys = nu["y_km"] + ts * (nv["y_km"] - nu["y_km"])
        slopes, r_prox = [], []
        for xk, yk in zip(xs, ys):
            rr, cc = _km_to_idx(xk, yk)
            slopes.append(twin.slope_deg[rr, cc])
            r_prox.append(twin.river_dist[rr, cc])

        G.add_edge(
            u,
            v,
            label=f"{u} ↔ {v}",
            dist_km=round(dist_km, 2),
            capacity=cap,
            is_bridge=is_bridge,
            max_slope=float(np.max(slopes)),
            mean_slope=float(np.mean(slopes)),
            river_exposure=float(np.max(r_prox)),
        )
    return G


# ---------------------------------------------------------------------------
# 2. Live Weather Fetcher (Open-Meteo Public API)
# ---------------------------------------------------------------------------
def fetch_open_meteo_rainfall(lat: float, lon: float) -> Tuple[Optional[float], str]:
    try:
        url = (
            f"https://api.open-meteo.com/v1/forecast?"
            f"latitude={lat}&longitude={lon}&current=precipitation,rain&timezone=auto"
        )
        resp = requests.get(url, timeout=4.0)
        if resp.status_code == 200:
            data = resp.json().get("current", {})
            rain_mm = float(data.get("precipitation", data.get("rain", 0.0)) or 0.0)
            return rain_mm, f"Live Open-Meteo ({lat:.2f}°, {lon:.2f}°): {rain_mm:.1f} mm/hr"
    except Exception:
        pass
    return None, "Open-Meteo offline — running deterministic monsoon timeline"


# ---------------------------------------------------------------------------
# 3. DisasterNav Engine (Slope + Rainfall + Land-Cover Susceptibility)
# ---------------------------------------------------------------------------
def compute_disaster_risk(
    twin: TerrainTwin, rainfall_mm: float
) -> Tuple[np.ndarray, float, float]:
    rain_factor = np.clip(rainfall_mm / 90.0, 0.0, 1.35)
    slope_norm = np.clip(twin.slope_deg / 42.0, 0.0, 1.0)

    lc_weight = np.select(
        [twin.land_cover == 0, twin.land_cover == 1, twin.land_cover == 2, twin.land_cover == 3],
        [0.90, 0.65, 0.35, 0.80],
        default=0.50,
    )

    landslide_risk = (0.58 * slope_norm + 0.42 * lc_weight) * (0.12 + 0.95 * rain_factor)
    flood_risk = twin.river_dist * (0.08 + 1.05 * rain_factor)
    total_risk = np.clip(np.maximum(landslide_risk, flood_risk), 0.0, 1.0)

    cell_km2 = (CELL_METERS / 1000.0) ** 2
    high_risk_km2 = float(np.sum(total_risk >= 0.65)) * cell_km2
    mod_risk_km2 = float(np.sum((total_risk >= 0.40) & (total_risk < 0.65))) * cell_km2
    return total_risk, high_risk_km2, mod_risk_km2


# ---------------------------------------------------------------------------
# 4. Viewshed & WatchPost Set-Cover Engine
# ---------------------------------------------------------------------------
def compute_single_viewshed(
    elev: np.ndarray,
    obs_r: int,
    obs_c: int,
    tower_h_m: float,
    range_cells: float,
) -> np.ndarray:
    rows, cols = elev.shape
    rr, cc = np.ogrid[:rows, :cols]
    dist_cells = np.sqrt((rr - obs_r) ** 2 + (cc - obs_c) ** 2)

    within_range = (dist_cells <= range_cells) & (dist_cells > 0)
    obs_elev = elev[obs_r, obs_c] + tower_h_m

    visible = np.zeros((rows, cols), dtype=bool)
    visible[obs_r, obs_c] = True

    target_r, target_c = np.where(within_range)
    if len(target_r) == 0:
        return visible

    steps = 20
    ts = np.linspace(0.07, 0.95, steps)[:, None]
    sample_r = np.rint(obs_r + ts * (target_r[None, :] - obs_r)).astype(int)
    sample_c = np.rint(obs_c + ts * (target_c[None, :] - obs_c)).astype(int)

    sample_elev = elev[sample_r, sample_c]
    target_elev = elev[target_r, target_c][None, :]
    los_elev = obs_elev + ts * (target_elev - obs_elev)

    blocked = np.any(sample_elev > los_elev + 1.5, axis=0)
    visible[target_r[~blocked], target_c[~blocked]] = True
    return visible


@st.cache_data(show_spinner=False)
def generate_candidate_sites(
    region_name: str, num_candidates: int = 34
) -> List[Tuple[int, int]]:
    twin = build_terrain_twin(region_name)
    elev_flat = twin.elev.copy()
    elev_flat[:4, :] = -1e9
    elev_flat[-4:, :] = -1e9
    elev_flat[:, :4] = -1e9
    elev_flat[:, -4:] = -1e9

    order = np.argsort(elev_flat.ravel())[::-1]
    selected: List[Tuple[int, int]] = []
    min_sep_cells = 8.5

    for idx in order:
        r, c = divmod(int(idx), GRID_SIZE)
        if elev_flat[r, c] < 0:
            break
        if all(math.hypot(r - sr, c - sc) >= min_sep_cells for sr, sc in selected):
            selected.append((r, c))
        if len(selected) >= num_candidates:
            break
    return selected


def solve_watchpost_set_cover(
    twin: TerrainTwin,
    risk_map: np.ndarray,
    n_posts: int,
    tower_h_m: float,
    range_km: float,
    rainfall_mm: float,
    max_curve: int = 10,
) -> Tuple[List[Tuple[int, int]], np.ndarray, float, List[float]]:
    weather_atten = max(0.50, 1.0 - 0.0038 * rainfall_mm)
    eff_range_km = range_km * weather_atten
    range_cells = (eff_range_km * 1000.0) / CELL_METERS

    candidates = generate_candidate_sites(twin.name, num_candidates=32)
    safe_candidates = [(r, c) for (r, c) in candidates if risk_map[r, c] < 0.78] or candidates[:8]

    cand_masks = [
        compute_single_viewshed(twin.elev, r, c, tower_h_m, range_cells)
        for (r, c) in safe_candidates
    ]

    covered = np.zeros((GRID_SIZE, GRID_SIZE), dtype=bool)
    chosen_sites: List[Tuple[int, int]] = []
    used = set()
    curve_pcts: List[float] = []
    coverage_count = np.zeros((GRID_SIZE, GRID_SIZE), dtype=np.int32)
    target_cov_pct = 0.0

    limit = min(max(n_posts, max_curve), len(safe_candidates))
    for step in range(1, limit + 1):
        best_gain = -1
        best_i = -1
        for i, mask in enumerate(cand_masks):
            if i in used:
                continue
            gain = int(np.sum(mask & (~covered)))
            if gain > best_gain:
                best_gain = gain
                best_i = i
        if best_i == -1:
            break
        used.add(best_i)
        covered |= cand_masks[best_i]
        pct = 100.0 * float(np.sum(covered)) / float(GRID_SIZE * GRID_SIZE)
        curve_pcts.append(round(pct, 2))
        if step <= n_posts:
            chosen_sites.append(safe_candidates[best_i])
            coverage_count += cand_masks[best_i].astype(np.int32)
            target_cov_pct = pct

    return chosen_sites, coverage_count, target_cov_pct, curve_pcts


# ---------------------------------------------------------------------------
# 5. GhostPath Engine (Covert Routing + Cross-Section Profile)
# ---------------------------------------------------------------------------
def _dijkstra_grid(
    cost_grid: np.ndarray, start: Tuple[int, int], goal: Tuple[int, int]
) -> List[Tuple[int, int]]:
    rows, cols = cost_grid.shape
    dist = np.full((rows, cols), np.inf, dtype=np.float64)
    parent: Dict[Tuple[int, int], Tuple[int, int]] = {}
    dist[start] = 0.0
    pq: List[Tuple[float, Tuple[int, int]]] = [(0.0, start)]

    neighbors = [
        (-1, 0, 1.0), (1, 0, 1.0), (0, -1, 1.0), (0, 1, 1.0),
        (-1, -1, 1.414), (-1, 1, 1.414), (1, -1, 1.414), (1, 1, 1.414),
    ]

    while pq:
        d, (r, c) = heapq.heappop(pq)
        if d > dist[r, c]:
            continue
        if (r, c) == goal:
            break
        for dr, dc, step_len in neighbors:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                nd = d + step_len * cost_grid[nr, nc]
                if nd < dist[nr, nc]:
                    dist[nr, nc] = nd
                    parent[(nr, nc)] = (r, c)
                    heapq.heappush(pq, (nd, (nr, nc)))

    path: List[Tuple[int, int]] = []
    cur = goal
    while cur != start and cur in parent:
        path.append(cur)
        cur = parent[cur]
    path.append(start)
    path.reverse()
    return path


def compute_ghost_paths(
    twin: TerrainTwin,
    exposure_count: np.ndarray,
    risk_map: np.ndarray,
    start_rc: Tuple[int, int],
    goal_rc: Tuple[int, int],
    stealth_weight: float = 14.0,
) -> Dict[str, object]:
    speed_cost = 1.0 + 0.03 * twin.slope_deg + 4.0 * (risk_map > 0.78)
    covert_cost = (
        1.0
        + 0.04 * twin.slope_deg
        + stealth_weight * (exposure_count > 0)
        + (stealth_weight * 0.6) * np.maximum(0, exposure_count - 1)
        + 18.0 * np.maximum(0.0, risk_map - 0.62)
    )

    covert_path = _dijkstra_grid(covert_cost, start_rc, goal_rc)
    speed_path = _dijkstra_grid(speed_cost, start_rc, goal_rc)

    def summarize(path: List[Tuple[int, int]]) -> Dict[str, object]:
        if len(path) < 2:
            return {"dist_km": 0.0, "exposed_pct": 0.0, "exposure_idx": 0.0, "profile": []}
        dist_m = 0.0
        exposed_steps = 0
        exp_sum = 0.0
        profile = []
        for i, (r, c) in enumerate(path):
            if i > 0:
                pr, pc = path[i - 1]
                dist_m += math.hypot(r - pr, c - pc) * CELL_METERS
            if exposure_count[r, c] > 0:
                exposed_steps += 1
            exp_sum += float(exposure_count[r, c])
            profile.append(
                {
                    "km": round(dist_m / 1000.0, 2),
                    "elev": float(twin.elev[r, c]),
                    "observers": int(exposure_count[r, c]),
                    "risk": float(risk_map[r, c]),
                }
            )
        return {
            "dist_km": round(dist_m / 1000.0, 2),
            "exposed_pct": round(100.0 * exposed_steps / len(path), 1),
            "exposure_idx": round(exp_sum, 1),
            "profile": profile,
        }

    return {
        "covert_path": covert_path,
        "speed_path": speed_path,
        "covert_stats": summarize(covert_path),
        "speed_stats": summarize(speed_path),
    }


# ---------------------------------------------------------------------------
# 6. SupplyShield & DisasterNav Road Graph Analysis
# ---------------------------------------------------------------------------
def analyze_road_network(
    G: nx.Graph,
    risk_map: np.ndarray,
    rainfall_mm: float,
    struck_edges: List[Tuple[str, str]],
    origin: str,
    destination: str,
) -> Dict[str, object]:
    base_edge_cent = nx.edge_betweenness_centrality(G, weight="dist_km")
    base_cap = sum(d["capacity"] for _, _, d in G.edges(data=True))

    active_G = nx.Graph()
    for n, ndata in G.nodes(data=True):
        active_G.add_node(n, **ndata)

    closed_rain: List[str] = []
    closed_strike: List[str] = []
    struck_set = {tuple(sorted(e)) for e in struck_edges}

    for u, v, d in G.edges(data=True):
        pair = tuple(sorted((u, v)))
        nu, nv = G.nodes[u], G.nodes[v]
        mid_r, mid_c = _km_to_idx(
            0.5 * (nu["x_km"] + nv["x_km"]), 0.5 * (nu["y_km"] + nv["y_km"])
        )
        seg_risk = max(
            float(risk_map[nu["row"], nu["col"]]),
            float(risk_map[nv["row"], nv["col"]]),
            float(risk_map[mid_r, mid_c]),
        )
        rain_closed = (seg_risk >= 0.68) or (
            rainfall_mm >= 75 and d["river_exposure"] >= 0.55 and d["is_bridge"]
        )

        if pair in struck_set:
            closed_strike.append(d["label"])
        elif rain_closed:
            closed_rain.append(d["label"])
        else:
            risk_weight = d["dist_km"] * (1.0 + 3.5 * seg_risk)
            active_G.add_edge(u, v, **d, seg_risk=seg_risk, risk_weight=risk_weight)

    surviving_cap = sum(d["capacity"] for _, _, d in active_G.edges(data=True))
    cap_loss_pct = round(100.0 * (1.0 - surviving_cap / max(1, base_cap)), 1)

    backup_path: List[str] = []
    backup_dist = None
    backup_min_cap = None
    if origin in active_G and destination in active_G:
        try:
            backup_path = nx.shortest_path(
                active_G, origin, destination, weight="risk_weight"
            )
            edges_in_path = [
                active_G[backup_path[i]][backup_path[i + 1]]
                for i in range(len(backup_path) - 1)
            ]
            backup_dist = round(sum(e["dist_km"] for e in edges_in_path), 2)
            backup_min_cap = min((e["capacity"] for e in edges_in_path), default=0)
        except nx.NetworkXNoPath:
            backup_path = []

    crit_rows = []
    for (u, v), cent in sorted(
        base_edge_cent.items(), key=lambda item: item[1], reverse=True
    ):
        d = G[u][v]
        pair = tuple(sorted((u, v)))
        status = "OPEN"
        if pair in struck_set:
            status = "STRUCK"
        elif d["label"] in closed_rain:
            status = "FLOOD/SLIDE CLOSED"
        crit_rows.append(
            {
                "Corridor": d["label"],
                "Bridge": "Bridge" if d["is_bridge"] else "Road",
                "Centrality": round(cent, 3),
                "Distance (km)": d["dist_km"],
                "Capacity (t/hr)": d["capacity"],
                "Status": status,
            }
        )

    return {
        "active_G": active_G,
        "closed_rain": closed_rain,
        "closed_strike": closed_strike,
        "base_cap": base_cap,
        "surviving_cap": surviving_cap,
        "cap_loss_pct": cap_loss_pct,
        "backup_path": backup_path,
        "backup_dist": backup_dist,
        "backup_min_cap": backup_min_cap,
        "criticality_df": pd.DataFrame(crit_rows),
    }


# ---------------------------------------------------------------------------
# 7. Interactive 3D & 2D Visualizations
# ---------------------------------------------------------------------------
def _surface_palette(
    twin: TerrainTwin,
    overlay_mode: str,
    coverage_count: np.ndarray,
    risk_map: np.ndarray,
) -> Tuple[np.ndarray, object, str]:
    if overlay_mode == "WatchPost Coverage":
        return (
            np.clip(coverage_count, 0, 3),
            [[0.0, "#0f172a"], [0.33, "#0284c7"], [0.66, "#10b981"], [1.0, "#facc15"]],
            "Observers",
        )
    if overlay_mode == "DisasterNav Hazard Risk":
        return (
            risk_map,
            [[0.0, "#064e3b"], [0.42, "#eab308"], [0.72, "#ea580c"], [1.0, "#dc2626"]],
            "Risk Index",
        )
    if overlay_mode == "GhostPath Exposure Cost":
        return (
            (coverage_count > 0).astype(float) * 0.72 + risk_map * 0.28,
            [[0.0, "#0b1120"], [0.35, "#1e293b"], [0.72, "#f97316"], [1.0, "#ef4444"]],
            "Exposure",
        )
    return twin.elev, "Earth", "Elev (m)"


def build_3d_figure(
    twin: TerrainTwin,
    G: nx.Graph,
    overlay_mode: str,
    coverage_count: np.ndarray,
    risk_map: np.ndarray,
    watchposts: List[Tuple[int, int]],
    hostile_obs: Optional[Tuple[int, int]],
    ghost_data: Dict[str, object],
    net_data: Dict[str, object],
    show_watchposts: bool,
    show_ghost: bool,
    show_roads: bool,
    mode: str,
) -> go.Figure:
    fig = go.Figure()
    surface_color, colorscale, c_title = _surface_palette(
        twin, overlay_mode, coverage_count, risk_map
    )

    fig.add_trace(
        go.Surface(
            x=twin.x_km,
            y=twin.y_km,
            z=twin.elev,
            surfacecolor=surface_color,
            colorscale=colorscale,
            colorbar=dict(title=c_title, len=0.58, thickness=14, x=1.01),
            opacity=0.96,
            name="Terrain Grid",
            hovertemplate="E: %{x:.1f} km<br>N: %{y:.1f} km<br>Elev: %{z:.0f} m<extra></extra>",
        )
    )

    z_lift = 40.0

    if show_roads:
        active_G: nx.Graph = net_data["active_G"]
        backup_path: List[str] = net_data["backup_path"]
        backup_pairs = {
            tuple(sorted((backup_path[i], backup_path[i + 1])))
            for i in range(max(0, len(backup_path) - 1))
        }

        open_x, open_y, open_z = [], [], []
        closed_x, closed_y, closed_z = [], [], []
        route_x, route_y, route_z = [], [], []

        for u, v in G.edges():
            nu, nv = G.nodes[u], G.nodes[v]
            pair = tuple(sorted((u, v)))
            ts = np.linspace(0.0, 1.0, 16)
            xs = nu["x_km"] + ts * (nv["x_km"] - nu["x_km"])
            ys = nu["y_km"] + ts * (nv["y_km"] - nu["y_km"])
            zs = [twin.elev[_km_to_idx(xk, yk)] + z_lift for xk, yk in zip(xs, ys)]

            if not active_G.has_edge(u, v):
                closed_x.extend(list(xs) + [None])
                closed_y.extend(list(ys) + [None])
                closed_z.extend(zs + [None])
            elif pair in backup_pairs:
                route_x.extend(list(xs) + [None])
                route_y.extend(list(ys) + [None])
                route_z.extend([z + 18.0 for z in zs] + [None])
            else:
                open_x.extend(list(xs) + [None])
                open_y.extend(list(ys) + [None])
                open_z.extend(zs + [None])

        if open_x:
            fig.add_trace(
                go.Scatter3d(
                    x=open_x, y=open_y, z=open_z,
                    mode="lines",
                    line=dict(color="#94a3b8", width=4),
                    name="Open Road Links",
                )
            )
        if closed_x:
            fig.add_trace(
                go.Scatter3d(
                    x=closed_x, y=closed_y, z=closed_z,
                    mode="lines",
                    line=dict(color="#ef4444", width=6, dash="dash"),
                    name="Struck / Flood-Closed",
                )
            )
        if route_x:
            route_label = (
                "Backup Supply Route"
                if mode.startswith("WAR")
                else "Safe Relief / Evacuation Route"
            )
            fig.add_trace(
                go.Scatter3d(
                    x=route_x, y=route_y, z=route_z,
                    mode="lines",
                    line=dict(color="#10b981", width=8),
                    name=route_label,
                )
            )

        fig.add_trace(
            go.Scatter3d(
                x=[d["x_km"] for _, d in G.nodes(data=True)],
                y=[d["y_km"] for _, d in G.nodes(data=True)],
                z=[d["elev"] + z_lift + 28.0 for _, d in G.nodes(data=True)],
                mode="markers+text",
                marker=dict(size=4.5, color="#f8fafc", line=dict(width=1, color="#0f172a")),
                text=list(G.nodes()),
                textposition="top center",
                textfont=dict(size=9, color="#e2e8f0"),
                name="Infrastructure Nodes",
            )
        )

    if show_watchposts and watchposts:
        wx, wy, wz = [], [], []
        stem_x, stem_y, stem_z = [], [], []
        for r, c in watchposts:
            xk, yk, zk = float(twin.x_km[c]), float(twin.y_km[r]), float(twin.elev[r, c])
            wx.append(xk)
            wy.append(yk)
            wz.append(zk + 125.0)
            stem_x.extend([xk, xk, None])
            stem_y.extend([yk, yk, None])
            stem_z.extend([zk, zk + 125.0, None])

        fig.add_trace(
            go.Scatter3d(
                x=stem_x, y=stem_y, z=stem_z,
                mode="lines",
                line=dict(color="#facc15", width=4),
                showlegend=False,
            )
        )
        fig.add_trace(
            go.Scatter3d(
                x=wx, y=wy, z=wz,
                mode="markers",
                marker=dict(size=7.5, color="#facc15", symbol="diamond"),
                name=f"WatchPosts ({len(watchposts)})",
            )
        )

    if hostile_obs is not None:
        hr, hc = hostile_obs
        hx, hy, hz = float(twin.x_km[hc]), float(twin.y_km[hr]), float(twin.elev[hr, hc])
        fig.add_trace(
            go.Scatter3d(
                x=[hx], y=[hy], z=[hz + 135.0],
                mode="markers+text",
                marker=dict(size=9, color="#f43f5e", symbol="x"),
                text=["Hostile Observer"],
                textposition="top center",
                textfont=dict(size=10, color="#fda4af"),
                name="Hostile Observer",
            )
        )

    if show_ghost:
        covert_path: List[Tuple[int, int]] = ghost_data["covert_path"]
        speed_path: List[Tuple[int, int]] = ghost_data["speed_path"]
        if speed_path:
            fig.add_trace(
                go.Scatter3d(
                    x=[float(twin.x_km[c]) for _, c in speed_path],
                    y=[float(twin.y_km[r]) for r, _ in speed_path],
                    z=[float(twin.elev[r, c]) + 46.0 for r, c in speed_path],
                    mode="lines",
                    line=dict(color="#fb923c", width=5, dash="dot"),
                    name="Speed Route (Exposed)",
                )
            )
        if covert_path:
            fig.add_trace(
                go.Scatter3d(
                    x=[float(twin.x_km[c]) for _, c in covert_path],
                    y=[float(twin.y_km[r]) for r, _ in covert_path],
                    z=[float(twin.elev[r, c]) + 62.0 for r, c in covert_path],
                    mode="lines",
                    line=dict(color="#22d3ee", width=8),
                    name="GhostPath (Covert)",
                )
            )

    fig.update_layout(
        height=600,
        margin=dict(l=0, r=0, t=8, b=0),
        paper_bgcolor="#090f1c",
        font=dict(color="#e2e8f0", family="Inter, sans-serif"),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.01,
            xanchor="left",
            x=0.0,
            bgcolor="rgba(9, 15, 28, 0.85)",
            font=dict(size=11),
        ),
        scene=dict(
            xaxis=dict(title="East-West (km)", gridcolor="#1e293b", backgroundcolor="#090f1c"),
            yaxis=dict(title="North-South (km)", gridcolor="#1e293b", backgroundcolor="#090f1c"),
            zaxis=dict(title="Elevation (m)", gridcolor="#1e293b", backgroundcolor="#090f1c"),
            aspectratio=dict(x=1.0, y=1.0, z=0.40),
            camera=dict(eye=dict(x=1.42, y=-1.52, z=0.92)),
        ),
    )
    return fig


def build_2d_tactical_map(
    twin: TerrainTwin,
    G: nx.Graph,
    overlay_mode: str,
    coverage_count: np.ndarray,
    risk_map: np.ndarray,
    watchposts: List[Tuple[int, int]],
    hostile_obs: Optional[Tuple[int, int]],
    ghost_data: Dict[str, object],
    net_data: Dict[str, object],
    show_watchposts: bool,
    show_ghost: bool,
    show_roads: bool,
) -> go.Figure:
    fig = go.Figure()
    z_data, colorscale, c_title = _surface_palette(
        twin, overlay_mode, coverage_count, risk_map
    )

    fig.add_trace(
        go.Heatmap(
            x=twin.x_km,
            y=twin.y_km,
            z=z_data,
            colorscale=colorscale,
            colorbar=dict(title=c_title, thickness=14),
            hovertemplate="E: %{x:.1f} km<br>N: %{y:.1f} km<br>Val: %{z:.2f}<extra></extra>",
        )
    )
    fig.add_trace(
        go.Contour(
            x=twin.x_km,
            y=twin.y_km,
            z=twin.elev,
            contours=dict(coloring="none", showlabels=False),
            line=dict(color="rgba(255,255,255,0.16)", width=1),
            showscale=False,
            hoverinfo="skip",
            name="Elevation Contours",
        )
    )

    if show_roads:
        active_G: nx.Graph = net_data["active_G"]
        backup_path: List[str] = net_data["backup_path"]
        backup_pairs = {
            tuple(sorted((backup_path[i], backup_path[i + 1])))
            for i in range(max(0, len(backup_path) - 1))
        }
        for u, v in G.edges():
            nu, nv = G.nodes[u], G.nodes[v]
            pair = tuple(sorted((u, v)))
            if not active_G.has_edge(u, v):
                color, dash, width = "#ef4444", "dash", 3
            elif pair in backup_pairs:
                color, dash, width = "#10b981", "solid", 4.5
            else:
                color, dash, width = "#cbd5e1", "solid", 2
            fig.add_trace(
                go.Scatter(
                    x=[nu["x_km"], nv["x_km"]],
                    y=[nu["y_km"], nv["y_km"]],
                    mode="lines",
                    line=dict(color=color, width=width, dash=dash),
                    showlegend=False,
                    hoverinfo="skip",
                )
            )
        fig.add_trace(
            go.Scatter(
                x=[d["x_km"] for _, d in G.nodes(data=True)],
                y=[d["y_km"] for _, d in G.nodes(data=True)],
                mode="markers+text",
                marker=dict(size=7, color="#f8fafc", line=dict(width=1.5, color="#0f172a")),
                text=list(G.nodes()),
                textposition="top center",
                textfont=dict(size=9, color="#f8fafc"),
                name="Nodes",
            )
        )

    if show_watchposts and watchposts:
        fig.add_trace(
            go.Scatter(
                x=[float(twin.x_km[c]) for _, c in watchposts],
                y=[float(twin.y_km[r]) for r, _ in watchposts],
                mode="markers",
                marker=dict(size=11, color="#facc15", symbol="diamond", line=dict(width=1, color="#000")),
                name="WatchPosts",
            )
        )

    if hostile_obs is not None:
        fig.add_trace(
            go.Scatter(
                x=[float(twin.x_km[hostile_obs[1]])],
                y=[float(twin.y_km[hostile_obs[0]])],
                mode="markers",
                marker=dict(size=12, color="#f43f5e", symbol="x"),
                name="Hostile Observer",
            )
        )

    if show_ghost:
        fig.add_trace(
            go.Scatter(
                x=[float(twin.x_km[c]) for _, c in ghost_data["speed_path"]],
                y=[float(twin.y_km[r]) for r, _ in ghost_data["speed_path"]],
                mode="lines",
                line=dict(color="#fb923c", width=2.5, dash="dot"),
                name="Speed Route",
            )
        )
        fig.add_trace(
            go.Scatter(
                x=[float(twin.x_km[c]) for _, c in ghost_data["covert_path"]],
                y=[float(twin.y_km[r]) for r, _ in ghost_data["covert_path"]],
                mode="lines",
                line=dict(color="#22d3ee", width=3.5),
                name="GhostPath",
            )
        )

    fig.update_layout(
        height=600,
        margin=dict(l=10, r=10, t=12, b=10),
        paper_bgcolor="#090f1c",
        plot_bgcolor="#090f1c",
        font=dict(color="#e2e8f0", family="Inter, sans-serif"),
        xaxis=dict(title="East-West (km)", range=[0, DOMAIN_KM], showgrid=False),
        yaxis=dict(title="North-South (km)", range=[0, DOMAIN_KM], scaleanchor="x", showgrid=False),
        legend=dict(orientation="h", yanchor="bottom", y=1.01, x=0.0, bgcolor="rgba(9,15,28,0.85)"),
    )
    return fig


# ---------------------------------------------------------------------------
# 8. Session State & Sidebar Command Controls
# ---------------------------------------------------------------------------
if "rainfall_mm" not in st.session_state:
    st.session_state.rainfall_mm = 24
if "struck_edges" not in st.session_state:
    st.session_state.struck_edges = []
if "weather_note" not in st.session_state:
    st.session_state.weather_note = "Scenario Timeline · Simulated Monsoon Curve"

with st.sidebar:
    st.markdown("## 🛡️ TerraShield C2")
    st.caption("VibeForge X · VIT Pune · 20 × 20 km Digital Twin")

    mode = st.radio(
        "Dual-Use Operational Switch",
        ["WAR MODE · Defence & Covert Ops", "PEACE MODE · HADR & Civil Relief"],
        index=0,
    )

    region_name = st.selectbox("Sector Selection", list(REGION_PRESETS.keys()))
    st.caption(REGION_PRESETS[region_name]["desc"])

    st.divider()
    st.markdown('<div class="section-label">Scenario Timeline</div>', unsafe_allow_html=True)

    tl_cols = st.columns(3)
    if tl_cols[0].button("Clear", use_container_width=True):
        st.session_state.rainfall_mm = 0
        st.session_state.struck_edges = []
        st.session_state.weather_note = "T+0 Clear Baseline (0 mm/hr)"
    if tl_cols[1].button("Monsoon", use_container_width=True):
        st.session_state.rainfall_mm = 78
        st.session_state.weather_note = "T+2 Heavy Monsoon (78 mm/hr)"
    if tl_cols[2].button("Crisis", use_container_width=True):
        st.session_state.rainfall_mm = 96
        st.session_state.struck_edges = [("Central Saddle", "Bridge Charlie")]
        st.session_state.weather_note = "T+4 Extreme Rain + Bridge Strike"

    rainfall_mm = st.slider(
        "Rainfall Intensity (mm/hr)",
        min_value=0,
        max_value=120,
        value=int(st.session_state.rainfall_mm),
        step=2,
    )
    st.session_state.rainfall_mm = rainfall_mm

    if st.button("🌦️ Sync Live Open-Meteo Rainfall", use_container_width=True):
        cfg = REGION_PRESETS[region_name]
        live_rain, note = fetch_open_meteo_rainfall(cfg["lat"], cfg["lon"])
        st.session_state.weather_note = note
        if live_rain is not None:
            st.session_state.rainfall_mm = int(min(120, round(live_rain)))
            st.rerun()
    st.caption(st.session_state.weather_note)

    st.divider()
    st.markdown('<div class="section-label">WatchPost & GhostPath</div>', unsafe_allow_html=True)
    n_posts = st.slider("Observation Posts (N)", 1, 10, 5)
    sensor_range_km = st.slider("Sensor Range (km)", 3.0, 10.0, 6.5, 0.5)
    tower_h_m = st.slider("Mast Height (m)", 10, 60, 28, 2)
    stealth_weight = st.slider("GhostPath Stealth Weight", 2.0, 25.0, 14.0, 1.0)

    enable_hostile_obs = st.checkbox("Inject Moving Hostile Observer", value=False)
    hostile_obs_rc: Optional[Tuple[int, int]] = None
    if enable_hostile_obs:
        hc1, hc2 = st.columns(2)
        hx_km = hc1.slider("Observer X (km)", 1.0, 19.0, 9.5, 0.5)
        hy_km = hc2.slider("Observer Y (km)", 1.0, 19.0, 8.5, 0.5)
        hostile_obs_rc = _km_to_idx(hx_km, hy_km)

    st.divider()
    st.markdown('<div class="section-label">Viewport & Layers</div>', unsafe_allow_html=True)
    view_mode = st.radio("Render Mode", ["3D Isometric Twin", "2D Tactical Contour Map"], horizontal=True)
    overlay_options = [
        "Terrain Elevation",
        "WatchPost Coverage",
        "GhostPath Exposure Cost",
        "DisasterNav Hazard Risk",
    ]
    default_overlay = 1 if mode.startswith("WAR") else 3
    overlay_mode = st.selectbox("Surface Layer", overlay_options, index=default_overlay)

    c_l1, c_l2, c_l3 = st.columns(3)
    show_watchposts = c_l1.checkbox("Posts", value=True)
    show_ghost = c_l2.checkbox("Ghost", value=mode.startswith("WAR"))
    show_roads = c_l3.checkbox("Roads", value=True)


# ---------------------------------------------------------------------------
# 9. Compute Shared Digital Twin State
# ---------------------------------------------------------------------------
twin = build_terrain_twin(region_name)
G = build_road_graph(region_name)
node_names = list(G.nodes())

# DisasterNav Hazard Model
risk_map, high_risk_km2, mod_risk_km2 = compute_disaster_risk(twin, float(rainfall_mm))

# WatchPost Set-Cover Optimization
watchposts, coverage_count, coverage_pct, wp_curve = solve_watchpost_set_cover(
    twin=twin,
    risk_map=risk_map,
    n_posts=n_posts,
    tower_h_m=float(tower_h_m),
    range_km=float(sensor_range_km),
    rainfall_mm=float(rainfall_mm),
)

# Add optional moving hostile observer viewshed into GhostPath exposure map
ghost_exposure = coverage_count.copy()
if hostile_obs_rc is not None:
    weather_atten = max(0.50, 1.0 - 0.0038 * rainfall_mm)
    obs_range_cells = (sensor_range_km * weather_atten * 1000.0) / CELL_METERS
    hostile_mask = compute_single_viewshed(
        twin.elev, hostile_obs_rc[0], hostile_obs_rc[1], float(tower_h_m), obs_range_cells
    )
    ghost_exposure += hostile_mask.astype(np.int32) * 2

# GhostPath Origin & Target selection (stored cleanly)
ghost_origin = st.session_state.get("ghost_origin", "Depot Alpha")
ghost_target = st.session_state.get("ghost_target", "Forward Base Delta")
if ghost_origin not in node_names:
    ghost_origin = node_names[0]
if ghost_target not in node_names:
    ghost_target = "Forward Base Delta"

ghost_data = compute_ghost_paths(
    twin=twin,
    exposure_count=ghost_exposure,
    risk_map=risk_map,
    start_rc=(G.nodes[ghost_origin]["row"], G.nodes[ghost_origin]["col"]),
    goal_rc=(G.nodes[ghost_target]["row"], G.nodes[ghost_target]["col"]),
    stealth_weight=float(stealth_weight),
)

# SupplyShield Network Analysis
supply_origin = "Depot Alpha"
supply_dest = "Forward Base Delta" if mode.startswith("WAR") else "Relief Camp Echo"
net_data = analyze_road_network(
    G=G,
    risk_map=risk_map,
    rainfall_mm=float(rainfall_mm),
    struck_edges=st.session_state.struck_edges,
    origin=supply_origin,
    destination=supply_dest,
)

covert_stats = ghost_data["covert_stats"]
speed_stats = ghost_data["speed_stats"]
exposure_reduction = max(0.0, round(speed_stats["exposed_pct"] - covert_stats["exposed_pct"], 1))
closed_count = len(net_data["closed_rain"]) + len(net_data["closed_strike"])


# ---------------------------------------------------------------------------
# 10. Command Header + Closed-Loop 4-Stage Reaction Cards
# ---------------------------------------------------------------------------
cfg = REGION_PRESETS[region_name]
mode_pill = (
    '<span class="mode-pill-war">⚔️ WAR MODE · DEFENCE</span>'
    if mode.startswith("WAR")
    else '<span class="mode-pill-peace">🕊️ PEACE MODE · HADR RELIEF</span>'
)

st.markdown(
    f"""
    <div class="c2-header">
        <div>
            <div class="c2-title">🛡️ TerraShield Digital Twin — {region_name}</div>
            <div class="c2-subtitle">
                SECTOR: 20×20 KM ({GRID_SIZE}×{GRID_SIZE} GRID) · COORDS: {cfg['lat']:.2f}°N, {cfg['lon']:.2f}°E · RAIN: {rainfall_mm} MM/HR · LINKS DOWN: {closed_count}
            </div>
        </div>
        <div>{mode_pill}</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Closed-Loop Scenario Chain Cards (One Event -> Four Reactions)
rc1, rc2, rc3, rc4 = st.columns(4)
with rc1:
    st.markdown(
        f"""
        <div class="chain-card" style="--accent:#f97316;">
            <div class="chain-step">1 · DisasterNav</div>
            <div class="chain-title">{high_risk_km2:.1f} km² High-Risk Terrain</div>
            <div class="chain-detail">Rainfall at {rainfall_mm} mm/hr closes <b>{len(net_data['closed_rain'])}</b> vulnerable corridors.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with rc2:
    route_msg = (
        f"Rerouted ({net_data['backup_dist']} km)"
        if net_data["backup_path"]
        else "Destination isolated"
    )
    st.markdown(
        f"""
        <div class="chain-card" style="--accent:#10b981;">
            <div class="chain-step">2 · SupplyShield</div>
            <div class="chain-title">{net_data['cap_loss_pct']}% Network Loss</div>
            <div class="chain-detail">{len(st.session_state.struck_edges)} active strike(s) · Status: <b>{route_msg}</b>.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with rc3:
    st.markdown(
        f"""
        <div class="chain-card" style="--accent:#22d3ee;">
            <div class="chain-step">3 · GhostPath</div>
            <div class="chain-title">-{exposure_reduction}% Sight Exposure</div>
            <div class="chain-detail">Covert convoy exposure held to <b>{covert_stats['exposed_pct']}%</b> vs {speed_stats['exposed_pct']}% speed route.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with rc4:
    st.markdown(
        f"""
        <div class="chain-card" style="--accent:#facc15;">
            <div class="chain-step">4 · WatchPost</div>
            <div class="chain-title">{coverage_pct:.1f}% Sector Coverage</div>
            <div class="chain-detail">{len(watchposts)} active towers placed · <b>{100 - coverage_pct:.1f}%</b> remaining blind spots.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("<div style='height:0.55rem'></div>", unsafe_allow_html=True)

# Top KPI Row
k1, k2, k3, k4 = st.columns(4)
k1.metric("WatchPost Coverage", f"{coverage_pct:.1f}%", f"{100 - coverage_pct:.1f}% blind spots")
k2.metric("GhostPath Exposure", f"{covert_stats['exposed_pct']}%", f"-{exposure_reduction}% vs speed route")
k3.metric("Surviving Capacity", f"{net_data['surviving_cap']} t/hr", f"-{net_data['cap_loss_pct']}% from baseline", delta_color="inverse")
k4.metric("High-Risk Area", f"{high_risk_km2:.1f} km²", f"+{mod_risk_km2:.1f} km² moderate", delta_color="inverse")


# ---------------------------------------------------------------------------
# 11. Primary Digital Twin Viewport (3D Isometric or 2D Contour)
# ---------------------------------------------------------------------------
if view_mode == "3D Isometric Twin":
    main_fig = build_3d_figure(
        twin=twin, G=G, overlay_mode=overlay_mode, coverage_count=coverage_count,
        risk_map=risk_map, watchposts=watchposts, hostile_obs=hostile_obs_rc,
        ghost_data=ghost_data, net_data=net_data, show_watchposts=show_watchposts,
        show_ghost=show_ghost, show_roads=show_roads, mode=mode,
    )
else:
    main_fig = build_2d_tactical_map(
        twin=twin, G=G, overlay_mode=overlay_mode, coverage_count=coverage_count,
        risk_map=risk_map, watchposts=watchposts, hostile_obs=hostile_obs_rc,
        ghost_data=ghost_data, net_data=net_data, show_watchposts=show_watchposts,
        show_ghost=show_ghost, show_roads=show_roads,
    )

st.plotly_chart(main_fig, use_container_width=True)


# ---------------------------------------------------------------------------
# 12. Four-Module Command & Analytics Tabs
# ---------------------------------------------------------------------------
tab_wp, tab_gp, tab_ss, tab_dn = st.tabs(
    [
        "📡 WatchPost · Siting & Coverage",
        "🥷 GhostPath · Covert Routing",
        "🚛 SupplyShield · Network & Strikes",
        "🌊 DisasterNav · Risk & Evacuation",
    ]
)

with tab_wp:
    w_left, w_right = st.columns([1.35, 1.0])
    with w_left:
        wp_rows = [
            {
                "Post ID": f"WP-{idx:02d}",
                "East (km)": round(float(twin.x_km[c]), 2),
                "North (km)": round(float(twin.y_km[r]), 2),
                "Elev (m)": round(float(twin.elev[r, c]), 1),
                "Slope (°)": round(float(twin.slope_deg[r, c]), 1),
                "Hazard Risk": round(float(risk_map[r, c]), 2),
            }
            for idx, (r, c) in enumerate(watchposts, start=1)
        ]
        st.markdown("**Optimal Set-Cover Tower Coordinates**")
        st.dataframe(pd.DataFrame(wp_rows), use_container_width=True, hide_index=True)

    with w_right:
        st.markdown("**Marginal Coverage Gain Curve (N = 1..10 Posts)**")
        curve_fig = go.Figure()
        xs = list(range(1, len(wp_curve) + 1))
        curve_fig.add_trace(
            go.Scatter(
                x=xs, y=wp_curve, mode="lines+markers",
                line=dict(color="#facc15", width=3),
                marker=dict(size=7, color="#fde047"),
                name="Coverage %",
            )
        )
        if 1 <= n_posts <= len(wp_curve):
            curve_fig.add_trace(
                go.Scatter(
                    x=[n_posts], y=[wp_curve[n_posts - 1]],
                    mode="markers",
                    marker=dict(size=12, color="#22d3ee", symbol="diamond"),
                    name=f"Active N={n_posts}",
                )
            )
        curve_fig.update_layout(
            height=265, margin=dict(l=10, r=10, t=10, b=10),
            paper_bgcolor="#0c1424", plot_bgcolor="#0c1424",
            font=dict(color="#e2e8f0", size=11),
            xaxis=dict(title="Number of Posts (N)", dtick=1, gridcolor="#1e293b"),
            yaxis=dict(title="Coverage (%)", range=[0, 100], gridcolor="#1e293b"),
            showlegend=False,
        )
        st.plotly_chart(curve_fig, use_container_width=True)

with tab_gp:
    gp_ctrl1, gp_ctrl2, gp_m1, gp_m2, gp_m3 = st.columns([1.1, 1.1, 0.9, 0.9, 0.9])
    new_origin = gp_ctrl1.selectbox("Patrol Origin", node_names, index=node_names.index(ghost_origin))
    new_target = gp_ctrl2.selectbox("Patrol Target", node_names, index=node_names.index(ghost_target))
    if new_origin != ghost_origin or new_target != ghost_target:
        st.session_state.ghost_origin = new_origin
        st.session_state.ghost_target = new_target
        st.rerun()

    gp_m1.metric("Covert Distance", f"{covert_stats['dist_km']} km", f"Speed: {speed_stats['dist_km']} km")
    gp_m2.metric("Time-in-Sight", f"{covert_stats['exposed_pct']}%", f"Speed: {speed_stats['exposed_pct']}%")
    gp_m3.metric("Observer Hits", f"{covert_stats['exposure_idx']}", f"Speed: {speed_stats['exposure_idx']}")

    # Elevation & Exposure Cross-Section Profile
    cov_prof = pd.DataFrame(covert_stats["profile"])
    spd_prof = pd.DataFrame(speed_stats["profile"])
    if not cov_prof.empty and not spd_prof.empty:
        prof_fig = go.Figure()
        prof_fig.add_trace(
            go.Scatter(
                x=spd_prof["km"], y=spd_prof["elev"], mode="lines",
                line=dict(color="#fb923c", width=2, dash="dot"),
                name="Speed Route Elevation (m)",
            )
        )
        prof_fig.add_trace(
            go.Scatter(
                x=cov_prof["km"], y=cov_prof["elev"], mode="lines",
                line=dict(color="#22d3ee", width=3),
                fill="tozeroy", fillcolor="rgba(34, 211, 238, 0.10)",
                name="GhostPath Elevation (m)",
            )
        )
        # Highlight exposed segments along covert route
        exp_pts = cov_prof[cov_prof["observers"] > 0]
        if not exp_pts.empty:
            prof_fig.add_trace(
                go.Scatter(
                    x=exp_pts["km"], y=exp_pts["elev"], mode="markers",
                    marker=dict(color="#ef4444", size=6),
                    name="Covert Route Sight Exposure",
                )
            )
        prof_fig.update_layout(
            height=250, margin=dict(l=10, r=10, t=24, b=10),
            title=dict(text="Route Elevation & Line-of-Sight Exposure Profile", font=dict(size=13)),
            paper_bgcolor="#0c1424", plot_bgcolor="#0c1424",
            font=dict(color="#e2e8f0", size=11),
            xaxis=dict(title="Route Distance (km)", gridcolor="#1e293b"),
            yaxis=dict(title="Elevation (m)", gridcolor="#1e293b"),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0.0),
        )
        st.plotly_chart(prof_fig, use_container_width=True)

with tab_ss:
    s_left, s_right = st.columns([1.0, 1.8])
    with s_left:
        st.markdown("**Strike & Blockade Simulator**")
        all_edges = [(u, v, d["label"]) for u, v, d in G.edges(data=True)]
        target_label = st.selectbox("Target Bridge / Corridor", [lbl for _, _, lbl in all_edges])

        b1, b2 = st.columns(2)
        if b1.button("💥 Strike Link", use_container_width=True):
            for u, v, lbl in all_edges:
                if lbl == target_label:
                    pair = tuple(sorted((u, v)))
                    if pair not in st.session_state.struck_edges:
                        st.session_state.struck_edges.append(pair)
                        st.rerun()
        if b2.button("🔧 Repair All", use_container_width=True):
            st.session_state.struck_edges = []
            st.rerun()

        if net_data["backup_path"]:
            st.success(
                f"**Active Supply Corridor ({supply_origin} ➔ {supply_dest})**\n\n"
                + " ➔ ".join(net_data["backup_path"])
                + f"\n\n**Distance:** {net_data['backup_dist']} km · "
                f"**Bottleneck Capacity:** {net_data['backup_min_cap']} t/hr"
            )
        else:
            st.error("No surviving road path! Sector is severed — airlift or bridge repair required.")

    with s_right:
        st.markdown("**Betweenness Centrality & Chokepoint Matrix**")
        st.dataframe(net_data["criticality_df"], use_container_width=True, hide_index=True)

with tab_dn:
    d_left, d_right = st.columns([1.0, 1.4])
    with d_left:
        st.markdown("**Rain-Triggered Road Closures**")
        if net_data["closed_rain"]:
            for road in net_data["closed_rain"]:
                st.warning(f"🚧 Flood / Landslide Closure: **{road}**")
        else:
            st.success("No rain-induced road closures at current rainfall intensity.")

    with d_right:
        st.markdown("**Multi-Settlement Civil Evacuation Matrix**")
        evac_origins = ["Civil Town West", "South Valley Depot", "Bridge Bravo"]
        evac_camps = ["Relief Camp Echo", "Civil Relief East"]
        evac_rows = []
        for orig in evac_origins:
            best_camp, best_dist, best_path = "NONE (CUT OFF)", None, []
            for camp in evac_camps:
                res = analyze_road_network(
                    G=G, risk_map=risk_map, rainfall_mm=float(rainfall_mm),
                    struck_edges=st.session_state.struck_edges, origin=orig, destination=camp,
                )
                if res["backup_path"] and (best_dist is None or res["backup_dist"] < best_dist):
                    best_dist = res["backup_dist"]
                    best_camp = camp
                    best_path = res["backup_path"]
            evac_rows.append(
                {
                    "Settlement": orig,
                    "Nearest Safe Camp": best_camp,
                    "Distance (km)": best_dist if best_dist is not None else "—",
                    "Evacuation Path": " ➔ ".join(best_path) if best_path else "Blocked",
                }
            )
        st.dataframe(pd.DataFrame(evac_rows), use_container_width=True, hide_index=True)


# ---------------------------------------------------------------------------
# 13. Exportable Mission SITREP (Sidebar Footer)
# ---------------------------------------------------------------------------
sitrep_payload = {
    "system": "TerraShield Digital Twin (VibeForge X - VIT Pune)",
    "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    "mode": mode,
    "region": region_name,
    "rainfall_mm_hr": rainfall_mm,
    "watchpost": {
        "count": len(watchposts),
        "coverage_pct": round(coverage_pct, 2),
        "blind_spot_pct": round(100.0 - coverage_pct, 2),
    },
    "ghostpath": {
        "origin": ghost_origin,
        "target": ghost_target,
        "covert_dist_km": covert_stats["dist_km"],
        "covert_exposed_pct": covert_stats["exposed_pct"],
        "speed_exposed_pct": speed_stats["exposed_pct"],
    },
    "supplyshield": {
        "capacity_loss_pct": net_data["cap_loss_pct"],
        "struck_links": net_data["closed_strike"],
        "backup_route": net_data["backup_path"],
    },
    "disasternav": {
        "high_risk_km2": round(high_risk_km2, 2),
        "rain_closed_roads": net_data["closed_rain"],
    },
}

with st.sidebar:
    st.divider()
    st.download_button(
        "📄 Export Mission SITREP (JSON)",
        data=json.dumps(sitrep_payload, indent=2),
        file_name="terrashield_sitrep.json",
        mime="application/json",
        use_container_width=True,
    )
