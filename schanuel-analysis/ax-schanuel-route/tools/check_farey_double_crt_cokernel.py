"""Exact Farey-edge double-CRT regressions for Note 764."""

from __future__ import annotations

import math

import sympy as sp


A, B = sp.symbols("A B")


def farey_fractions(height: int):
    return sorted(
        (sp.Rational(m, n), m, n)
        for n in range(1, height + 1)
        for m in range(0, n + 1)
        if math.gcd(m, n) == 1
    )


def main() -> None:
    checked = 0
    fractions = farey_fractions(9)
    for left, right in zip(fractions, fractions[1:]):
        _left_value, m, n = left
        _right_value, other_m, other_n = right
        if m == 0 or other_m == 0:
            continue
        assert other_m * n - m * other_n == 1
        exponent = m * other_n
        resultant_a = abs(
            int(
                sp.resultant(
                    A**n - 2**m,
                    A**other_n - 2**other_m,
                    A,
                )
            )
        )
        resultant_b = abs(
            int(
                sp.resultant(
                    B**m - 3**n,
                    B**other_m - 3**other_n,
                    B,
                )
            )
        )
        assert resultant_a == 2**exponent
        assert resultant_b == 2 * 3**exponent
        assert math.gcd(resultant_a, resultant_b) == 2
        gcd_a = sp.gcd(
            sp.Poly(A**n, A, modulus=2),
            sp.Poly(A**other_n, A, modulus=2),
        )
        gcd_b = sp.gcd(
            sp.Poly(B**m - 1, B, modulus=2),
            sp.Poly(B**other_m - 1, B, modulus=2),
        )
        assert gcd_a.monic() == sp.Poly(A ** min(n, other_n), A, modulus=2)
        assert gcd_b.monic() == sp.Poly(B - 1, B, modulus=2)
        quotient_dimension = gcd_a.degree() * gcd_b.degree()
        assert quotient_dimension == min(n, other_n)
        checked += 1
    print(f"Farey double-CRT cokernels: accepted ({checked} edges)")


if __name__ == "__main__":
    main()

