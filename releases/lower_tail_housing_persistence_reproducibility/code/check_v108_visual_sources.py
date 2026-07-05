#!/usr/bin/env python3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
required = [
    '05_source_data/figure_source_data_v108/Figure2A_B_phase_space_and_data_collapse_v108.csv',
    '05_source_data/figure_source_data_v108/Figure2C_gate_conditioned_persistence_probability_v108.csv',
    '05_source_data/figure_source_data_v108/Figure2D_longest_streak_distribution_v108.csv',
    '05_source_data/figure_source_data_v108/Figure2E_null_diagnostics_v108.csv',
    '05_source_data/figure_source_data_v108/Figure2F_temporal_prediction_gain_matrix_v108.csv',
    '05_source_data/figure_source_data_v108/Figure5C_false_alert_missed_risk_tradeoff_v108.csv',
    '05_source_data/figure_source_data_v108/Figure5F_robustness_cube_market_threshold_v108.csv',
    '05_source_data/figure_source_data_v108/Fig_S7_PCA_state_morphology_source_v108.csv',
    '05_source_data/figure_source_data_v108/Fig_S8_hardening_cascade_source_v108.csv',
    '03_figures/main_figures_current package_v108/Figure_2_current package_hardening_state_space_robustness_v108.png',
    '03_figures/main_figures_current package_v108/Figure_5_current package_early_warning_operating_boundaries_v108.png',
    '03_figures/SI_appendix_figures_current package_v108/Fig_S7_current package_latent_state_morphology_v108.png',
    '03_figures/SI_appendix_figures_current package_v108/Fig_S8_current package_support_validation_warning_textures_v108.png',
]
missing = [p for p in required if not (ROOT / p).exists()]
if missing:
    raise SystemExit('Missing required v108 visual source/output files:\n' + '\n'.join(missing))
print('All v108 visual source/output files are present.')
