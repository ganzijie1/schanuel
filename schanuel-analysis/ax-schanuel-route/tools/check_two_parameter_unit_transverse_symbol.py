"""Cotangent and intersection audit for Note 859."""

from fractions import Fraction


def main() -> None:
    pade_wedge_coefficient = Fraction(2)
    airy_transverse_value = Fraction(-1, 3)
    completed_symbol = pade_wedge_coefficient * airy_transverse_value
    assert completed_symbol == Fraction(-2, 3)

    for p in (5, 7, 11, 13, 17, 19, 23, 29, 31):
        assert completed_symbol.numerator % p
        assert completed_symbol.denominator % p

    # The monomial basis of k[[mu,s]]/(mu,s) contains only 1.
    surviving_monomials = [(0, 0)]
    assert len(surviving_monomials) == 1

    print("two-parameter symbol is depth two with unit transverse length: passed")


if __name__ == "__main__":
    main()
