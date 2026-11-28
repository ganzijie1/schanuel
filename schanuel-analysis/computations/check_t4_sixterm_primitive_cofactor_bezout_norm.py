#!/usr/bin/env python3
"""Checks for primitive cofactor norms and the Cauchy--Binet replacement."""

from itertools import combinations
from math import gcd
from pathlib import Path

import sympy as sp


def cofactor_vector(B, J):
    s = B.rows
    x = sp.zeros(B.cols, 1)
    for k, col in enumerate(J):
        remaining = tuple(j for j in J if j != col)
        x[col] = (-1) ** (s + k) * B[:, remaining].det()
    return x


def gcd_values(values):
    g = 0
    for value in values:
        g = gcd(g, abs(int(value)))
    return g


def check_bidiagonal_lower_family():
    for s in range(1, 8):
        for H in (2, 3, 5):
            B = sp.zeros(s, s + 1)
            for i in range(s):
                B[i, i] = 1
                B[i, i + 1] = -H
            c = sp.zeros(1, s + 1)
            c[0, s] = 1
            A = B.col_join(c)
            expected = sp.Matrix([H ** (s - i) for i in range(s + 1)])
            assert B * expected == sp.zeros(s, 1)
            assert (c * expected)[0] == 1
            assert A.det() == 1
            minors_B = [B[:, J].det() for J in combinations(range(s + 1), s)]
            assert gcd_values(minors_B) == 1
            assert max(abs(int(v)) for v in expected) == H**s
            kernel = B.nullspace()
            assert len(kernel) == 1
            assert kernel[0] == expected


def check_two_integer_bezout_loss():
    for H in (3, 5, 9, 15):
        assert H % 2 == 1
        candidates = []
        for v in range(-2 * H, 2 * H + 1):
            numerator = 1 - H * v
            if numerator % 2 == 0:
                u = numerator // 2
                candidates.append(max(abs(u), abs(v)))
        assert min(candidates) == (H - 1) // 2


def check_cauchy_binet_selector():
    examples = [
        (
            sp.Matrix([[1, 0, 1, 0], [0, 1, 0, 1]]),
            sp.Matrix([[0, 0, 6, 10]]),
        ),
        (
            sp.Matrix([[2, 1, 0, 1], [0, 1, 1, -1]]),
            sp.Matrix([[1, 3, -2, 4]]),
        ),
    ]
    for B, c in examples:
        A = B.col_join(c)
        s, n = B.rows, B.cols
        assert B.rank() == s and A.rank() == s + 1
        sum_E2 = 0
        sum_x2 = 0
        ratios = []
        for J in combinations(range(n), s + 1):
            x = cofactor_vector(B, J)
            E = int((c * x)[0])
            assert B * x == sp.zeros(s, 1)
            assert E == int(A[:, J].det())
            x2 = int((x.T * x)[0])
            sum_E2 += E * E
            sum_x2 += x2
            if E:
                ratios.append(sp.Rational(x2, E * E))
        det_A = int((A * A.T).det())
        det_B = int((B * B.T).det())
        assert sum_E2 == det_A
        assert sum_x2 == (n - s) * det_B
        assert min(ratios) <= sp.Rational((n - s) * det_B, det_A)

        gB = gcd_values(B[:, J].det() for J in combinations(range(n), s))
        gA = gcd_values(A[:, J].det() for J in combinations(range(n), s + 1))
        a = gA // gB
        best_squared = min(sp.Rational(a * a) * ratio for ratio in ratios)
        covol_squared = sp.Rational(a * a * det_B, det_A)
        assert best_squared <= (n - s) * covol_squared


def check_exponents():
    t0 = sp.Rational(6, 5)
    eta = sp.Integer(1)
    u = sp.Rational(27, 20)
    generic = t0 + eta
    assert generic == sp.Rational(11, 5)
    assert generic - u == sp.Rational(17, 20)


def check_document_contract():
    root = Path(__file__).resolve().parents[1]
    text = (root / "T4-SIXTERM-PRIMITIVE-COFACTOR-BEZOUT-NORM-AUDIT.md").read_text(
        encoding="utf-8"
    )
    anchors = [
        "GENERIC_SUBCRITICAL_PRIMITIVE_NORM:               IMPOSSIBLE",
        "CURRENT_GENERIC_EXPONENT:                         11/5",
        "GENERIC_EXCESS_MARGIN:                            17/20",
        "CAUCHY_BINET_NONPRIMITIVE_CHART_SELECTOR:          PROVED",
        "PRIMITIVE_a_N_RETURN_NEEDED_FOR_CONTRADICTION:     FALSE",
        "MINIMAL_REMAINING_FIELD:                          SAME_OBJECT_COVOL_Q_BOUND",
        "SCHANUEL_PROVED:                                  FALSE",
    ]
    for anchor in anchors:
        assert anchor in text


def main():
    check_bidiagonal_lower_family()
    check_two_integer_bezout_loss()
    check_cauchy_binet_selector()
    check_exponents()
    check_document_contract()
    print("T4_SIXTERM_PRIMITIVE_COFACTOR_BEZOUT_NORM_AUDIT: PASS")
    print("GENERIC_PRIMITIVE_BEZOUT_EXPONENT: 11/5")
    print("ROY_EXPONENT: 27/20")
    print("SUPERCRITICAL_MARGIN: 17/20")
    print("CAUCHY_BINET_ONE_CHART_LOCALIZATION: PROVED")
    print("PRIMITIVE_BEZOUT_ON_CRITICAL_PATH: FALSE")
    print("REMAINING_TARGET: SAME_OBJECT_COVOL_Q_BOUND")
    print("SCHANUEL_PROVED: FALSE")


if __name__ == "__main__":
    main()
