#!/usr/bin/env python3
"""Verify the public archive and source-data interface."""
from __future__ import annotations
from pathlib import Path
import hashlib
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "source_data" / "figure_source_data_final"
FIG = ROOT / "figures" / "main"
REQUIRED_SOURCE = [
    "Figure1A_raw_listing_support_coverage.csv",
    "Figure1B_temporal_depth_listing_panel.csv",
    "Figure2A_gate_pathway_prevalence_matrix.csv",
    "Figure2B_gate_conditioned_persistence_probability.csv",
    "Figure3_city_transaction_validation_summary.csv",
    "Figure3_matched_pair_concordance.csv",
    "Figure4A_cross_market_portability_matrix.csv",
    "Figure4B_france_holdout_calibration.csv",
    "Figure4D_F_residual_error_distributions.csv",
    "Figure4E_component_delta_mae.csv",
    "Figure5B_C_operating_metrics.csv",
    "Figure5E_integrated_alert_gain.csv",
]
REQUIRED_FIGURES = [
    "Figure_1_data_universe_pathway_architecture_final.png",
    "Figure_2_hardening_state_space_robustness_final.png",
    "Figure_3_independent_transaction_validation_final.png",
    "Figure_4_cross_regime_transfer_geometry_final.png",
    "Figure_5_early_warning_operating_boundaries_final.png",
]

def sha256(path: Path) -> str:
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1<<20), b''):
            h.update(chunk)
    return h.hexdigest()

def main() -> None:
    missing=[]
    for name in REQUIRED_SOURCE:
        if not (SRC/name).exists():
            missing.append(str(SRC/name))
    for name in REQUIRED_FIGURES:
        if not (FIG/name).exists():
            missing.append(str(FIG/name))
    if missing:
        raise SystemExit("Missing required files:\n" + "\n".join(missing))

    port = pd.read_csv(SRC/"Figure4A_cross_market_portability_matrix.csv")
    france = float(port.loc[port["model_label"].eq("Full pathway"), "FRA_DVF"].iloc[0])
    if not (0.011 <= france <= 0.013):
        raise SystemExit(f"Unexpected Figure 4 France full-pathway MAE: {france}")

    op = pd.read_csv(SRC/"Figure5B_C_operating_metrics.csv")
    row = op[(op["label"].eq("Pathway score")) & (op["budget"].round(2).eq(0.20))]
    if row.empty:
        raise SystemExit("Could not find Figure 5 top-20% pathway operating row")
    capture = float(row["target_capture"].iloc[0])
    if not (0.35 <= capture <= 0.38):
        raise SystemExit(f"Unexpected Figure 5 pathway target-capture value: {capture}")

    print("Archive verification passed.")
    print(f"Figure 4 held-out France full-pathway MAE: {france:.3f}")
    print(f"Figure 5 top-20% pathway capture: {capture:.3f}")
    print("Main figure PNG checksums:")
    for name in REQUIRED_FIGURES:
        print(f"  {name}: {sha256(FIG/name)[:16]}")

if __name__ == "__main__":
    main()
