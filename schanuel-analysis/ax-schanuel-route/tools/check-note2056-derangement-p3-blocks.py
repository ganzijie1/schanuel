#!/usr/bin/env python3
"""Exact checks for Note 2056's third derangement digit."""

from __future__ import annotations

from math import factorial
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
NOTE = HERE.parent / "notes" / (
    "2056-the-third-derangement-digit-has-a-universal-four-feature-block.md"
)


def derangement(n: int) -> int:
    value = 1
    for k in range(1, n + 1):
        value = k * value + (-1) ** k
    return value


def data(p: int):
    d = [derangement(r) for r in range(p + 1)]
    c_hat = [0] * p
    c_hat[0] = -d[p - 1]
    for r in range(1, p):
        c_hat[r] = d[r - 1] + r * c_hat[r - 1]
    c = [value % p for value in c_hat]
    kappa = c[p - 1]
    e = [0] * p
    j = [0] * p
    e[0] = -kappa % p
    j[0] = kappa
    for r in range(1, p):
        e[r] = (r * e[r - 1] + c[r - 1]) % p
        j[r] = r * j[r - 1] % p
    return d, c_hat, c, e, j


def check_derangement_expansion() -> None:
    triples = 0
    for p in list(sp.primerange(3, 44)):
        d, c_hat, _, e, j = data(p)
        modulus = p**3
        for m in range(1, p):
            for r in range(p):
                rhs = (-1) ** m * (
                    d[r] + m * p * c_hat[r]
                    + p * p * (m * m * e[r] + m * j[r])
                )
                assert (derangement(m * p + r) - rhs) % modulus == 0
                triples += 1
    assert triples == 7974


def check_factorial_and_moment_expansions() -> None:
    s_values = (0, 1, 2, 7)
    for p in list(sp.primerange(3, 32)):
        d, c_hat, _, e, j = data(p)
        modulus = p**3
        wilson = ((factorial(p - 1) + 1) // p) % p
        harmonic = 0
        for r in range(p):
            if r:
                harmonic = (harmonic + pow(r, -1, p)) % p
            for m in range(1, p):
                factorial_rhs = 0
                if m == 1:
                    factorial_rhs = (
                        -p * factorial(r)
                        + p * p * factorial(r) * (wilson - harmonic)
                    )
                elif m == 2:
                    factorial_rhs = 2 * p * p * factorial(r)
                assert (factorial(m * p + r) - factorial_rhs) % modulus == 0

                for s_value in s_values:
                    actual = (-1) ** (m * p + r) * (
                        derangement(m * p + r) * s_value
                        - factorial(m * p + r)
                    )
                    bracket = (
                        (d[r] + m * p * c_hat[r]
                         + p * p * (m * m * e[r] + m * j[r]))
                        * s_value
                    )
                    if m == 1:
                        bracket += (
                            -p * factorial(r)
                            + p * p * factorial(r) * (wilson - harmonic)
                        )
                    elif m == 2:
                        bracket -= 2 * p * p * factorial(r)
                    rhs = (-1) ** r * bracket
                    assert (actual - rhs) % modulus == 0


def check_universal_feature_block() -> None:
    a, kappa = sp.symbols("A K")
    d = [1, 0, 1, 2, 9]
    c = [a]
    for r in range(1, 5):
        c.append(sp.expand(d[r - 1] + r * c[r - 1]))
    e = [-kappa]
    for r in range(1, 5):
        e.append(sp.expand(r * e[r - 1] + c[r - 1]))
    columns = (0, 1, 3, 4)
    matrix = sp.Matrix([
        [d[r] for r in columns],
        [c[r] for r in columns],
        [factorial(r) for r in columns],
        [e[r] for r in columns],
    ])
    assert sp.factor(matrix.det()) == -6

    for p in list(sp.primerange(5, 100)):
        d_p, _, c_p, e_p, _ = data(p)
        numeric = sp.Matrix([
            [d_p[r] for r in columns],
            [c_p[r] for r in columns],
            [factorial(r) for r in columns],
            [e_p[r] for r in columns],
        ])
        assert int(numeric.det()) % p == (-6) % p


def check_raw_moment_minor() -> None:
    """Verify det M == 12 p^4 A^3 B (mod p^5)."""
    columns = (0, 1, 3, 4)
    for p in list(sp.primerange(5, 32)):
        modulus = p**5
        for a in (1, 2, 3, p - 1):
            for b in (1, 2, p - 1):
                matrix = sp.Matrix([
                    [
                        (-1) ** (m * p + r)
                        * (derangement(m * p + r) * a
                           - factorial(m * p + r) * b)
                        for r in columns
                    ]
                    for m in (1, 2, 3, 4)
                ])
                determinant = int(matrix.det())
                target = 12 * p**4 * a**3 * b
                assert (determinant - target) % modulus == 0
                assert determinant % p**4 == 0
                assert determinant % p**5 != 0

    profiles = sp.Matrix([
        [1, m, -int(m == 1), m * m]
        for m in (1, 2, 3, 4)
    ])
    assert profiles.det() == -2


def check_beta_interface() -> None:
    """Check the fixed beta alternants and the same-order competitor."""
    a, kappa = sp.symbols("A K")
    d = [1, 0, 1, 2, 9]
    c = [a]
    for r in range(1, 5):
        c.append(sp.expand(d[r - 1] + r * c[r - 1]))
    e = [-kappa]
    for r in range(1, 5):
        e.append(sp.expand(r * e[r - 1] + c[r - 1]))
    competitor = (0, 1, 2, 3)
    matrix = sp.Matrix([
        [d[r] for r in competitor],
        [c[r] for r in competitor],
        [factorial(r) for r in competitor],
        [e[r] for r in competitor],
    ])
    assert sp.factor(matrix.det()) == -a - 2

    def vandermonde(indices):
        value = 1
        for i, left in enumerate(indices):
            for right in indices[i + 1:]:
                value *= right - left
        return value

    assert vandermonde((0, 1, 3, 4)) == 72
    assert vandermonde(competitor) == 12

    # Catalan-scaled beta minors in (6.2) are p-adic units for p>=13.
    for prime in list(sp.primerange(13, 60)):
        for b in (7 * prime, 7 * prime + 1):
            q = 4 * prime
            numerator = (
                factorial(b) * factorial(b + 1)
                * factorial(b + 3) * factorial(b + 4)
                * sp.prod(factorial(q + j) for j in range(4))
            )
            denominator = (
                factorial(b + q + 4) * factorial(b + q + 5)
                * factorial(b + q + 7) * factorial(b + q + 8)
            )
            ratio = sp.Rational(72 * numerator, denominator)
            assert sp.factorint(ratio.p).get(prime, 0) == 0
            assert sp.factorint(ratio.q).get(prime, 0) == 0


def check_note_format() -> None:
    text = NOTE.read_text(encoding="utf-8")
    assert text.count(r"\(") == text.count(r"\)") >= 25
    assert text.count(r"\[") == text.count(r"\]") >= 15
    for marker in ("ﾃ", "・ｽ", ":quad"):
        assert marker not in text


if __name__ == "__main__":
    check_derangement_expansion()
    check_factorial_and_moment_expansions()
    check_universal_feature_block()
    check_raw_moment_minor()
    check_beta_interface()
    check_note_format()
    print("PASS: Note 2056 derangement p^3 block audit")
    print("  exact derangement and mixed-moment expansions hold modulo p^3")
    print("  columns r=0,1,3,4 give the universal feature determinant -6")
    print("  the raw 4x4 minor is 12*p^4*A^3*B modulo p^5")
    print("  its beta alternant is a p-unit, but same-order competitors exist")
    print("  the four-feature block is nonzero for every prime p>=5")
