#!/usr/bin/env python3
"""Create a compact reproducibility rendering of Figure 1 from final source data."""

from __future__ import annotations
from pathlib import Path
import pandas as pd
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "source_data" / "figure_source_data_final"
OUT = ROOT / "code" / "recreated_figures" / "main_figures"
OUT.mkdir(parents=True, exist_ok=True)
COL = {"teal":"#5E8F8C", "blue":"#6F7F96", "ochre":"#C7A86B", "grey":"#9AA5AD", "text":"#2F3640"}
mpl.rcParams.update({"font.family":"DejaVu Sans", "font.size":8, "pdf.fonttype":42, "ps.fonttype":42, "svg.fonttype":"none"})

def clean(ax):
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    ax.grid(True, alpha=0.25, linewidth=0.6)

def save(fig, stem):
    # PNG-only recreation keeps the public code lightweight and stable.
    # High-resolution PDF/SVG/TIFF copies are supplied in 03_main_figures/.
    (OUT / f"{stem}.png").unlink(missing_ok=True)
    fig.savefig(OUT / f"{stem}.png", dpi=180, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main():
    city = pd.read_csv(SRC / "Figure1A_raw_listing_support_coverage.csv")
    year = pd.read_csv(SRC / "Figure1B_temporal_depth_listing_panel.csv")
    comp = pd.read_csv(SRC / "Figure1_pathway_state_overall_composition.csv")
    follow = pd.read_csv(SRC / "Figure1E_pathway_by_available_followup.csv")
    fig, axs = plt.subplots(2, 2, figsize=(9.2, 6.2))
    ax=axs[0,0]; ax.plot(city["rank"], city["n_communities_all_years"], color=COL["teal"]); ax.set_yscale("log"); ax.set_title("A. Raw listing-support coverage"); ax.set_xlabel("City rank"); ax.set_ylabel("Community identifiers"); clean(ax)
    ax=axs[0,1]; ax.plot(year["year"], year["active_communities"], marker="o", color=COL["blue"]); ax.set_title("B. Temporal depth"); ax.set_xlabel("Year"); ax.set_ylabel("Active communities"); clean(ax)
    ax=axs[1,0]; ax.bar(comp["pathway_class"], comp["count"], color=COL["teal"]); ax.set_title("C. Pathway-state counts"); ax.tick_params(axis='x', rotation=35); ax.set_ylabel("Count"); clean(ax)
    ax=axs[1,1]; pivot = follow.pivot_table(index="available_category", columns="pathway_class", values="share", aggfunc="sum").fillna(0); pivot.plot(ax=ax, linewidth=1.4); ax.set_title("D. Pathway composition by follow-up"); ax.set_xlabel("Available follow-up category"); ax.set_ylabel("Share"); clean(ax); ax.legend(fontsize=6, frameon=False)
    fig.suptitle("Figure 1 compact reproduction - data universe and pathway states", fontsize=11, fontweight="bold")
    fig.tight_layout()
    save(fig, "Figure_1_data_universe_pathway_architecture_recreated")
if __name__ == "__main__": main()
