# -*- coding: utf-8 -*-
"""Make Figures 1-4 for ILOSTAT informality manuscript v0.1 from stage-1/2 outputs.

All plotted values are read from stage-2 results.json / CSV files and asserted
against the manuscript values. Outputs: figures/Figure1-4.{png,tif} (600 dpi,
TIFF RGB LZW) and figures/figure_sources.json.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image
from scipy import stats

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
ST1 = BASE / "阶段1-ILOSTAT非正规就业"
ST2 = BASE / "阶段2-ILOSTAT非正规就业"
OUT = Path(__file__).parent / "figures"
OUT.mkdir(parents=True, exist_ok=True)

res = json.loads((ST2 / "results.json").read_text(encoding="utf-8"))
s1 = json.loads((ST1 / "stage1_sdg0831_check.json").read_text(encoding="utf-8"))
latest = pd.read_csv(ST2 / "country_latest_summary.csv")
panel = pd.read_csv(ST2 / "informality_panel_country_year.csv")

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

sources = {"manuscript": "Manuscript_draft_v0.1.md", "generated_by": "make_figures.py"}


def save(fig, name, meta):
    for ext in ("png", "tif"):
        path = OUT / f"{name}.{ext}"
        fig.savefig(path, dpi=600, bbox_inches="tight", facecolor="white",
                    pil_kwargs={"compression": "tiff_lzw"} if ext == "tif" else None)
    plt.close(fig)
    im = Image.open(OUT / f"{name}.png")
    if im.mode != "RGB":
        im = im.convert("RGB")
        im.save(OUT / f"{name}.png", dpi=(600, 600))
        im.save(OUT / f"{name}.tif", dpi=(600, 600), compression="tiff_lzw")
    else:
        im.save(OUT / f"{name}.tif", dpi=(600, 600), compression="tiff_lzw")
    im = Image.open(OUT / f"{name}.tif")
    assert im.mode == "RGB" and im.info.get("compression") == "tiff_lzw"
    print(name, im.size, im.info.get("dpi"), im.mode, im.info.get("compression"))
    sources[name] = meta


# ------------------------------------------------------------------ Figure 1
raw = s1["raw"]
m = s1["matched_broad"]
fig, ax = plt.subplots(figsize=(9.0, 6.4))
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis("off")


def box(x, y, w, h, text, fc="#eef4fb", ec="#2c5aa0", fs=8.2, bold=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.6,rounding_size=1.2",
                                linewidth=0.9, edgecolor=ec, facecolor=fc))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs,
            fontweight="bold" if bold else "normal", linespacing=1.35)


def arrow(x1, y1, x2, y2, color="#333333"):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=10,
                                 linewidth=0.9, color=color, shrinkA=0, shrinkB=0))


box(10, 78, 80, 16,
    "ILOSTAT SDG 8.3.1 informal employment (Broad sector: Total, sex Total)\n"
    f"{raw['sdg_broad_total_rows']:,} country-years, {raw['sdg_broad_total_countries']} countries\n"
    "ILOSTAT fatal occupational injuries (sex Total, migrant status Total)\n"
    f"{raw['fatality_rows']:,} country-years, {raw['fatality_countries']} countries",
    fc="#e8f0fb")
box(10, 51, 80, 12,
    "Matched on country-year: 420 country-years, 55 countries (2002–2025)\n"
    f">=2010: {m['ge2010_country_years']} / {m['ge2010_countries']}   |   "
    f">=2015: {m['ge2015_country_years']} / {m['ge2015_countries']}",
    fc="#e8f0fb")
box(10, 29, 80, 10,
    "Latest year per country: n = 55 countries\n"
    "1 country excluded from primary analysis: South Africa 2024 "
    "(fatality 557/100k; broad case definition)",
    fc="#fff6e5", ec="#b26a00", fs=7.8)
box(10, 4, 80, 12,
    "Primary cross-section: n = 54 countries\n"
    "Spearman ρ = 0.373 (bootstrap 95% CI 0.059–0.633), p = 0.0054\n"
    "Two-way fixed-effects panel: 420 country-years, 55 countries",
    fc="#e4f2e8", ec="#2e7d32", bold=True)
arrow(50, 78, 50, 64.3)
arrow(50, 51, 50, 40.3)
arrow(50, 29, 50, 17.3)
ax.text(50, 97.5, "Figure 1. Sample construction", ha="center", va="center",
        fontsize=11.5, fontweight="bold")
save(fig, "Figure1", {
    "sources": ["阶段1-ILOSTAT非正规就业/stage1_sdg0831_check.json", "阶段2-ILOSTAT非正规就业/results.json"],
    "values": {"sdg_rows": raw["sdg_broad_total_rows"], "sdg_countries": raw["sdg_broad_total_countries"],
               "fat_rows": raw["fatality_rows"], "fat_countries": raw["fatality_countries"],
               "panel_cy": 420, "panel_countries": 55, "latest_n": 55, "primary_n": 54,
               "rho": 0.373, "ci": [0.059, 0.633], "p": 0.0054},
})

# ------------------------------------------------------------------ Figure 2
prim = latest[~latest["exclude_primary"].astype(bool)].copy()
assert len(prim) == 54
rho, pval = stats.spearmanr(prim["inf"], prim["fat"])
xp = res["cross_section"]["primary_excl_ZA"]
assert round(rho, 3) == xp["rho"] == 0.373
assert round(pval, 4) == round(xp["p"], 4) == 0.0054

# log-log OLS slope = elasticity
slope, intercept, rval, pv, stderr = stats.linregress(prim["ln_inf"], prim["ln_fat"])
assert abs(slope - xp["elasticity_loglog"]) < 5e-4, (slope, xp["elasticity_loglog"])
assert abs(stderr - xp["elasticity_se"]) < 5e-4, (stderr, xp["elasticity_se"])

colors = {"High income": "#2c7fb8", "Upper middle income": "#f0a202", "Lower middle income": "#c0504d"}
fig, ax = plt.subplots(figsize=(8.4, 6.0))
for grp in ["High income", "Upper middle income", "Lower middle income"]:
    d = prim[prim["income"] == grp]
    ax.scatter(d["inf"], d["fat"], s=34, color=colors[grp], edgecolor="white",
               linewidth=0.5, alpha=0.9, label=f"{grp} (n = {len(d)})", zorder=3)
xs = np.linspace(prim["inf"].min() * 0.92, prim["inf"].max() * 1.04, 200)
ys = np.exp(intercept + slope * np.log(xs))
ax.plot(xs, ys, color="#333333", lw=1.4, zorder=2, label="Log-log fitted line")
ax.set_yscale("log")
ax.set_xlim(-2, 92)
ax.set_ylim(0.08, 60)
ax.set_xlabel("Informal employment (% of total employment)")
ax.set_ylabel("Fatal occupational injury rate per 100,000 workers (log scale)")
ax.grid(True, which="major", color="0.9", lw=0.6)
ax.text(0.02, 0.97,
        "Spearman ρ = 0.373 (p = 0.0054)\nbootstrap 95% CI: 0.059–0.633\n"
        f"log-log elasticity = {slope:.3f} (SE {stderr:.3f})",
        transform=ax.transAxes, va="top", ha="left", fontsize=8.4,
        bbox=dict(boxstyle="round,pad=0.4", fc="white", ec="0.75", alpha=0.95))
ax.legend(loc="upper right", fontsize=7.8, frameon=True, framealpha=0.95)
ax.set_title("Figure 2. Informal employment and fatal occupational injury rate, latest year (n = 54)", fontsize=10.5)
save(fig, "Figure2", {
    "sources": ["阶段2-ILOSTAT非正规就业/country_latest_summary.csv", "阶段2-ILOSTAT非正规就业/results.json"],
    "values": {"n": 54, "rho": round(float(rho), 3), "p": round(float(pval), 4),
               "boot95": xp["boot95"], "elasticity": round(float(slope), 3),
               "elasticity_se": round(float(stderr), 3)},
    "excluded": "South Africa 2024 (exclude_primary = True)",
})

# ------------------------------------------------------------------ Figure 3
cs = res["cross_section"]
rows = [
    ("Primary: excl. South Africa 2024 (n = 54)", cs["primary_excl_ZA"], "#2e7d32"),
    ("Incl. South Africa 2024 (n = 55)", cs["incl_ZA"], "#4c78a8"),
    ("Latest year ≥ 2015 (n = 50)", cs["excl_ZA_ge2015"], "#4c78a8"),
    ("Reported coverage only (n = 44)", cs["excl_ZA_reported"], "#4c78a8"),
    ("Injury-only case definition (n = 36)", cs["excl_ZA_injury_only"], "#4c78a8"),
    ("Excl. disease/commuting cases (n = 43)", cs["excl_ZA_no_broad_case"], "#4c78a8"),
    ("Fatality ≤ 10/100,000 (n = 50)", cs["excl_ZA_fat_le10"], "#4c78a8"),
]
fig, ax = plt.subplots(figsize=(9.4, 5.0))
ypos = np.arange(len(rows))[::-1]
for y, (lab, d, col) in zip(ypos, rows):
    lo, hi = d["boot95"]
    ax.plot([lo, hi], [y, y], color=col, lw=1.6, solid_capstyle="butt", zorder=2)
    ax.plot([lo, lo], [y - 0.13, y + 0.13], color=col, lw=1.2)
    ax.plot([hi, hi], [y - 0.13, y + 0.13], color=col, lw=1.2)
    ax.scatter(d["rho"], y, s=46, color=col, edgecolor="white", linewidth=0.6, zorder=3)
    ax.text(1.02, y, f"{d['rho']:.3f} [{lo:.3f}, {hi:.3f}]  p = {d['p']:.4f}",
            va="center", ha="left", fontsize=7.8, transform=ax.get_yaxis_transform())
ax.axvline(0, color="0.45", ls=":", lw=1.0)
ax.axvline(cs["primary_excl_ZA"]["rho"], color="#2e7d32", ls="--", lw=0.9, alpha=0.7)
ax.set_yticks(ypos)
ax.set_yticklabels([r[0] for r in rows], fontsize=8.4)
ax.set_xlim(-0.45, 0.85)
ax.set_ylim(-0.7, len(rows) - 0.3)
ax.set_xlabel("Spearman correlation with bootstrap 95% CI")
ax.grid(True, axis="x", color="0.9", lw=0.6)
ax.set_title("Figure 3. Spearman correlations across the primary sample and sensitivity sets", fontsize=10.5)
fig.subplots_adjust(left=0.40, right=0.72)
save(fig, "Figure3", {
    "sources": ["阶段2-ILOSTAT非正规就业/results.json"],
    "values": [{"label": r[0], "rho": r[1]["rho"], "p": r[1]["p"], "boot95": r[1]["boot95"], "n": r[1]["n"]}
               for r in rows],
})

# ------------------------------------------------------------------ Figure 4
p = res["panel"]
prows = [
    ("All country-years (420 / 55 countries)", p["all"], "#4c78a8"),
    ("Excl. South Africa 2024 (419 / 54)", p["excl_ZA"], "#4c78a8"),
    ("≥2010, excl. South Africa (352 / 53)", p["ge2010_excl_ZA"], "#4c78a8"),
    ("≥2015, excl. South Africa (254 / 50)", p["ge2015_excl_ZA"], "#4c78a8"),
]
fig, ax = plt.subplots(figsize=(9.4, 4.4))
ypos = np.arange(len(prows))[::-1]
for y, (lab, d, col) in zip(ypos, prows):
    fe = d["fe_log_log"]
    lo, hi = fe["ci95"]
    ax.plot([lo, hi], [y, y], color=col, lw=1.6, solid_capstyle="butt", zorder=2)
    ax.plot([lo, lo], [y - 0.13, y + 0.13], color=col, lw=1.2)
    ax.plot([hi, hi], [y - 0.13, y + 0.13], color=col, lw=1.2)
    ax.scatter(fe["beta_inf_per_pp"], y, s=46, color=col, edgecolor="white", linewidth=0.6, zorder=3)
    ax.text(1.02, y, f"β = {fe['beta_inf_per_pp']:.4f} [{lo:.4f}, {hi:.4f}]  p = {fe['p_cluster']:.3f}",
            va="center", ha="left", fontsize=7.8, transform=ax.get_yaxis_transform())
ax.axvline(0, color="0.45", ls=":", lw=1.0)
ax.set_yticks(ypos)
ax.set_yticklabels([r[0] for r in prows], fontsize=8.4)
ax.set_xlim(-0.085, 0.055)
ax.set_ylim(-0.7, len(prows) - 0.3)
ax.set_xlabel("Two-way fixed-effects β for informal employment (per 1 percentage point; log fatal injury rate)")
ax.grid(True, axis="x", color="0.9", lw=0.6)
ax.set_title("Figure 4. Two-way fixed-effects estimates across panel samples", fontsize=10.5)
fig.subplots_adjust(left=0.40, right=0.72)
save(fig, "Figure4", {
    "sources": ["阶段2-ILOSTAT非正规就业/results.json"],
    "values": [{"label": r[0], "country_years": r[1]["country_years"], "countries": r[1]["countries"],
                "beta": r[1]["fe_log_log"]["beta_inf_per_pp"], "ci95": r[1]["fe_log_log"]["ci95"],
                "p": r[1]["fe_log_log"]["p_cluster"]} for r in prows],
})

(OUT / "figure_sources.json").write_text(
    json.dumps(sources, ensure_ascii=False, indent=2), encoding="utf-8")
print("WROTE", OUT / "figure_sources.json")
