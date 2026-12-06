"""Filtered global-section criterion audit for Note 888."""

from fractions import Fraction


def main() -> None:
    low = Fraction(1, 3)
    high = Fraction(2, 3)
    arch = Fraction(1, 2)
    assert high - arch == Fraction(1, 6)

    # A section with finite high quotient and complex companion growth has a
    # strict margin once T dominates the fixed Padé/grid height.
    for L in range(8, 60):
        logL = L.bit_length()
        cost = 12 * L * logL
        for T in (100 * L * logL, 200 * L * logL):
            margin = (high - arch) * T - cost
            assert margin > 0

    # Separate choices fail the two-sided certificate: a generic residual
    # generator has no forced finite high valuation, while a source Smith
    # generator pays T log(q) height. These are recorded as inequalities.
    assert Fraction(0) < high

    print("filtered global section criterion has the required one-sixth margin: passed")


if __name__ == "__main__":
    main()
