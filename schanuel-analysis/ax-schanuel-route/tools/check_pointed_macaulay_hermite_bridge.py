#!/usr/bin/env python3
"""Exact finite checks for Note 995's Macaulay--Hermite bridge."""

from itertools import product


def monomials_2(max_degree):
    return [(a, b) for a in range(max_degree + 1)
            for b in range(max_degree + 1 - a)]


def pairing(functional, monomial):
    return functional.get(monomial, 0)


def contract(functional, variable):
    """Transpose of multiplication by x (variable=0) or y (variable=1)."""
    out = {}
    for (a, b), value in functional.items():
        if variable == 0 and a > 0:
            out[(a - 1, b)] = value
        if variable == 1 and b > 0:
            out[(a, b - 1)] = value
    return out


def top_x_functional(N):
    return {(N, 0): 1}


def top_y_functional(N):
    return {(0, N): 1}


def check_generator_level_counterexample():
    # I=(y), N=2. Lambda kills y but not its multiplier x*y.
    bad = {(1, 1): 1}
    assert pairing(bad, (0, 1)) == 0
    assert pairing(bad, (1, 1)) == 1


def check_full_macaulay_annihilation_and_cramer_complement():
    # For I=(y), all monomials containing y are Macaulay rows.  Adding all
    # degrees <N leaves exactly x^N as the one nonpivot endpoint column.
    for N in range(1, 12):
        basis = set(monomials_2(N))
        ideal_rows = {(a, b) for (a, b) in basis if b >= 1}
        lower_rows = {(a, b) for (a, b) in basis if a + b < N}
        pivots = ideal_rows | lower_rows
        complement = basis - pivots
        assert complement == {(N, 0)}

        lam = top_x_functional(N)
        assert all(pairing(lam, row) == 0 for row in ideal_rows)
        assert pairing(lam, (N, 0)) == 1


def check_contraction_compatibility():
    for N in range(1, 20):
        assert contract(top_x_functional(N + 1), 0) == top_x_functional(N)
        assert contract(top_x_functional(N + 1), 1) == {}


def check_restriction_is_wrong_transition():
    # A pure degree-(N+1) functional is zero on all monomials of degree <=N.
    for N in range(1, 10):
        lam = top_x_functional(N + 1)
        assert all(pairing(lam, monomial) == 0
                   for monomial in monomials_2(N))


def check_alternating_endpoints_are_not_one_ray():
    levels = {N: (top_x_functional(N) if N % 2 == 0
                  else top_y_functional(N))
              for N in range(1, 12)}
    for variable in (0, 1):
        compatible = True
        for N in range(1, 11):
            if contract(levels[N + 1], variable) != levels[N]:
                compatible = False
                break
        assert not compatible


def check_newton_endpoint_recurrence():
    # Store a univariate polynomial by low-to-high coefficients.
    polynomial = [1]
    for node in range(8):
        old = polynomial
        new = [0] * (len(old) + 1)
        for degree, coefficient in enumerate(old):
            new[degree] -= node * coefficient
            new[degree + 1] += coefficient
        polynomial = new
        assert polynomial[-1] == 1  # exact top-monomial unit
        # The new endpoint polynomial vanishes at every preceding node.
        for previous_node in range(node + 1):
            value = sum(c * previous_node**d
                        for d, c in enumerate(polynomial))
            assert value == 0


if __name__ == "__main__":
    check_generator_level_counterexample()
    check_full_macaulay_annihilation_and_cramer_complement()
    check_contraction_compatibility()
    check_restriction_is_wrong_transition()
    check_alternating_endpoints_are_not_one_ray()
    check_newton_endpoint_recurrence()
    print("pointed Macaulay--Hermite bridge: all checks passed")
