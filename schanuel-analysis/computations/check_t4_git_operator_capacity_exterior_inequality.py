from fractions import Fraction


def main() -> None:
    u = Fraction(27, 20)
    generic_capacity_power = 2 * u
    threshold = generic_capacity_power - 1

    assert generic_capacity_power == Fraction(27, 10)
    assert threshold == Fraction(17, 10)

    # A loss N^(2u+o(1)) is exp(-q o(N)) only above this strict threshold.
    assert generic_capacity_power < Fraction(18, 10) + 1
    assert not (generic_capacity_power < Fraction(17, 10) + 1)

    print("T4 GIT/operator-capacity exterior inequality audit: PASS")


if __name__ == "__main__":
    main()
