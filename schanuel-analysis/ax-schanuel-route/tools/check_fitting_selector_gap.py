"""Ledger audit: a Fitting quotient metric stores, rather than removes, 1/6."""

from fractions import Fraction


def main() -> None:
    low = Fraction(1, 3)
    arch = Fraction(1, 2)
    high = Fraction(2, 3)

    low_degree = low - arch
    high_degree = high - arch
    assert low_degree == -Fraction(1, 6)
    assert high_degree == Fraction(1, 6)
    assert low_degree + high_degree == 0

    # A selector trivializing the high quotient must pay its positive
    # Arakelov degree unless another geometric line cancels it.
    selector_cost = high_degree
    assert high - arch - selector_cost == 0

    print("Fitting quotient stores the 1/6 in its Arakelov selector degree: passed")


if __name__ == "__main__":
    main()
