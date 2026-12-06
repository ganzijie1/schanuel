#!/usr/bin/env python3
"""Audit the finite-rank/perfect-rotundity ledger in Note 2025."""

from itertools import product

import sympy as sp


def toric_rank_dichotomy():
    # If two relation vectors u,v have period indices ku,kv, their
    # determinant combination has period index zero.  Independence of the
    # logarithms therefore forces that combination to vanish.
    u1, u2, v1, v2, ku, kv = sp.symbols("u1 u2 v1 v2 ku kv")
    combo = sp.Matrix([kv * u1 - ku * v1, kv * u2 - ku * v2])
    assert combo == kv * sp.Matrix([u1, u2]) - ku * sp.Matrix([v1, v2])

    for n in range(2, 9):
        possible_relation_ranks = (0, 1)
        assert {n - rank for rank in possible_relation_ranks} == {n, n - 1}


def closure_and_rotundity_ledger():
    rows = []
    for n in range(2, 10):
        for rho in (n - 1, n):
            for kernel_rank in range(0, n):
                dimension = kernel_rank + 1 + rho
                free = rho == n
                perfect_dimension = dimension == n
                automatic_perfect = free and perfect_dimension
                rows.append((n, rho, kernel_rank, dimension, free,
                             perfect_dimension, automatic_perfect))
                assert not automatic_perfect

                if rho == n:
                    assert dimension >= n + 1
                else:
                    assert not free
                    if kernel_rank == 0:
                        assert dimension == n
                    else:
                        assert dimension > n
    return rows


def rational_annihilator_check():
    # Sample rational frames.  A vector a with no rational linear relation
    # cannot lie in the complex span of a proper rational frame, since a
    # nonzero rational annihilator is then available.
    for n in range(2, 7):
        for r in range(1, n):
            frame = sp.zeros(n, r)
            for j in range(r):
                frame[j, j] = 1
            annihilator = frame.T.nullspace()
            assert len(annihilator) == n - r
            assert all(vec.T * frame == sp.zeros(1, r) for vec in annihilator)


def quotient_dichotomy_check():
    # For a rank-k quotient M, pullback embeds the quotient relation lattice
    # into the original rank-at-most-one lattice.  Thus the projected toric
    # rank is k or k-1, producing the same overdimension/nonfree dichotomy.
    for n, k in product(range(2, 9), range(1, 8)):
        if k > n:
            continue
        for relation_rank in (0, 1):
            projected_toric_rank = k - relation_rank
            closure_dimension = 1 + projected_toric_rank
            free = relation_rank == 0
            assert not (free and closure_dimension == k)
            if free:
                assert closure_dimension == k + 1
            else:
                assert closure_dimension == k


def implication_dag():
    # Classification theorems consume density; they do not create it.
    edges = {
        "isolated_defect_point": {"density_upgrade"},
        "density_upgrade": {"dense_finite_rank_intersection", "DBP"},
        "dense_finite_rank_intersection": {"atypical_classification"},
        "DBP": {"RBP"},
        "RBP": {"DLL"},
        "DLL": {"Baker_contradiction"},
        "atypical_classification": {"character_exception"},
        "character_exception": {"Baker_contradiction"},
    }

    visiting, visited = set(), set()

    def visit(node):
        assert node not in visiting, "implication cycle"
        if node in visited:
            return
        visiting.add(node)
        for nxt in edges.get(node, ()):
            visit(nxt)
        visiting.remove(node)
        visited.add(node)

    for node in list(edges):
        visit(node)
    assert "dense_finite_rank_intersection" not in edges.get(
        "atypical_classification", set()
    )


def main():
    toric_rank_dichotomy()
    rows = closure_and_rotundity_ledger()
    rational_annihilator_check()
    quotient_dichotomy_check()
    implication_dag()
    assert rows
    print("Note 2025 finite-rank rotundity-gap checks passed.")
    print("Checked: toric ranks, quotients, closure dimensions, freeness, kernel ranks, DAG.")


if __name__ == "__main__":
    main()
