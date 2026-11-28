#!/usr/bin/env python3
"""Exact low-memory checks for labelled old/high mixed minors."""

from itertools import combinations
from pathlib import Path
import sys

import sympy as sp


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from check_t4_old_factorial_singleprime_hasse_attachment import (
    X,
    cleared_tails,
    first_admissible_prime,
    hasse_matrix,
)


def subsets(n: int):
    for size in range(n + 1):
        yield from combinations(range(n), size)


def mixed_matrix(old: sp.Matrix, high: sp.Matrix, old_levels) -> sp.Matrix:
    old_set = set(old_levels)
    return sp.Matrix(
        [
            list(old.row(level) if level in old_set else high.row(level))
            for level in range(old.rows)
        ]
    )


def principal_rank(matrix: sp.Matrix):
    best = ()
    for levels in subsets(matrix.rows):
        if len(levels) <= len(best):
            continue
        if matrix.extract(levels, levels).det() != 0:
            best = levels
    return len(best), best


def verify_principal_minor_formula(old: sp.Matrix, high: sp.Matrix):
    assert old.rows == old.cols == high.rows == high.cols
    assert high.det() != 0
    comparison = old * high.inv()
    high_det = high.det()
    for old_levels in subsets(old.rows):
        mixed_det = sp.expand(mixed_matrix(old, high, old_levels).det())
        principal_det = sp.expand(
            comparison.extract(old_levels, old_levels).det()
        )
        assert sp.expand(mixed_det - high_det * principal_det) == 0
    pr, witness = principal_rank(comparison)
    minimum_high = old.rows - pr
    assert mixed_matrix(old, high, witness).det() != 0
    return comparison, pr, minimum_high, witness


def generic_theorem_checks():
    high = sp.Matrix([[2, 1, 0], [1, 2, 1], [0, 1, 2]])
    assert high.det() != 0

    arbitrary = sp.Matrix([[1, 2, 0], [0, 3, 1], [4, 0, 5]])
    old = arbitrary * high
    _, pr, minimum_high, _ = verify_principal_minor_formula(old, high)
    assert pr <= arbitrary.rank()
    assert minimum_high >= 3 - old.rank()

    # Rank defect one, all old rows nonzero, but every principal 2-minor
    # vanishes.  Two high rows are necessary, not one.
    counterexample = sp.Matrix([[1, 0, 0], [0, 0, 1], [1, 0, 0]])
    old_counterexample = counterexample * sp.eye(3)
    assert all(any(entry != 0 for entry in old_counterexample.row(i)) for i in range(3))
    _, counter_pr, counter_minimum, witness = verify_principal_minor_formula(
        old_counterexample, sp.eye(3)
    )
    assert old_counterexample.rank() == 2
    assert counter_pr == 1
    assert counter_minimum == 2 > 3 - old_counterexample.rank()
    assert witness == (0,)

    # Symmetric comparison matrices have principal rank equal to rank.
    symmetric = sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 0]])
    _, symmetric_pr, symmetric_minimum, _ = verify_principal_minor_formula(
        symmetric, sp.eye(3)
    )
    assert symmetric == symmetric.T
    assert symmetric_pr == symmetric.rank() == 2
    assert symmetric_minimum == 3 - symmetric.rank()


def actual_packet_check(A: int, B: int, r: int, nu: int):
    T = nu - 2 * r + 1
    L = nu + 1
    old_tails = cleared_tails(A, B, r, nu, T)
    high_tails = cleared_tails(A, B, r, nu, L)
    prime, old_rank, old, high = first_admissible_prime(
        old_tails, high_tails, r, L
    )
    comparison, pr, minimum_high, witness = verify_principal_minor_formula(old, high)
    assert comparison.rank() == old_rank

    # Origin certificate: the prefix-old/suffix-high mixed Wronskian is a
    # nonzero integer polynomial.  A prime not dividing its origin value or
    # the high Wronskian origin value preserves both determinants modulo p.
    old_symbolic = hasse_matrix(old_tails, range(r), X)
    high_symbolic = hasse_matrix(high_tails, range(r), X)
    prefix = tuple(range(old_rank))
    mixed_symbolic = old_symbolic.extract(prefix, range(r)).col_join(
        high_symbolic.extract(range(old_rank, r), range(r))
    )
    mixed_origin = int(mixed_symbolic.det().subs(X, 0))
    high_origin = int(high_symbolic.det().subs(X, 0))
    assert mixed_origin != 0 and high_origin != 0
    certified_prime = int(sp.nextprime(max(L, 2)))
    while (mixed_origin * high_origin) % certified_prime == 0:
        certified_prime = int(sp.nextprime(certified_prime))
    old_certified = hasse_matrix(old_tails, range(r), certified_prime)
    high_certified = hasse_matrix(high_tails, range(r), certified_prime)
    mixed_certified = mixed_matrix(old_certified, high_certified, prefix)
    assert int(high_certified.det()) % certified_prime == high_origin % certified_prime
    assert int(mixed_certified.det()) % certified_prime == mixed_origin % certified_prime
    assert high_certified.det() != 0 and mixed_certified.det() != 0
    return {
        "packet": (A, B, r, nu),
        "prime": prime,
        "old_rank": old_rank,
        "principal_rank": pr,
        "minimum_high": minimum_high,
        "rank_defect": r - old_rank,
        "old_level_witness": witness,
        "origin_certificate": mixed_origin,
        "certified_prime": certified_prime,
    }


def main():
    generic_theorem_checks()
    packets = (
        (3, 4, 3, 10),
        (4, 5, 4, 14),
        (2, 4, 2, 8),
    )
    results = [actual_packet_check(*packet) for packet in packets]
    assert all(item["minimum_high"] == item["rank_defect"] for item in results)
    print("labelled mixed determinant = det(H) times matching principal minor: PASS")
    print("rank-defect-only exchange theorem: FALSE (exact nonzero-row counterexample)")
    print("symmetric-comparison sufficient condition: PASS")
    print("origin mixed-Wronskian prime selection: PASS")
    print(f"actual finite Hasse packets: {results}")
    print("UNIFORM_HASSE_PRINCIPAL_RANK_THEOREM=OPEN")


if __name__ == "__main__":
    main()
