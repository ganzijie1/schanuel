"""Exact denominator experiment for the CDT pair (a,b)=(3,2).

The computation forms H(3,x) star H(2,x), symmetrizes under
x -> x/(x-1), changes to y=x^2/(x-1), and clears the necessary 4^n
factor.  It reports the common denominator growth of the resulting y-series.
"""

from fractions import Fraction
from math import comb, lcm, log
import argparse

import sympy as sp


def legendre_values(c: int, size: int) -> list[Fraction]:
    values = [Fraction(1), Fraction(c)]
    for n in range(1, size):
        values.append(
            (Fraction((2 * n + 1) * c) * values[n] - n * values[n - 1])
            / Fraction(n + 1)
        )
    return values[: size + 1]


def h_values(a_values: list[Fraction], size: int) -> list[Fraction]:
    values = [Fraction(0)] * (size + 1)
    for n in range(1, size + 1):
        values[n] = sum(
            (
                a_values[n - 1 - j] * a_values[j] / Fraction(j + 1)
                for j in range(n)
            ),
            Fraction(0),
        )
    return values


def symmetrized_coefficients(size: int) -> list[Fraction]:
    ua = legendre_values(3, 2 * size)
    ub = legendre_values(2, 2 * size)
    va = h_values(ua, 2 * size)
    vb = h_values(ub, 2 * size)
    hadamard = [va[n] * vb[n] for n in range(2 * size + 1)]

    # S(x)=P(x)+P(x/(x-1)).
    series = [Fraction(0)] * (2 * size + 1)
    for m in range(1, 2 * size + 1):
        series[m] = hadamard[m] + sum(
            (
                (-1) ** k * comb(m - 1, k - 1) * hadamard[k]
                for k in range(1, m + 1)
            ),
            Fraction(0),
        )

    # Triangular conversion S(x)=sum_n g_n y(x)^n with
    # y(x)=-x^2/(1-x).
    residual = series[:]
    result = [Fraction(0)] * (size + 1)
    for n in range(1, size + 1):
        result[n] = (-1) ** n * residual[2 * n]
        for m in range(2 * n, 2 * size + 1):
            residual[m] -= (
                result[n] * (-1) ** n * comb(m - n - 1, m - 2 * n)
            )
    assert all(value == 0 for value in residual)
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--terms", type=int, default=100)
    args = parser.parse_args()

    coefficients = symmetrized_coefficients(args.terms)
    common_denominator = 1
    for n in range(1, args.terms + 1):
        cleared = coefficients[n] * 4**n
        common_denominator = lcm(common_denominator, cleared.denominator)
        if n <= 20 or n % 10 == 0 or n == args.terms:
            print(
                n,
                f"log(common denominator)/n={log(common_denominator) / n:.12f}",
                f"log(coefficient denominator)/n={log(cleared.denominator) / n:.12f}",
            )

    factorization = sp.factorint(common_denominator)
    upper_half_primes = {
        p: exponent
        for p, exponent in factorization.items()
        if args.terms < p <= 2 * args.terms
    }
    print("prime exponents in (N,2N] =", upper_half_primes)

    # The proof in DENOMINATOR-LOWER-BOUND.md predicts that p^2 divides the
    # denominator of coefficient n=(p+1)/2 for every odd prime p>3.
    certificates = {}
    for p in sp.primerange(5, 2 * args.terms):
        n = (p + 1) // 2
        scaled = coefficients[n] * 4**n
        denominator = scaled.denominator
        exponent = 0
        while denominator % p == 0:
            denominator //= p
            exponent += 1
        normalized = scaled * p**2
        residue = (
            normalized.numerator
            * pow(normalized.denominator, -1, p)
        ) % p
        expected = (48 * (-1) ** n) % p
        certificates[p] = (n, exponent, residue, expected)
    print(
        "prime-square coefficient certificate =",
        all(
            exponent == 2 and residue == expected
            for _, exponent, residue, expected in certificates.values()
        ),
    )
    print("certificate sample =", dict(list(certificates.items())[-10:]))


if __name__ == "__main__":
    main()
