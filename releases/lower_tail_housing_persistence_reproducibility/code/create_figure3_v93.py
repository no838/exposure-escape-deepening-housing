#!/usr/bin/env python3
"""Recreate current package v93 Figure 3 from supplied source tables.

Run from the package root:
    python 04_code/create_figure3_v93.py

Inputs:
    05_source_data/figure_source_data_v58/Figure2_city_transaction_validation_v58.csv
    05_source_data/figure_source_data_v58/Figure2_concordance_with_wilson_ci_v58.csv
    05_source_data/figure_source_data_v89/Fig_S5_panelC_city_prevalence_field.csv

Outputs:
    03_figures/main_figures_current package_v93/Figure_3_current package_transaction_validation_v93.{png,pdf,svg,tiff}
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.axes_grid1.inset_locator import inset_axes

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "05_source_data"
OUTDIR = ROOT / "03_figures" / "main_figures_current package_v93"
OUTDIR.mkdir(parents=True, exist_ok=True)

city_tx = pd.read_csv(SOURCE / "figure_source_data_v58" / "Figure2_city_transaction_validation_v58.csv")
city_tx = city_tx[city_tx["city"].notna()].copy()
city_tx["city_en"] = city_tx.get("city_en", city_tx["city"]).fillna(city_tx["city"])
conc = pd.read_csv(SOURCE / "figure_source_data_v58" / "Figure2_concordance_with_wilson_ci_v58.csv")
cityfield = pd.read_csv(SOURCE / "figure_source_data_v89" / "Fig_S5_panelC_city_prevalence_field.csv")
city_name_map = {"北京":"Beijing","上海":"Shanghai","南京":"Nanjing","常州":"Changzhou","徐州":"Xuzhou","无锡":"Wuxi"}
cityfield["city_en"] = cityfield["city"].map(city_name_map).fillna(cityfield["city"])

COL = {
    "text": "#2F3640", "muted": "#606772", "axis": "#D4D6D8", "grid": "#EBECE9",
    "teal": "#5E8F8C", "blue": "#6F7F96", "blue_light": "#D6DDE4",
    "ochre": "#C7A86B", "grey": "#B8B4AE"
}
CITY_COL = ["#7E9B8A", "#8FA7B4", "#A9847A", "#B7AEC6", "#C7A86B", "#97A4B1"]
mpl.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 8.3, "axes.titlesize": 10.0,
    "axes.labelsize": 8.5, "xtick.labelsize": 7.0, "ytick.labelsize": 7.0,
    "legend.fontsize": 6.2, "axes.edgecolor": COL["axis"], "axes.linewidth": 0.65,
    "xtick.color": "#5E6570", "ytick.color": "#5E6570", "axes.labelcolor": "#5E6570",
    "text.color": COL["text"], "savefig.dpi": 420, "pdf.fonttype": 42, "ps.fonttype": 42,
    "svg.fonttype": "none",
})
def clean(ax, xgrid=True, ygrid=True):
    for side in ["top", "right"]:
        ax.spines[side].set_visible(False)
    ax.spines["left"].set_color(COL["axis"])
    ax.spines["bottom"].set_color(COL["axis"])
    if xgrid: ax.grid(True, axis="x", color=COL["grid"], lw=0.55, alpha=0.9)
    if ygrid: ax.grid(True, axis="y", color=COL["grid"], lw=0.55, alpha=0.9)
    ax.set_axisbelow(True)
def panel(ax, lab, title, x=-0.075, y=1.07):
    ax.text(x, y, lab, transform=ax.transAxes, fontsize=15, fontweight="bold",
            ha="left", va="top", bbox=dict(facecolor="white", edgecolor="none", pad=0.18), zorder=100)
    ax.text(x + 0.07, y, title, transform=ax.transAxes, fontsize=10, fontweight="bold",
            ha="left", va="top", bbox=dict(facecolor="white", edgecolor="none", pad=0.14), zorder=100)

fig = plt.figure(figsize=(15.0, 10.0), facecolor="white")
fig.text(0.5, 0.992, "Completed-transaction validation gate", ha="center", va="top",
         fontsize=9.2, color=COL["muted"], bbox=dict(facecolor="white", edgecolor="none", pad=0.25))
gs = fig.add_gridspec(2, 3, width_ratios=[1.05, 1.08, 1.12], height_ratios=[1.0, 1.0],
                      wspace=0.38, hspace=0.43, top=0.93)
axA, axB, axC = fig.add_subplot(gs[0,0]), fig.add_subplot(gs[0,1]), fig.add_subplot(gs[0,2])
axD, axE, axF = fig.add_subplot(gs[1,0]), fig.add_subplot(gs[1,1]), fig.add_subplot(gs[1,2])

panel(axA, "A", "Transaction-rank ladder", x=-0.10)
x = np.arange(3)
for i, (_, r) in enumerate(city_tx.iterrows()):
    vals = [r[c] for c in ["persistent_bottom_mean_tx_rank_2018_2022",
                           "transient_bottom_mean_tx_rank_2018_2022",
                           "never_bottom_mean_tx_rank_2018_2022"]]
    axA.plot(x, vals, marker="o", lw=1.55, color=CITY_COL[i % len(CITY_COL)], alpha=0.92, label=r["city_en"])
axA.set_xticks(x, ["Persistent", "Transient", "Never"])
axA.set_ylabel("Mean transaction rank")
axA.set_xlim(-0.1, 2.15)
clean(axA, xgrid=False, ygrid=True)
axA.legend(frameon=False, ncol=2, fontsize=5.6, loc="upper left")

panel(axB, "B", "City-level rank gap", x=-0.10)
s = city_tx.sort_values("never_minus_persistent_rank_gap").reset_index(drop=True)
y = np.arange(len(s))
sizes = 65 + 260 * (s["matched_2018_2022"] / s["matched_2018_2022"].max())
axB.axvline(s["never_minus_persistent_rank_gap"].median(), color=COL["axis"], lw=1.0, ls=":", zorder=1)
axB.scatter(s["never_minus_persistent_rank_gap"], y, s=sizes, color=COL["teal"], edgecolor="white", lw=0.7, zorder=3)
axB.set_yticks(y, s["city_en"])
axB.set_xlim(s["never_minus_persistent_rank_gap"].min() - 0.004, s["never_minus_persistent_rank_gap"].max() + 0.004)
axB.set_xlabel("Transaction-rank gap: never − persistent")
clean(axB, xgrid=True, ygrid=False)
axB.text(0.98, 0.05, "point area ∝\nmatched support", transform=axB.transAxes, ha="right", va="bottom", fontsize=5.8,
         bbox=dict(facecolor="white", edgecolor="none", pad=0.05), zorder=6)
badge = inset_axes(axB, width="47%", height="30%", loc="upper left", borderpad=1.0)
badge.set_facecolor((1,1,1,0.92))
for side in ["top","right","left","bottom"]:
    badge.spines[side].set_color(COL["axis"]); badge.spines[side].set_linewidth(0.45)
badge.set_xlim(0.90, 1.005); badge.set_ylim(-0.2, 1.2); badge.set_xticks([]); badge.set_yticks([])
badge.set_title("Matched-pair direction", fontsize=6.2, pad=2)
for ypos, (_, r) in zip([0.78, 0.32], conc.iterrows()):
    badge.plot([r["ci_low"], r["ci_high"]], [ypos, ypos], color=COL["blue"], lw=1.3, zorder=1)
    badge.scatter([r["rate"]], [ypos], s=32, color=COL["teal"], edgecolor="white", lw=0.5, zorder=3)
    badge.text(0.902, ypos, f"{int(r['concordant'])}/{int(r['total'])}", va="center", fontsize=5.5,
               bbox=dict(facecolor="white", edgecolor="none", pad=0.01), zorder=5)
badge.text(0.902, 0.04, "Wilson 95% CI", fontsize=5.1, color=COL["muted"], va="bottom")

panel(axC, "C", "Validation cities in listing-support field", x=-0.10)
axC.scatter(cityfield["n_communities"], cityfield["persistent3_share"], s=22, color=COL["grey"], alpha=0.34, edgecolor="none", label="Listing-support cities")
vf = cityfield[cityfield["city_en"].isin(list(city_name_map.values()))].copy()
axC.scatter(vf["n_communities"], vf["persistent3_share"], s=62, color=COL["teal"], edgecolor="white", lw=0.7, label="Transaction-validation cities", zorder=3)
for _, r in vf[vf["city_en"].isin(["Beijing", "Shanghai", "Nanjing"])].iterrows():
    dy = {"Beijing":0.003, "Shanghai":-0.004, "Nanjing":0.002}.get(r["city_en"], 0.002)
    axC.text(r["n_communities"]*1.05, r["persistent3_share"]+dy, r["city_en"], fontsize=6.0,
             bbox=dict(facecolor="white", edgecolor="none", pad=0.02), zorder=5)
axC.set_xscale("log")
axC.set_xlabel("Listing-support communities, 2018–2022")
axC.set_ylabel("Persistent 3+ share")
axC.set_ylim(-0.005, max(0.07, cityfield["persistent3_share"].quantile(0.98)*1.2))
clean(axC, xgrid=True, ygrid=True)
axC.legend(frameon=False, fontsize=5.6, loc="upper left")

panel(axD, "D", "Matched support by state", x=-0.10)
support_cols = [("persistent_bottom_matched_2018_2022", "Persistent", COL["ochre"], "o"),
                ("transient_bottom_matched_2018_2022", "Transient", COL["blue_light"], "s"),
                ("never_bottom_matched_2018_2022", "Never", COL["teal"], "D")]
ss = city_tx.sort_values("matched_2018_2022").reset_index(drop=True)
y = np.arange(len(ss))
for yi, (_, r) in zip(y, ss.iterrows()):
    vals = [r[col] for col, _, _, _ in support_cols]
    axD.plot([min(vals), max(vals)], [yi, yi], color=COL["axis"], lw=1.0, alpha=0.45, zorder=1)
for col, lab, color, marker in support_cols:
    axD.scatter(ss[col], y, s=42, color=color, marker=marker, edgecolor="white", lw=0.5, label=lab, zorder=3)
axD.set_xscale("log"); axD.set_yticks(y, ss["city_en"]); axD.set_xlabel("Matched transaction communities (log scale)")
clean(axD, xgrid=True, ygrid=False); axD.legend(frameon=False, fontsize=5.8, loc="lower right")

panel(axE, "E", "Support versus effect size", x=-0.10)
ef = city_tx.sort_values("matched_2018_2022").copy()
sizes = 95 + 420 * (ef["persistent_bottom_matched_2018_2022"] / ef["persistent_bottom_matched_2018_2022"].max())
axE.scatter(ef["matched_2018_2022"], ef["never_minus_persistent_rank_gap"], s=sizes, color=COL["teal"], alpha=0.84, edgecolor="white", lw=0.7, zorder=3)
for _, r in ef.iterrows():
    if r["city_en"] in {"Shanghai", "Xuzhou", "Changzhou"}:
        dy = {"Xuzhou":0.0012, "Shanghai":-0.0015}.get(r["city_en"], 0.0007)
        axE.text(r["matched_2018_2022"]*1.045, r["never_minus_persistent_rank_gap"]+dy, r["city_en"], fontsize=6.0,
                 bbox=dict(facecolor="white", edgecolor="none", pad=0.03), zorder=6)
axE.set_xscale("log")
axE.set_xlim(ef["matched_2018_2022"].min()*0.72, ef["matched_2018_2022"].max()*1.52)
axE.set_ylim(ef["never_minus_persistent_rank_gap"].min()-0.006, ef["never_minus_persistent_rank_gap"].max()+0.007)
axE.set_xlabel("Matched communities, 2018–2022 (log scale)")
axE.set_ylabel("Rank gap: never − persistent")
clean(axE, xgrid=True, ygrid=True)
axE.text(0.98, 0.06, "point area ∝ persistent matched support", transform=axE.transAxes, ha="right", va="bottom", fontsize=6.0,
         bbox=dict(facecolor="white", edgecolor="none", pad=0.05), zorder=5)

panel(axF, "F", "Validation coverage profile", x=-0.10)
ff = city_tx.sort_values("match_rate_2018_2022").reset_index(drop=True)
y = np.arange(len(ff))
axF.hlines(y, ff["match_rate_2018_2022"], ff["match_rate_any"], color=COL["axis"], lw=1.7)
axF.scatter(ff["match_rate_2018_2022"], y, s=36, color=COL["ochre"], edgecolor="white", lw=0.5, label="2018–2022")
axF.scatter(ff["match_rate_any"], y, s=36, color=COL["teal"], edgecolor="white", lw=0.5, label="Any match")
axF.set_yticks(y, ff["city_en"]); axF.set_xlim(0.75, 1.02); axF.set_xlabel("Match rate")
clean(axF, xgrid=True, ygrid=False); axF.legend(frameon=False, fontsize=5.8, loc="lower right")

stem = "Figure_3_current package_transaction_validation_v93"
for ext in ["png", "pdf", "svg", "tiff"]:
    out = OUTDIR / f"{stem}.{ext}"
    if ext == "tiff":
        fig.savefig(out, dpi=600, bbox_inches="tight", pad_inches=0.03, facecolor="white",
                    pil_kwargs={"compression": "tiff_lzw"})
    else:
        fig.savefig(out, dpi=420, bbox_inches="tight", pad_inches=0.03, facecolor="white")
plt.close(fig)
