"""Rational slope ledger for Note 878."""

from fractions import Fraction


def main() -> None:
    low = Fraction(1, 3)
    high = Fraction(2, 3)
    complex_weight = Fraction(1, 2)

    old_katz_cost = complex_weight - low
    high_margin = high - complex_weight
    assert old_katz_cost == high_margin == Fraction(1, 6)
    assert high_margin - old_katz_cost == 0

    cartan_internal_cost = Fraction(0)
    reopened_margin = high_margin - cartan_internal_cost
    assert reopened_margin == Fraction(1, 6)

    for blocks in range(1, 50):
        depth = 3 * blocks
        assert reopened_margin * depth == Fraction(blocks, 2)

    print("conditional marked-Cartan one-sixth slope ledger: passed")


if __name__ == "__main__":
    main()
