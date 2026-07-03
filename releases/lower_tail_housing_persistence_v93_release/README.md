# Lower-tail housing persistence reproducibility package v93

This public archive contains derived source data, figure source data, final figure-rendering scripts, figure files and reproducibility metadata for the lower-tail housing persistence analysis.

Raw official transaction archives, restricted raw records and non-redistributable listing-level source files are not included. Derived tables needed for the manuscript-facing figures and supplementary diagnostics are included under `source_data/`.

Repository: https://github.com/no838/exposure-escape-deepening-housing
Release tag: v93-reproducibility
Zenodo DOI: pending until the GitHub release is harvested or published by Zenodo.

## Minimal reproduction

Install dependencies with:

```bash
pip install -r requirements.txt
```

Run the final figure-update scripts with:

```bash
python code/create_figure3_v93.py
python code/create_supplementary_figures_s5_s6_v93.py
```

The scripts use the packaged `source_data/` tables and write updated figure outputs.
