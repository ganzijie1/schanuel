"""Exact finite checks for the polynomial grid/envelope ledger, Note 1609."""

from itertools import product

import sympy as sp


def lattice_count(n: int, radius: int) -> int:
    return sum(
        radius - sum(abs(x) for x in m) + 1
        for m in product(range(-radius, radius + 1), repeat=n)
        if sum(abs(x) for x in m) <= radius
    )


def generating_formula(n: int, radius: int) -> int:
    # [z^<=R] (1+z)/(1-z)^(n+2): summing multiplicities R-|m|+1.
    z = sp.symbols("z")
    series = sp.series((1 + z) ** n / (1 - z) ** (n + 2), z, 0, radius + 1)
    return int(sp.expand(series.removeO()).coeff(z, radius))


def check_counts() -> None:
    for n in range(1, 5):
        values = []
        for radius in range(0, 10):
            direct = lattice_count(n, radius)
            formula = generating_formula(n, radius)
            assert direct == formula
            values.append(direct)
        # The count is a polynomial of degree n+1 on nonnegative integers.
        differences = values
        for _ in range(n + 1):
            differences = [b - a for a, b in zip(differences, differences[1:])]
        assert len(set(differences)) == 1


def check_exponents() -> None:
    for n in range(1, 50):
        sample_exp = n + 1
        denominator_exp = n + 2
        degree_exp = sample_exp + n * denominator_exp
        height_exp = sample_exp + n * denominator_exp
        assert degree_exp == n * n + 3 * n + 1
        assert height_exp == n * n + 3 * n + 1
        assert degree_exp > 1


if __name__ == "__main__":
    check_counts()
    check_exponents()
    print("polynomial grid/envelope exponent ledger: PASS")
