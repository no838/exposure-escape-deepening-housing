#!/usr/bin/env python3
"""Create a compact reproducibility rendering of Figure 5 from final source data."""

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
    excess = pd.read_csv(SRC / "Figure5A_excess_capture_curves.csv")
    op = pd.read_csv(SRC / "Figure5B_C_operating_metrics.csv")
    cal = pd.read_csv(SRC / "Figure5D_score_decile_calibration.csv")
    gain = pd.read_csv(SRC / "Figure5E_integrated_alert_gain.csv")
    fig, axs = plt.subplots(2, 2, figsize=(9.2, 6.2))
    ax=axs[0,0];
    for lab,g in excess.groupby("label"): ax.plot(g["budget"], g["excess_capture"], label=lab, linewidth=1.4)
    ax.set_title("A. Excess capture curves"); ax.set_xlabel("Alert budget"); ax.set_ylabel("Excess capture"); ax.legend(fontsize=6, frameon=False); clean(ax)
    ax=axs[0,1]; top=op[op["budget"].round(2).eq(0.20)].copy(); ax.bar(top["label"], top["target_capture"], color=COL["teal"]); ax.set_title("B. Top-20% target capture"); ax.set_ylabel("Target capture"); ax.tick_params(axis='x', rotation=25); clean(ax)
    ax=axs[1,0];
    for lab,g in cal.groupby("label"): ax.plot(g["decile"], g["future_repeat_risk"], marker="o", label=lab, linewidth=1.2)
    ax.set_title("C. Decile calibration"); ax.set_xlabel("Score decile"); ax.set_ylabel("Future repeat risk"); ax.legend(fontsize=6, frameon=False); clean(ax)
    ax=axs[1,1]; ax.barh(gain["label"], gain["integrated_alert_gain"], color=COL["blue"]); ax.set_title("D. Integrated alert gain"); ax.set_xlabel("Gain"); clean(ax)
    fig.suptitle("Figure 5 compact reproduction - strict non-overlap warning", fontsize=11, fontweight="bold")
    fig.tight_layout()
    save(fig, "Figure_5_early_warning_operating_boundaries_recreated")
if __name__ == "__main__": main()
