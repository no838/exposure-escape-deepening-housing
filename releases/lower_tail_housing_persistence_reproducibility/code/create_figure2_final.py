#!/usr/bin/env python3
"""Create a compact reproducibility rendering of Figure 2 from final source data."""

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
    gate = pd.read_csv(SRC / "Figure2B_gate_conditioned_persistence_probability.csv")
    streak = pd.read_csv(SRC / "Figure2C_longest_streak_distribution.csv")
    hold = pd.read_csv(SRC / "Figure2D_holdout_stability.csv")
    gain = pd.read_csv(SRC / "Figure2F_temporal_prediction_gain.csv")
    fig, axs = plt.subplots(2, 2, figsize=(9.2, 6.2))
    ax=axs[0,0]; gp = gate[gate["gate_state"].eq("gate positive")].copy(); ax.bar(gp["gate"], gp["probability"], color=COL["teal"]); ax.set_ylim(0,1); ax.set_title("A. Persistence under positive gates"); ax.tick_params(axis='x', rotation=25); ax.set_ylabel("Probability"); clean(ax)
    ax=axs[0,1]; order = ["One-shot escape","Short repeat non-persistent","Fragmented persistent","Continuous persistent"]; data=[streak.loc[streak["pathway_class"].eq(o),"longest_bottom_streak"] for o in order if o in set(streak["pathway_class"])]; labels=[o for o in order if o in set(streak["pathway_class"])]; ax.boxplot(data, tick_labels=labels, vert=True, showfliers=False); ax.set_title("B. Longest lower-tail streak"); ax.tick_params(axis='x', rotation=30); ax.set_ylabel("Years"); clean(ax)
    ax=axs[1,0]; hp=hold[hold["rowtype"].eq("pooled")].copy(); ax.bar(hp["group"], hp["estimate"], color=COL["blue"]); ax.axhline(0, color="black", linewidth=0.7); ax.set_title("C. Holdout stability diagnostic"); ax.tick_params(axis='x', rotation=25); ax.set_ylabel("Estimate"); clean(ax)
    ax=axs[1,1]; g = gain.dropna(subset=["delta_mae"]).head(12); ax.barh(g["predictor_label"], g["delta_mae"], color=COL["ochre"]); ax.set_title("D. Temporal prediction gain"); ax.set_xlabel("Delta MAE"); clean(ax)
    fig.suptitle("Figure 2 compact reproduction - entry, non-escape and deepening", fontsize=11, fontweight="bold")
    fig.tight_layout()
    save(fig, "Figure_2_hardening_state_space_robustness_recreated")
if __name__ == "__main__": main()
