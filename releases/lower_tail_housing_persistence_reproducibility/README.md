# Early warning of durable lower-tail state conversion in urban housing markets

This public archive contains derived source data, figure source data, provenance notes, final figures and compact reproducibility scripts for the study **Early warning of durable lower-tail state conversion in urban housing markets**.

## Contents

- `source_data/`: derived source-data tables, provenance notes and data-scale summaries.
- `figures/main/`: final main-figure files in portable formats.
- `figures/supplementary/`: supplementary figure files.
- `code/`: compact verification and figure-check scripts.
- `MANIFEST.csv` and `SHA256SUMS.txt`: file inventory and checksums.
- `EXCLUSIONS.csv`: non-redistributed material and reasons.

## Reproduce compact figure checks

```bash
pip install -r requirements.txt
python code/run_reproduce_all_figures.py
```

The scripts use derived source data only. They do not require or redistribute restricted raw listing records, address-level identifiers, raw official transaction archives or non-redistributable listing-level files.

## DOI

Zenodo DOI: https://doi.org/10.5281/zenodo.21207147
