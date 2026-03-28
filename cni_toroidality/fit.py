"""Author: Vasiliy Zdanovskiy <vasilyvz@gmail.com>"""

from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Sequence

import numpy as np
from scipy.optimize import minimize

from .io import CniDataset
from .models import MODEL_SPECS, normalize_tau


@dataclass(slots=True)
class FitResult:
    model_name: str
    success: bool
    objective: float
    shared_shape: list[float]
    amplitudes: dict[str, list[float]]
    edge_asymmetry: dict[str, float]
    sign_flip_removed: dict[str, bool]

    def as_dict(self):
        return asdict(self)


def _dataset_metric(dataset: CniDataset, correction: np.ndarray) -> tuple[float, float, bool]:
    corrected_model = dataset.model * (1.0 + correction)
    resid = (dataset.data - corrected_model) / dataset.error
    edge_n = max(1, len(resid) // 5)
    left = float(np.nanmean(resid[:edge_n]))
    right = float(np.nanmean(resid[-edge_n:]))
    edge_asymmetry = abs(left - right)
    sign_flip_removed = not ((left > 0 and right < 0) or (left < 0 and right > 0))
    objective = float(np.nanmean(resid**2))
    return objective, edge_asymmetry, sign_flip_removed


def fit_model(model_name: str, datasets: Sequence[CniDataset]) -> FitResult:
    spec = MODEL_SPECS[model_name]
    if spec.amplitude_mode == "shared":
        total_params = spec.shape_param_count + 1
    else:
        total_params = spec.shape_param_count + 2 * len(datasets)

    def unpack(x: np.ndarray):
        shape = x[: spec.shape_param_count]
        tail = x[spec.shape_param_count :]
        amps = {}
        if spec.amplitude_mode == "shared":
            for ds in datasets:
                amps[ds.name] = tail[:1]
        else:
            for idx, ds in enumerate(datasets):
                amps[ds.name] = tail[2 * idx : 2 * idx + 2]
        return shape, amps

    def objective(x: np.ndarray) -> float:
        shape, amps = unpack(x)
        total = 0.0
        penalty = 0.0
        for ds in datasets:
            tau = normalize_tau(ds.t)
            correction = spec.function(tau, shape, amps[ds.name])
            obj, edge, _ = _dataset_metric(ds, correction)
            total += obj
            penalty += 0.05 * edge
        return total + penalty

    x0 = np.zeros(total_params, dtype=float)
    result = minimize(objective, x0, method="Powell", options={"maxiter": 2000, "xtol": 1e-6, "ftol": 1e-6})
    shape, amps = unpack(result.x)
    edge_asymmetry = {}
    sign_flip_removed = {}
    for ds in datasets:
        tau = normalize_tau(ds.t)
        correction = spec.function(tau, shape, amps[ds.name])
        _, edge, flip = _dataset_metric(ds, correction)
        edge_asymmetry[ds.name] = edge
        sign_flip_removed[ds.name] = flip
    return FitResult(
        model_name=model_name,
        success=bool(result.success),
        objective=float(result.fun),
        shared_shape=[float(v) for v in shape],
        amplitudes={k: [float(v) for v in vals] for k, vals in amps.items()},
        edge_asymmetry=edge_asymmetry,
        sign_flip_removed=sign_flip_removed,
    )


def fit_all_models(datasets: Sequence[CniDataset]) -> list[FitResult]:
    return [fit_model(name, datasets) for name in ("p2", "s1", "i2", "i1")]
