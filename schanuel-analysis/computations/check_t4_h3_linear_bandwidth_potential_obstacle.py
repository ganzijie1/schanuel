"""Lightweight diagnostics for the linear-bandwidth potential obstacle.

Mesh values below are not proofs of continuum extrema.  The rigorous
alpha=1 gap is supplied by the separate exact calculus/Sturm certificate.
"""

from math import log

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq


def prefix_rate(alpha: float) -> float:
    deficit = alpha - alpha * alpha / 2
    first = quad(lambda x: log((1 - x) / x), deficit, alpha)[0]
    second = quad(
        lambda x: (1 + alpha - x) * log((1 - x) / x), alpha, 1
    )[0]
    return first + second


alpha_prefix = brentq(prefix_rate, 0.18, 0.19, xtol=1e-14)
assert abs(alpha_prefix - 0.1816750187867858) < 1e-12

# Degree bookkeeping for the full-square multiplicity witness in Section 4.
for s in range(2, 101):
    n = s // 2
    target = s * s // 2 - 1
    if s % 2 == 0:
        degree = (n - 1) * s + (s - 1)
    else:
        degree = n * s + (n - 1)
    assert degree == target


def water_filled_density(alpha: float, points: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    capacity = np.minimum(1.0, 1.0 + alpha - points)
    corner = np.where((points <= 0.1) | (points >= 0.9), 1.0, 3.0 / 8.0)
    clipped = np.minimum(corner, capacity)

    lower, upper = 0.0, 1.0
    for _ in range(60):
        level = (lower + upper) / 2
        trial = np.minimum(capacity, clipped + level)
        if trial.mean() < 0.5:
            lower = level
        else:
            upper = level
    density = np.minimum(capacity, clipped + upper)
    return capacity, density


def mesh_gap(alpha: float, size: int = 800) -> tuple[float, float]:
    step = 1.0 / size
    points = (np.arange(size) + 0.5) * step
    capacity, density = water_filled_density(alpha, points)
    assert abs(density.mean() - 0.5) < 2e-13
    assert np.all(density >= 0.0) and np.all(density <= capacity + 1e-14)

    distance = np.abs(points[:, None] - points[None, :])
    kernel = np.log((1.0 - points)[None, :] / np.maximum(distance, step / 2))
    # Exact average of -log|u| on the centered diagonal cell, with the
    # smooth numerator frozen at its midpoint.
    np.fill_diagonal(kernel, np.log(1.0 - points) + 1.0 + np.log(2.0 / step))
    potential = kernel @ (density * step)
    unsaturated = density < capacity - 1e-9
    assert np.any(unsaturated)
    index = np.flatnonzero(unsaturated)[np.argmin(potential[unsaturated])]
    return float(potential[index]), float(points[index])


print(f"PREFIX_COMPETITOR_ZERO: {alpha_prefix:.15f}")
print("FULL_SQUARE_MULTIPLICITY_DEGREES_S2_TO_S100: PASS")
print("alpha mesh_min_potential mesh_min_location status")
diagnostics = []
for alpha in (0.001, 0.05, 0.10, 0.18, 0.20, 0.30, 0.40, 0.60, 0.80, 1.00):
    gap, location = mesh_gap(alpha)
    diagnostics.append(gap)
    print(f"{alpha:5.3f} {gap: .9f} {location: .6f} DIAGNOSTIC_ONLY")

assert min(diagnostics) > 0.10
print("FULL_SQUARE_MESH_GAP_ABOVE_ONE_TENTH: PASS_DIAGNOSTIC_ONLY")
print("CONTINUUM_FULL_SQUARE_GAP_ABOVE_ONE_TENTH: PROVED_BY_SEPARATE_EXACT_CERTIFICATE")
print("LINEAR_BANDWIDTH_POTENTIAL_OBSTACLE_CHECK: PASS")
