from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from cni_toroidality.api import fit_shared_corrections


def _make_csv(path: Path, shift: float) -> None:
    t = np.linspace(0.005, 0.2, 41)
    tau = (t - (t.min() + t.max()) / 2.0) / (t.max() - t.min())
    model = np.ones_like(t)
    correction = 0.2 * tau + 0.6 * tau**3
    data = model * (1.0 + correction) + shift
    error = np.full_like(t, 0.05)
    pull = (data - model) / error
    pd.DataFrame({"t": t, "data": data, "error": error, "model": model, "pull": pull}).to_csv(path, index=False)


def test_fit_shared_corrections_creates_outputs(tmp_path: Path):
    csv7 = tmp_path / 'cni_7.csv'
    csv13 = tmp_path / 'cni_13.csv'
    _make_csv(csv7, shift=0.0)
    _make_csv(csv13, shift=0.0)

    outdir = tmp_path / 'results'
    summary = fit_shared_corrections(csv7, csv13, outdir)

    assert (outdir / 'fit_table.csv').exists()
    assert (outdir / 'summary.json').exists()
    assert (outdir / 'corrected_7TeV.csv').exists()
    assert (outdir / 'corrected_13TeV.csv').exists()
    assert 'best_model' in summary
