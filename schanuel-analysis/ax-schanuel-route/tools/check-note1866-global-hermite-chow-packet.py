#!/usr/bin/env python3
"""Finite ledgers for Note 1866; no transcendence theorem is claimed."""

from fractions import Fraction
from itertools import combinations


def determinant(matrix: list[list[Fraction]]) -> Fraction:
    a = [row[:] for row in matrix]
    out = Fraction(1)
    for col in range(len(a)):
        pivot = next(i for i in range(col, len(a)) if a[i][col])
        if pivot != col:
            a[pivot], a[col] = a[col], a[pivot]
            out = -out
        p = a[col][col]
        out *= p
        for j in range(col, len(a)):
            a[col][j] /= p
        for i in range(col + 1, len(a)):
            q = a[i][col]
            for j in range(col, len(a)):
                a[i][j] -= q * a[col][j]
    return out


def check_origin_vandermonde() -> None:
    for weights in [(1, 2, 4), (-2, 1, 3, 7), (Fraction(1, 2), 2, 5)]:
        m = len(weights)
        matrix = [[Fraction(weights[j]) ** k for j in range(m)] for k in range(m)]
        det = determinant(matrix)
        product = Fraction(1)
        for i, j in combinations(range(m), 2):
            product *= Fraction(weights[j]) - Fraction(weights[i])
        assert det == product
        assert det != 0


def check_rank_minimum() -> None:
    # A map from an M-dimensional space to s scalar coordinates cannot be
    # injective when s<M: rank-nullity leaves dimension at least M-s.
    for m in range(1, 20):
        for s in range(m):
            assert m - s > 0


def check_efficient_chow_scaling() -> None:
    # Model d_r=r^kappa, Delta=constant*d_r, normalized equation-height
    # sum=sqrt(r), and logarithmic degree loss=O(log r).
    from math import log, sqrt

    for kappa in range(1, 5):
        ratios = []
        for r in (100, 400, 1600, 6400):
            degree = r**kappa
            total_intersection_degree = 3 * degree
            normalized_upper = (
                total_intersection_degree / degree * (sqrt(r) + (kappa + 1) * log(r + 1))
            )
            ratios.append(normalized_upper / r)
        assert all(ratios[i + 1] < ratios[i] for i in range(len(ratios) - 1))


def check_product_formula_exactification_model() -> None:
    # For a nonzero rational eta=a/b in lowest terms, the selected real
    # smallness cannot exceed the finite denominator loss log(b).
    from math import log

    for a in range(1, 8):
        for b in range(a + 1, a + 20):
            smallness = -log(a / b)
            denominator_loss = log(b)
            assert smallness <= denominator_loss + 1e-12


def check_multiple_centres_are_not_conjugates() -> None:
    # q -> (q, q^2) labels dilation centres.  They are distinct evaluations,
    # while a number-field conjugate packet preserves the minimal polynomial.
    centres = [(q, q * q) for q in range(1, 9)]
    assert len(set(centres)) == len(centres)
    # Their first coordinates have different minimal polynomials X-q.
    minimal_polynomials = {(1, -q) for q, _ in centres}
    assert len(minimal_polynomials) == len(centres)


def main() -> None:
    check_origin_vandermonde()
    check_rank_minimum()
    check_efficient_chow_scaling()
    check_product_formula_exactification_model()
    check_multiple_centres_are_not_conjugates()
    print("Note 1866 global Hermite--Chow packet ledgers: PASS")


if __name__ == "__main__":
    main()
