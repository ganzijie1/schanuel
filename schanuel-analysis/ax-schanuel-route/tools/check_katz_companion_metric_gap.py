"""Exact slope audit for the Katz/companion metric gap in Note 847."""

from fractions import Fraction


def main() -> None:
    katz_finite_and_arch = Fraction(1, 3)
    companion_first_arch = Fraction(1, 2)
    companion_high_finite = Fraction(2, 3)

    comparison_cost = companion_first_arch - katz_finite_and_arch
    proposed_margin = companion_high_finite - companion_first_arch
    assert comparison_cost == Fraction(1, 6)
    assert proposed_margin == Fraction(1, 6)
    assert proposed_margin - comparison_cost == 0

    print("standard Katz metric exactly consumes the Airy 1/6 margin: passed")


if __name__ == "__main__":
    main()

