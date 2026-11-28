"""Audit the constrained-equilibrium corner potential optimization.

Exact arithmetic certifies the constant inequality.  Quadrature and the
finite-dimensional variational problem are diagnostics only.
"""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path

import mpmath as mp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-CONSTRAINED-EQUILIBRIUM-POTENTIAL-OPTIMIZATION-AUDIT.md"


def add_interval(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]):
    return a[0] + b[0], a[1] + b[1]


def scale_interval(c: Fraction, a: tuple[Fraction, Fraction]):
    values = c * a[0], c * a[1]
    return min(values), max(values)


def log_interval(value: Fraction, terms: int = 80) -> tuple[Fraction, Fraction]:
    """Rigorous bounds using log(y)=2*atanh((y-1)/(y+1))."""
    assert value > 0
    exponent = 0
    reduced = value
    while reduced < 1:
        reduced *= 2
        exponent -= 1
    while reduced >= 2:
        reduced /= 2
        exponent += 1

    def unit_log(y: Fraction) -> tuple[Fraction, Fraction]:
        z = (y - 1) / (y + 1)
        partial = 2 * sum(
            z ** (2 * k + 1) / (2 * k + 1) for k in range(terms)
        )
        remainder = (
            2 * z ** (2 * terms + 1)
            / ((2 * terms + 1) * (1 - z * z))
        )
        return partial, partial + remainder

    return add_interval(
        unit_log(reduced),
        scale_interval(Fraction(exponent), unit_log(Fraction(2))),
    )


def exact_gap_check() -> None:
    log3 = log_interval(Fraction(3))
    log2 = log_interval(Fraction(2))
    gap = add_interval(scale_interval(Fraction(3, 4), log3),
                       scale_interval(Fraction(-1), log2))
    assert gap[0] > Fraction(13, 100)
    assert gap[1] < Fraction(131, 1000)
    print("EXACT: 13/100 < 3/4 log(3)-log(2) < 131/1000")


def density(c: mp.mpf, x: mp.mpf) -> mp.mpf:
    d = mp.sqrt(1 - c * c)
    u = 2 * x - 1
    if abs(u) >= d:
        return mp.mpf(1)
    return 2 / mp.pi * mp.asin(c / mp.sqrt(1 - u * u))


def h(t: mp.mpf) -> mp.mpf:
    return t * mp.log(abs(t)) - t if t else mp.mpf(0)


def potential_by_quadrature(c: mp.mpf, x: mp.mpf) -> mp.mpf:
    d = mp.sqrt(1 - c * c)
    a = (1 - d) / 2
    b = 1 - a
    points = sorted(set([mp.mpf(0), a, x, b, mp.mpf(1)]))
    total = mp.mpf(0)
    for left, right in zip(points, points[1:]):
        if right > left:
            total += mp.quad(lambda y: density(c, y) * mp.log(abs(x-y)),
                             [left, right])
    return total


def analytic_and_quadrature_checks() -> None:
    mp.mp.dps = 50
    c = mp.mpf("0.5")
    d = mp.sqrt(1-c*c)
    a = (1-d)/2
    b = 1-a

    mass = mp.quad(lambda x: density(c, x), [0, a, mp.mpf("0.5"), b, 1])
    assert abs(mass-c) < mp.mpf("1e-35")

    samples = [a, (2*a+b)/3, mp.mpf("0.5"), (a+2*b)/3, b]
    values = [potential_by_quadrature(c, x) for x in samples]
    assert max(values)-min(values) < mp.mpf("1e-25")
    endpoint = potential_by_quadrature(c, mp.mpf(1))
    exact_gap = mp.mpf(3)/4*mp.log(3)-mp.log(2)
    assert abs(endpoint-values[2]-exact_gap) < mp.mpf("1e-25")
    print("NUMERICAL QUADRATURE: mass=", mp.nstr(mass, 18))
    print("NUMERICAL QUADRATURE: gap=", mp.nstr(endpoint-values[2], 18))


def cell_log_integral(x: float, left: float, right: float) -> float:
    """Integral_left^right log|x-y|dy, including x inside the cell."""
    def hf(t: float) -> float:
        return t * mp.log(abs(t)) - t if t else 0.0
    return float(hf(x-left)-hf(x-right))


def lp_diagnostic(n: int) -> tuple[float, int]:
    """Numerical marked-point maximin with symmetric saturated edge cells."""
    try:
        import numpy as np
        from scipy.optimize import linprog
    except ImportError:
        print("NUMERICAL LP: skipped (numpy/scipy unavailable)")
        return float("nan"), -1

    centers = (np.arange(n)+0.5)/n
    kernel = np.empty((n+1, n), dtype=float)
    for i, x in enumerate(list(centers)+[1.0]):
        for j in range(n):
            kernel[i, j] = cell_log_integral(x, j/n, (j+1)/n)

    best = (-1e100, -1)
    predicted = (2-mp.sqrt(3))/4
    center_k = int(mp.nint(n*predicted))
    for k in range(max(1, center_k-2), center_k+3):
        free_rows = range(k, n-k)
        # Variables are alpha_0,...,alpha_(n-1),t; maximize t.
        a_ub = np.empty((n-2*k, n+1), dtype=float)
        for row, i in enumerate(free_rows):
            diff = kernel[n]-kernel[i]
            a_ub[row, :n] = -diff
            a_ub[row, n] = 1.0
        b_ub = np.zeros(n-2*k)
        a_eq = np.zeros((1, n+1))
        a_eq[0, :n] = 1.0
        bounds = [(1.0, 1.0) if j < k or j >= n-k else (0.0, 1.0)
                  for j in range(n)] + [(None, None)]
        result = linprog(
            np.r_[np.zeros(n), -1.0], A_ub=a_ub, b_ub=b_ub,
            A_eq=a_eq, b_eq=np.array([n/2]), bounds=bounds,
            method="highs",
        )
        assert result.success, result.message
        value = result.x[-1]
        if value > best[0]:
            best = value, k
    return best


def numerical_variation_checks() -> None:
    target = float(mp.mpf(3)/4*mp.log(3)-mp.log(2))
    for n in (40, 80, 120):
        value, k = lp_diagnostic(n)
        if k >= 0:
            # Cell averaging and forcing whole edge cells cause O(1/n) error.
            assert abs(value-target) < 0.025
            print(f"NUMERICAL LP: n={n} edge_cells={k} gap={value:.12f}")


def finite_comparison_check() -> None:
    audited = {
        4: 0.026394164914, 5: 0.018908532785, 6: 0.036215839935,
        7: 0.065918377660, 8: 0.092836844079, 9: 0.100323094431,
        10: 0.105828478580, 11: 0.109413052546, 12: 0.114327364566,
    }
    assert max(audited.values()) < 0.13
    prior = (ROOT / "T4-H3-CORNER-MULTIPLICITY-WEIGHT-BRIDGE-AUDIT.md").read_text(
        encoding="utf-8"
    )
    for value in audited.values():
        assert f"{value:.12f}" in prior
    print("FINITE EXACT-ARITHMETIC AUDIT IMPORT: s=4,...,12 exponents < 0.13")


def report_check() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "CONSTRAINED_EQUILIBRIUM_DENSITY_MASS_HALF:             PROVED",
        "EQUILIBRIUM_ENDPOINT_FREE_BAND_GAP_EXACT:              THREE_QUARTERS_LOG3_MINUS_LOG2",
        "EQUILIBRIUM_GAP_GREATER_THAN_POINT_13:                 PROVED",
        "BOUNDED_DISCREPANCY_MULTIPLICITY_EXPONENT_BELOW_GSTAR: PROVED",
        "FINITE_EVALUATION_EXPONENT_S4_TO_S12_BELOW_GSTAR:      VERIFIED",
        "ALL_ADMISSIBLE_DENSITY_GLOBAL_GAP_MAXIMALITY:           NOT_PROVED",
        "GROWING_CONFLUENCE_CHEBYSHEV_TRANSFER:                 OPEN",
        "ASYMPTOTIC_EVALUATION_EXPONENT_STRICTLY_BELOW_GSTAR:   NOT_PROVED",
        "SCHANUEL_PROVED:                                       FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def main() -> None:
    exact_gap_check()
    analytic_and_quadrature_checks()
    numerical_variation_checks()
    finite_comparison_check()
    report_check()
    print("PASS: constrained-equilibrium potential optimization audit")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
