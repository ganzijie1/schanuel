"""Exact exponent and valuation ledger for Note 823."""

from fractions import Fraction


def main() -> None:
    # x-x0=N^a*xi. Matching y''=N^2*(x-x0)y gives
    # N^(-2a)=N^(2+a), hence a=-2/3.
    a = Fraction(-2, 3)
    assert -2 * a == 2 + a

    # For N=p^k, each Airy-coordinate derivative costs 2k/3 p-adically.
    for k in [3, 6, 12]:
        coordinate_val = a * k
        derivative_cost = -coordinate_val
        assert derivative_cost == Fraction(2 * k, 3)
        for r in [1, 2, 5]:
            assert r * derivative_cost == Fraction(2 * k * r, 3)

    print("turning-point Airy scaling and p-adic denominator ledger: passed")


if __name__ == "__main__":
    main()

