# Reproducibility code

This folder contains scripts for verifying the public archive and recreating compact PNG checks of main Figures 1-5 from derived source data.

## Requirements

Python 3.10+ with `numpy`, `pandas` and `matplotlib`.

## Commands

From the archive root:

```bash
python code/run_reproduce_all_figures.py
python code/verify_reproducibility_package.py
```

Recreated PNG check figures are written to:

```text
code/recreated_figures/main_figures/
```
