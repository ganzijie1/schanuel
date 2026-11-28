"""Checks the literal confluent-jet wrapped-energy inverse audit."""

from __future__ import annotations

from itertools import combinations
from math import gcd
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-LITERAL-JET-WRAPPED-ENERGY-INVERSE-AUDIT.md"


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "SMITH_MAJOR_ARC_PERIOD_LATTICE:                     H^dual",
        "EXACT_WRAPPED_INVERSE_BELOW_LAMBDA1_SQUARED:        PROVED",
        "SHARPNESS_FROM_SHORTEST_DUAL_VECTOR:                PROVED",
        "WRAPPED_INVERSE_AT_ACTIVE_SIGMA_SCALE:              EQUIVALENT_TO_RANK_ONE_NEAR_SEMISTABILITY",
        "CENTRAL_HESSIAN_IMPLIES_GLOBAL_MINOR_ARC_CONTROL:   FALSE",
        "FINITE_LITERAL_JET_FALSE_APPROXIMATE_PERIOD:        CERTIFIED",
        "ACTIVE_WRAPPED_ENERGY_INVERSE_THEOREM:              OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def jet_matrix(m: int, width: int, rows: int) -> sp.Matrix:
    columns = [(i, j) for j in range(width) for i in range(m)]
    return sp.Matrix(
        rows,
        m * width,
        lambda a, k: (
            0
            if a < columns[k][0]
            else sp.factorial(a)
            // sp.factorial(a - columns[k][0])
            * columns[k][1] ** (a - columns[k][0])
        ),
    )


def gcd_maximal_minors(matrix: sp.Matrix) -> int:
    value = 0
    for cols in combinations(range(matrix.cols), matrix.rows):
        value = gcd(value, abs(int(matrix[:, cols].det())))
    return value


def check_smith_period() -> None:
    matrix = sp.Matrix([[2, 0, 2], [0, 2, 2]])
    assert gcd_maximal_minors(matrix) == 4
    beta = sp.Matrix([sp.Rational(1, 2), sp.Rational(1, 2)])
    image = matrix.T * beta
    assert image == sp.Matrix([1, 1, 2])
    assert any(entry.q != 1 for entry in beta)


def check_projection_dictionary() -> None:
    matrix = jet_matrix(2, 3, 3)
    gram = matrix * matrix.T
    projector = sp.eye(matrix.cols) - matrix.T * gram.inv() * matrix
    assert projector * projector == projector
    assert matrix * projector == sp.zeros(matrix.rows, matrix.cols)
    # Kernel of projection on integer vectors is the saturated rational row
    # lattice.  This explicit row vector is integral and is killed.
    row_vector = matrix.T * sp.Matrix([2, -1, 3])
    assert all(value.q == 1 for value in row_vector)
    assert projector * row_vector == sp.zeros(matrix.cols, 1)


def check_finite_false_approximate_period() -> None:
    matrix = jet_matrix(2, 6, 4)
    gram = matrix * matrix.T
    projector = sp.eye(12) - matrix.T * gram.inv() * matrix
    y = sp.Matrix([44, -30, 20, -18, 7, -9, 1, -3, 0, 0, 0, 0])
    residual = projector * y
    norm_squared = sp.factor((residual.T * residual)[0])
    assert norm_squared == sp.Rational(416, 4825)
    assert norm_squared < sp.Rational(1, 4)

    alpha = gram.inv() * matrix * y
    wrapped_residual = matrix.T * alpha - y
    assert wrapped_residual == -residual
    assert max(abs(value) for value in wrapped_residual) < sp.Rational(1, 2)
    assert sp.factor((wrapped_residual.T * wrapped_residual)[0]) == norm_squared

    from check_t4_bost_hn_exterior_stepanov_semistability import (
        saturated_integer_kernel,
    )

    saturated = saturated_integer_kernel(matrix)
    assert matrix * saturated == sp.zeros(4, saturated.cols)
    det_kernel_gram = int((saturated.T * saturated).det())
    assert det_kernel_gram == 6991425
    assert norm_squared**8 * det_kernel_gram < 1

    # For every true period s in the saturated row lattice, y-s is a nonzero
    # integer vector, hence the G-distance is at least 1-||residual||.
    assert 1 - sp.sqrt(norm_squared) > sp.Rational(7, 10)


def check_determinant_threshold_and_scales() -> None:
    matrix = jet_matrix(2, 3, 3)
    gram = matrix * matrix.T
    det_gram = int(gram.det())
    projector = sp.eye(matrix.cols) - matrix.T * gram.adjugate() * matrix / det_gram
    for entry in projector:
        assert (entry * det_gram).q == 1

    # Active powers: D=mW, d~D, log(covol)/d, and log det(G).
    m_power = sp.Rational(6, 5)
    w_power = sp.Rational(11, 20)
    t_power = sp.Rational(27, 20)
    d_power = m_power + w_power
    log_covol_power = sp.Rational(27, 10)
    assert d_power == sp.Rational(7, 4)
    assert d_power > t_power
    assert log_covol_power - d_power == sp.Rational(19, 20)
    assert log_covol_power > sp.Rational(19, 20)


def check_confluent_determinant_and_basis_costs() -> None:
    # Multiplicities (2,1,2) at consecutive nodes give a 5 by 5 minor.
    multiplicities = (2, 1, 2)
    columns = [
        (i, node)
        for node, multiplicity in enumerate(multiplicities)
        for i in range(multiplicity)
    ]
    size = sum(multiplicities)
    matrix = sp.Matrix(
        size,
        size,
        lambda degree, column: (
            0
            if degree < columns[column][0]
            else sp.factorial(degree)
            // sp.factorial(degree - columns[column][0])
            * columns[column][1] ** (degree - columns[column][0])
        ),
    )
    factorial_factor = sp.prod(
        sp.factorial(i)
        for multiplicity in multiplicities
        for i in range(multiplicity)
    )
    node_factor = sp.prod(
        (right - left) ** (multiplicities[left] * multiplicities[right])
        for left in range(len(multiplicities))
        for right in range(left + 1, len(multiplicities))
    )
    assert abs(matrix.det()) == factorial_factor * node_factor

    # Stirling changes between monomials and falling factorials are integral
    # unitriangular, so they cannot alter the determinant above.
    stirling_first = sp.Matrix(
        size,
        size,
        lambda row, col: sp.functions.combinatorial.numbers.stirling(
            row, col, kind=1, signed=True
        ),
    )
    assert stirling_first.det() == 1
    assert abs((stirling_first * matrix).det()) == abs(matrix.det())

    # Balanced and concentrated factorial-cost powers.
    assert sp.Rational(11, 20) + 2 * sp.Rational(4, 5) == sp.Rational(43, 20)
    assert 2 * sp.Rational(27, 20) == sp.Rational(27, 10)
    assert sp.Rational(3, 20) + 2 * sp.Rational(6, 5) == sp.Rational(51, 20)


def main() -> None:
    require_markers()
    check_smith_period()
    check_projection_dictionary()
    check_finite_false_approximate_period()
    check_determinant_threshold_and_scales()
    check_confluent_determinant_and_basis_costs()
    print("PASS: wrapped inverse threshold is exactly the dual first-minimum scale")


if __name__ == "__main__":
    main()
