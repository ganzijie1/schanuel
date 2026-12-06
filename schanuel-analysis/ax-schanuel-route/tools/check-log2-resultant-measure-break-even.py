#!/usr/bin/env python3
"""Exact and numerical ledger checks for Note 1817."""

import math

import sympy as sp


def kawashima_delta_rational(m: int, c: int, d: int) -> float:
    ell = abs(math.log(1 + c / d))
    root = math.sqrt(1 + 4 * ell)
    middle = m * (1 + root) / 2 + 2 * ell / (1 + root)
    return (
        m * math.log(m / ell)
        - middle
        - math.log(d)
        - (m - 2) * (m * (1 + math.log(2)) + math.log(d) + math.log(1 + abs(c / d)))
    )


def kawashima_delta_root_cover(m: int, k: int) -> float:
    radius = 2 ** (1 / k)
    ell = math.log(2) / k
    root = math.sqrt(1 + 4 * ell)
    A = m * math.log(m / ell) - (m * (1 + root) / 2 + 2 * ell / (1 + root))
    conjugates = [radius * complex(math.cos(2 * math.pi * j / k), math.sin(2 * math.pi * j / k)) - 1 for j in range(k)]
    Acals = [m * (1 + math.log(2)) + math.log(1 + abs(value)) for value in conjugates]
    return A + Acals[0] - (m - 1) * sum(Acals)


def main() -> None:
    X, Y = sp.symbols("X Y")

    # Every Q(Y)^r occurs as a resultant against one fixed X-degree-r P.
    Q = 3 - 2 * Y + 5 * Y**4
    for r in range(1, 6):
        P = X**r + (Y + 1) * X + Y**2 + 2
        if r == 1:
            P = X + Y**2 + 2
        resultant = sp.resultant(P, Q, X)
        assert sp.expand(resultant - Q**r) == 0

    # Support width ignores a removable monomial shift, not exponent gaps.
    sparse = 7 * Y**11 - 3 * Y**101 + 2 * Y**37
    poly = sp.Poly(sparse, Y)
    support = [monomial[0] for monomial, coefficient in poly.terms() if coefficient]
    valuation = min(support)
    width = max(support) - valuation
    normalized = sp.expand(sparse / Y**valuation)
    assert valuation == 11 and width == 90
    assert sp.Poly(normalized, Y).degree() == width

    # Kawashima's rational delta is negative at alpha=1 for all tested M.
    deltas = [kawashima_delta_rational(m, 1, 1) for m in range(2, 1001)]
    assert max(deltas) < 0
    assert abs(deltas[0] - (-1.2941527467999725)) < 1e-12
    ratios = [deltas[index] / (index + 2) for index in range(len(deltas))]
    assert all(ratios[i + 1] < ratios[i] for i in range(len(ratios) - 1))

    # Extracting k-th roots of 2 restores the full conjugate-field penalty.
    for k in range(2, 21):
        for m in range(2, 41):
            assert kawashima_delta_root_cover(m, k) < 0

    # Power exponents from max(kappa+2 rho, 3 rho, 1).
    rows = [
        (1, 1, 3),
        (2, 1, 4),
        (3, 1, 5),
        (1, sp.Rational(1, 2), 2),
        (1, sp.Rational(1, 3), sp.Rational(5, 3)),
    ]
    for kappa, rho, expected in rows:
        exponent = max(sp.Rational(kappa) + 2 * rho, 3 * rho, 1)
        assert exponent == expected

    # With w=d/log d and log L=O(d log d), the leading tax is d^3/log^2 d.
    d = sp.symbols("d", positive=True)
    w = d / sp.log(d)
    height_term = sp.simplify(w**2 * (d * sp.log(d)) / sp.log(d))
    cubic_term = sp.simplify(w**3)
    assert sp.simplify(height_term - d**3 / sp.log(d) ** 2) == 0
    assert sp.simplify(cubic_term / height_term - 1 / sp.log(d)) == 0

    print("Note 1817 log2 resultant-measure audit: PASS")
    print("fixed-P resultant universality checked through X-degree 5")
    print("Kawashima delta(alpha=1) negative for M=2,...,1000")
    print("root-cover conjugate penalty checked for k=2,...,20")
    print("break-even exponent rows and logarithmic-width saving verified")


if __name__ == "__main__":
    main()

