#!/usr/bin/env python3
"""Exact checks for the high-precision relative-halo transport."""

from math import factorial, gcd

import sympy as sp


X = sp.symbols("X")


def truncated_log_power(i: int, precision: int) -> sp.Poly:
    ell = sum(
        sp.Rational((-1) ** (k - 1), k) * X**k
        for k in range(1, precision)
    )
    return sp.Poly(sp.series(ell**i, X, 0, precision).removeO(), X)


def check_packet(T: int, r: int, A: int, label_prime: int) -> None:
    L = T + 2 * r
    assert label_prime > L
    old_factorial = factorial(T - 1)
    new_factorial = factorial(L - 1)
    relative = new_factorial // old_factorial

    assert gcd(label_prime, old_factorial) == 1
    assert gcd(label_prime, new_factorial) == 1
    assert gcd(label_prime, relative) == 1

    for i in range(A + 1):
        old = truncated_log_power(i, T)
        high = truncated_log_power(i, L)
        difference = sp.Poly(high.as_expr() - old.as_expr(), X)

        for degree in range(T):
            assert difference.coeff_monomial(X**degree) == 0
        assert difference.degree() < L or difference.is_zero

        halo = sp.Poly(new_factorial * difference.as_expr(), X)
        assert all(value.q == 1 for value in halo.all_coeffs())

        lhs = sp.Poly(new_factorial * high.as_expr(), X)
        rhs = sp.Poly(
            relative * old_factorial * old.as_expr() + halo.as_expr(), X
        )
        assert lhs == rhs

        for degree in range(T, L):
            expected = sp.Rational(
                new_factorial
                * factorial(i)
                * sp.functions.combinatorial.numbers.stirling(
                    degree, i, kind=1, signed=True
                ),
                factorial(degree),
            )
            assert halo.coeff_monomial(X**degree) == expected


def check_active_exponents() -> None:
    rho = sp.Rational(3, 5)
    alpha = sp.Rational(6, 5)
    gain = sp.Rational(39, 20)
    assert 2 * rho < gain
    assert rho + alpha < gain


def main() -> None:
    for packet in ((5, 2, 3, 11), (8, 3, 4, 17), (11, 4, 5, 23)):
        check_packet(*packet)
    print("relative 2r-layer halo identity and integrality: PASS")
    print("selected large-prime unit preservation: PASS")
    check_active_exponents()
    print("incremental denominator-ratio exponent ledger: PASS")
    print("NORMALIZED_HALO_HEIGHT=CONDITIONAL_ON_COMMON_F_T_OWNER")
    print("OLD_T_FACTORIAL_DETERMINANT_OWNER=OPEN")
    print("LITERAL_T4_T2_HALO_GRAM=OPEN")


if __name__ == "__main__":
    main()
