"""Author: Vasiliy Zdanovskiy <vasilyvz@gmail.com>"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

import numpy as np


@dataclass(frozen=True, slots=True)
class ModelSpec:
    name: str
    shape_param_count: int
    amplitude_mode: str  # "shared" or "per_dataset"
    function: Callable[[np.ndarray, np.ndarray, np.ndarray], np.ndarray]


def normalize_tau(t: np.ndarray) -> np.ndarray:
    t = np.asarray(t, dtype=float)
    t_min = float(np.min(t))
    t_max = float(np.max(t))
    t_mid = 0.5 * (t_min + t_max)
    span = max(t_max - t_min, 1e-12)
    return (t - t_mid) / span


def p2(tau: np.ndarray, shape: np.ndarray, amps: np.ndarray) -> np.ndarray:
    a1, a3 = shape
    scale = amps[0]
    return scale * (a1 * tau + a3 * tau**3)


def s1(tau: np.ndarray, shape: np.ndarray, amps: np.ndarray) -> np.ndarray:
    lam = np.exp(shape[0])
    scale = amps[0]
    return scale * np.tanh(lam * tau)


def i2(tau: np.ndarray, shape: np.ndarray, amps: np.ndarray) -> np.ndarray:
    alpha1 = np.exp(shape[0])
    alpha2 = np.exp(shape[1])
    k1, k2 = amps
    return k1 * tau * np.exp(-alpha1 * tau**2) + k2 * tau * np.exp(-alpha2 * tau**2)


def i1(tau: np.ndarray, shape: np.ndarray, amps: np.ndarray) -> np.ndarray:
    alpha1 = np.exp(shape[0])
    alpha2 = np.exp(shape[1])
    k1, k2 = amps
    return k1 * np.exp(-alpha1 * tau**2) + k2 * np.exp(-alpha2 * tau**2)


MODEL_SPECS = {
    "p2": ModelSpec("p2", shape_param_count=2, amplitude_mode="shared", function=p2),
    "s1": ModelSpec("s1", shape_param_count=1, amplitude_mode="shared", function=s1),
    "i2": ModelSpec("i2", shape_param_count=2, amplitude_mode="per_dataset", function=i2),
    "i1": ModelSpec("i1", shape_param_count=2, amplitude_mode="per_dataset", function=i1),
}
