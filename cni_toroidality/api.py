"""Author: Vasiliy Zdanovskiy <vasilyvz@gmail.com>"""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from .fit import fit_all_models
from .io import load_dataset
from .models import MODEL_SPECS, normalize_tau


def fit_shared_corrections(csv7: str | Path, csv13: str | Path, outdir: str | Path) -> dict:
    outdir = Path(outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    datasets = [load_dataset(csv7, name="7TeV"), load_dataset(csv13, name="13TeV")]
    results = fit_all_models(datasets)
    ranked = sorted(results, key=lambda r: r.objective)

    fit_table = pd.DataFrame([
        {
            "model": r.model_name,
            "success": r.success,
            "objective": r.objective,
            "edge_asymmetry_7TeV": r.edge_asymmetry["7TeV"],
            "edge_asymmetry_13TeV": r.edge_asymmetry["13TeV"],
            "sign_flip_removed_7TeV": r.sign_flip_removed["7TeV"],
            "sign_flip_removed_13TeV": r.sign_flip_removed["13TeV"],
        }
        for r in ranked
    ])
    fit_table.to_csv(outdir / "fit_table.csv", index=False)

    summary = {"best_model": ranked[0].as_dict(), "all_models": [r.as_dict() for r in ranked]}
    (outdir / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

    # emit corrected tables for best model
    best = ranked[0]
    spec = MODEL_SPECS[best.model_name]
    for ds in datasets:
        tau = normalize_tau(ds.t)
        correction = spec.function(tau, best.shared_shape, best.amplitudes[ds.name])
        frame = ds.frame.copy()
        frame["tau"] = tau
        frame["correction"] = correction
        frame["corrected_model"] = frame["model"] * (1.0 + frame["correction"])
        frame["corrected_pull"] = (frame["data"] - frame["corrected_model"]) / frame["error"]
        frame.to_csv(outdir / f"corrected_{ds.name}.csv", index=False)

    return summary
