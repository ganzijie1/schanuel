"""Non-rigorous screens for simple explicit radius certificates.

The script works in the corrected d=5 coordinate T(z)=-z/(1+3z), which sends
the genuine singularity -1/3 to infinity.  It tests two deliberately simple
subdomains: shrunk two-puncture modular covers and an exterior ellipse.
Neither reaches the CDT threshold.  The calculations select candidates only;
they are not interval certifications.
"""

from __future__ import annotations

import itertools
import math
import sys

import mpmath as mp
import numpy as np
from scipy.optimize import differential_evolution

from structured_pullback_family import pair_radius
from structured_pullback_fem import coordinate_pullback, original_punctures


mp.mp.dps = 40


def modular_tau(value: complex) -> complex:
    tau = 1j * mp.ellipk(1 - value) / mp.ellipk(value)
    if mp.im(tau) < 0:
        tau = mp.conj(tau)
    return complex(tau)


def gamma_two_matrices(bound: int) -> tuple[np.ndarray, ...]:
    rows = []
    for a in range(1, bound + 1, 2):
        for b in range(-bound, bound + 1, 2):
            for c in range(-bound, bound + 1, 2):
                numerator = 1 + b * c
                if numerator % a:
                    continue
                d = numerator // a
                if d % 2:
                    rows.append((a, b, c, d))
    matrix = np.asarray(rows, dtype=float)
    return tuple(matrix[:, index] for index in range(4))


def best_two_puncture_score(points: list[complex], bound: int = 50) -> tuple:
    aa, bb, cc, dd = gamma_two_matrices(bound)
    best = None
    for i, j in itertools.combinations(range(len(points)), 2):
        first, second = points[i], points[j]
        tau_zero = modular_tau(-first / (second - first))
        cutoff = 1.0
        worst = None
        for k, point in enumerate(points):
            if k in (i, j):
                continue
            tau_point = modular_tau((point - first) / (second - first))
            orbit = (aa * tau_point + bb) / (cc * tau_point + dd)
            radii = np.abs(
                (orbit - tau_zero) / (orbit - tau_zero.conjugate())
            )
            radius = float(np.min(radii))
            if radius < cutoff:
                cutoff, worst = radius, k
        pair = float(pair_radius(first, second))
        row = (pair * cutoff, pair, cutoff, i, j, worst)
        if best is None or row[0] > best[0]:
            best = row
    return best


def ellipse_radius(parameters: np.ndarray, points: np.ndarray) -> float:
    center, horizontal, vertical = parameters
    containment = ((points.real - center) / horizontal) ** 2
    containment += (points.imag / vertical) ** 2
    if np.max(containment) > 1 or horizontal >= -center:
        return 0.0
    leading = (horizontal + vertical) / 2
    trailing = (horizontal - vertical) / 2
    roots = np.roots([leading, center, trailing])
    exterior = [root for root in roots if abs(root) > 1]
    if not exterior:
        return 0.0
    q = 1 / max(exterior, key=abs)
    derivative = -leading / q**2 + trailing
    return 2 * abs(derivative) * abs(q) * math.log(1 / abs(q))


def optimize_ellipse(points: list[complex]) -> tuple[np.ndarray, float]:
    array = np.asarray(points)

    def objective(parameters: np.ndarray) -> float:
        center, horizontal, vertical = parameters
        containment = ((array.real - center) / horizontal) ** 2
        containment += (array.imag / vertical) ** 2
        violation = np.maximum(containment - 1, 0)
        outside = max(horizontal + center + 1e-5, 0)
        return (
            -ellipse_radius(parameters, array)
            + 1e5 * float(np.sum(violation**2))
            + 1e5 * outside**2
        )

    result = differential_evolution(
        objective,
        [(-30, -0.34), (0.02, 29.5), (0.01, 8)],
        popsize=20,
        maxiter=600,
        tol=1e-10,
        polish=True,
        seed=23,
    )
    return result.x, ellipse_radius(result.x, array)


def main() -> None:
    points = coordinate_pullback(original_punctures(5), -1, 3)
    threshold = math.exp(37 / 160)
    pair = best_two_puncture_score(points)
    ellipse, ellipse_score = optimize_ellipse(points)
    print(f"threshold={threshold:.12f}")
    print(
        "two-puncture score={:.12f} pair-radius={:.12f} cutoff={:.12f} "
        "indices=({}, {}) worst={}".format(*pair)
    )
    print(
        f"ellipse score={ellipse_score:.12f} "
        f"center={ellipse[0]:.12f} a={ellipse[1]:.12f} b={ellipse[2]:.12f}"
    )


if __name__ == "__main__":
    main()
