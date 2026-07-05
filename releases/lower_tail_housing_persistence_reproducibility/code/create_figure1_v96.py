#!/usr/bin/env python3
"""Recreate current package v108 Figure 1 from supplied source tables.

Run from the package root:
    python 04_code/create_figure1_v108.py

This script recreates the v108 Figure 1 architecture, including the corrected Panel D
city-level pathway composition strips.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.gridspec import GridSpec
from matplotlib.lines import Line2D

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "05_source_data"
OUTDIR = ROOT / "03_figures" / "main_figures_current package_v108"
SRC = SOURCE / "figure_source_data_v108"
OUTDIR.mkdir(parents=True, exist_ok=True)

city_counts = pd.read_csv(SRC / "Figure1A_raw_listing_support_coverage_v108.csv")
year_counts = pd.read_csv(SRC / "Figure1B_temporal_depth_listing_panel_v108.csv")
glyph_src = pd.read_csv(SRC / "Figure1C_compressed_event_history_glyph_source_v108.csv")
city_df = pd.read_csv(SRC / "Figure1D_city_level_pathway_composition_strips_v108.csv")
avail_tab = pd.read_csv(SRC / "Figure1E_pathway_by_available_followup_v108.csv")
streak_tab = pd.read_csv(SRC / "Figure1F_pathway_by_longest_streak_v108.csv")

order = ["One-shot escape", "Short repeat non-persistent", "Fragmented persistent", "Continuous persistent"]
palette = {
    "One-shot escape": "#D8CEC2",
    "Short repeat non-persistent": "#B9C6CF",
    "Fragmented persistent": "#8FA7A0",
    "Continuous persistent": "#5E8F8C",
}
short_labels = {k:k for k in order}
light_avail="#ECE7DF"; dark_text="#2F3640"; muted="#606772"; grid="#E8E8E4"; axis="#CFCFCF"; teal_dark="#456F6C"; teal="#5E8F8C"; blue_light="#D6DDE4"; window="#D8CEC2"
mpl.rcParams.update({"font.family":"DejaVu Sans","font.size":8.5,"axes.titlesize":10.0,"axes.labelsize":8.5,
                     "xtick.labelsize":7.2,"ytick.labelsize":7.2,"legend.fontsize":6.4,"axes.edgecolor":axis,
                     "axes.linewidth":0.7,"xtick.color":dark_text,"ytick.color":dark_text,"axes.labelcolor":dark_text,
                     "text.color":dark_text,"pdf.fonttype":42,"ps.fonttype":42,"svg.fonttype":"none"})
def panel_label(ax, lab, title, x=-0.08, y=1.08):
    ax.text(x,y,lab,transform=ax.transAxes,fontsize=14,fontweight="bold",va="top",ha="left",
            bbox=dict(facecolor="white",edgecolor="none",pad=0.1),zorder=50)
    ax.text(x+0.075,y,title,transform=ax.transAxes,fontsize=10,fontweight="bold",va="top",ha="left",
            bbox=dict(facecolor="white",edgecolor="none",pad=0.1),zorder=50)
def clean(ax, xgrid=False, ygrid=True):
    for side in ["top","right"]: ax.spines[side].set_visible(False)
    ax.spines["left"].set_color(axis); ax.spines["bottom"].set_color(axis)
    if xgrid: ax.grid(True,axis="x",color=grid,lw=0.6,alpha=0.9)
    if ygrid: ax.grid(True,axis="y",color=grid,lw=0.6,alpha=0.9)
    ax.set_axisbelow(True)

fig=plt.figure(figsize=(15.0,8.95),facecolor="white")
gs=GridSpec(2,3,figure=fig,width_ratios=[1.05,1.05,1.25],height_ratios=[1.0,1.0],
            wspace=0.33,hspace=0.46,top=0.91,bottom=0.15,left=0.06,right=0.98)

ax=fig.add_subplot(gs[0,0]); panel_label(ax,"A","National raw listing-support coverage",x=-0.12)
ax.plot(city_counts["rank"],city_counts["n_communities_all_years"],color=teal_dark,lw=1.9)
ax.fill_between(city_counts["rank"],city_counts["n_communities_all_years"],color=teal,alpha=0.16)
ax.set_yscale("log"); ax.set_xlabel("City rank in raw listing-support source"); ax.set_ylabel("Unique community identifiers"); ax.set_xlim(1,city_counts["rank"].max())
for city,dy in [("上海",1.20),("北京",1.02)]:
    rr=city_counts[city_counts["city"]==city]
    if len(rr):
        rr=rr.iloc[0]; ax.text(rr["rank"]+1.4,rr["n_communities_all_years"]*dy,{"上海":"Shanghai","北京":"Beijing"}[city],fontsize=7.5,va="bottom")
ax.text(0.98,0.06,f"122 cities; {int(city_counts['n_communities_all_years'].sum()):,}\ncommunity identifiers",transform=ax.transAxes,ha="right",va="bottom",fontsize=7.2,bbox=dict(facecolor="white",edgecolor="none",alpha=0.85,pad=0.2))
clean(ax)

ax=fig.add_subplot(gs[0,1]); panel_label(ax,"B","Temporal depth of the China listing panel",x=-0.12)
ax.plot(year_counts["year"],year_counts["active_communities"],color=teal_dark,lw=1.9)
ax.fill_between(year_counts["year"],year_counts["active_communities"],color=blue_light,alpha=0.45)
ax.axvspan(2018,2022,color=window,alpha=0.55,zorder=0)
ax.text(2020,year_counts["active_communities"].max()*0.83,"2018–2022\ndiscovery window",ha="center",va="center",fontsize=7.4)
ax.set_xticks([2005,2010,2015,2018,2020,2022]); ax.set_xticklabels(["2005","2010","2015","2018","2020","2022"])
ax.set_xlabel("Listing year"); ax.set_ylabel("Active communities"); ax.set_xlim(year_counts["year"].min(),year_counts["year"].max())
clean(ax)

ax=fig.add_subplot(gs[0,2]); panel_label(ax,"C","Compressed event-history glyphs",x=-0.10)
glyph=glyph_src.copy(); glyph["class_order"]=glyph["pathway_class"].map({c:i for i,c in enumerate(order)})
glyph=glyph.sort_values(["class_order","available_years_after_first","longest_bottom_streak","community_id"]).reset_index(drop=True)
y=0; bounds=[]
for cls in order:
    sub=glyph[glyph["pathway_class"]==cls]; start=y
    for _,r in sub.iterrows():
        ax.plot([0,int(r["available_years_after_first"])+1],[y,y],color=light_avail,lw=0.45,solid_capstyle="butt")
        ax.plot([0,int(r["longest_bottom_streak"])],[y,y],color=palette[cls],lw=0.45,solid_capstyle="butt")
        y+=1
    bounds.append((cls,start,y))
for cls,start,end in bounds:
    ax.axhline(start,color="white",lw=1.2)
    ax.text(5.18,(start+end)/2,cls,va="center",ha="left",fontsize=6.8)
ax.set_xlim(0,6.15); ax.set_ylim(y,0); ax.set_xticks([0,1,2,3,4,5]); ax.set_xlabel("Years from first lower-tail exposure"); ax.set_yticks([])
for side in ["top","right","left"]: ax.spines[side].set_visible(False)
ax.spines["bottom"].set_color(axis); ax.grid(True,axis="x",color=grid,lw=0.6)
ax.add_line(Line2D([0.03,0.12],[0.88,0.88],transform=ax.transAxes,color=light_avail,lw=2,solid_capstyle="butt"))
ax.text(0.135,0.88,"available support",transform=ax.transAxes,va="center",fontsize=6.4,bbox=dict(facecolor="white",edgecolor="none",alpha=0.8,pad=0.05))
ax.add_line(Line2D([0.03,0.12],[0.82,0.82],transform=ax.transAxes,color=teal,lw=2,solid_capstyle="butt"))
ax.text(0.135,0.82,"longest streak",transform=ax.transAxes,va="center",fontsize=6.4,bbox=dict(facecolor="white",edgecolor="none",alpha=0.8,pad=0.05))
ax.text(0.03,0.94,"n = 1,651 histories",transform=ax.transAxes,ha="left",va="top",fontsize=6.8,bbox=dict(facecolor="white",edgecolor="none",alpha=0.85,pad=0.1))

ax=fig.add_subplot(gs[1,0]); panel_label(ax,"D","City-level pathway composition",x=-0.12)
xpos=np.arange(len(city_df)); bottom=np.zeros(len(city_df))
for col,cls in [("one_shot_share","One-shot escape"),("short_repeat_share","Short repeat non-persistent"),("fragmented_share","Fragmented persistent"),("continuous_share","Continuous persistent")]:
    vals=city_df[col].values
    ax.bar(xpos,vals,bottom=bottom,width=0.98,color=palette[cls],edgecolor="white",linewidth=0.15)
    bottom+=vals
ax.set_ylim(0,1); ax.set_xlim(-0.5,len(city_df)-0.5); ax.set_ylabel("Pathway-class share"); ax.set_xlabel("Cities sorted by continuous-persistent share")
ax.set_xticks([0,4,9,14,19]); ax.set_xticklabels(["1","5","10","15","20"])
clean(ax)
ax.text(0.02,0.96,"20 transition-history cities",transform=ax.transAxes,ha="left",va="top",fontsize=6.6,bbox=dict(facecolor="white",edgecolor="none",alpha=0.8,pad=0.1))
ax.text(0.98,0.05,"overall histories:\n640 | 233 | 80 | 698",transform=ax.transAxes,ha="right",va="bottom",fontsize=6.4,bbox=dict(facecolor="white",edgecolor="none",alpha=0.85,pad=0.1))

def plot_stacked(ax, tab, cat_col, cats, title, lab, xlabel):
    panel_label(ax,lab,title,x=-0.12)
    bottom=np.zeros(len(cats)); xpos=np.arange(len(cats))
    for cls in order:
        vals=[]
        for cat in cats:
            row=tab[(tab[cat_col].astype(str)==str(cat)) & (tab["pathway_class"]==cls)]
            vals.append(float(row["share"].iloc[0]) if len(row) else 0.0)
        ax.bar(xpos,vals,bottom=bottom,width=0.72,color=palette[cls],edgecolor="white",linewidth=0.7,label=cls)
        bottom+=np.array(vals)
    ax.set_ylim(0,1); ax.set_xticks(xpos,cats); ax.set_ylabel("Pathway-class share"); ax.set_xlabel(xlabel)
    clean(ax)

ax=fig.add_subplot(gs[1,1]); plot_stacked(ax, avail_tab, "available_category", ["0","1","2","3","4"], "Class by available follow-up", "E", "Available follow-up after first exposure (years)")
for i,cat in enumerate(["0","1","2","3","4"]):
    total=int(avail_tab[avail_tab["available_category"].astype(str)==cat]["count"].sum())
    ax.text(i,0.985,f"n={total}",ha="center",va="top",fontsize=6.1,color=muted)
ax=fig.add_subplot(gs[1,2]); plot_stacked(ax, streak_tab, "streak_category", ["1","2","3","4","5"], "Class by longest lower-tail streak", "F", "Longest lower-tail streak (years)")
for i,cat in enumerate(["1","2","3","4","5"]):
    total=int(streak_tab[streak_tab["streak_category"].astype(str)==cat]["count"].sum())
    ax.text(i,0.985,f"n={total}",ha="center",va="top",fontsize=6.1,color=muted)

fig.legend(handles=[Patch(facecolor=palette[cls],edgecolor="none",label=cls) for cls in order],
           loc="lower center",bbox_to_anchor=(0.5,0.055),ncol=4,frameon=False,fontsize=7.4,columnspacing=1.8,handlelength=1.2)
fig.suptitle("Figure 1 | Data universe and pathway-state architecture",fontsize=12.5,fontweight="bold",y=0.985)
fig.text(0.5,0.025,"Panels A–B show raw listing-support scale. Panels C–F use the quality-gated pathway discovery and transition-history layers.",ha="center",va="bottom",fontsize=8.2,color=muted)
stem="Figure_1_current package_data_universe_pathway_architecture_v108"
for ext in ["png","pdf","svg"]:
    fig.savefig(OUTDIR / f"{stem}.{ext}",dpi=420,bbox_inches="tight",facecolor="white",pad_inches=0.03)
fig.savefig(OUTDIR / f"{stem}.tiff",dpi=600,bbox_inches="tight",facecolor="white",pad_inches=0.03,pil_kwargs={"compression":"tiff_lzw"})
plt.close(fig)
