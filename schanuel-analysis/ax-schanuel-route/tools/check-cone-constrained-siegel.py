from __future__ import annotations

import itertools
import sympy as sp


def check_congruence_lattice():
    for L, H in [(2, 7), (3, 11), (4, 17)]:
        # (H,1,...,1) is primitive, hence its integral kernel is saturated.
        assert sp.gcd_list([H] + [1] * L) == 1
        # Basis: e_i-e_L and H e_L; determinant is H.
        B = sp.zeros(L)
        for i in range(L - 1):
            B[i, i] = 1
            B[L - 1, i] = -1
        B[L - 1, L - 1] = H
        assert abs(B.det()) == H
        short = [1, -1] + [0] * (L - 2)
        assert sum(short) % H == 0
        positives = [
            u for u in itertools.product(range(1, H + 1), repeat=L)
            if sum(u) % H == 0
        ]
        minimum = min(max(u) for u in positives)
        assert minimum >= (H + L - 1) // L


def check_exact_positive_chart_vector():
    A0 = sp.Matrix([[2, 1], [1, 3]])
    AE = sp.Matrix([[1, 0, 2], [2, 1, 1]])
    D = A0.det()
    u = sp.ones(3, 1) * D
    c0 = -A0.adjugate() * AE * sp.ones(3, 1)
    assert A0 * c0 + AE * u == sp.zeros(2, 1)
    assert all(x == D for x in u)


if __name__ == "__main__":
    check_congruence_lattice()
    check_exact_positive_chart_vector()
    print("cone-constrained Siegel checks passed")
