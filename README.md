# Early warning of durable lower-tail state conversion in urban housing markets

This repository provides a public reproducibility archive for the study **Early warning of durable lower-tail state conversion in urban housing markets**.

The archive contains derived source-data tables, figure source data, provenance notes, final figures and compact reproducibility scripts for checking the main figure inputs and recreating lightweight figure checks. Raw official transaction archives, restricted raw records, address-level identifiers and non-redistributable listing-level files are not included.

## Archive directory

The public archive is stored in:

```text
releases/lower_tail_housing_persistence_reproducibility/
```

## Minimal reproduction

Install dependencies with:

```bash
pip install -r releases/lower_tail_housing_persistence_reproducibility/requirements.txt
```

Run the compact verification and figure-check workflow:

```bash
cd releases/lower_tail_housing_persistence_reproducibility
python code/run_reproduce_all_figures.py
```

The command checks required derived source-data tables and recreates compact PNG checks for main Figures 1-5 under `code/recreated_figures/main_figures/`.

## Availability boundary

The repository supports reproduction from derived, non-identifying source data. It does not redistribute raw official transaction archives, restricted raw records, address-level identifiers, private correspondence or non-redistributable listing-level files. Access routes, processing gates and exclusion boundaries are documented in `source_data/README.md` and `EXCLUSIONS.csv`.

## DOI

Zenodo DOI: https://doi.org/10.5281/zenodo.21207147
