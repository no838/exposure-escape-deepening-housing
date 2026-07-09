#!/usr/bin/env python3
"""Create a compact reproducibility rendering of Figure 4 from final source data."""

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
    port = pd.read_csv(SRC / "Figure4A_cross_market_portability_matrix.csv")
    pred = pd.read_csv(SRC / "Figure4B_france_holdout_calibration.csv")
    resid = pd.read_csv(SRC / "Figure4D_F_residual_error_distributions.csv")
    comp = pd.read_csv(SRC / "Figure4E_component_delta_mae.csv")
    fig, axs = plt.subplots(2, 2, figsize=(9.2, 6.2))
    ax=axs[0,0]; mat=port.set_index("model_label"); im=ax.imshow(mat.values, aspect="auto", cmap="viridis"); ax.set_xticks(range(len(mat.columns)), mat.columns); ax.set_yticks(range(len(mat.index)), mat.index); ax.set_title("A. Cross-market MAE matrix"); fig.colorbar(im, ax=ax, fraction=0.046)
    ax=axs[0,1]; ax.scatter(pred["P_observed"], pred["P_full_pathway"], s=20, color=COL["teal"], alpha=0.75); mx=max(pred["P_observed"].max(), pred["P_full_pathway"].max()); ax.plot([0,mx],[0,mx], color="black", linestyle="--", linewidth=0.8); ax.set_title("B. Held-out France calibration"); ax.set_xlabel("Observed"); ax.set_ylabel("Predicted"); clean(ax)
    ax=axs[1,0]; order=["Full pathway","Aggregate Markov","Unit Markov","Exposure-only"]; data=[resid.loc[resid["model"].eq(m),"absolute_error"] for m in order if m in set(resid["model"])]; labels=[m for m in order if m in set(resid["model"])]; ax.boxplot(data, tick_labels=labels, showfliers=False); ax.tick_params(axis='x', rotation=25); ax.set_title("C. France absolute-error distributions"); ax.set_ylabel("Absolute error"); clean(ax)
    ax=axs[1,1]; ax.barh(comp["readable_label"], comp["delta_mae_vs_full"], color=COL["ochre"]); ax.set_title("D. Benchmark penalty vs full pathway"); ax.set_xlabel("Delta MAE"); clean(ax)
    fig.suptitle("Figure 4 compact reproduction - locked transfer geometry", fontsize=11, fontweight="bold")
    fig.tight_layout()
    save(fig, "Figure_4_cross_regime_transfer_geometry_recreated")
if __name__ == "__main__": main()
