"""Exact checks for the one-flow collapse of the Roy orbit grid."""

from __future__ import annotations

from math import factorial
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "ROY-GRID-ONE-FLOW-HERMITE-COLLAPSE.md"
Z, W, t, x, y = sp.symbols("Z W t x y")


def derivation(poly: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(poly, Z) + W * sp.diff(poly, W))


def iterate_d(poly: sp.Expr, order: int) -> sp.Expr:
    for _ in range(order):
        poly = derivation(poly)
    return sp.expand(poly)


def check_flow_identity() -> None:
    coefficients = sp.symbols("p0:9")
    polynomial = sum(
        coefficients[3 * i + j] * Z**i * W**j
        for i in range(3)
        for j in range(3)
    )
    exponential_curve = polynomial.subs({Z: y + t, W: 3 * sp.exp(t)})
    for order in range(4):
        left = sp.diff(exponential_curve, t, order)
        right = iterate_d(polynomial, order).subs({Z: y + t, W: 3 * sp.exp(t)})
        assert sp.simplify(left - right) == 0


def hermite_matrix(additive_degree: int, spectral_degree: int) -> sp.Matrix:
    rows: list[list[sp.Expr]] = []
    for node in range(spectral_degree + 1):
        for order in range(additive_degree + 1):
            row = []
            for frequency in range(spectral_degree + 1):
                for degree in range(additive_degree + 1):
                    value = 0
                    for lowered in range(min(degree, order) + 1):
                        falling = factorial(degree) // factorial(degree - lowered)
                        value += (
                            sp.binomial(order, lowered)
                            * falling
                            * frequency ** (order - lowered)
                            * (node * x) ** (degree - lowered)
                        )
                    row.append(sp.expand(2 ** (node * frequency) * value))
            rows.append(row)
    return sp.Matrix(rows)


def check_small_determinants() -> None:
    expected = {
        (1, 1): 1 - 2 * x**2,
        (1, 2): 4 * (4 * x - 3) * (12 * x**2 - 4 * x - 3),
        (2, 1): -2 * (x**4 - 12 * x**3 + 12 * x**2 - 2),
    }
    for degrees, target in expected.items():
        determinant = sp.factor(hermite_matrix(*degrees).det())
        assert sp.expand(determinant - target) == 0
        assert abs(float(determinant.subs(x, sp.log(2)))) > 1e-10


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "ROY_GRID_TWO_INDEPENDENT_FLOWS:              FALSE_AT_TARGET",
        "ONE_FLOW_HERMITE_IDENTITY:                   PROVED",
        "FULL_RECTANGULAR_REAL_SAMPLING_MAP:          INJECTIVE",
        "PRIMITIVE_SMITH_PLUCKER_PIVOT_BOUND:         OPEN",
        "SCHANUEL_PROVED:                             FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    check_flow_identity()
    check_small_determinants()
    check_report_contract()
    print("ROY_GRID_ONE_FLOW_HERMITE_COLLAPSE_CHECK=PASS")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
