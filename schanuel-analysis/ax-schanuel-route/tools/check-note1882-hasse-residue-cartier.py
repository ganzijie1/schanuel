#!/usr/bin/env python3
"""Exact ledgers for Note 1882; no transcendence theorem is claimed."""

from math import prod

import sympy as sp


def index_set(r: int, degree: int) -> list[tuple[int, int]]:
    return [(i, j) for i in range(r) for j in range(degree - i + 1)]


def check_hasse_identity_and_translation() -> None:
    u0, v0 = sp.symbols("u0 v0")
    for r, degree in ((2, 3), (3, 4), (4, 5)):
        indices = index_set(r, degree)
        matrix = sp.zeros(len(indices))
        for row, (a, b) in enumerate(indices):
            for col, (i, j) in enumerate(indices):
                if i >= a and j >= b:
                    matrix[row, col] = (
                        sp.binomial(i, a) * sp.binomial(j, b)
                        * u0 ** (i-a) * v0 ** (j-b)
                    )
        # Ordering the lower set by increasing total degree makes the
        # translation matrix triangular up to simultaneous row permutation;
        # determinant is exactly one in absolute value.
        assert sp.expand(matrix.det()) in (1, -1)


def cartier_decompose(poly: dict[tuple[int, int], int], p: int):
    blocks: dict[tuple[int, int], dict[tuple[int, int], int]] = {}
    for (i, j), coefficient in poly.items():
        residue = (i % p, j % p)
        quotient = (i // p, j // p)
        blocks.setdefault(residue, {})[quotient] = coefficient
    return blocks


def cartier_recompose(blocks, p: int):
    poly: dict[tuple[int, int], int] = {}
    for (a, b), block in blocks.items():
        for (i, j), coefficient in block.items():
            poly[(a + p*i, b + p*j)] = coefficient
    return poly


def check_cartier_permutation() -> None:
    poly = {(i, j): 1 + 3*i - 2*j for i in range(9) for j in range(7)}
    for p in (2, 3, 5, 7):
        blocks = cartier_decompose(poly, p)
        assert cartier_recompose(blocks, p) == poly
        original_items = sorted(poly.items())
        blocked_items = sorted(
            ((a + p*i, b + p*j), coefficient)
            for (a, b), block in blocks.items()
            for (i, j), coefficient in block.items()
        )
        assert blocked_items == original_items


def check_frobenius_tautology() -> None:
    u, v = sp.symbols("u v")
    expression = 1 + 2*u + 3*v + u*v
    coefficients = sp.Poly(expression, u, v).coeffs()
    for p in (5, 7, 11):
        difference = sp.Poly(
            sp.expand(expression.subs({u: u**p, v: v**p}) - expression**p),
            u, v, domain=sp.ZZ,
        )
        assert all(int(c) % p == 0 for c in difference.coeffs())
        assert any(int(c) % p != 0 for c in coefficients)


def check_multi_prime_threshold() -> None:
    primes = [2, 3, 5, 7, 11]
    modulus = prod(primes)
    for height_bound in (10, 100, 1000):
        if modulus > 2 * height_bound:
            candidates = [n for n in range(-height_bound, height_bound + 1)
                          if all(n % p == 0 for p in primes)]
            assert candidates == [0]


def main() -> None:
    check_hasse_identity_and_translation()
    check_cartier_permutation()
    check_frobenius_tautology()
    check_multi_prime_threshold()
    print("Note 1882 Hasse--residue--Cartier ledgers: PASS")


if __name__ == "__main__":
    main()
