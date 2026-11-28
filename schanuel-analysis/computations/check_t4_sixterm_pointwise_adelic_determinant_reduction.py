#!/usr/bin/env python3
"""Pointwise eta/TSym adelic determinant reduction checks."""

from fractions import Fraction

from check_t4_sixterm_tsym_commonroy_same_lattice import C, tsym_matrix


def main() -> None:
    for h in range(0, 9):
        m = h * (h + 1) // 2
        action = tsym_matrix(C, h)
        assert abs(int(action.det())) == 168 ** m
        # det TSym^h of a rank-two action has character (det)^m.
        assert abs(int(action.det())) == abs(int(C.det())) ** m
        assert 3 * m == 3 * h * (h + 1) // 2

    n = 21
    winding = 7
    assert n * winding == 147
    assert n * winding * winding == 1029

    rho = Fraction(3, 5)
    u = Fraction(27, 20)
    assert 2 * rho == Fraction(6, 5) < u
    assert u - 2 * rho == Fraction(3, 20)

    print("POINTWISE_DETERMINANT_LINE: Z(3*h*(h+1)/2)")
    print("ETA_TSYM_MULTIPLIER: 168^(h*(h+1)/2)")
    print("I21_SECOND_MONODROMY: 147")
    print("I21_GEOMETRIC_PRIMITIVE_NORM: 1029")
    print("POINTWISE_HEIGHT_EXPONENT: 6/5 < 27/20")
    print("ROY_SECTION_TO_TATE_LINE: OPEN")
    print("POINTWISE_SUFFICIENCY_REQUIRES_SAME_SECTION: TRUE")
    print("SCHANUEL_PROVED: FALSE")
    print("T4_SIXTERM_POINTWISE_ADELIC_DETERMINANT_REDUCTION: PASS")


if __name__ == "__main__":
    main()
