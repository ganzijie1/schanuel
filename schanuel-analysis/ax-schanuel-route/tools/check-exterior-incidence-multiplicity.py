#!/usr/bin/env python3
"""Exact checks for Note 1708's exterior-incidence multiplicity lift."""

from itertools import combinations

import sympy as sp


THETA = sp.symbols("Theta")


def incidence_sign(N, B, C, e):
    return (-1) ** (
        N + C.index(e) + sum(1 for b in B if b > e)
    )


def check_all_overlap_patterns():
    for N in range(1, 5):
        M = N + 3
        A = sp.Matrix([
            [(i + 2) * (j + 3) + (1 if i == j else 0)
             for j in range(M)]
            for i in range(N)
        ])
        v = sp.Matrix([[(j + 1) ** 2 + 2 for j in range(M)]])
        augmented = A.col_join(v)

        def w(indices):
            return A[:, list(indices)].det()

        def h(indices):
            return augmented[:, list(indices)].det()

        seen_overlaps = set()
        for B in combinations(range(M), N):
            for C in combinations(range(M), N + 1):
                outside = tuple(e for e in C if e not in B)
                assert outside
                seen_overlaps.add(len(set(B).intersection(C)))
                rhs = 0
                for e in outside:
                    B_plus_e = tuple(sorted(B + (e,)))
                    C_minus_e = tuple(value for value in C if value != e)
                    rhs += (
                        incidence_sign(N, B, C, e)
                        * h(B_plus_e)
                        * w(C_minus_e)
                    )
                assert sp.expand(w(B) * h(C) - rhs) == 0
        assert seen_overlaps == set(range(max(0, N - 2), N + 1))


def valuation(poly):
    value = sp.Poly(sp.expand(poly), THETA)
    if value.is_zero:
        return sp.oo
    return min(monomial[0] for monomial, coefficient in value.terms()
               if coefficient)


def check_dvr_valuation_conclusion():
    # The selected chart is singular at Theta=0, but the full old and
    # augmented matrices have unit maximal minors.
    A = sp.Matrix([
        [THETA**2, 0, 1, 0],
        [0, 1, 0, THETA],
    ])
    v = sp.Matrix([[1, 0, 0, 1]])
    augmented = A.col_join(v)
    B = (0, 1)
    determinant = A[:, list(B)].det()
    d = valuation(determinant)
    assert d == 2

    old_minors = [
        A[:, list(I)].det() for I in combinations(range(4), 2)
    ]
    new_minors = [
        augmented[:, list(I)].det()
        for I in combinations(range(4), 3)
    ]
    assert min(map(valuation, old_minors)) == 0
    assert min(map(valuation, new_minors)) == 0

    borders = []
    for e in set(range(4)) - set(B):
        indices = tuple(sorted(B + (e,)))
        borders.append(augmented[:, list(indices)].det())
    assert min(map(valuation, borders)) <= d


def main():
    check_all_overlap_patterns()
    check_dvr_valuation_conclusion()
    print("exterior-incidence multiplicity audit: PASS")


if __name__ == "__main__":
    main()
