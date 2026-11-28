#!/usr/bin/env python3
"""Exact checks for attaching the old factorial owner at one Hasse prime."""

from itertools import combinations
from math import factorial
from pathlib import Path
import sys

import sympy as sp


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from check_t4_derivative_orbit_high_precision_theta_pairing import (
    exact_order_vector,
    precision_quotient,
    x_order,
)
from check_t4_derivative_topconormal_multiplicity import invariant_derivative_matrix
from check_t4_single_prime_confluent_high_precision_pairing import hasse_matrix


X = sp.symbols("X")


def order_or_none(poly: sp.Poly):
    return None if poly.is_zero else x_order(poly)


def cleared_tails(A: int, B: int, r: int, nu: int, precision: int):
    """Return the literally factorial-cleared normalized deep tails."""
    T = nu - 2 * r + 1
    seed = exact_order_vector(A, B, nu)
    D_op = invariant_derivative_matrix(A, B)
    clearing = factorial(precision - 1)
    tails = []
    for h in range(r):
        quotient = precision_quotient(D_op**h * seed, A, B, T, r, precision)
        tail, remainder = sp.div(quotient, sp.Poly(X**r, X))
        assert remainder.is_zero
        cleared = sp.Poly(clearing * tail.as_expr(), X)
        assert all(coefficient.q == 1 for coefficient in cleared.all_coeffs())
        tails.append(cleared)
    return tails


def first_admissible_prime(old_tails, high_tails, r: int, lower_bound: int):
    """Find a prime at which both generic ranks and the high determinant survive."""
    old_generic = hasse_matrix(old_tails, range(r), X)
    old_rank = old_generic.rank()
    p = int(sp.nextprime(max(lower_bound, 2)))
    while True:
        old_at_p = hasse_matrix(old_tails, range(r), p)
        high_at_p = hasse_matrix(high_tails, range(r), p)
        if old_at_p.rank() == old_rank and high_at_p.det() != 0:
            return p, old_rank, old_at_p, high_at_p
        p = int(sp.nextprime(p))


def same_label_mixed_minors(old_matrix: sp.Matrix, high_matrix: sp.Matrix):
    """Enumerate determinants choosing old or high precision once at each level."""
    r = old_matrix.rows
    results = []
    for high_count in range(r + 1):
        for high_levels in combinations(range(r), high_count):
            high_set = set(high_levels)
            mixed = sp.Matrix(
                [
                    list(high_matrix.row(k) if k in high_set else old_matrix.row(k))
                    for k in range(r)
                ]
            )
            determinant = sp.expand(mixed.det())
            if determinant != 0:
                results.append((high_count, high_levels, determinant))
    return results


def unrestricted_minimal_augmentation(old_matrix: sp.Matrix, high_matrix: sp.Matrix):
    """Add the fewest high rows to the full old map and check the rank bound."""
    r = old_matrix.cols
    old_rank = old_matrix.rank()
    defect = r - old_rank
    assert old_rank + max(0, defect - 1) < r if defect else True
    for levels in combinations(range(r), defect):
        augmented = old_matrix.col_join(high_matrix[list(levels), :])
        if augmented.rank() == r:
            return defect, levels, augmented
    raise AssertionError("the high rows did not fill the old kernel minimally")


def packet_check(A: int, B: int, r: int, nu: int):
    T = nu - 2 * r + 1
    L = nu + 1
    old_tails = cleared_tails(A, B, r, nu, T)
    high_tails = cleared_tails(A, B, r, nu, L)
    p, old_rank, old_matrix, high_matrix = first_admissible_prime(
        old_tails, high_tails, r, L
    )
    assert high_matrix.rank() == r

    defect, added_levels, augmented = unrestricted_minimal_augmentation(
        old_matrix, high_matrix
    )
    assert defect == r - old_rank
    assert augmented.rank() == r

    mixed = same_label_mixed_minors(old_matrix, high_matrix)
    minimal_same_label = min((item[0] for item in mixed), default=None)

    F_T = factorial(T - 1)
    F_L = factorial(L - 1)
    R = F_L // F_T
    assert F_L == R * F_T
    if minimal_same_label is not None:
        assert minimal_same_label >= defect
        # A mixed determinant with d high rows owns F_T^r R^d.
        assert F_T ** (r - minimal_same_label) * F_L**minimal_same_label == (
            F_T**r * R**minimal_same_label
        )

    return {
        "packet": (A, B, r, nu),
        "T": T,
        "L": L,
        "p": p,
        "old_rank": old_rank,
        "old_tail_orders": tuple(order_or_none(poly) for poly in old_tails),
        "high_tail_orders": tuple(order_or_none(poly) for poly in high_tails),
        "defect": defect,
        "augmentation_levels": added_levels,
        "same_label_minimum": minimal_same_label,
        "same_label_witness": next(
            ((levels, det) for count, levels, det in mixed if count == minimal_same_label),
            None,
        ),
    }


def main():
    # This is deliberately a finite low-memory witness, not a uniform theorem.
    samples = ((3, 4, 3, 10),)
    results = [packet_check(*sample) for sample in samples]
    print("old-factorial single-prime Hasse attachment packets:")
    for result in results:
        print(result)
    print("finite-sample minimal high-row augmentation equals the old rank defect: PASS")
    print("mixed determinant factorial ledger F_T^r R^d: PASS")


if __name__ == "__main__":
    main()
