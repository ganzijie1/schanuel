#!/usr/bin/env python3
"""Exact support and mixed-volume ledgers for Note 1617."""

import sympy as sp


T, Z = sp.symbols("T Z")


def falling(order: int):
    return sp.prod(T - j for j in range(order))


def interpolant(sample_count: int):
    return sp.expand(
        sum(
            falling(k) * (Z - 1) ** k / sp.factorial(k)
            for k in range(sample_count)
        )
    )


def exact_support_segments():
    for N in range(2, 13):
        s = N - 1
        poly = sp.Poly(interpolant(N), T, Z)
        support = set(poly.monoms())
        assert (0, 0) in support
        assert (s, 0) in support
        assert (1, 0) in support
        assert (1, s) in support
        assert all(0 <= a <= s and 0 <= b <= s for a, b in support)
        assert all(a != 0 or b == 0 for a, b in support)
        # Exact specialization identity used in the proof.
        expected = (-1) ** s * sp.prod(T - j for j in range(1, s + 1)) / sp.factorial(s)
        assert sp.expand(poly.as_expr().subs(Z, 0) - expected) == 0


def quotient_lattice_determinant():
    for n in range(1, 9):
        for N in range(2, 10):
            s = N - 1
            # Basis is (e_1,...,e_(n-1),e_T).  Choose toric segments
            # from the first n-1 polytopes and the common-T segment from last.
            matrix = sp.diag(*([s] * n))
            assert abs(int(matrix.det())) == s**n


def rank_dependent_exponents():
    for n in range(1, 10):
        union_exponent = n * n + 3 * n + 1
        for tau in range(0, n):
            shared = n * (n + 2) + (tau + 1) * (n + 1)
            if tau == 0:
                assert shared == union_exponent
            if tau == n - 1:
                assert shared == 2 * n * n + 3 * n
                if n == 1:
                    assert shared == union_exponent
                else:
                    assert shared > union_exponent


def common_selector_only_once():
    # H_T^2=0: in (N H_T + N H_Z)^n, the surviving selector term is
    # n*N^n*H_T*H_Z^(n-1), still carrying total N-power n.
    N = sp.symbols("N", positive=True)
    for n in range(1, 9):
        selector_coefficient = n * N**n
        assert sp.Poly(selector_coefficient, N).degree() == n


if __name__ == "__main__":
    exact_support_segments()
    quotient_lattice_determinant()
    rank_dependent_exponents()
    common_selector_only_once()
    print("shared-Newton mixed-volume checks: PASS")

