"""Tiny exact checks for the anchored adelic covering reduction."""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from math import comb, factorial, gcd
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-ANCHORED-ADELIC-COVERING-EXACT-REDUCTION-AUDIT.md"


def determinant_divisor(matrix: sp.Matrix) -> int:
    """Gcd of maximal minors for a tiny full-row-rank matrix."""
    rank = matrix.rows
    values = []
    for cols in combinations(range(matrix.cols), rank):
        value = abs(int(matrix[:, cols].det()))
        values.append(value)
    result = 0
    for value in values:
        result = gcd(result, value)
    return result


def endpoint_order(a: sp.Matrix, b: sp.Matrix) -> int:
    return determinant_divisor(a) // determinant_divisor(a.row_join(b))


def falling(h: int, r: int) -> int:
    if r > h:
        return 0
    value = 1
    for term in range(r):
        value *= h - term
    return value


def jet_matrix(s: int) -> tuple[sp.Matrix, sp.Matrix]:
    order = s * s // 2
    columns = []
    for j in range(s):
        for r in range(s):
            columns.append(
                [falling(h, r) * (j ** (h - r) if h >= r else 0) for h in range(order)]
            )
    a = sp.Matrix(order, s * s, lambda h, q: columns[q][h])
    b = sp.Matrix([s**h for h in range(order)])
    return a, b


def check_determinantal_endpoint_order() -> None:
    # 2Z contains 2 but not 1: the endpoint orders are respectively 1 and 2.
    a = sp.Matrix([[2]])
    assert endpoint_order(a, sp.Matrix([2])) == 1
    assert endpoint_order(a, sp.Matrix([1])) == 2

    # A two-row example checks the index ratio beyond rank one.
    diagonal = sp.diag(2, 3)
    assert endpoint_order(diagonal, sp.Matrix([4, 6])) == 1
    assert endpoint_order(diagonal, sp.Matrix([1, 0])) == 2


def check_literal_s2_certificate_and_primitivity() -> None:
    a, b = jet_matrix(2)
    assert a.shape == (2, 4)
    assert endpoint_order(a, b) == 1

    # Ordering is (j,r)=(0,0),(0,1),(1,0),(1,1).
    c = sp.Matrix([0, 0, -1, -1])
    assert a * c == -b
    assert c[0] + c[2] == -1
    assert gcd(*[abs(int(value)) for value in c]) == 1
    assert gcd(*[abs(int(value)) for value in c.col_join(sp.Matrix([1]))]) == 1


def check_smith_cvp_parameterization() -> None:
    # This matrix is already in Smith coordinates.  The endpoint-one fiber
    # is (-2,-2,z), exactly the displayed affine closest-vector form.
    a = sp.Matrix([[2, 0, 0], [0, 3, 0]])
    b = sp.Matrix([4, 6])
    for z in range(-3, 4):
        c = sp.Matrix([-2, -2, z])
        assert a * c == -b
    assert min(max(2, 2, abs(z)) for z in range(-3, 4)) == 2


def check_fibonacci_dual_gap() -> None:
    # A=[5,3], ker_Z(A)=Z(3,-5).  In the induced infinity norm the
    # fundamental interval has radius 5/2.  Bezout vector z=(2,1) obeys
    # z.(3,-5)=1, and its l1 distance to row_R(A) is 1/5.
    g = sp.Matrix([3, -5])
    z = sp.Matrix([2, 1])
    assert int((z.T * g)[0]) == 1

    # The weighted median minimizing |2-5t|+|1-3t| is t=2/5.
    t = Fraction(2, 5)
    distance = abs(Fraction(2) - 5 * t) + abs(Fraction(1) - 3 * t)
    gamma = Fraction(1, 5)
    covering_radius = Fraction(5, 2)
    assert distance == gamma
    assert covering_radius * gamma == Fraction(1, 2)


def check_inverse_hermite_critical_spread() -> None:
    for s in range(2, 10):
        middle = (s - 1) // 2
        q_endpoint = factorial(s - 1) ** s
        q_middle = (factorial(middle) * factorial(s - 1 - middle)) ** s
        assert q_endpoint // q_middle == comb(s - 1, middle) ** s
        # The reciprocal highest-jet weights have the reverse ratio.
        endpoint_weight = Fraction(1, factorial(s - 1) * q_endpoint)
        middle_weight = Fraction(1, factorial(s - 1) * q_middle)
        assert middle_weight / endpoint_weight == comb(s - 1, middle) ** s


def check_report_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = [
        "ENDPOINT_MULTIPLIER_DETERMINANT_DIVISOR_FORMULA:      PROVED",
        "CONSTANT_ROW_IMPLIES_OLD_BLOCK_LOCAL_PRIMITIVITY:     PROVED",
        "DUAL_JET_CODE_GAP_FORMULA:                            PROVED",
        "KANNAN_LOVASZ_TRANSFERENCE_APPLIES:                   PROVED",
        "DIRECT_INVERSE_HERMITE_PARITY_BASIS_SUBCRITICAL:       FALSE",
        "SUBCRITICAL_DUAL_JET_CODE_GAP:                        FALSE_BY_MINOR_RATIO_NOGO",
        "PHASE_SPECIFIC_ENDPOINT_CVP_HEIGHT:                   OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
        "mu_infinity(Lambda_s) gamma_s <=C k^2",
        "Integral jet-code separation (IJCS)",
    ]
    for marker in markers:
        assert marker in text, marker


def main() -> None:
    check_determinantal_endpoint_order()
    check_literal_s2_certificate_and_primitivity()
    check_smith_cvp_parameterization()
    check_fibonacci_dual_gap()
    check_inverse_hermite_critical_spread()
    check_report_markers()
    print("PASS: anchored adelic covering exact reduction")
    print("finite endpoint/primitive conditions: CLOSED")
    print("global integral jet-code separation: FALSE by minor ratio")
    print("phase-specific endpoint CVP: OPEN")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
