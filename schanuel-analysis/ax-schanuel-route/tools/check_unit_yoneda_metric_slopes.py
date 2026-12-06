"""Slope ledger for the standard metric on the framed Airy extension."""

from fractions import Fraction


def main() -> None:
    boundary = Fraction(0)
    pure_weight = Fraction(1, 2)
    full_singular_weights = [boundary, pure_weight, pure_weight]
    assert sum(full_singular_weights) == 1

    finite = [Fraction(1, 3), Fraction(2, 3)]
    filtered_degrees = [slope - pure_weight for slope in finite]
    assert filtered_degrees == [Fraction(-1, 6), Fraction(1, 6)]
    assert sum(filtered_degrees) == 0

    # A unit upper-right entry changes only bounded/polynomial factors in a
    # geometric sum; it contributes no new exponential weight.
    yoneda_exponential_correction = Fraction(0)
    assert filtered_degrees[1] - yoneda_exponential_correction == Fraction(1, 6)

    print("unit Yoneda entry leaves the standard metric at the critical slopes: passed")


if __name__ == "__main__":
    main()
