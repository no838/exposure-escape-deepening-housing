#!/usr/bin/env python3
"""Recreate current package v108 Figure 2: empirical hardening law and robustness.

Run from package root:
    python 04_code/create_figure2_v108.py

Inputs:
    05_source_data/figure_source_data_v108/Figure2A_gate_pathway_prevalence_matrix_v108.csv
    05_source_data/figure_source_data_v108/Figure2B_gate_conditioned_persistence_probability_v108.csv
    05_source_data/figure_source_data_v108/Figure2C_longest_streak_distribution_v108.csv
    05_source_data/figure_source_data_v108/Figure2D_holdout_stability_v108.csv
    05_source_data/figure_source_data_v108/Figure2E_null_diagnostics_v108.csv
    05_source_data/figure_source_data_v108/Figure2F_temporal_prediction_gain_v108.csv

Outputs:
    03_figures/main_figures_current package_v108/Figure_2_current package_empirical_hardening_law_robustness_v108.{png,pdf,svg,tiff}
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from matplotlib.patches import Patch

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "05_source_data" / "figure_source_data_v108"
OUT = ROOT / "03_figures" / "main_figures_current package_v108"
OUT.mkdir(parents=True, exist_ok=True)

gate_matrix = pd.read_csv(SRC / "Figure2A_gate_pathway_prevalence_matrix_v108.csv")
gate_prob = pd.read_csv(SRC / "Figure2B_gate_conditioned_persistence_probability_v108.csv")
streak = pd.read_csv(SRC / "Figure2C_longest_streak_distribution_v108.csv")
holdout = pd.read_csv(SRC / "Figure2D_holdout_stability_v108.csv")
null = pd.read_csv(SRC / "Figure2E_null_diagnostics_v108.csv")
bench = pd.read_csv(SRC / "Figure2F_temporal_prediction_gain_v108.csv")

order = ["One-shot escape","Short repeat non-persistent","Fragmented persistent","Continuous persistent"]
palette = {"One-shot escape":"#D8CEC2","Short repeat non-persistent":"#B9C6CF","Fragmented persistent":"#8FA7A0","Continuous persistent":"#5E8F8C"}
teal="#5E8F8C"; teal_dark="#456F6C"; grey="#9AA5AD"; light_grey="#E8E8E4"; axis="#CFCFCF"; text="#2F3640"; muted="#606772"; mauve="#A9847A"; purple="#8B88A6"
mpl.rcParams.update({"font.family":"DejaVu Sans","font.size":8.3,"axes.titlesize":10.0,"axes.labelsize":8.5,"xtick.labelsize":7.0,"ytick.labelsize":7.0,"legend.fontsize":6.2,"axes.edgecolor":axis,"axes.linewidth":0.7,"xtick.color":text,"ytick.color":text,"axes.labelcolor":text,"text.color":text,"pdf.fonttype":42,"ps.fonttype":42,"svg.fonttype":"none"})

def panel_label(ax, lab, title, x=-0.10, y=1.08):
    ax.text(x,y,lab,transform=ax.transAxes,fontsize=14,fontweight="bold",va="top",ha="left",
            bbox=dict(facecolor="white",edgecolor="none",pad=0.1),zorder=50)
    ax.text(x+0.075,y,title,transform=ax.transAxes,fontsize=10,fontweight="bold",va="top",ha="left",
            bbox=dict(facecolor="white",edgecolor="none",pad=0.1),zorder=50)
def clean(ax,xgrid=True,ygrid=True):
    for side in ["top","right"]: ax.spines[side].set_visible(False)
    ax.spines["left"].set_color(axis); ax.spines["bottom"].set_color(axis)
    if xgrid: ax.grid(True,axis="x",color=light_grey,lw=0.6,alpha=0.9)
    if ygrid: ax.grid(True,axis="y",color=light_grey,lw=0.6,alpha=0.9)
    ax.set_axisbelow(True)

fig=plt.figure(figsize=(15,9.4),facecolor="white")
gs=GridSpec(2,3,figure=fig,width_ratios=[1.06,1.08,1.08],height_ratios=[1,1],wspace=0.36,hspace=0.47,top=0.92,bottom=0.10,left=0.065,right=0.98)

ax=fig.add_subplot(gs[0,0]); panel_label(ax,"A","Gate × pathway prevalence matrix",x=-0.12)
xlabels=order; ylabels=["Immediate repeat","Any repeat","Re-entry after gap"]
for yi,gate in enumerate(ylabels):
    for xi,cls in enumerate(xlabels):
        r=gate_matrix[(gate_matrix["gate"]==gate)&(gate_matrix["pathway_class"]==cls)].iloc[0]
        ax.scatter(xi,yi,s=30+420*r["prevalence"],color=teal,alpha=0.14+0.78*r["prevalence"],edgecolor="white",linewidth=0.6)
        if r["prevalence"]>=0.70 or (0<r["prevalence"]<0.08):
            ax.text(xi,yi,f"{r['prevalence']*100:.0f}%",ha="center",va="center",fontsize=6.1,color=text if r["prevalence"]<0.65 else "white")
ax.set_xticks(range(4),["One-shot\nescape","Short repeat\nnon-persistent","Fragmented\npersistent","Continuous\npersistent"],fontsize=6.4)
ax.set_yticks(range(3),ylabels); ax.invert_yaxis(); ax.set_xlim(-0.6,3.6); ax.set_ylim(2.5,-0.5); ax.set_xlabel("Pathway class"); ax.grid(True,color=light_grey,lw=0.6); ax.set_axisbelow(True)
for side in ["top","right"]: ax.spines[side].set_visible(False)
ax.text(0.98,0.05,"bubble size/color ∝\nwithin-class gate prevalence",transform=ax.transAxes,ha="right",va="bottom",fontsize=6.0,bbox=dict(facecolor="white",edgecolor="none",alpha=0.8,pad=0.1))

ax=fig.add_subplot(gs[0,1]); panel_label(ax,"B","Persistent probability by gate state",x=-0.12)
gate_order=["Immediate repeat","Any repeat","Re-entry after gap"]
for i,gate in enumerate(gate_order):
    sub=gate_prob[gate_prob["gate"]==gate]
    neg=sub[sub["gate_state"]=="gate negative"].iloc[0]; pos=sub[sub["gate_state"]=="gate positive"].iloc[0]
    ax.plot([neg["probability"],pos["probability"]],[i,i],color=axis,lw=1.4,zorder=1)
    ax.plot([neg["ci_low"],neg["ci_high"]],[i-0.08,i-0.08],color=grey,lw=1.2)
    ax.scatter([neg["probability"]],[i-0.08],s=35,color=grey,edgecolor="white",lw=0.5,zorder=3)
    ax.plot([pos["ci_low"],pos["ci_high"]],[i+0.08,i+0.08],color=teal_dark,lw=1.5)
    ax.scatter([pos["probability"]],[i+0.08],s=45,color=teal,edgecolor="white",lw=0.5,zorder=3)
    ax.text(1.01,i,f"Δ={pos['probability']-neg['probability']:+.2f}",va="center",ha="left",fontsize=6.5,bbox=dict(facecolor="white",edgecolor="none",alpha=0.8,pad=0.05))
ax.set_yticks(range(3),gate_order); ax.set_xlabel("Pr(persistent 3+ state)"); ax.set_xlim(-0.03,1.15); ax.text(0.03,0.96,"grey = gate negative\nteal = gate positive",transform=ax.transAxes,ha="left",va="top",fontsize=6.2,bbox=dict(facecolor="white",edgecolor="none",alpha=0.85,pad=0.1)); clean(ax,xgrid=True,ygrid=False)

ax=fig.add_subplot(gs[0,2]); panel_label(ax,"C","Longest-streak distributions by pathway class",x=-0.12)
streak_order=["Continuous persistent","Fragmented persistent","Short repeat non-persistent","One-shot escape"]
data=[streak[streak["pathway_class"]==cls]["longest_bottom_streak"].values for cls in streak_order]
parts=ax.violinplot(data,positions=range(len(streak_order)),vert=False,widths=0.78,showmeans=False,showmedians=False,showextrema=False)
for body,cls in zip(parts["bodies"],streak_order):
    body.set_facecolor(palette[cls]); body.set_edgecolor("none"); body.set_alpha(0.55)
for i,vals in enumerate(data):
    med=np.median(vals); q1,q3=np.quantile(vals,[0.25,0.75])
    ax.plot([q1,q3],[i,i],color=text,lw=1.5); ax.scatter([med],[i],color=text,s=18,zorder=3); ax.text(5.35,i,f"n={len(vals)}",va="center",fontsize=6.5,color=muted)
ax.set_yticks(range(len(streak_order)),[s.replace(" non-persistent","\nnon-persistent") for s in streak_order]); ax.invert_yaxis(); ax.set_xlabel("Longest lower-tail streak (years)"); ax.set_xlim(0.5,5.7); ax.set_xticks([1,2,3,4,5]); clean(ax,xgrid=True,ygrid=False)

# Shared routine for panels D/E/F
ax=fig.add_subplot(gs[1,0]); panel_label(ax,"D","Holdout stability of hardening contrasts",x=-0.12)
label_map={"Pooled bootstrap":"pooled","Leave out IRL_PPR":"LOMO IRL","Leave out SGP_HDB":"LOMO SGP","Leave out 2018-2022":"LOWO 2018–22","Leave out 2021-2025":"LOWO 2021–25"}
rows=[]
for prefix, group in [("NE","Non-escape"),("DD","Deepening")]:
    sub=holdout[holdout["group"].str.contains("Non-escape" if prefix=="NE" else "Deepening")]
    ordered=pd.concat([sub[sub["rowtype"]=="pooled"], sub[sub["rowtype"]=="holdout"]])
    for _,r in ordered.iterrows(): rows.append((prefix,label_map.get(r["label"],r["label"]),r["estimate"],r["coef_p025"],r["coef_p975"],r["rowtype"]))
ys=[]; labels=[]
for idx,row in enumerate(rows):
    ys.append(len(rows)-1-idx-(1 if idx>=5 else 0)); labels.append(f"{row[0]} {row[1]}")
for y,(prefix,lbl,est,lo,hi,rowtype) in zip(ys,rows):
    color=teal_dark if rowtype=="pooled" else teal
    if pd.notna(lo) and pd.notna(hi): ax.plot([lo,hi],[y,y],color=color,lw=1.8)
    ax.scatter([est],[y],color=color,s=30 if rowtype=="pooled" else 22,edgecolor="white",lw=0.4,zorder=3)
ax.axvline(0,color=axis,lw=1); ax.set_yticks(ys,labels); ax.set_xlabel("Interaction coefficient"); clean(ax,xgrid=True,ygrid=False)

ax=fig.add_subplot(gs[1,1]); panel_label(ax,"E","Null diagnostics against resampled baselines",x=-0.12)
nmap={"Shuffle intensity":"shuffle","Permute vulnerability":"vulnerability","Permute outcome":"outcome"}
rows=[]
for prefix, group in [("NE","Non-escape"),("DD","Deepening")]:
    sub=null[null["group"].str.contains("Non-escape" if prefix=="NE" else "Deepening")]
    for _,r in sub.iterrows(): rows.append((prefix,nmap.get(r["null_label"],r["null_label"]),r["null_p025"],r["null_p50"],r["null_p975"],r["observed_coef_interaction"],r["empirical_pvalue"]))
ys=[]; labels=[]
for idx,row in enumerate(rows):
    ys.append(len(rows)-1-idx-(1 if idx>=3 else 0)); labels.append(f"{row[0]} {row[1]}")
for y,(prefix,lbl,lo,med,hi,obs,pv) in zip(ys,rows):
    ax.plot([lo,hi],[y,y],color=grey,lw=5,solid_capstyle="butt",alpha=0.75); ax.scatter([med],[y],marker="s",s=28,color=grey,zorder=3); ax.scatter([obs],[y],marker="D",s=34,color=mauve,edgecolor="white",lw=0.4,zorder=4); ax.text(hi+0.004,y,f"p={pv:.3f}",va="center",ha="left",fontsize=6.4)
ax.axvline(0,color=axis,lw=1); ax.set_yticks(ys,labels); ax.set_xlabel("Interaction coefficient"); clean(ax,xgrid=True,ygrid=False); ax.legend(handles=[Patch(facecolor=grey,alpha=0.75,label="null interval"), Patch(facecolor=mauve,label="observed")],frameon=False,loc="lower right",fontsize=6)

ax=fig.add_subplot(gs[1,2]); panel_label(ax,"F","Temporal prediction gain across alert thresholds",x=-0.12)
pred_order=["Last-state Markov","Strict early pathway","Early pathway","Independence null","Exposure only"]; colors={"Last-state Markov":purple,"Strict early pathway":teal_dark,"Early pathway":teal,"Independence null":grey,"Exposure only":"#555555"}
for i,pred in enumerate(pred_order):
    sub=bench[bench["predictor_label"]==pred].sort_values("cutoff_q"); vals=sub["mae_reduction_vs_exposure_only"].values; qs=sub["cutoff_q"].values
    ax.plot(vals,[i]*len(vals),color=colors[pred],lw=1.1,alpha=0.55); ax.scatter(vals,[i]*len(vals),s=22+80*(qs-qs.min())/(qs.max()-qs.min() if qs.max()>qs.min() else 1),color=colors[pred],edgecolor="white",lw=0.4,zorder=3); ax.text(vals.max()+0.008,i,f"{vals.max():.3f}",va="center",fontsize=6.4)
ax.set_yticks(range(len(pred_order)),pred_order); ax.invert_yaxis(); ax.set_xlabel("MAE reduction vs exposure-only"); ax.set_xlim(-0.005,0.18); clean(ax,xgrid=True,ygrid=False); ax.text(0.98,0.04,"point area increases\nwith alert threshold q",transform=ax.transAxes,ha="right",va="bottom",fontsize=6.2,bbox=dict(facecolor="white",edgecolor="none",alpha=0.85,pad=0.1))

fig.suptitle("Figure 2 | Empirical hardening law and robustness",fontsize=12.5,fontweight="bold",y=0.985)
fig.text(0.5,0.025,"Panels A–C define the pathway-hardening structure; panels D–F test stability, null separation and temporal prediction gain.",ha="center",va="bottom",fontsize=8.2,color=muted)
stem="Figure_2_current package_empirical_hardening_law_robustness_v108"
for ext in ["png","pdf","svg"]:
    fig.savefig(OUT / f"{stem}.{ext}",dpi=420,bbox_inches="tight",facecolor="white",pad_inches=0.03)
fig.savefig(OUT / f"{stem}.tiff",dpi=600,bbox_inches="tight",facecolor="white",pad_inches=0.03,pil_kwargs={"compression":"tiff_lzw"})
plt.close(fig)
