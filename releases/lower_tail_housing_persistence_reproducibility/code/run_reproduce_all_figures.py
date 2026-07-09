#!/usr/bin/env python3
"""Verify the final package and recreate compact main-figure PNG checks.

Run from the archive root:
    python code/run_reproduce_all_figures.py
"""
from __future__ import annotations
from pathlib import Path
import gc
import importlib.util

ROOT = Path(__file__).resolve().parents[1]
CODE = ROOT / "code"
SCRIPTS = [
    "verify_reproducibility_package.py",
    "create_figure1_final.py",
    "create_figure2_final.py",
    "create_figure3_final.py",
    "create_figure4_final.py",
    "create_figure5_final.py",
]

def run_script(script_name: str) -> None:
    path = CODE / script_name
    module_name = path.stem + "_module"
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Could not load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if not hasattr(module, "main"):
        raise RuntimeError(f"{script_name} has no main()")
    print(f"[Archive] Running {script_name}", flush=True)
    module.main()
    # Explicit cleanup keeps the lightweight runner stable in small containers.
    try:
        import matplotlib.pyplot as plt
        plt.close("all")
    except Exception:
        pass
    gc.collect()

for script in SCRIPTS:
    run_script(script)
print("Archive verification and figure recreation completed.", flush=True)
print("Recreated PNG check figures are in code/recreated_figures/main_figures/.", flush=True)
