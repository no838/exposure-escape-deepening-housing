#!/usr/bin/env python3
"""Recreate current package v108 Figure 4: cross-regime transfer geometry.

Run from package root:
    python 04_code/create_figure4_v108.py

Inputs:
    05_source_data/figure_source_data_v108/Figure4A_cross_market_portability_matrix_v108.csv
    05_source_data/figure_source_data_v108/Figure4B_france_holdout_calibration_v108.csv
    05_source_data/figure_source_data_v108/Figure4C_F_residual_error_distributions_v108.csv
    05_source_data/figure_source_data_v108/Figure4E_component_delta_mae_v108.csv

Outputs:
    03_figures/main_figures_current package_v108/Figure_4_current package_cross_regime_transfer_geometry_v108.{png,pdf,svg,tiff}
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

port = pd.read_csv(SRC / "Figure4A_cross_market_portability_matrix_v108.csv")
pred = pd.read_csv(SRC / "Figure4B_france_holdout_calibration_v108.csv")
resid = pd.read_csv(SRC / "Figure4C_F_residual_error_distributions_v108.csv")
comp = pd.read_csv(SRC / "Figure4E_component_delta_mae_v108.csv")

COL = {"text":"#2F3640","muted":"#606772","axis":"#D4D6D8","grid":"#EBECE9","teal":"#5E8F8C","teal_dark":"#456F6C","blue":"#6F7F96","ochre":"#C7A86B","grey":"#9AA5AD","mauve":"#A9847A","purple":"#8B88A6"}
model_colors = {"Full pathway":COL["teal_dark"],"Fixed formula":COL["teal"],"Aggregate Markov":COL["grey"],"Unit Markov":COL["blue"],"Exposure-only":COL["ochre"],"Exposure + non-escape":COL["blue"],"Exposure + deepening":COL["mauve"],"Non-escape + deepening":COL["purple"]}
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
gs = GridSpec(2,3,figure=fig,width_ratios=[1.06,1.08,1.08],height_ratios=[1,1],wspace=0.38,hspace=0.46,top=0.92,bottom=0.10,left=0.065,right=0.98)

# A
ax=fig.add_subplot(gs[0,0]); panel(ax,"A","Cross-market portability matrix",x=-0.12)
markets=["SGP_HDB","IRL_PPR","FRA_DVF"]; model_order=["Full pathway","Fixed formula","Aggregate Markov","Unit Markov","Exposure-only"]
for yi,model in enumerate(model_order):
    row=port[port["model_label"]==model].iloc[0]
    for xi,m in enumerate(markets):
        mae=float(row[m]); size=45+520*mae/port[markets].max().max(); color=model_colors.get(model,COL["grey"])
        ax.scatter(xi,yi,s=size,color=color,alpha=0.82,edgecolor="white",lw=0.6)
        ax.text(xi,yi,f"{mae:.3f}",ha="center",va="center",fontsize=5.5,color="white" if mae>0.055 else COL["text"])
ax.set_xticks(range(3),["Singapore\nHDB","Ireland\nPPR","France\nDVF"]); ax.set_yticks(range(5),model_order); ax.invert_yaxis(); ax.set_xlabel("Held-out market"); ax.set_xlim(-0.6,2.6); ax.set_ylim(4.5,-0.5); ax.grid(True,color=COL["grid"],lw=0.6)
for side in ["top","right"]: ax.spines[side].set_visible(False)
ax.text(0.98,0.05,"bubble area ∝ MAE",transform=ax.transAxes,ha="right",va="bottom",fontsize=6.2,bbox=dict(facecolor="white",edgecolor="none",alpha=0.85,pad=0.1))

# B
ax=fig.add_subplot(gs[0,1]); panel(ax,"B","Held-out France calibration",x=-0.12)
x=pred["P_observed"]; y=pred["P_full_pathway"]
ax.scatter(x,y,s=26+60*(pred["n_units"]/pred["n_units"].max()),color=COL["teal"],edgecolor="white",lw=0.45,alpha=0.82)
mx=max(x.max(),y.max())*1.08
ax.plot([0,mx],[0,mx],color=COL["axis"],lw=1.0,ls="--")
order_idx=np.argsort(x.values); xs=x.values[order_idx]; ys=y.values[order_idx]; bins=np.linspace(xs.min(),xs.max(),8)
cent=[]; med=[]; qlo=[]; qhi=[]
for i in range(len(bins)-1):
    mask=(xs>=bins[i])&(xs<=bins[i+1])
    if mask.sum()>=3:
        vals=ys[mask]; cent.append((bins[i]+bins[i+1])/2); med.append(np.median(vals)); qlo.append(np.quantile(vals,0.25)); qhi.append(np.quantile(vals,0.75))
if cent:
    ax.fill_between(cent,qlo,qhi,color=COL["teal"],alpha=0.16,linewidth=0); ax.plot(cent,med,color=COL["teal_dark"],lw=1.5)
ax.set_xlim(0,mx); ax.set_ylim(0,mx); ax.set_xlabel("Observed persistent share"); ax.set_ylabel("Predicted persistent share"); clean(ax)
ax.text(0.04,0.94,f"MAE = {pred['full_error'].mean():.3f}\nn = {len(pred)} cells",transform=ax.transAxes,ha="left",va="top",fontsize=6.5,bbox=dict(facecolor="white",edgecolor="none",alpha=0.9,pad=0.1))

# C
ax=fig.add_subplot(gs[0,2]); panel(ax,"C","France residual geometry",x=-0.12)
r=pred.copy().sort_values("full_residual"); yy=np.arange(len(r)); colors=np.where(r["full_residual"]>=0,COL["teal"],COL["mauve"])
ax.hlines(yy,0,r["full_residual"],color=COL["axis"],lw=0.55,alpha=0.7); ax.scatter(r["full_residual"],yy,s=18+45*r["n_units"]/r["n_units"].max(),color=colors,edgecolor="white",lw=0.3); ax.axvline(0,color=COL["axis"],lw=1.0)
ax.set_yticks([]); ax.set_xlabel("Full-pathway residual (predicted − observed)"); ax.set_ylabel("France cells sorted by residual")
lim=max(abs(r["full_residual"].min()),abs(r["full_residual"].max()))*1.15; ax.set_xlim(-lim,lim); clean(ax,xgrid=True,ygrid=False)
ax.text(0.98,0.06,"point area ∝ cell support",transform=ax.transAxes,ha="right",va="bottom",fontsize=6.2,bbox=dict(facecolor="white",edgecolor="none",alpha=0.85,pad=0.1))

# D
ax=fig.add_subplot(gs[1,0]); panel(ax,"D","France absolute-error distributions",x=-0.12)
dist_order=["Full pathway","Aggregate Markov","Unit Markov","Exposure-only"]; data=[resid[resid["model"]==m]["absolute_error"].values for m in dist_order]; pos=np.arange(len(dist_order))
parts=ax.violinplot(data,positions=pos,vert=False,widths=0.75,showmeans=False,showmedians=False,showextrema=False)
for body,m in zip(parts["bodies"],dist_order):
    body.set_facecolor(model_colors.get(m,COL["grey"])); body.set_edgecolor("none"); body.set_alpha(0.46)
for i,vals in enumerate(data):
    med=np.median(vals); q1,q3=np.quantile(vals,[0.25,0.75])
    ax.plot([q1,q3],[i,i],color=COL["text"],lw=1.4); ax.scatter([med],[i],s=18,color=COL["text"],zorder=3); ax.text(max(vals)*1.03,i,f"MAE={np.mean(vals):.3f}",va="center",fontsize=6.2)
ax.set_yticks(pos,dist_order); ax.set_xlabel("Absolute error"); ax.set_xlim(0,max(resid["absolute_error"].max()*1.15,0.13)); clean(ax,xgrid=True,ygrid=False)

# E
ax=fig.add_subplot(gs[1,1]); panel(ax,"E","Component-removal and benchmark penalty",x=-0.12)
comp_order=["Full pathway","Exposure + deepening","Non-escape + deepening","Exposure + non-escape","Aggregate Markov","Unit Markov","Exposure only"]
cc=comp.copy(); cc["readable_label"]=pd.Categorical(cc["readable_label"],categories=comp_order,ordered=True); cc=cc.sort_values("readable_label"); y=np.arange(len(cc))
ax.hlines(y,0,cc["delta_mae_vs_full"],color=COL["axis"],lw=1.2)
for yi,(_,rr) in zip(y,cc.iterrows()):
    label=rr["readable_label"]; ax.scatter(rr["delta_mae_vs_full"],yi,s=44,color=model_colors.get(label,COL["grey"]),edgecolor="white",lw=0.5,zorder=3); ax.text(rr["delta_mae_vs_full"]+0.0015,yi,f"{rr['delta_mae_vs_full']:.3f}",va="center",fontsize=6.2)
ax.set_yticks(y,cc["readable_label"]); ax.invert_yaxis(); ax.set_xlabel("ΔMAE vs full pathway"); ax.set_xlim(-0.001,cc["delta_mae_vs_full"].max()*1.18); clean(ax,xgrid=True,ygrid=False)

# F
ax=fig.add_subplot(gs[1,2]); panel(ax,"F","Prediction-error ECDF",x=-0.12)
for m in dist_order:
    vals=np.sort(resid[resid["model"]==m]["absolute_error"].values); ecdf=np.arange(1,len(vals)+1)/len(vals)
    ax.plot(vals,ecdf,lw=1.6,color=model_colors.get(m,COL["grey"]),label=m)
ax.set_xlabel("Absolute error"); ax.set_ylabel("Cumulative share"); ax.set_xlim(0,0.15); ax.set_ylim(0,1.02); clean(ax); ax.legend(frameon=False,fontsize=6.0,loc="lower right")

fig.suptitle("Figure 4 | Cross-regime transfer geometry",fontsize=12.5,fontweight="bold",y=0.985)
fig.text(0.5,0.025,"Panels A–C test portability into held-out regimes; panels D–F decompose the France error geometry by model and pathway components.",ha="center",va="bottom",fontsize=8.2,color=COL["muted"])
stem="Figure_4_current package_cross_regime_transfer_geometry_v108"
for ext in ["png","pdf","svg"]:
    fig.savefig(OUT / f"{stem}.{ext}",dpi=420,bbox_inches="tight",facecolor="white",pad_inches=0.03)
fig.savefig(OUT / f"{stem}.tiff",dpi=600,bbox_inches="tight",facecolor="white",pad_inches=0.03,pil_kwargs={"compression":"tiff_lzw"})
plt.close(fig)
