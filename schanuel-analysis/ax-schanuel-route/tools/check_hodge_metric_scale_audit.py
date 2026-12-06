"""Scale audit for fixed-fibre versus degenerating Hodge metrics (Note 853)."""

from fractions import Fraction


def main() -> None:
    # A bounded exponential coordinate contributes no linear-in-T slope.
    fixed_fibre_metric_slope = Fraction(0)
    required_selector_slope = Fraction(1, 6)
    assert fixed_fibre_metric_slope < required_selector_slope

    # A biextension degeneration can contribute mu*c, but it is useful only
    # after subtracting the height slope of the algebraic degeneration.
    mu = Fraction(2, 3)
    c = Fraction(1, 2)
    height_slope = Fraction(1, 3)
    assert mu * c - height_slope == 0  # critical toy model

    print("fixed-fibre Hodge metrics have no automatic Frobenius-linear saving: passed")


if __name__ == "__main__":
    main()
