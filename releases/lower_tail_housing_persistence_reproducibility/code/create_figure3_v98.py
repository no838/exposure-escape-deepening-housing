#!/usr/bin/env python3
"""Recreate current package v108 Figure 3: independent completed-transaction validation.

Run from package root:
    python 04_code/create_figure3_v108.py

Inputs:
    05_source_data/figure_source_data_v58/Figure2_city_transaction_validation_v58.csv
    05_source_data/figure_source_data_v58/Figure2_concordance_with_wilson_ci_v58.csv
    05_source_data/figure_source_data_v89/Fig_S5_panelC_city_prevalence_field.csv

Outputs:
    03_figures/main_figures_current package_v108/Figure_3_current package_independent_transaction_validation_v108.{png,pdf,svg,tiff}
"""
from pathlib import Path
import numpy as np, pandas as pd, matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from mpl_toolkits.axes_grid1.inset_locator import inset_axes

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "05_source_data"
OUT = ROOT / "03_figures" / "main_figures_current package_v108"
OUT.mkdir(parents=True, exist_ok=True)
city_tx = pd.read_csv(SOURCE/"figure_source_data_v58/Figure2_city_transaction_validation_v58.csv")
city_tx = city_tx[city_tx["city"].notna()].copy()
city_tx["city_en"] = city_tx.get("city_en", city_tx["city"]).fillna(city_tx["city"])
conc = pd.read_csv(SOURCE/"figure_source_data_v58/Figure2_concordance_with_wilson_ci_v58.csv")
cityfield = pd.read_csv(SOURCE/"figure_source_data_v89/Fig_S5_panelC_city_prevalence_field.csv")
city_name_map={"北京":"Beijing","上海":"Shanghai","南京":"Nanjing","常州":"Changzhou","徐州":"Xuzhou","无锡":"Wuxi"}
cityfield["city_en"]=cityfield["city"].map(city_name_map).fillna(cityfield["city"])
COL={"text":"#2F3640","muted":"#606772","axis":"#D4D6D8","grid":"#EBECE9","teal":"#5E8F8C","blue":"#6F7F96","blue_light":"#D6DDE4","ochre":"#C7A86B","grey":"#B8B4AE"}
CITY_COL=["#7E9B8A","#8FA7B4","#A9847A","#B7AEC6","#C7A86B","#97A4B1"]
mpl.rcParams.update({"font.family":"DejaVu Sans","font.size":8.3,"axes.titlesize":10.0,"axes.labelsize":8.5,"xtick.labelsize":7.0,"ytick.labelsize":7.0,"legend.fontsize":6.2,"axes.edgecolor":COL["axis"],"axes.linewidth":0.65,"xtick.color":"#5E6570","ytick.color":"#5E6570","axes.labelcolor":"#5E6570","text.color":COL["text"],"pdf.fonttype":42,"ps.fonttype":42,"svg.fonttype":"none"})
def clean(ax,xgrid=True,ygrid=True):
    for side in ["top","right"]: ax.spines[side].set_visible(False)
    ax.spines["left"].set_color(COL["axis"]); ax.spines["bottom"].set_color(COL["axis"])
    if xgrid: ax.grid(True,axis="x",color=COL["grid"],lw=0.55,alpha=0.9)
    if ygrid: ax.grid(True,axis="y",color=COL["grid"],lw=0.55,alpha=0.9)
    ax.set_axisbelow(True)
def panel(ax,lab,title,x=-0.075,y=1.07):
    ax.text(x,y,lab,transform=ax.transAxes,fontsize=15,fontweight="bold",ha="left",va="top",bbox=dict(facecolor="white",edgecolor="none",pad=0.18),zorder=100)
    ax.text(x+0.07,y,title,transform=ax.transAxes,fontsize=10,fontweight="bold",ha="left",va="top",bbox=dict(facecolor="white",edgecolor="none",pad=0.14),zorder=100)

fig=plt.figure(figsize=(15.0,10.0),facecolor="white")
gs=GridSpec(2,3,figure=fig,width_ratios=[1.04,1.05,1.10],height_ratios=[1,1],wspace=0.38,hspace=0.45,top=0.91,bottom=0.08,left=0.06,right=0.98)
ax=fig.add_subplot(gs[0,0]); panel(ax,"A","Validation cities in listing-support field",x=-0.10)
ax.scatter(cityfield["n_communities"],cityfield["persistent3_share"],s=20,color=COL["grey"],alpha=0.32,edgecolor="none",label="Listing-support cities")
vf=cityfield[cityfield["city_en"].isin(list(city_name_map.values()))].copy()
ax.scatter(vf["n_communities"],vf["persistent3_share"],s=58,color=COL["teal"],edgecolor="white",lw=0.7,label="Validation cities",zorder=3)
for _,r in vf[vf["city_en"].isin(["Beijing","Shanghai","Nanjing"])].iterrows():
    ax.text(r["n_communities"]*1.05,r["persistent3_share"]+{"Beijing":0.003,"Shanghai":-0.004,"Nanjing":0.002}.get(r["city_en"],0.002),r["city_en"],fontsize=5.8,bbox=dict(facecolor="white",edgecolor="none",pad=0.02),zorder=5)
ax.set_xscale("log"); ax.set_xlabel("Listing-support communities, 2018–2022"); ax.set_ylabel("Persistent 3+ share"); ax.set_ylim(-0.005,max(0.07,cityfield["persistent3_share"].quantile(0.98)*1.2)); clean(ax); ax.legend(frameon=False,fontsize=5.6,loc="upper left"); ax.text(0.98,0.05,"six cities pass\ntransaction gate",transform=ax.transAxes,ha="right",va="bottom",fontsize=6.2,bbox=dict(facecolor="white",edgecolor="none",alpha=0.85,pad=0.1))

ax=fig.add_subplot(gs[0,1]); panel(ax,"B","Transaction-rank ladder",x=-0.10)
for i,(_,r) in enumerate(city_tx.iterrows()):
    ax.plot(np.arange(3),[r[c] for c in ["persistent_bottom_mean_tx_rank_2018_2022","transient_bottom_mean_tx_rank_2018_2022","never_bottom_mean_tx_rank_2018_2022"]],marker="o",lw=1.55,color=CITY_COL[i%len(CITY_COL)],alpha=0.92,label=r["city_en"])
ax.set_xticks(np.arange(3),["Persistent","Transient","Never"]); ax.set_ylabel("Mean transaction rank"); ax.set_xlim(-0.1,2.15); clean(ax,xgrid=False,ygrid=True); ax.legend(frameon=False,ncol=2,fontsize=5.6,loc="upper left")

ax=fig.add_subplot(gs[0,2]); panel(ax,"C","City-level rank gap",x=-0.10)
s=city_tx.sort_values("never_minus_persistent_rank_gap").reset_index(drop=True); y=np.arange(len(s)); xmin=s["never_minus_persistent_rank_gap"].min()-0.004; xmax=s["never_minus_persistent_rank_gap"].max()+0.004
ax.axvline(s["never_minus_persistent_rank_gap"].median(),color=COL["axis"],lw=1.0,ls=":")
ax.hlines(y,xmin,s["never_minus_persistent_rank_gap"],color=COL["axis"],lw=1.0,alpha=0.55)
ax.scatter(s["never_minus_persistent_rank_gap"],y,s=65+260*(s["matched_2018_2022"]/s["matched_2018_2022"].max()),color=COL["teal"],edgecolor="white",lw=0.7,zorder=3)
ax.set_yticks(y,s["city_en"]); ax.set_xlim(xmin,xmax); ax.set_xlabel("Transaction-rank gap: never − persistent"); clean(ax,xgrid=True,ygrid=False)
badge=inset_axes(ax,width="43%",height="27%",loc="upper left",borderpad=0.9); badge.set_facecolor((1,1,1,0.94)); badge.set_xlim(0.90,1.005); badge.set_ylim(-0.2,1.2); badge.set_xticks([]); badge.set_yticks([]); badge.set_title("Matched-pair direction",fontsize=6.0,pad=2)
for side in ["top","right","left","bottom"]: badge.spines[side].set_color(COL["axis"]); badge.spines[side].set_linewidth(0.45)
for ypos,(_,r) in zip([0.78,0.32],conc.iterrows()):
    badge.plot([r["ci_low"],r["ci_high"]],[ypos,ypos],color=COL["blue"],lw=1.3); badge.scatter([r["rate"]],[ypos],s=28,color=COL["teal"],edgecolor="white",lw=0.5); badge.text(0.902,ypos,f"{int(r['concordant'])}/{int(r['total'])}",va="center",fontsize=5.2,bbox=dict(facecolor="white",edgecolor="none",pad=0.01))
ax.text(0.98,0.05,"point area ∝\nmatched support",transform=ax.transAxes,ha="right",va="bottom",fontsize=5.8,bbox=dict(facecolor="white",edgecolor="none",pad=0.05))

ax=fig.add_subplot(gs[1,0]); panel(ax,"D","Matched support by state",x=-0.10)
ss=city_tx.sort_values("matched_2018_2022").reset_index(drop=True); y=np.arange(len(ss)); left=np.zeros(len(ss))
for col,lab,color in [("persistent_bottom_matched_2018_2022","Persistent",COL["ochre"]),("transient_bottom_matched_2018_2022","Transient",COL["blue_light"]),("never_bottom_matched_2018_2022","Never",COL["teal"])]:
    vals=ss[col].values; ax.barh(y,vals,left=left,color=color,edgecolor="white",height=0.72,label=lab); left+=vals
ax.set_yticks(y,ss["city_en"]); ax.set_xlabel("Matched transaction communities, 2018–2022"); ax.set_xlim(0,city_tx["matched_2018_2022"].max()*1.08); clean(ax,xgrid=True,ygrid=False); ax.legend(frameon=False,fontsize=5.8,loc="lower right")

ax=fig.add_subplot(gs[1,1]); panel(ax,"E","Support versus effect size",x=-0.10)
ef=city_tx.sort_values("matched_2018_2022").copy(); sizes=95+420*(ef["persistent_bottom_matched_2018_2022"]/ef["persistent_bottom_matched_2018_2022"].max())
ax.scatter(ef["matched_2018_2022"],ef["never_minus_persistent_rank_gap"],s=sizes,color=COL["teal"],alpha=0.84,edgecolor="white",lw=0.7,zorder=3)
for _,r in ef.iterrows():
    if r["city_en"] in {"Shanghai","Xuzhou","Changzhou"}:
        ax.text(r["matched_2018_2022"]*1.045,r["never_minus_persistent_rank_gap"]+{"Xuzhou":0.0012,"Shanghai":-0.0015}.get(r["city_en"],0.0007),r["city_en"],fontsize=6.0,bbox=dict(facecolor="white",edgecolor="none",pad=0.03),zorder=6)
ax.set_xscale("log"); ax.set_xlim(ef["matched_2018_2022"].min()*0.72,ef["matched_2018_2022"].max()*1.52); ax.set_ylim(ef["never_minus_persistent_rank_gap"].min()-0.006,ef["never_minus_persistent_rank_gap"].max()+0.007); ax.set_xlabel("Matched communities, 2018–2022 (log scale)"); ax.set_ylabel("Rank gap: never − persistent"); clean(ax); ax.text(0.98,0.06,"point area ∝ persistent matched support",transform=ax.transAxes,ha="right",va="bottom",fontsize=6.0,bbox=dict(facecolor="white",edgecolor="none",pad=0.05))

ax=fig.add_subplot(gs[1,2]); panel(ax,"F","Validation coverage profile",x=-0.10)
ff=city_tx.sort_values("match_rate_2018_2022").reset_index(drop=True); y=np.arange(len(ff))
ax.hlines(y,ff["match_rate_2018_2022"],ff["match_rate_any"],color=COL["axis"],lw=1.7); ax.scatter(ff["match_rate_2018_2022"],y,s=38,color=COL["ochre"],edgecolor="white",lw=0.5,label="2018–2022"); ax.scatter(ff["match_rate_any"],y,s=38,color=COL["teal"],edgecolor="white",lw=0.5,label="Any match")
ax.set_yticks(y,ff["city_en"]); ax.set_xlim(0.75,1.02); ax.set_xlabel("Match rate"); clean(ax,xgrid=True,ygrid=False); ax.legend(frameon=False,fontsize=5.8,loc="lower right"); ax.text(0.98,0.94,"line spans window-specific\nto any-match coverage",transform=ax.transAxes,ha="right",va="top",fontsize=6.0,bbox=dict(facecolor="white",edgecolor="none",alpha=0.85,pad=0.1))

fig.suptitle("Figure 3 | Independent completed-transaction validation",fontsize=12.5,fontweight="bold",y=0.975)
fig.text(0.5,0.025,"Panel A locates the six-city validation gate within the larger listing-support field; panels B–F test transaction-rank ordering, support and coverage.",ha="center",va="bottom",fontsize=8.2,color=COL["muted"])
stem="Figure_3_current package_independent_transaction_validation_v108"
for ext in ["png","pdf","svg"]:
    fig.savefig(OUT / f"{stem}.{ext}",dpi=420,bbox_inches="tight",facecolor="white",pad_inches=0.03)
fig.savefig(OUT / f"{stem}.tiff",dpi=600,bbox_inches="tight",facecolor="white",pad_inches=0.03,pil_kwargs={"compression":"tiff_lzw"})
plt.close(fig)
