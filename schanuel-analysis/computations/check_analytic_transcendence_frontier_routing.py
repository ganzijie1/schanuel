from fractions import Fraction


def main():
    rho = Fraction(3, 5)
    gamma = Fraction(6, 5)
    gain = Fraction(39, 20)
    differentiated_cost = rho + gamma

    assert differentiated_cost == Fraction(9, 5)
    assert differentiated_cost < gain
    assert gain - differentiated_cost == Fraction(3, 20)

    # A quadratic dependence c_2(B)=B^2 still fits the derivative window:
    # B=N^(3/5), hence B^2=N^(6/5).
    spectral = Fraction(3, 5)
    assert 2 * spectral == gamma

    print("rank-r Roy gain:", gain)
    print("rank times uniform Shidlovsky derivative cost:", differentiated_cost)
    print("conditional exponent margin:", gain - differentiated_cost)
    print("PASS: analytic/transcendence frontier routing ledger")


if __name__ == "__main__":
    main()
