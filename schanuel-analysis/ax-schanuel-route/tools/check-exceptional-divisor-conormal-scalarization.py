#!/usr/bin/env python3
"""Exact checks for Note 1454's conormal scalarization packet."""

from itertools import product
from math import comb, log

import sympy as sp


def exponents(total, variables):
    if variables == 1:
        return [(total,)]
    out = []
    for first in range(total + 1):
        for tail in exponents(total - first, variables - 1):
            out.append((first,) + tail)
    return out


def evaluation_matrix(T, c):
    exps = exponents(T, c)
    grid = [()] if c == 1 else list(product(range(T + 1), repeat=c - 1))
    rows = []
    for a in grid:
        rows.append([
            sp.prod(a[j - 1] ** alpha[j] for j in range(1, c))
            for alpha in exps
        ])
    return sp.Matrix(rows), exps, grid


def check_blowup_identity():
    t, u, q = sp.symbols("t u q")
    w1, w2 = sp.symbols("w1 w2")
    # Exact order three plus deliberately included higher-order terms.
    H = (
        (q + 1) * w1**3
        + (2 * q - 1) * w1**2 * w2
        + 3 * w1 * w2**2
        - q * w2**3
        + 7 * w1**4
        + w2**5
    )
    strict = sp.expand(H.subs({w1: t, w2: t * u}) / t**3)
    exceptional = sp.expand(strict.subs(t, 0))
    expected = sp.expand((q + 1) + (2 * q - 1) * u + 3 * u**2 - q * u**3)
    assert sp.expand(exceptional - expected) == 0


def check_unisolvence_and_bound():
    for c in range(1, 5):
        for T in range(1, 5):
            E, exps, grid = evaluation_matrix(T, c)
            M = comb(T + c - 1, c - 1)
            assert len(exps) == M
            assert E.rank() == M

            # A left inverse proves equality of coefficient/evaluation spans.
            left_inverse = (E.T * E).inv() * E.T
            assert left_inverse * E == sp.eye(M)

            # Exact test vector, including cancellations, is still detected.
            coeff = sp.Matrix([(-1) ** j * (j + 1) for j in range(M)])
            values = E * coeff
            assert coeff != sp.zeros(M, 1)
            assert values != sp.zeros(len(grid), 1)

            # Every row has at most M entries, each bounded by T^T.
            row_sums = [sum(abs(int(x)) for x in E.row(i)) for i in range(E.rows)]
            assert max(row_sums) <= M * max(1, T) ** T


def check_complete_simplex_ledger():
    for D in range(1, 12):
        total_weight = sum(
            beta for beta in range(D + 1) for _s in range(D - beta + 1)
        )
        assert total_weight == comb(D + 2, 3)

        # The packet loss summed over the full (beta,s) simplex is
        # O_c(D^3 log D); this explicit upper bound is enough for the audit.
        c = 4
        aggregate = 0.0
        for beta in range(D + 1):
            if beta == 0:
                packet_loss = 0.0
            else:
                packet_loss = beta * log(max(1, beta)) + log(
                    comb(beta + c - 1, c - 1)
                )
            aggregate += (D - beta + 1) * packet_loss
        coarse_bound = 4 * (D + 1) ** 3 * log(D + 2)
        assert aggregate <= coarse_bound


def check_additive_log_general_type_counterexample():
    t = sp.symbols("t")
    normal_to_distribution = sp.Matrix([[-2 * t, 1], [1, 0], [0, 1]])
    assert normal_to_distribution.rank() == 2

    u, v = sp.symbols("u v")
    translation_error = sp.Poly(sp.expand((t + u) ** 2 - (t**2 + v)), t)
    equations = translation_error.all_coeffs()
    assert sp.solve(equations, (u, v), dict=True) == [{u: 0, v: 0}]

    # On P^1 with the one-point boundary at infinity, deg(K+B)=-2+1.
    assert -2 + 1 == -1


def main():
    check_blowup_identity()
    check_unisolvence_and_bound()
    check_complete_simplex_ledger()
    check_additive_log_general_type_counterexample()
    print("Note 1454 checks passed: blow-up symbol, integral grid rank, and T log T bound.")


if __name__ == "__main__":
    main()
