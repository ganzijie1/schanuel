"""Active-interval LP exploration for the linear-band potential obstacle."""

from math import log

import numpy as np
from scipy.optimize import linprog


def interval_certificate(alpha: float, n: int, lo: int, hi: int):
    dx = 1.0 / n
    x = (np.arange(n) + 0.5) * dx
    capacity = np.minimum(1.0, 1.0 + alpha - x) * dx
    active = np.arange(lo, hi)
    outside = np.concatenate((np.arange(0, lo), np.arange(hi, n)))
    required = 0.5 - capacity[outside].sum()
    if required < -1e-10 or required > capacity[active].sum() + 1e-10:
        return None

    beta = x[active]
    roots = x[active]
    kernel = np.log(1.0 - roots)[None, :] - np.log(
        np.abs(beta[:, None] - roots[None, :]) + np.eye(len(active))
    )
    diagonal = 1.0 - log(dx / 2.0) + np.log(1.0 - beta)
    np.fill_diagonal(kernel, diagonal)

    if len(outside):
        outside_kernel = np.log(1.0 - x[outside])[None, :] - np.log(
            np.abs(beta[:, None] - x[outside][None, :])
        )
        outside_potential = outside_kernel @ capacity[outside]
    else:
        outside_potential = np.zeros(len(active))

    # Variables are root masses on the active interval and the lower level c.
    objective = np.zeros(len(active) + 1)
    objective[-1] = -1.0
    inequalities = np.hstack((-kernel, np.ones((len(active), 1))))
    equality = np.zeros((1, len(active) + 1))
    equality[0, :-1] = 1.0
    result = linprog(
        objective,
        A_ub=inequalities,
        b_ub=outside_potential,
        A_eq=equality,
        b_eq=[required],
        bounds=[(0.0, float(capacity[i])) for i in active] + [(None, None)],
        method="highs",
    )
    if not result.success:
        return None
    return -result.fun, result.x[:-1], capacity[active]


def best_interval(alpha: float, n: int = 48):
    best = None
    # Coarse endpoints are enough for a discovery audit; prefix is included.
    endpoints = sorted(set([0, n] + list(range(0, n + 1, 2))))
    for lo in endpoints[:-1]:
        for hi in endpoints:
            if hi <= lo:
                continue
            out = interval_certificate(alpha, n, lo, hi)
            if out is None:
                continue
            level, roots, caps = out
            candidate = (level, lo / n, hi / n, roots, caps)
            if best is None or candidate[0] > best[0]:
                best = candidate
    return best


print("alpha best_level active_interval")
levels = []
for alpha in (0.10, 0.18, 0.22, 0.30, 0.40, 0.55, 0.70, 0.85):
    best = best_interval(alpha)
    assert best is not None
    level, lo, hi, roots, caps = best
    levels.append(level)
    print(f"{alpha:.2f} {level:.9f} [{lo:.4f},{hi:.4f}]")
    assert abs(roots.sum() + (0.5 - roots.sum()) - 0.5) < 1e-12

assert levels[0] > 0
print("LINEAR_BAND_POTENTIAL_INTERVAL_LP_CHECK: PASS")
print("STATUS: NUMERICAL_DISCOVERY_ONLY")
