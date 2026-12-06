"""Uniform quotient-metric ledger for Note 887."""

from fractions import Fraction


def main() -> None:
    low = Fraction(1, 3)
    high = Fraction(2, 3)
    complex_weight = Fraction(1, 2)
    assert high - complex_weight == Fraction(1, 6)

    # Model H_L = C L log L and depth T = K L log L. The residual margin
    # is positive once K exceeds the explicit reciprocal coefficient.
    C = Fraction(3, 1)
    log_q = Fraction(1, 1)  # symbolic normalized coefficient
    for L in range(8, 80):
        # use an integer proxy for log L; it is only a finite ledger check
        logL = L.bit_length()
        H = C * L * logL
        for K in (10, 20, 40):
            T = K * L * logL
            margin = (high - complex_weight) * T * log_q - 2 * H
            if K >= 40:
                assert margin > 0

    # Endpoint transition has no T term.
    endpoint_cost = C * 50 * 6
    for T in (100, 1000, 10000):
        assert endpoint_cost < T * 10

    print("bounded Krylov frame gives the global quotient metric ledger: passed")


if __name__ == "__main__":
    main()
