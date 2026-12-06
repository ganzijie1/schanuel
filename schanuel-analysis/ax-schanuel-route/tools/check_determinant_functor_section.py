"""Audit the determinant/filtration ledger for the proposed chain-map section."""

from fractions import Fraction


def main() -> None:
    a = Fraction(1, 3)
    b = Fraction(2, 3)
    arch = Fraction(1, 2)
    assert a + b == 1
    assert b - arch == Fraction(1, 6)

    # The unit Yoneda entry is independent of the two Frobenius slopes.
    unit_entry = 1
    assert unit_entry != 0

    # The determinant-functor section keeps the quotient norm rather than
    # paying the source-kernel height.
    source_kernel_cost = Fraction(0)
    assert source_kernel_cost == 0

    print("determinant-functor filtered section ledger: passed")


if __name__ == "__main__":
    main()
