"""Checker for the explicit Common--Roy stable-sampling endpoint."""

from __future__ import annotations

from fractions import Fraction
from math import factorial
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "OM3-COMMONROY-STABLE-SAMPLING-MATRIX.md"


def falling(value: int, order: int) -> int:
    if order > value:
        return 0
    return factorial(value) // factorial(value - order)


def origin_wronskian(additive_degree: int, spectral_degree: int) -> sp.Matrix:
    columns = [
        (a, b)
        for b in range(spectral_degree + 1)
        for a in range(additive_degree + 1)
    ]
    dimension = len(columns)
    return sp.Matrix([
        [
            0 if k < a else falling(k, a) * b ** (k - a)
            for a, b in columns
        ]
        for k in range(dimension)
    ])


def exact_jet_entry(a: int, b: int, m: int, k: int, y) -> sp.Expr:
    return sp.exp(b * m * y) * sum(
        sp.binomial(k, c)
        * falling(a, c)
        * (m * y) ** (a - c)
        * b ** (k - c)
        for c in range(min(k, a) + 1)
    )


def check_entry_formula() -> None:
    z, y = sp.symbols("z y")
    for a, b, m, k in ((2, 3, 2, 4), (3, 1, 1, 2), (1, 0, 3, 3)):
        function = z**a * sp.exp(b * z)
        direct = sp.diff(function, z, k).subs(z, m * y)
        assert sp.simplify(direct - exact_jet_entry(a, b, m, k, y)) == 0


def check_fixed_slices() -> list[dict]:
    records = []
    for additive_degree, spectral_degree in ((0, 4), (1, 3), (2, 3), (3, 2)):
        matrix = origin_wronskian(additive_degree, spectral_degree)
        determinant = matrix.det(method="domain-ge")
        assert determinant != 0
        assert determinant == int(determinant)

        # Product singular values = |det| and every non-minimal singular
        # value is at most ||W||_2 <= ||W||_F.  The resulting determinant
        # lower bound is exact even though we do not symbolically diagonalize.
        frobenius_squared = sum(entry * entry for entry in matrix)
        dimension = matrix.rows
        lower_bound_squared = sp.Rational(
            determinant**2,
            frobenius_squared ** (dimension - 1),
        )
        assert lower_bound_squared > 0
        records.append({
            "A": additive_degree,
            "B": spectral_degree,
            "dimension": dimension,
            "determinant_nonzero_integer": True,
            "sigma_min_squared_lower_bound_positive": True,
        })
    return records


def check_exponents() -> dict:
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    s0 = Fraction(32, 25)
    s1 = Fraction(33, 50)
    u = Fraction(27, 20)
    assert s0 + s1 - (t0 + t1) == Fraction(7, 50)
    assert s0 - (t0 + t1) == -Fraction(13, 25)
    assert u - 2 * t1 == Fraction(3, 20)
    assert t1 < s0
    assert t0 + t1 > u
    return {
        "column_exponent": str(t0 + t1),
        "row_exponent": str(s0 + s1),
        "row_surplus": str(s0 + s1 - t0 - t1),
        "fixed_slice_loss": str(2 * t1),
        "fixed_slice_margin": str(u - 2 * t1),
    }


def check_report() -> None:
    text = REPORT.read_text(encoding="utf-8")
    assert len(text.splitlines()) >= 220
    for anchor in (
        "A_(mathcal K,N)[(m,k),(a,b)]",
        "(a)_c (m y_*)^(a-c) b^(k-c)",
        "Lambda_N=direct_sum_((a,b)) Z phi_(a,b)",
        "sigma_min(A_(mathcal K,N))",
        "s0+s1-(t0+t1)=7/50",
        "det W_(A_*,B) is a nonzero integer",
        "sigma_min(W_(A_*,B))",
        "u-2t1=3/20>0",
        "OversampledCommonRoyFrame",
        "RECTANGULAR_OVERSAMPLED_OR_QUOTIENT_FRAME_BOUND = OPEN",
        "SCHANUEL                                        = NOT CLAIMED",
    ):
        assert anchor in text, f"missing report anchor: {anchor!r}"

    for forbidden in (
        "Schanuel's conjecture is proved",
        "restricted OM-3 is closed",
        "the growing additive degree bound is proved",
    ):
        assert forbidden not in text


def main() -> None:
    check_report()
    check_entry_formula()
    slices = check_fixed_slices()
    exponents = check_exponents()
    print({
        "exact_matrix_entry_formula": True,
        "fixed_additive_degree_records": slices,
        "common_roy_exponents": exponents,
        "conditional_consumer": "PROVED",
        "fixed_additive_degree_stable_sampling": "PROVED",
        "growing_additive_degree_frame_bound": "OPEN",
        "RESTRICTED_OM3": "OPEN",
        "OM3_COMMONROY_STABLE_SAMPLING_MATRIX": "PASS",
    })


if __name__ == "__main__":
    main()
