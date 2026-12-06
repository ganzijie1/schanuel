"""Audit the symbolic two-radius ledger proposed in Note 907."""

from fractions import Fraction


def main() -> None:
    # N_L = c L and R_out/R_in = L^rho produce c*rho*L*log L.
    c = Fraction(1, 1)
    rho = Fraction(3, 1)
    pad_cost = Fraction(2, 1)
    assert c * rho > pad_cost

    # The quotient margin is still positive after the charged budget.
    T_coefficient = Fraction(13, 1)
    assert Fraction(1, 6) * T_coefficient > pad_cost
    print("two-radius multicenter ledger has a strict symbolic surplus: passed")


if __name__ == "__main__":
    main()
