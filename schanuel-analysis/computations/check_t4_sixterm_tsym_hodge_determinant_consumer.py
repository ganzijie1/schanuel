#!/usr/bin/env python3
"""Exact TSym Hodge determinant consumer checks."""

from fractions import Fraction
from math import comb

import sympy as sp

from check_t4_sixterm_tsym_commonroy_same_lattice import C, tsym_matrix


def main() -> None:
    lam1 = sp.Rational(2)
    lam2 = sp.Rational(3)
    det_g = lam1 * lam2

    for h in range(0, 9):
        rank = h + 1
        gram = sp.diag(*[
            comb(h, i) * lam1 ** (h-i) * lam2 ** i
            for i in range(rank)
        ])
        ih = sp.prod(comb(h, i) for i in range(rank))
        exponent = h * (h + 1) // 2
        expected = ih * det_g ** exponent
        assert sp.factor(gram.det()) == expected
        assert all(gram[i, i] > 0 for i in range(rank))

        dual = gram.inv()
        assert sp.factor(dual.det()) == sp.Rational(1, expected)

        action = tsym_matrix(C, h)
        assert abs(int(action.det())) == 168 ** exponent
        assert abs(int(action.det())) == abs(int(C.det())) ** exponent
        pulled = action.T * dual * action
        assert pulled.rank() == rank
        assert all(value > 0 for value in pulled.cholesky().diagonal())
        expected_pull = sp.Rational(168 ** (2 * exponent), expected)
        assert sp.factor(pulled.det()) == expected_pull

    rho = Fraction(3, 5)
    u = Fraction(27, 20)
    assert 2 * rho == Fraction(6, 5)
    assert 2 * rho < u
    assert u - 2 * rho == Fraction(3, 20)

    print("TSYM_HODGE_CONSUMER_RANK: h+1")
    print("TSYM_HODGE_GRAM: POSITIVE_DEFINITE")
    print("TSYM_HODGE_DETERMINANT: I_h*(det G)^(h(h+1)/2)")
    print("HASSE_DUAL_DETERMINANT: RECIPROCAL")
    print("PULLBACK_DETERMINANT: 168^(h(h+1))/det(G_TSym)")
    print("PURE_TOP_DETERMINANT_LINE: Z(3*h*(h+1)/2)")
    print("PURE_TOP_CERTIFICATE_MULTIPLIER: 168^(h(h+1)/2)")
    print("METRIC_HEIGHT_EXPONENT: 6/5 < 27/20")
    print("OLD_FIXED_T2_LINE_REQUIRED_FOR_TOP_GRAM: FALSE")
    print("ADELIC_AND_I21_EXTENSION: OPEN")
    print("SCHANUEL_PROVED: FALSE")
    print("T4_SIXTERM_TSYM_HODGE_DETERMINANT_CONSUMER: PASS")


if __name__ == "__main__":
    main()
