from __future__ import annotations

import numpy as np

from cni_toroidality.models import normalize_tau, p2


def test_normalize_tau_is_centered():
    t = np.array([0.0, 1.0, 2.0])
    tau = normalize_tau(t)
    assert np.isclose(tau[1], 0.0)


def test_p2_is_odd_when_a1_nonzero_and_a3_nonzero():
    tau = np.array([-0.3, 0.0, 0.3])
    y = p2(tau, np.array([1.0, 2.0]), np.array([1.0]))
    assert np.isclose(y[0], -y[2])
    assert np.isclose(y[1], 0.0)
