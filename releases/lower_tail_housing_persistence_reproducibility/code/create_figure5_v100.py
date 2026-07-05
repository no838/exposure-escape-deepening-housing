#!/usr/bin/env python3
"""Recreate current package v108 Figure 5: early-warning operating boundaries.

Run from package root:
    python 04_code/create_figure5_v108.py

Inputs:
    05_source_data/figure_source_data_v108/Figure5A_excess_capture_curves_v108.csv
    05_source_data/figure_source_data_v108/Figure5B_C_operating_metrics_v108.csv
    05_source_data/figure_source_data_v108/Figure5D_score_decile_calibration_v108.csv
    05_source_data/figure_source_data_v108/Figure5E_integrated_alert_gain_v108.csv
    05_source_data/figure_source_data_v108/Figure5F_rank_stability_summary_v108.csv

Outputs:
    03_figures/main_figures_current package_v108/Figure_5_current package_early_warning_operating_boundaries_v108.{png,pdf,svg,tiff}
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "05_source_data" / "figure_source_data_v108"
OUT = ROOT / "03_figures" / "main_figures_current package_v108"
OUT.mkdir(parents=True, exist_ok=True)

excess = pd.read_csv(SRC / "Figure5A_excess_capture_curves_v108.csv")
op = pd.read_csv(SRC / "Figure5B_C_operating_metrics_v108.csv")
cal = pd.read_csv(SRC / "Figure5D_score_decile_calibration_v108.csv")
gain = pd.read_csv(SRC / "Figure5E_integrated_alert_gain_v108.csv")
stab_summary = pd.read_csv(SRC / "Figure5F_rank_stability_summary_v108.csv")

COL = {"text":"#2F3640","muted":"#606772","axis":"#D4D6D8","grid":"#EBECE9","teal":"#5E8F8C","teal_dark":"#456F6C","blue":"#6F7F96","ochre":"#C7A86B"}
label_order = ["Pathway score","Past persistence","Markov retention","Exposure-only"]
label_colors = {"Pathway score":COL["teal_dark"],"Past persistence":COL["teal"],"Markov retention":COL["blue"],"Exposure-only":COL["ochre"]}
mpl.rcParams.update({"font.family":"DejaVu Sans","font.size":8.3,"axes.titlesize":10.0,"axes.labelsize":8.5,"xtick.labelsize":7.0,"ytick.labelsize":7.0,"legend.fontsize":6.2,"axes.edgecolor":COL["axis"],"axes.linewidth":0.65,"xtick.color":"#5E6570","ytick.color":"#5E6570","axes.labelcolor":"#5E6570","text.color":COL["text"],"pdf.fonttype":42,"ps.fonttype":42,"svg.fonttype":"none"})

def clean(ax,xgrid=True,ygrid=True):
    for side in ["top","right"]:
        ax.spines[side].set_visible(False)
    ax.spines["left"].set_color(COL["axis"]); ax.spines["bottom"].set_color(COL["axis"])
    if xgrid: ax.grid(True,axis="x",color=COL["grid"],lw=0.55,alpha=0.9)
    if ygrid: ax.grid(True,axis="y",color=COL["grid"],lw=0.55,alpha=0.9)
    ax.set_axisbelow(True)
def panel(ax, lab, title, x=-0.08, y=1.07):
    ax.text(x,y,lab,transform=ax.transAxes,fontsize=15,fontweight="bold",ha="left",va="top",bbox=dict(facecolor="white",edgecolor="none",pad=0.16),zorder=100)
    ax.text(x+0.07,y,title,transform=ax.transAxes,fontsize=10,fontweight="bold",ha="left",va="top",bbox=dict(facecolor="white",edgecolor="none",pad=0.14),zorder=100)

fig = plt.figure(figsize=(15.0,9.6),facecolor="white")
gs = GridSpec(2,3,figure=fig,width_ratios=[1.08,1.08,1.08],height_ratios=[1,1],wspace=0.36,hspace=0.46,top=0.92,bottom=0.10,left=0.065,right=0.98)

ax=fig.add_subplot(gs[0,0]); panel(ax,"A","Alert-budget excess-capture frontier",x=-0.12)
for lab in label_order:
    sub=excess[excess["label"]==lab].sort_values("budget"); color=label_colors[lab]
    ax.fill_between(sub["budget"],sub["lo"],sub["hi"],color=color,alpha=0.12,linewidth=0)
    ax.plot(sub["budget"],sub["excess_capture"],color=color,lw=1.6,label=lab)
ax.set_xlabel("Alert budget"); ax.set_ylabel("Excess target capture"); ax.set_xlim(0,0.30); ax.set_ylim(0,excess.loc[excess["budget"]<=0.30,"hi"].max()*1.08); clean(ax); ax.legend(frameon=False,fontsize=6.0,loc="upper left")

ax=fig.add_subplot(gs[0,1]); panel(ax,"B","Precision–capture operating frontier",x=-0.12)
for lab in label_order:
    sub=op[op["label"]==lab].sort_values("budget"); color=label_colors[lab]; sizes=28+220*(sub["budget"]/sub["budget"].max())
    ax.plot(sub["target_capture"],sub["precision"],color=color,lw=1.0,alpha=0.55)
    ax.scatter(sub["target_capture"],sub["precision"],s=sizes,color=color,edgecolor="white",lw=0.5,zorder=3,label=lab)
ax.set_xlabel("Target capture"); ax.set_ylabel("Precision"); ax.set_xlim(0,op["target_capture"].max()*1.12); ax.set_ylim(max(0,op["precision"].min()*0.75),op["precision"].max()*1.10); clean(ax); ax.text(0.98,0.05,"point area ∝ alert budget",transform=ax.transAxes,ha="right",va="bottom",fontsize=6.2,bbox=dict(facecolor="white",edgecolor="none",alpha=0.85,pad=0.1))

ax=fig.add_subplot(gs[0,2]); panel(ax,"C","Missed-risk trade-off",x=-0.12)
for lab in label_order:
    sub=op[op["label"]==lab].sort_values("budget"); missed=1-sub["target_capture"]
    ax.plot(sub["budget"],missed,color=label_colors[lab],lw=1.5,label=lab); ax.scatter(sub["budget"],missed,s=26,color=label_colors[lab],edgecolor="white",lw=0.5)
ax.set_xlabel("Alert budget"); ax.set_ylabel("Residual target-risk share"); ax.set_xlim(0.04,0.31); ax.set_ylim(0.45,1.0); clean(ax); ax.legend(frameon=False,fontsize=6.0,loc="upper right")

ax=fig.add_subplot(gs[1,0]); panel(ax,"D","Score-decile calibration",x=-0.12)
for lab in label_order:
    sub=cal[cal["label"]==lab].sort_values("decile"); color=label_colors[lab]
    ax.fill_between(sub["decile"],sub["ci_low"],sub["ci_high"],color=color,alpha=0.13,linewidth=0)
    ax.plot(sub["decile"],sub["future_repeat_risk"],color=color,lw=1.4,label=lab)
    ax.scatter(sub["decile"],sub["future_repeat_risk"],s=20,color=color,edgecolor="white",lw=0.4)
ax.set_xlabel("Score decile"); ax.set_ylabel("Observed future repeat risk"); ax.set_xticks(range(1,11)); clean(ax)

ax=fig.add_subplot(gs[1,1]); panel(ax,"E","Integrated alert gain",x=-0.12)
gg=gain.copy(); gg["label"]=pd.Categorical(gg["label"],categories=label_order,ordered=True); gg=gg.sort_values("label"); y=np.arange(len(gg))
for yi,(_,r) in zip(y,gg.iterrows()):
    color=label_colors[r["label"]]; ax.plot([r["ci_low"],r["ci_high"]],[yi,yi],color=color,lw=1.8); ax.scatter([r["integrated_alert_gain"]],[yi],s=48,color=color,edgecolor="white",lw=0.5,zorder=3); ax.text(r["ci_high"]+0.006,yi,f"{r['integrated_alert_gain']:.3f}",va="center",fontsize=6.4)
ax.set_yticks(y,gg["label"]); ax.invert_yaxis(); ax.set_xlabel("Integrated alert gain"); ax.set_xlim(0,gg["ci_high"].max()*1.25); clean(ax,xgrid=True,ygrid=False)

ax=fig.add_subplot(gs[1,2]); panel(ax,"F","Rank stability across windows and markets",x=-0.12)
stab_summary["label"]=pd.Categorical(stab_summary["label"],categories=label_order,ordered=True); stab_summary=stab_summary.sort_values("label"); y=np.arange(len(stab_summary))
ax.hlines(y,0,stab_summary["top2_share"],color=COL["axis"],lw=1.2)
for yi,(_,r) in zip(y,stab_summary.iterrows()):
    color=label_colors[r["label"]]; size=55+240*(4-r["mean_rank"])/3
    ax.scatter(r["top2_share"],yi,s=size,color=color,edgecolor="white",lw=0.5,zorder=3)
    ax.text(r["top2_share"]+0.035,yi,f"mean rank={r['mean_rank']:.1f}",va="center",fontsize=6.3)
ax.set_yticks(y,stab_summary["label"]); ax.invert_yaxis(); ax.set_xlabel("Share of tests ranked 1st or 2nd"); ax.set_xlim(0,1.08); clean(ax,xgrid=True,ygrid=False); ax.text(0.98,0.05,"point area ∝ rank quality",transform=ax.transAxes,ha="right",va="bottom",fontsize=6.2,bbox=dict(facecolor="white",edgecolor="none",alpha=0.85,pad=0.1))

fig.suptitle("Figure 5 | Early-warning operating boundaries",fontsize=12.5,fontweight="bold",y=0.985)
fig.text(0.5,0.025,"Panels A–C define budget-dependent operating frontiers; panels D–F test calibration, integrated gain and cross-window rank stability.",ha="center",va="bottom",fontsize=8.2,color=COL["muted"])
stem="Figure_5_current package_early_warning_operating_boundaries_v108"
for ext in ["png","pdf","svg"]:
    fig.savefig(OUT / f"{stem}.{ext}",dpi=420,bbox_inches="tight",facecolor="white",pad_inches=0.03)
fig.savefig(OUT / f"{stem}.tiff",dpi=600,bbox_inches="tight",facecolor="white",pad_inches=0.03,pil_kwargs={"compression":"tiff_lzw"})
plt.close(fig)
