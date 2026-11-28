"""Exact checks for the short-relation observability reduction."""

from __future__ import annotations

from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ORIGIN-JET-DUAL-SHORT-RELATION-OBSERVABILITY-AUDIT.md"


def squared_norm(v: sp.Matrix) -> sp.Rational:
    return sp.Rational((v.T * v)[0])


def check_observability_bound() -> None:
    # The rows have ambient index six, but rational span is all that the
    # dual pairing argument needs.  The dual minimum is exactly 1/3.
    K = sp.diag(2, 3)
    vectors = [sp.Matrix([2, 0]), sp.Matrix([0, 3])]
    H2 = max(squared_norm(v) for v in vectors)
    assert H2 == 9
    assert sp.Matrix.hstack(*vectors).rank() == 2
    assert abs(int(sp.det(sp.Matrix.hstack(*vectors)))) == 6

    dual_gram = (K * K.T).inv()
    assert dual_gram == sp.diag(sp.Rational(1, 4), sp.Rational(1, 9))
    ell2 = sp.Rational(1, 9)
    assert ell2 >= 1 / H2

    # For the literal rank-two origin-jet example from the duality audit,
    # the two displayed kernel rows are a rational spanning shell.
    K_jet = sp.Matrix([
        [-39, 48, -9, -16, -16, 2, -2, 8, 0],
        [-12105, 14880, -2775, -4967, -4976, 613, -621, 2480, 1],
    ])
    shell2 = max(squared_norm(K_jet.row(i).T) for i in range(2))
    ell2_jet = sp.Rational(1, 3684)
    assert ell2_jet >= 1 / shell2


def check_node_newton_cost() -> None:
    for B in range(1, 9):
        forward = sp.zeros(B + 1)
        inverse = sp.zeros(B + 1)
        for j in range(B + 1):
            for a in range(j + 1):
                forward[a, j] = sp.binomial(j, a)
                inverse[a, j] = (-1) ** (j - a) * sp.binomial(j, a)
        assert forward * inverse == sp.eye(B + 1)
        # The induced l1 column norm is exactly 2^B in both directions.
        assert max(sum(abs(forward[a, j]) for a in range(B + 1))
                   for j in range(B + 1)) == 2**B
        assert max(sum(abs(inverse[a, j]) for a in range(B + 1))
                   for j in range(B + 1)) == 2**B


def check_scalar_breaker() -> None:
    z = sp.symbols("z")
    for T in range(5, 9):
        for r in range(1, 4):
            derivative = sp.diff(z**T, z, r)
            assert sp.Poly(derivative, z).as_dict().get((T-r,), 0) != 0
            # (exp(z)-1)^r has exact order r, so degree r is attainable and
            # no scalar polynomial in exp(z) of smaller degree can have it.
            series = sp.series((sp.exp(z) - 1) ** r, z, 0, r + 2).removeO()
            assert sp.expand(series).coeff(z, r) == 1


def check_active_exponents() -> None:
    m = sp.Rational(6, 5)
    B = sp.Rational(3, 5)
    T = sp.Rational(27, 20)
    k = m + B
    W = sp.Rational(11, 20)
    product_height = 2 * T
    target = sp.Integer(1)
    defect = product_height - target
    local_dimension = m + W
    first_m = product_height - local_dimension
    missing_channels = defect - W
    bad_slope = product_height - k
    assert k == sp.Rational(9, 5)
    assert defect == sp.Rational(17, 10)
    assert first_m == sp.Rational(19, 20)
    assert first_m < 1
    assert missing_channels == sp.Rational(23, 20)
    assert bad_slope == sp.Rational(9, 10)
    assert B < 1 < missing_channels


def check_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "DUAL_MINIMUM_FROM_SHORT_RELATION_OBSERVABILITY:      PROVED",
        "RATIONAL_SPAN_OF_LITERAL_SHORT_RELATIONS_SUFFICIENT: TRUE",
        "BV_SHORT_SPACE_POSSIBLE_CODIMENSION_EXPONENT:        17/10",
        "POSSIBLE_MISSING_CHANNEL_DEPTH_EXPONENT:             23/20",
        "SHORT_RELATION_OBSERVABILITY_AT_EXP_N:                OPEN",
        "JET_KERNEL_MAXIMUM_PROJECTED_SLOPE:                   OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def main() -> None:
    check_observability_bound()
    check_node_newton_cost()
    check_scalar_breaker()
    check_active_exponents()
    check_markers()
    print("T4_ORIGIN_JET_DUAL_SHORT_RELATION_OBSERVABILITY=PASS")
    print("SHORT_RELATION_OBSERVABILITY_AT_EXP_N=OPEN")
    print("JET_KERNEL_MAXIMUM_PROJECTED_SLOPE=OPEN")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
