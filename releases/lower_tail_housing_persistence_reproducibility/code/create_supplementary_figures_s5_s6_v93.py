#!/usr/bin/env python3
"""Recreate current package v93 Supplementary Figures S5 and S6 from supplied source tables.

Run from the package root:
    python 04_code/create_supplementary_figures_s5_s6_v93.py

Inputs are supplied in:
    05_source_data/figure_source_data_v89/
    05_source_data/figure_source_data_v93/

Outputs:
    03_figures/SI_appendix_figures_current package_v93/Fig_S5_current package_large_scale_listing_support_v93.*
    03_figures/SI_appendix_figures_current package_v93/Fig_S6_current package_robustness_null_diagnostics_v93.*
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
SRC89 = ROOT / "05_source_data" / "figure_source_data_v89"
OUTDIR = ROOT / "03_figures" / "SI_appendix_figures_current package_v93"
OUTDIR.mkdir(parents=True, exist_ok=True)

city_counts = pd.read_csv(SRC89 / "Fig_S5_panelA_city_coverage_rank.csv")
year_counts = pd.read_csv(SRC89 / "Fig_S5_panelB_yearly_active_communities.csv")
citystat = pd.read_csv(SRC89 / "Fig_S5_panelC_city_prevalence_field.csv")
conv_sum = pd.read_csv(SRC89 / "Fig_S5_panelD_convergence_curve.csv")
forest = pd.read_csv(SRC89 / "Fig_S5_panelE_holdout_stability_forest.csv")
null2 = pd.read_csv(SRC89 / "Fig_S5_panelF_null_diagnostics.csv")

city_en = {"上海":"Shanghai", "北京":"Beijing"}
slate="#556270"; teal="#6f9d9a"; dark_teal="#3f6f6b"; beige="#d6cec2"; light_blue="#b9c6cf"; accent="#b0826b"; grid="#d9d9d9"; text="#2f3b4c"; gray="#9aa5ad"
mpl.rcParams.update({"font.size":9, "axes.titlesize":10, "axes.labelsize":9, "xtick.labelsize":8, "ytick.labelsize":8, "font.family":"DejaVu Sans", "axes.edgecolor":"#b8b8b8", "text.color":text, "axes.labelcolor":text, "xtick.color":text, "ytick.color":text})

# S5 A-D
fig = plt.figure(figsize=(13.5,8.0), facecolor="white")
gs = fig.add_gridspec(2,2,hspace=0.38,wspace=0.30)
ax=fig.add_subplot(gs[0,0]); ax.plot(city_counts["rank"], city_counts["n_communities_all_years"], color=dark_teal, lw=2); ax.fill_between(city_counts["rank"], city_counts["n_communities_all_years"], color=teal, alpha=0.18); ax.set_yscale("log"); ax.set_xlabel("City rank in raw listing-support source"); ax.set_ylabel("Unique communities (log scale)"); ax.set_title("A  National raw listing-support coverage", loc="left"); ax.grid(axis="y", color=grid, lw=0.6)
for city in ["上海","北京"]:
    rr=city_counts[city_counts["city"]==city]
    if len(rr):
        rr=rr.iloc[0]; ax.text(rr["rank"]+1.3, rr["n_communities_all_years"]*(1.18 if city=="上海" else 1.02), city_en[city], fontsize=8)
ax.text(0.98,0.06,f"122 cities; {city_counts['n_communities_all_years'].sum():,} community identifiers", transform=ax.transAxes, ha="right", va="bottom", fontsize=8)

ax=fig.add_subplot(gs[0,1]); ax.plot(year_counts["year"], year_counts["active_communities"], color=dark_teal, lw=2); ax.fill_between(year_counts["year"], year_counts["active_communities"], color=light_blue, alpha=0.35); ax.axvspan(2018,2022,color=beige,alpha=0.5); ax.set_xticks([2005,2010,2015,2018,2020,2022]); ax.set_xticklabels(["2005","2010","2015","2018","2020","2022"]); ax.set_xlabel("Listing year"); ax.set_ylabel("Active communities"); ax.set_title("B  Temporal depth of the China listing panel", loc="left"); ax.grid(axis="y",color=grid,lw=0.6)
ax=fig.add_subplot(gs[1,0])
for _,r in citystat.iterrows(): ax.plot([r["n_communities"],r["n_communities"]],[r["persistent3_share"],r["ever_lower_share"]], color=grid, lw=0.7)
ax.scatter(citystat["n_communities"], citystat["ever_lower_share"], s=22, facecolors="white", edgecolors=slate, linewidths=0.8, label="Ever lower-tail share"); ax.scatter(citystat["n_communities"], citystat["persistent3_share"], s=28, color=teal, alpha=0.85, label="Persistent 3+ share")
for city in ["北京","上海"]:
    rr=citystat[citystat["city"]==city]
    if len(rr):
        rr=rr.iloc[0]; ax.text(rr["n_communities"]*1.03, rr["persistent3_share"], city_en[city], fontsize=8)
ax.set_xscale("log"); ax.set_xlabel("Listing-support communities, 2018–2022 (log scale)"); ax.set_ylabel("Share of communities"); ax.set_title("C  City-scale prevalence field", loc="left"); ax.legend(frameon=False, fontsize=8); ax.grid(axis="y",color=grid,lw=0.6)
ax=fig.add_subplot(gs[1,1]); ax.fill_between(conv_sum["cum_n_med"], conv_sum["share_p10"], conv_sum["share_p90"], color=light_blue, alpha=0.5, label="Random city-order 10–90% band"); ax.plot(conv_sum["cum_n_med"], conv_sum["share_p50"], color=dark_teal, lw=2, label="Random city-order median"); final_share=citystat["persistent3_count"].sum()/citystat["n_communities"].sum(); ax.axhline(final_share,color=accent,lw=1.4,ls="--",label="National persistent 3+ share"); ax.set_xlabel("Cumulative communities included"); ax.set_ylabel("Persistent 3+ share"); ax.set_title("D  Convergence of the national persistence estimate", loc="left"); ax.legend(frameon=False,fontsize=8); ax.grid(color=grid,lw=0.6)
fig.suptitle("Supplementary Figure S5 | Large-scale listing support and discovery-window context", fontsize=12, fontweight="bold")
for ext in ["png","pdf","svg","tiff"]:
    fig.savefig(OUTDIR / f"Fig_S5_current package_large_scale_listing_support_v93.{ext}", bbox_inches="tight", dpi=300)
plt.close(fig)

# S6 A-B
fig = plt.figure(figsize=(13.5,4.8), facecolor="white")
gs = fig.add_gridspec(1,2,wspace=0.34)
ax=fig.add_subplot(gs[0,0])
label_map={"Pooled bootstrap":"pooled","Leave out IRL_PPR":"LOMO IRL","Leave out SGP_HDB":"LOMO SGP","Leave out 2018-2022":"LOWO 2018–22","Leave out 2021-2025":"LOWO 2021–25"}
rows=[]
for prefix, group in [("NE","Non-escape contrast"),("DD","Deepening contrast")]:
    sub=forest[forest["group"]==group].copy(); ordered=pd.concat([sub[sub["rowtype"]=="pooled"], sub[sub["rowtype"]=="holdout"]])
    for _,r in ordered.iterrows(): rows.append((prefix,label_map.get(r["label"],r["label"]),r["estimate"],r["coef_p025"],r["coef_p975"],r["rowtype"]))
ys=[]; labels=[]
for idx,row in enumerate(rows):
    ys.append(len(rows)-1-idx-(1 if idx>=5 else 0)); labels.append(f"{row[0]} {row[1]}")
for y,(prefix,lbl,est,lo,hi,rowtype) in zip(ys, rows):
    color=dark_teal if rowtype=="pooled" else teal
    if pd.notna(lo) and pd.notna(hi): ax.plot([lo,hi],[y,y], color=color, lw=1.8)
    ax.scatter([est],[y], color=color, s=28 if rowtype=="pooled" else 22, zorder=3)
ax.axvline(0,color=grid,lw=1); ax.set_yticks(ys,labels); ax.set_xlabel("Interaction coefficient"); ax.set_title("A  Holdout stability of pathway-hardening contrasts", loc="left"); ax.grid(axis="x",color=grid,lw=0.6)
ax=fig.add_subplot(gs[0,1])
nmap={"Shuffle intensity":"shuffle","Permute vulnerability":"vulnerability","Permute outcome":"outcome"}
rows=[]
for prefix, group in [("NE","Non-escape contrast"),("DD","Deepening contrast")]:
    for _,r in null2[null2["group"]==group].iterrows(): rows.append((prefix,nmap.get(r["null_label"],r["null_label"]),r["null_p025"],r["null_p50"],r["null_p975"],r["observed_coef_interaction"],r["empirical_pvalue"]))
ys=[]; labels=[]
for idx,row in enumerate(rows):
    ys.append(len(rows)-1-idx-(1 if idx>=3 else 0)); labels.append(f"{row[0]} {row[1]}")
for y,(prefix,lbl,lo,med,hi,obs,pv) in zip(ys, rows):
    ax.plot([lo,hi],[y,y], color=gray, lw=5, solid_capstyle="butt", alpha=0.8); ax.scatter([med],[y], marker="s", s=28, color=gray); ax.scatter([obs],[y], marker="D", s=30, color=accent); ax.text(hi+0.003, y, f"p={pv:.3f}", va="center", ha="left", fontsize=7)
ax.axvline(0,color=grid,lw=1); ax.set_yticks(ys,labels); ax.set_xlabel("Interaction coefficient"); ax.set_title("B  Null diagnostics against resampled baselines", loc="left"); ax.grid(axis="x",color=grid,lw=0.6)
fig.suptitle("Supplementary Figure S6 | Robustness and null diagnostics", fontsize=12, fontweight="bold")
for ext in ["png","pdf","svg","tiff"]:
    fig.savefig(OUTDIR / f"Fig_S6_current package_robustness_null_diagnostics_v93.{ext}", bbox_inches="tight", dpi=300)
plt.close(fig)
