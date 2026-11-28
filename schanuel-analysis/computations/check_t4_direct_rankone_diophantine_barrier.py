"""Exact checks for the direct rank-one Diophantine audit."""

from __future__ import annotations

from itertools import combinations
from math import factorial, gcd, lcm
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-DIRECT-RANKONE-DIOPHANTINE-BARRIER-AUDIT.md"


def jet_matrix(m: int, w: int, t: int) -> sp.Matrix:
    return sp.Matrix(
        [
            [
                0 if h < i else factorial(h) // factorial(h - i) * j ** (h - i)
                for j in range(w)
                for i in range(m)
            ]
            for h in range(t)
        ]
    )


def primitive_integer_vector(vector: sp.Matrix) -> sp.Matrix:
    denominator = sp.ilcm(*[entry.q for entry in vector])
    entries = [int(entry * denominator) for entry in vector]
    content = gcd(*[abs(entry) for entry in entries])
    return sp.Matrix([entry // content for entry in entries])


def gcd_maximal_minors(matrix: sp.Matrix) -> int:
    value = 0
    for columns in combinations(range(matrix.cols), matrix.rows):
        value = gcd(value, abs(int(matrix[:, columns].det())))
    return value


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "DIRECT_DIOPHANTINE_ENERGY_IDENTITY:                 PROVED",
        "RATIONAL_KERNEL_BASIS_NORM_CRITERION:               PROVED",
        "FALLING_FACTORIAL_FULL_ORDER_DENOMINATOR:           lcm(1,...,T-1)",
        "RAW_TO_HASSE_DIAGONAL_DENOMINATOR:                  (m-1)!",
        "FALLING_FACTORIAL_CLEARING_IS_SUBCRITICAL:          FALSE",
        "CANONICAL_RESIDUE_BOUNDARY_HEIGHT_IS_SUBCRITICAL:   FALSE",
        "FINITE_EXACT_SEMISTABILITY_COUNTEREXAMPLE:          PROVED",
        "ACTIVE_ASYMPTOTIC_RANK_ONE_COUNTEREXAMPLE:          NOT_PROVED",
        "ACTIVE_RANK_ONE_NEAR_SEMISTABILITY:                 OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def check_energy_identity_and_basis_criterion() -> None:
    x = sp.symbols("x")
    for m, w, t in ((2, 4, 5), (2, 5, 6), (3, 4, 7)):
        jets = jet_matrix(m, w, t)
        y = sp.Matrix([(-1) ** k * (k + 2) for k in range(m * w)])
        coefficients = (jets * jets.T).inv() * jets * y
        polynomial = sum(coefficients[h] * x**h for h in range(t))
        errors = sp.Matrix(
            [
                y[j * m + i] - sp.diff(polynomial, x, i).subs(x, j)
                for j in range(w)
                for i in range(m)
            ]
        )
        projection = sp.eye(m * w) - jets.T * (jets * jets.T).inv() * jets
        assert errors == projection * y
        assert sp.factor((errors.T * errors)[0] - (y.T * projection * y)[0]) == 0

        # Any rational kernel basis detects every nonzero quotient class.
        kernel = [primitive_integer_vector(vector) for vector in jets.nullspace()]
        if projection * y != sp.zeros(m * w, 1):
            detecting = [vector for vector in kernel if (vector.T * y)[0] != 0]
            assert detecting
            bound = min(
                sp.sqrt((vector.T * vector)[0]) * sp.sqrt((errors.T * errors)[0])
                for vector in detecting
            )
            assert bound >= 1


def check_falling_factorial_denominator() -> None:
    # In the binomial/falling-factorial basis, Delta is the nilpotent shift
    # and D=log(1+Delta)=sum (-1)^(k-1) Delta^k/k exactly in degree < n.
    for n in range(3, 14):
        delta = sp.zeros(n)
        for i in range(n - 1):
            delta[i, i + 1] = 1
        derivative = sp.zeros(n)
        for k in range(1, n):
            derivative += sp.Rational((-1) ** (k - 1), k) * delta**k
        assert derivative.exp() == sp.eye(n) + delta
        denominator = sp.ilcm(*[entry.q for entry in derivative])
        assert denominator == lcm(*range(1, n))

    # Replacing the literal raw derivatives by Hasse derivatives is the
    # diagonal rescaling diag(1/i!); its exact common denominator is (m-1)!.
    for m in range(2, 14):
        hasse_scaling = sp.diag(*[sp.Rational(1, factorial(i)) for i in range(m)])
        denominator = sp.ilcm(*[entry.q for entry in hasse_scaling])
        assert denominator == factorial(m - 1)


def check_residue_boundary_height() -> None:
    # Clearing the endpoint factorials in the highest principal-part layer
    # gives the primitive vector (binom(w-1,j)^m)_j.
    for m, w in ((2, 6), (3, 7), (4, 8), (5, 9)):
        vector = [sp.binomial(w - 1, j) ** m for j in range(w)]
        assert gcd(*[int(value) for value in vector]) == 1
        assert max(vector) == sp.binomial(w - 1, (w - 1) // 2) ** m
        assert max(vector) >= (sp.Rational(2 ** (w - 1), w)) ** m


def check_finite_counterexample_and_scales() -> None:
    jets = jet_matrix(2, 6, 4)
    y = sp.Matrix([44, -30, 20, -18, 7, -9, 1, -3, 0, 0, 0, 0])
    projection = sp.eye(12) - jets.T * (jets * jets.T).inv() * jets
    norm_squared = sp.factor((y.T * projection * y)[0])
    assert norm_squared == sp.Rational(416, 4825)
    g = gcd_maximal_minors(jets)
    covol_squared = sp.factor((jets * jets.T).det() / g**2)
    assert covol_squared == 6991425
    d = jets.cols - jets.rows
    assert norm_squared**d * covol_squared < 1

    m_power = sp.Rational(6, 5)
    t_power = sp.Rational(27, 20)
    w_power = sp.Rational(11, 20)
    d_power = m_power + w_power
    sigma_power = sp.Rational(27, 10) - d_power
    assert sigma_power == sp.Rational(19, 20)
    assert t_power > 1 and m_power > 1
    assert m_power + w_power == sp.Rational(7, 4) > 1
    assert sigma_power < 1


def main() -> None:
    require_markers()
    check_energy_identity_and_basis_criterion()
    check_falling_factorial_denominator()
    check_residue_boundary_height()
    check_finite_counterexample_and_scales()
    print("PASS: direct rank-one identity and two exact subcriticality barriers")


if __name__ == "__main__":
    main()
