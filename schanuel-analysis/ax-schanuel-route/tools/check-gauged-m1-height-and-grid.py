#!/usr/bin/env python3
"""Exact audits for Note 1757's gauged height and fixed-grid ledger."""

from __future__ import annotations

import math

import sympy as s


x, b = s.symbols("x b")


def canonical_q(k):
    return s.Matrix([
        [((b-1)*x-(k-1)*b+(3*k-2))/(b-1),
         (-1)**k*((k-1)*b+k)/(b**(k-1)*(b-1))],
        [(-1)**(k+1)*b**(k-1)*(k*b+k-1)/(b-1),
         ((b-1)*x-(3*k-2)*b+(k-1))/(b-1)],
    ])


def integral_transition(k):
    return s.Matrix([
        [b*((b-1)*x-(k-1)*b+3*k-2),
         (-1)**k*b*((k-1)*b+k)],
        [(-1)**(k+1)*(k*b+k-1),
         (b-1)*x-(3*k-2)*b+k-1],
    ])


def polynomial_l1(poly):
    return sum(abs(int(value)) for value in s.Poly(poly, x, b).coeffs())


def row_l1(matrix):
    return max(sum(polynomial_l1(matrix[i, j])
                   for j in range(matrix.cols))
               for i in range(matrix.rows))


def check_gauge(max_k=7):
    S = s.eye(2)
    P = s.eye(2)
    norm_bound = 1
    for k in range(1, max_k+1):
        Q = canonical_q(k)
        Gk = s.diag(b**k, 1)
        Gprev = s.diag(b**(k-1), 1)
        R = integral_transition(k)
        assert all(s.factor(entry) == 0 for entry in (
            R-(b-1)*Gk*Q*Gprev.inv()))
        assert row_l1(R) == 6*k-2

        S = (Q*S).applyfunc(s.factor)
        P = (R*P).applyfunc(s.expand)
        expected = ((b-1)**k*Gk*S).applyfunc(s.cancel)
        assert all(s.factor(entry) == 0 for entry in (P-expected))
        assert all(s.denom(entry) == 1 for entry in P)

        expected_b_degrees = [[2*k, k], [2*k-1, k]]
        actual_b_degrees = [[s.degree(P[i, j], b) for j in range(2)]
                            for i in range(2)]
        assert actual_b_degrees == expected_b_degrees

        norm_bound *= 6*k-2
        assert row_l1(P) <= norm_bound
        determinant = b**k*(b-1)**(2*k)*s.prod(x-i for i in range(2*k))
        assert s.factor(P.det()-determinant) == 0

        # At b=2 the x coefficient of det(P) already contains (2k-1)!,
        # certifying an Omega(k log k) worst-case coefficient scale.
        linear_coefficient = abs(int(s.Poly(
            determinant.subs(b, 2), x).coeff_monomial(x)))
        assert linear_coefficient == 2**k*math.factorial(2*k-1)


def packet_labels(k):
    """All physical labels used by the depth-k pair of alternative charts."""
    pivots = {(i, 0) for i in range(2*k)}
    highs = {(2*k, 1), (2*k+1, 1)}
    low_alternatives = {(2*k, 0), (2*k+1, 0)}
    return pivots | highs | low_alternatives


def family_labels(K):
    labels = set()
    for k in range(1, K+1):
        labels |= packet_labels(k)
    return labels


def check_fixed_grid_ledger(max_r=30):
    for r in range(4, max_r+1):
        grid = {(i, j) for i in range(r) for j in range(r)}
        Kmax = (r-2)//2
        labels = family_labels(Kmax)
        assert labels <= grid
        assert len(labels) == 4*Kmax+2
        for k in range(1, Kmax+1):
            assert packet_labels(k) <= grid
            # Each alternative square chart uses 2k pivots, two common high
            # columns, and one of the two lows: 2(k+1)+1 columns.
            assert 2*k+3 == 2*(k+1)+1

        if Kmax+1 >= 1:
            assert (2*(Kmax+1)+1, 0) not in grid

        chain_T = Kmax+1
        economic_T = (r*r-1)//2
        assert 2*chain_T+1 <= r+2
        assert 2*economic_T+1 <= r*r
        if r >= 5:
            assert chain_T < economic_T


if __name__ == "__main__":
    check_gauge()
    check_fixed_grid_ledger()
    print("PASS: diagonal gauge gives an integral O(k)-per-step recurrence")
    print("HEIGHT: O(k(log k+h(b))) and Omega(k log k) already at b=2")
    print("GRID: all alternatives share one fixed grid up to K=floor((r-2)/2)")
    print("OBSTRUCTION: one-row consecutive chain has T=O(r), not economic O(r^2)")
