# v12 clean final raw-figure package

This package is the cleaned final raw-figure bundle after a label/annotation sweep.

## Scope of sweep
I checked the figure set specifically for:
- point-label collisions
- direct-label overlap inside panels
- annotation text that sits too close to neighboring points or arrows
- labels that touch panel boundaries or titles

## Actions taken
### Fixed and overwritten in the standard package names
- Extended_Data_Figure_1_nonoverlap_warning
  - Panel D labels were manually re-spaced.
  - Leader lines were added.
  - The fixed version now overwrites the standard filename:
    - `figures_png/Extended_Data_Figure_1_nonoverlap_warning_v10.png`
    - `figures_pdf/Extended_Data_Figure_1_nonoverlap_warning_v10.pdf`
    - `figures_svg/Extended_Data_Figure_1_nonoverlap_warning_v10.svg`
  - A versioned alias is also included:
    - `Extended_Data_Figure_1_nonoverlap_warning_v12.*`

### Checked and retained
- Figure_1_NC_pathway_discovery_v10
- Figure_2_NC_transaction_validation_v10
- Figure_3_NC_open_regime_transfer_v10
- Figure_4_NC_design_universe_component_ablation_v10
- Extended_Data_Figure_2_event_screen_v10

## Important usage note
If you update manuscript or SI assets, use the ED1 files from the standard names in this v12 package, because those names now already point to the corrected figure.

## Included scripts
- `create_top_journal_figures_v14_41_v10_unified.py`
- `create_top_journal_figures_v14_41_base.py`
- `fix_extended_data_figure1_nonoverlap_v11.py`

The fix script remains included for traceability, but the corrected ED1 files are already promoted to the default filenames in this package.
