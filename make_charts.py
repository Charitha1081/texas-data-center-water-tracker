"""Phase 3 charts for the Texas Data Center Water Tracker.
Reads the CSV snapshots in this folder (sheet snapshot 2026-12-22) and writes PNGs to ./charts.
Run:  python make_charts.py
"""
import json
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PatchCollection
from matplotlib.patches import Polygon

SURF, TXT, TXT2, GRID = "#ffffff", "#191919", "#666666", "#e6e6e6"
BLUE, ORANGE, GRAY = "#257de0", "#f47230", "#c9c9c9"
SEQ = ["#cce3fd", "#b6d5f8", "#9dc8f7", "#84b9f3", "#6aabf1", "#519ced", "#338ced",
       "#257de0", "#2370cd", "#1b64be", "#1757ac", "#0f4a96", "#0e3d7e"]
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": TXT, "axes.labelcolor": TXT2,
                     "xtick.color": TXT2, "ytick.color": TXT2, "figure.facecolor": SURF,
                     "axes.facecolor": SURF, "savefig.facecolor": SURF})

dc = pd.read_csv("data_centers.csv")
dr = pd.read_csv("drought_by_county.csv")
dw = pd.read_csv("drought_weekly_long.csv")
n_sites = len(dc)

def clean(ax):
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(length=0)

def caption(fig, text, y=0.01):
    fig.text(0.02, y, text, fontsize=8, color=TXT2, ha="left", va="bottom", wrap=True)

# ---------- 1. what is known vs missing ----------
fields = [("County", "county"), ("Cooling type", "cooling_type"), ("Water source", "water_source"),
          ("Site size (MW)", "site_size_MW"), ("Water use amount", "water_use"),
          ("Permitted / planned water", "future_water_use")]
filled = [int(dc[c].notna().sum()) for _, c in fields]
fig, ax = plt.subplots(figsize=(9, 4.6))
y = np.arange(len(fields))[::-1]
ax.barh(y, filled, color=BLUE, height=0.55, label="filled")
ax.barh(y, [n_sites - f for f in filled], left=filled, color=GRAY, height=0.55, label="missing")
for yi, f in zip(y, filled):
    if f:
        ax.text(f / 2, yi, str(f), ha="center", va="center", color="#ffffff", fontsize=10, fontweight="bold")
    if n_sites - f:
        ax.text(f + (n_sites - f) / 2, yi, str(n_sites - f), ha="center", va="center", color=TXT, fontsize=10)
ax.set_yticks(y); ax.set_yticklabels([l for l, _ in fields], fontsize=10)
ax.set_xlim(0, n_sites); ax.set_xticks([])
clean(ax)
fig.text(0.02, 0.945, f"What is known about {n_sites} Texas data center sites", fontsize=13, fontweight="bold", color=TXT)
fig.text(0.02, 0.895, "Blue = a value with a source in the tracker. Gray = no source found (blank, not zero).", fontsize=9, color=TXT2)
fig.subplots_adjust(top=0.82, bottom=0.2, left=0.22, right=0.97)
caption(fig, "Source: Texas Data Center Water Tracker sheet, snapshot 2026-12-22 (each cell has a source link and date in the sheet).\nOnly 4 of the 6 water amounts are checked against a primary document (Google 2025 report).")
fig.savefig("charts/1_whats_known.png", dpi=200); plt.close(fig)

# ---------- 2. Google withdrawn vs consumed ----------
g = dc[dc["water_measure"].eq("withdrawal") & pd.to_numeric(dc["water_use"], errors="coerce").notna()].copy()
g["w"] = pd.to_numeric(g["water_use"]); g["c"] = g["water_consumed_same_unit"].astype(float)
g["back"] = g["w"] - g["c"]
g = g.sort_values("w")
labels = [f"{r['name']} {r['city']}" for _, r in g.iterrows()]
fig, ax = plt.subplots(figsize=(9, 4.2))
y = np.arange(len(g))
ax.barh(y, g["c"], color=BLUE, height=0.55)
ax.barh(y, g["back"], left=g["c"], color=ORANGE, height=0.55)
xmax = g["w"].max()
for yi, (_, r) in zip(y, g.iterrows()):
    share = r["c"] / r["w"] * 100
    ax.text(r["w"] + xmax * 0.015, yi, f"{r['w']:.1f} withdrawn  |  {r['c']:.1f} consumed ({share:.0f}%)  |  {r['back']:.1f} sent back",
            va="center", fontsize=9, color=TXT)
ax.set_yticks(y); ax.set_yticklabels(labels, fontsize=10)
ax.set_xlim(0, xmax * 2.15); ax.set_xticks([])
clean(ax)
fig.text(0.02, 0.945, "Google: water withdrawn, consumed and sent back, 2025", fontsize=13, fontweight="bold", color=TXT)
fig.text(0.02, 0.895, "Million gallons. Blue = consumed (does not go back). Orange = withdrawn but sent back.", fontsize=9, color=TXT2)
fig.subplots_adjust(top=0.82, bottom=0.22, left=0.2, right=0.98)
caption(fig, "Source: Google 2026 Environmental Report, p. 97 (2025 data), retrieved 2026-12-22. Only Google reports both numbers; no other site can be shown this way.\nWilmer and Pflugerville rows are unverified (county and site tie, see the tracker notes).")
fig.savefig("charts/2_google_withdrawn_consumed.png", dpi=200); plt.close(fig)

# ---------- 3. drought in each site county ----------
sites_per = dc.groupby("county").size()
d = dr.copy()
d["sites"] = d["county"].map(sites_per).fillna(0).astype(int)
d = d.sort_values(["pct_area_D2_or_worse", "pct_area_D1_or_worse"])
fig, ax = plt.subplots(figsize=(9, 6.2))
y = np.arange(len(d))
ax.barh(y, d["pct_area_D1_or_worse"], color=SEQ[3], height=0.62, label="Moderate drought (D1) or worse")
ax.barh(y, d["pct_area_D2_or_worse"], color=SEQ[10], height=0.62, label="Severe drought (D2) or worse")
for yi, (_, r) in zip(y, d.iterrows()):
    ax.text(101, yi, f"{r['pct_area_D1_or_worse']:.0f}% / {r['pct_area_D2_or_worse']:.0f}%", va="center", fontsize=9, color=TXT)
ax.set_yticks(y)
ax.set_yticklabels([f"{r['county']}  ({r['sites']} site{'s' if r['sites'] != 1 else ''})" for _, r in d.iterrows()], fontsize=10)
ax.set_xlim(0, 125); ax.set_xticks([0, 25, 50, 75, 100]); ax.set_xticklabels(["0%", "25%", "50%", "75%", "100%"])
ax.xaxis.grid(True, color=GRID, lw=0.8); ax.set_axisbelow(True)
clean(ax)
ax.legend(loc="upper center", bbox_to_anchor=(0.45, -0.07), ncol=2, frameon=False, fontsize=9)
fig.text(0.02, 0.965, "Drought in the counties where the 16 sites sit", fontsize=13, fontweight="bold", color=TXT)
fig.text(0.02, 0.925, "Share of county area, week of 2026-12-15 to 2026-12-21. Labels: D1 or worse / D2 or worse.", fontsize=9, color=TXT2)
fig.subplots_adjust(top=0.88, bottom=0.18, left=0.24, right=0.97)
caption(fig, "Source: US Drought Monitor county statistics (cumulative, percent of area), retrieved 2026-12-22.\nA county average says nothing about how much water a site draws or how much its city or aquifer has left.")
fig.savefig("charts/3_drought_by_county.png", dpi=200); plt.close(fig)

# ---------- 4. 12-week trend, small multiples ----------
dw["week_start"] = pd.to_datetime(dw["week_start"])
order = list(d.sort_values(["pct_area_D2_or_worse", "pct_area_D1_or_worse"], ascending=False)["county"])
fig, axes = plt.subplots(4, 4, figsize=(11, 8.2), sharex=True, sharey=True)
for ax, cty in zip(axes.flat, order):
    s = dw[dw["county"] == cty].sort_values("week_start")
    ax.plot(s["week_start"], s["D1_or_worse"], color=BLUE, lw=2)
    ax.plot(s["week_start"], s["D2_or_worse"], color=ORANGE, lw=2)
    ax.set_title(cty, fontsize=10, loc="left", color=TXT)
    ax.set_ylim(-3, 103); ax.set_yticks([0, 50, 100])
    ax.yaxis.grid(True, color=GRID, lw=0.7); ax.set_axisbelow(True)
    clean(ax)
    ax.set_xticks([s["week_start"].iloc[0], s["week_start"].iloc[-1]])
    ax.set_xticklabels([s["week_start"].iloc[0].strftime("%b %d"), s["week_start"].iloc[-1].strftime("%b %d")], fontsize=8)
for ax in list(axes.flat)[len(order):]:
    ax.axis("off")
last = axes.flat[len(order)]
last.text(0.0, 0.7, "Blue: D1 (moderate) or worse", color=BLUE, fontsize=10, transform=last.transAxes, fontweight="bold")
last.text(0.0, 0.5, "Orange: D2 (severe) or worse", color="#c4521a", fontsize=10, transform=last.transAxes, fontweight="bold")
last.text(0.0, 0.3, "% of county area, weekly", color=TXT2, fontsize=9, transform=last.transAxes)
fig.suptitle("Drought in the same 13 counties over 12 weeks (week of Sep 29 to Dec 15, 2026)", x=0.02, ha="left", fontsize=13, fontweight="bold", color=TXT)
fig.subplots_adjust(top=0.9, bottom=0.1, left=0.05, right=0.98, hspace=0.45)
caption(fig, "Source: US Drought Monitor county statistics (cumulative, percent of area), retrieved 2026-12-22. One panel per county, same scale in every panel.")
fig.savefig("charts/4_drought_trend_12_weeks.png", dpi=200); plt.close(fig)

# ---------- 5. county map ----------
geo = json.load(open("texas_counties.geojson"))
val = dict(zip(dr["fips"].astype(str), dr["pct_area_D2_or_worse"]))
name_by_fips = dict(zip(dr["fips"].astype(str), dr["county"]))
# the fips column in the sheet snapshot is numeric (e.g. 48065), same as the geojson id
def color_for(p):
    idx = int(round(min(max(p, 0), 100) / 100 * (len(SEQ) - 1)))
    return SEQ[idx]
fig, ax = plt.subplots(figsize=(9, 9))
k = np.cos(np.radians(31))
patches, faces, edges, lws = [], [], [], []
cent = {}
for f in geo["features"]:
    fid = str(f["id"])
    geom = f["geometry"]
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    biggest = max(polys, key=lambda p: len(p[0]))
    for p in polys:
        ring = np.array(p[0]); ring[:, 0] *= k
        patches.append(Polygon(ring, closed=True))
        if fid in val:
            faces.append(color_for(val[fid])); edges.append("#191919"); lws.append(1.1)
        else:
            faces.append("#f0f0f0"); edges.append("#ffffff"); lws.append(0.4)
    r = np.array(biggest[0]); cent[fid] = (r[:, 0].mean() * k, r[:, 1].mean())
ax.add_collection(PatchCollection(patches, facecolor=faces, edgecolor=edges, linewidths=lws))
ax.autoscale_view(); ax.set_aspect("equal"); ax.axis("off")
rank = sorted(val.items(), key=lambda kv: -kv[1])
tbl = []
for n, (fid, pct) in enumerate(rank, 1):
    if fid not in cent: continue
    nm = name_by_fips[fid]; ns = int(sites_per.get(nm, 0))
    x, yv = cent[fid]
    ax.text(x, yv, str(n), ha="center", va="center", fontsize=8, fontweight="bold", color=TXT,
            bbox=dict(boxstyle="circle,pad=0.18", fc="#ffffff", ec="#191919", lw=0.8))
    tbl.append(f"{n:>2}  {nm:<10} {ns} site{'s' if ns != 1 else ' '}  {pct:5.1f}%")
fig.text(0.03, 0.86, "No. County     Sites    D2 or worse\n" + "\n".join(tbl), fontsize=8, family="DejaVu Sans Mono", color=TXT, va="top")
fig.suptitle("Texas counties with a tracked data center, shaded by severe drought", x=0.04, y=0.97, ha="left", fontsize=13, fontweight="bold", color=TXT)
fig.text(0.04, 0.925, "Shade = share of county area in severe drought (D2) or worse, week of 2026-12-15. Light gray = no tracked site.", fontsize=9, color=TXT2)
# legend ramp
lax = fig.add_axes([0.06, 0.1, 0.25, 0.018]); lax.imshow(np.arange(len(SEQ))[None, :], cmap=matplotlib.colors.ListedColormap(SEQ), aspect="auto")
lax.set_yticks([]); lax.set_xticks([0, len(SEQ) - 1]); lax.set_xticklabels(["0%", "100%"], fontsize=8); lax.tick_params(length=0)
for s in lax.spines.values(): s.set_visible(False)
fig.text(0.06, 0.135, "Severe drought (D2) or worse", fontsize=8, color=TXT2)
caption(fig, "Sources: US Drought Monitor county statistics, retrieved 2026-12-22; site counts from the tracker sheet (snapshot 2026-12-22); county boundaries from\nplotly/datasets geojson-counties-fips.json (US Census-based). Sites are placed by county, not by exact location, because the tracker holds no site coordinates.")
fig.subplots_adjust(top=0.9, bottom=0.07, left=0.03, right=0.97)
fig.savefig("charts/5_county_map.png", dpi=200); plt.close(fig)
print("done")
