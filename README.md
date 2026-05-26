
# Exposure, escape and deepening shape persistent housing disadvantage

This repository contains the figure source data, derived frame-window tables, provenance notes and minimal analysis scripts for the manuscript-facing release "Exposure, escape and deepening shape persistent housing disadvantage".

## What is included

- Figure-ready source data for all main and Extended Data figures
- Supplementary transfer-audit tables for the frozen `g(X,N,delta)` relation and France held-out component ablation
- Source-data workbooks for manuscript figure review
- Provenance notes and raw-data access instructions for non-redistributed official sources
- A minimal script that reproduces the headline transfer and non-overlap monitoring readouts from the derived tables

## What is not redistributed

Raw official transaction archives, address-level records, large intermediate files and local processing caches are not redistributed. The repository contains non-identifying derived tables only. Source access and reconstruction notes are provided under `data/provenance/` and `data/raw_access/`.

## Reproduce the headline readouts

Use Python 3.10 or later. No third-party packages are required for the key-readout script.

```bash
python3 scripts/reproduce_key_readouts.py
```

The script writes:

```text
outputs/key_metrics.json
```

## Repository structure

```text
data/source_data_submission/   Excel source-data workbooks
data/derived/                  Non-identifying derived CSV tables
data/provenance/               Source and checksum notes
data/raw_access/               Official raw-data access instructions
scripts/                       Minimal readout script
outputs/                       Recreated readout outputs
```

## Versioning and archive

This public release corresponds to the Nature Sustainability-facing manuscript package `v14.40`. An archival DOI should be minted from a tagged GitHub release through Zenodo before formal submission.
