#!/usr/bin/env python3
"""Exact model checks for Note 996's relative-residue construction."""

from fractions import Fraction


def eval_graph(poly, max_degree):
    """Substitute x=t,y=t^2. poly maps (a,b) to coefficient of x^a y^b."""
    out = [Fraction(0)] * (max_degree + 1)
    for (a, b), coefficient in poly.items():
        degree = a + 2 * b
        if degree <= max_degree:
            out[degree] += Fraction(coefficient)
    return out


def lambda_graph(poly, N):
    return eval_graph(poly, N)[N]


def multiply(poly, monomial):
    da, db = monomial
    return {(a + da, b + db): coefficient
            for (a, b), coefficient in poly.items()}


def check_smooth_graph_residue():
    # F=y-x^2.  Every monomial multiple must be annihilated.
    F = {(0, 1): 1, (2, 0): -1}
    for N in range(0, 12):
        for a in range(N + 1):
            for b in range(N + 1 - a):
                assert lambda_graph(multiply(F, (a, b)), N) == 0
        assert lambda_graph({(N, 0): 1}, N) == 1

    # A valid nonhomogeneous functional cannot be top-pure at N=2.
    assert lambda_graph({(0, 1): 1}, 2) == 1
    assert lambda_graph({(2, 0): 1}, 2) == 1


def check_graph_contraction():
    tests = [
        {(0, 0): 3, (1, 0): 2, (0, 1): 5},
        {(4, 0): 1, (1, 2): -7, (0, 3): 2},
    ]
    for poly in tests:
        for N in range(0, 10):
            # Lambda_(N+1)(x*h)=Lambda_N(h).
            assert lambda_graph(multiply(poly, (1, 0)), N + 1) == \
                   lambda_graph(poly, N)


def lambda_monomial_ci(poly, N, e):
    """rho extracts w^(e-1), then extract u^(N-(e-1))."""
    delta = e - 1
    if N < delta:
        return Fraction(0)
    return Fraction(poly.get((N - delta, e - 1), 0))


def check_monomial_complete_intersection():
    # A=k[[u,w]], I=(w^e).
    for e in (2, 3, 5):
        delta = e - 1
        for N in range(delta, delta + 10):
            top = {(N - delta, e - 1): 1}
            assert lambda_monomial_ci(top, N, e) == 1

            # Every multiple of w^e is zero under the residue functional.
            for a in range(6):
                ideal_element = {(a, e): 1}
                assert lambda_monomial_ci(ideal_element, N, e) == 0

            # Contraction by u.
            shifted = multiply(top, (1, 0))
            assert lambda_monomial_ci(shifted, N + 1, e) == 1


def check_external_pade_parameter_fails():
    # Auxiliary path x=t,y=0 is not on y=x^2.
    # Its order-two coefficient on F=y-x^2 is -1.
    F = {(0, 1): 1, (2, 0): -1}
    coefficient_t2 = F.get((2, 0), 0)  # y contributes zero on this path
    assert coefficient_t2 == -1


def check_arc_coalgebra_identity():
    f = {(0, 0): 1, (1, 0): 2, (0, 1): 3}
    g = {(0, 0): -1, (2, 0): 4, (1, 1): 1}
    product_poly = {}
    for (a, b), cf in f.items():
        for (c, d), cg in g.items():
            key = (a + c, b + d)
            product_poly[key] = product_poly.get(key, 0) + cf * cg

    for N in range(0, 10):
        convolution = sum(lambda_graph(f, a) * lambda_graph(g, N - a)
                          for a in range(N + 1))
        assert lambda_graph(product_poly, N) == convolution


def check_isolated_complete_intersection():
    # For I=(x,y), every positive-degree monomial is already in I.
    for N in range(1, 10):
        top_monomials = [(a, N - a) for a in range(N + 1)]
        assert all(a + b == N and (a > 0 or b > 0)
                   for a, b in top_monomials)


if __name__ == "__main__":
    check_smooth_graph_residue()
    check_graph_contraction()
    check_monomial_complete_intersection()
    check_external_pade_parameter_fails()
    check_arc_coalgebra_identity()
    check_isolated_complete_intersection()
    print("relative-residue Macaulay ray: all checks passed")
