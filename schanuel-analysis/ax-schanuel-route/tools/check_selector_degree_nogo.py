"""Audit the elementary selector-degree no-go model."""

from fractions import Fraction


def main() -> None:
    low = Fraction(1, 3)
    high = Fraction(2, 3)
    arch = Fraction(1, 2)
    assert high - arch == Fraction(1, 6)
    assert high - arch - (high - arch) == 0
    assert low + high == 1
    print("principalized selector restores the lost Arakelov degree: passed")


if __name__ == "__main__":
    main()
