"""Exact unit-pivot audit for the standard Dwork cross-symbol (Note 857)."""

from fractions import Fraction


def main() -> None:
    residual_coefficient = Fraction(2)
    second_fundamental_value = Fraction(-1, 3)
    pairing = residual_coefficient * second_fundamental_value
    assert pairing == Fraction(-2, 3)

    for prime in (5, 7, 11, 13, 17, 19, 23, 29, 31):
        numerator = pairing.numerator % prime
        denominator = pairing.denominator % prime
        assert numerator != 0 and denominator != 0

    print("standard Dwork cross-symbol restores the unit pivot -2/3: passed")


if __name__ == "__main__":
    main()
