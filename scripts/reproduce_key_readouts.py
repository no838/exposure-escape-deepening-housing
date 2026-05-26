
#!/usr/bin/env python3

from __future__ import annotations

import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "derived"
OUT = ROOT / "outputs"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def as_float(value: str) -> float:
    return float(value) if value != "" else float("nan")


def find_row(rows: list[dict[str, str]], **criteria: str) -> dict[str, str]:
    for row in rows:
        if all(row.get(key) == value for key, value in criteria.items()):
            return row
    raise RuntimeError(f"Row not found: {criteria}")


def audit_value(rows: list[dict[str, str]], item: str) -> str:
    return find_row(rows, section="audit", item=item)["value"]


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)

    monitoring = read_csv(DATA / "fig4_nonoverlap_monitoring.csv")
    st21 = read_csv(DATA / "st21_transfer_relation_frozen_audit.csv")
    st22 = read_csv(DATA / "st22_france_transfer_component_ablation.csv")

    sample = "strict_public_core"
    group_mode = "within_market"
    threshold = "0.2"

    precision = {}
    fdr = {}
    for label, key in [
        ("Pathway score", "pathway_score"),
        ("Exposure-only", "exposure_only"),
        ("Past persistence", "past_persistence"),
        ("Markov retention", "markov_retention"),
    ]:
        row = find_row(
            monitoring,
            sample_definition=sample,
            group_mode=group_mode,
            threshold=threshold,
            label=label,
        )
        precision[key] = as_float(row["mean_precision_at_k"])
        fdr[key] = as_float(row["mean_false_discovery_rate"])

    transfer = {
        "train_cells_total": int(float(audit_value(st21, "train_cells_total"))),
        "train_cells_SGP_HDB": int(float(audit_value(st21, "train_cells_SGP_HDB"))),
        "train_cells_IRL_PPR": int(float(audit_value(st21, "train_cells_IRL_PPR"))),
        "test_cells_FRA_DVF": int(float(audit_value(st21, "test_cells_FRA_DVF"))),
        "france_holdout_mae": as_float(audit_value(st21, "France_holdout_mae")),
        "france_prediction_min": as_float(audit_value(st21, "France_prediction_min")),
        "france_prediction_max": as_float(audit_value(st21, "France_prediction_max")),
    }

    ablation = {
        row["model_label"]: as_float(row["france_mae"])
        for row in st22
        if row.get("france_mae", "") != ""
    }

    payload = {
        "monitoring_screen": {
            "sample_definition": sample,
            "group_mode": group_mode,
            "threshold": threshold,
            "precision_at_20pct": precision,
            "false_discovery_rate": fdr,
        },
        "frozen_transfer_audit": transfer,
        "france_component_ablation_mae": ablation,
    }

    out_file = OUT / "key_metrics.json"
    out_file.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print("Key manuscript readouts")
    print(
        "precision@20% pathway/exposure/past/markov: "
        f"{precision['pathway_score']:.3f} / {precision['exposure_only']:.3f} / "
        f"{precision['past_persistence']:.3f} / {precision['markov_retention']:.3f}"
    )
    print(
        "FDR pathway/exposure: "
        f"{fdr['pathway_score']:.3f} / {fdr['exposure_only']:.3f}"
    )
    print(f"France holdout MAE, full g: {transfer['france_holdout_mae']:.6f}")
    print(f"Output: {out_file}")


if __name__ == "__main__":
    main()
