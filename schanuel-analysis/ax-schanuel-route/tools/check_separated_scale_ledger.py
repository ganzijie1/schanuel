"""Exact rational-coefficient audit of the separated-scale ledger."""

from fractions import Fraction


def main() -> None:
    finite_high = Fraction(2, 3)
    complex_weight = Fraction(1, 2)
    margin = finite_high - complex_weight
    assert margin == Fraction(1, 6)

    # If T log(q) >= C L log(L) with C>6A/log(q), the leading coefficient
    # margin*C-A is positive. Test this algebraically after absorbing log(q)
    # into the scale variable: choose C=6A+1.
    for A in range(1, 30):
        C = 6 * A + 1
        assert margin * C - A == Fraction(1, 6)

    print("separated Pade/Frobenius scale has strict 1/6 leading margin: passed")


if __name__ == "__main__":
    main()

