"""Audit the generalized two-log common-kernel optimization."""

from __future__ import annotations

import math

import numpy as np
from numpy.polynomial import polynomial as poly


PHI = np.array([0.0, 1.0 / 6.0, -5.0 / 6.0, 1.0])
DPHI = poly.polyder(PHI)


def critical_roots(x: float) -> list[float]:
    equation = poly.polysub(poly.polymul(DPHI, [-1.0, 1.0]), x * PHI)
    roots = poly.polyroots(equation)
    real_roots = sorted(root.real for root in roots if abs(root.imag) < 1e-10)
    assert len(real_roots) == 3
    alpha, beta, gamma = real_roots
    assert 0.0 < alpha < 1.0 / 3.0 < beta < 0.5 < 1.0 < gamma
    return real_roots


def potential(t: float, x: float) -> float:
    return math.log(abs(poly.polyval(t, PHI))) - x * math.log(abs(t - 1.0))


def normalized_gap(x: float) -> tuple[float, float, float]:
    alpha, beta, gamma = critical_roots(x)
    first_error = potential(alpha, x)
    second_error = potential(beta, x)
    assert first_error > second_error
    gap = potential(gamma, x) - first_error
    return gap / max(x, 3.0 - x), gap, first_error - second_error


def main() -> None:
    optimum, gap, error_margin = normalized_gap(1.5)
    assert abs(optimum - 3.9732162690982873) < 2e-14
    assert error_margin > 0.59

    print("balanced ratio x=3/2")
    print(f"gap={gap:.15f}")
    print(f"gap/width={optimum:.15f}")
    print()
    print("best integer exponent pairs with A<=30")

    rows: list[tuple[float, int, int]] = []
    for a in range(1, 31):
        for b in range(1, 3 * a):
            ratio, _, _ = normalized_gap(b / a)
            rows.append((ratio, a, b))

    rows.sort(reverse=True)
    for ratio, a, b in rows[:15]:
        print(f"A={a:2d} B={b:2d} B/A={b/a:5.3f} gap/width={ratio:.12f}")
        assert ratio <= optimum + 2e-12


if __name__ == "__main__":
    main()
