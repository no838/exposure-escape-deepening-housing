# CLEAN FINAL RAW-FIGURE PACKAGE v12

# Original figures and code package

This package contains the manuscript-facing figure files and runnable code for the v10 unified figure set.

Folders:
- `figures_png/`: PNG figure outputs.
- `figures_svg/`: SVG vector figure outputs.
- `figures_pdf/`: PDF vector figure outputs.
- `source_data/`: source-data CSVs used by the plotting code.
- `figures_preview/`: manuscript-facing preview SVGs used to recover two panels where granular CSVs were not included.
- `create_top_journal_figures_v14_41_v10_unified.py`: runnable plotting script.
- `create_top_journal_figures_v14_41_base.py`: helper/base plotting script copied from the previous figure package.

Run:
```bash
python create_top_journal_figures_v14_41_v10_unified.py --package-root . --out-dir ./reproduced_figures
```

Notes:
- Figure 1C and Figure 2C still depend on preview SVG-derived coordinates because the current export did not include the granular city-level calibration CSV or pair-level transaction validation CSV.
- Replace those SVG parsers with direct CSV reads when those raw plotting tables are added.


## v11 fix for Extended Data Figure 1
This package additionally includes a corrected version of `Extended_Data_Figure_1_nonoverlap_warning`
with non-overlapping direct labels in panel D:

- `figures_png/Extended_Data_Figure_1_nonoverlap_warning_v10_fixed.png`
- `figures_pdf/Extended_Data_Figure_1_nonoverlap_warning_v10_fixed.pdf`
- `figures_svg/Extended_Data_Figure_1_nonoverlap_warning_v10_fixed.svg`

A standalone patch script is also included:
- `fix_extended_data_figure1_nonoverlap_v11.py`


See `V12_CLEAN_AUDIT_MANIFEST.md` for the annotation/label sweep and the corrected default ED1 filenames.
