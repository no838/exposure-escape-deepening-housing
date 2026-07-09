#!/usr/bin/env python3
"""Create a compact reproducibility rendering of Figure 3 from final source data."""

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
    city = pd.read_csv(SRC / "Figure3_city_transaction_validation_summary.csv")
    conc = pd.read_csv(SRC / "Figure3_matched_pair_concordance.csv")
    field = pd.read_csv(SRC / "Figure3_validation_city_listing_support_placement.csv")
    fig, axs = plt.subplots(2, 2, figsize=(9.2, 6.2))
    ax=axs[0,0]; ax.scatter(field["n_communities"], field["persistent3_share"], s=18, color=COL["grey"], alpha=0.35); vf = field[field["city"].isin(city["city"])]; ax.scatter(vf["n_communities"], vf["persistent3_share"], s=45, color=COL["teal"]); ax.set_xscale("log"); ax.set_title("A. Validation cities in listing field"); ax.set_xlabel("Communities"); ax.set_ylabel("Persistent share"); clean(ax)
    ax=axs[0,1]; x=[0,1,2]; labels=["Persistent","Transient","Never"]; cols=["persistent_bottom_mean_tx_rank_2018_2022","transient_bottom_mean_tx_rank_2018_2022","never_bottom_mean_tx_rank_2018_2022"];
    for _,r in city.iterrows(): ax.plot(x, [r[c] for c in cols], marker="o", linewidth=1.2)
    ax.set_xticks(x, labels); ax.set_title("B. Transaction-rank ladder"); ax.set_ylabel("Mean transaction rank"); clean(ax)
    ax=axs[1,0]; s=city.sort_values("never_minus_persistent_rank_gap"); ax.barh(s["city_en"], s["never_minus_persistent_rank_gap"], color=COL["teal"]); ax.set_title("C. Never-minus-persistent rank gap"); ax.set_xlabel("Rank gap"); clean(ax)
    ax=axs[1,1]; ax.bar(conc["test"], conc["rate"], color=COL["blue"]); ax.set_ylim(0,1.05); ax.set_title("D. Matched-pair concordance"); ax.set_ylabel("Rate"); clean(ax)
    fig.suptitle("Figure 3 compact reproduction - completed-transaction validation", fontsize=11, fontweight="bold")
    fig.tight_layout()
    save(fig, "Figure_3_independent_transaction_validation_recreated")
if __name__ == "__main__": main()
