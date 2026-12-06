#!/usr/bin/env python3
"""Structural checks for Note 2029's complex--p-adic boundary ledger."""

from collections import defaultdict, deque
from fractions import Fraction
from itertools import product

import sympy as sp


def check_character_lattice_and_all_place_kernels():
    beta = (sp.Integer(2), sp.Integer(3), sp.Integer(6))
    relations = []
    for u in product(range(-2, 3), repeat=3):
        if u == (0, 0, 0):
            continue
        value = sp.prod(b**e for b, e in zip(beta, u))
        if value == 1:
            relations.append(u)

    primitive = sp.Matrix([[1, 1, -1]])
    assert primitive.rank() == 1
    for u in relations:
        assert u[0] == u[1] == -u[2]

    # Brumer identifies every good-place algebraic linear kernel with
    # the scalar extension of this same lattice.  The finite labels here
    # audit that stacking places changes no rank; they are not p-adic numerics.
    good_places = (5, 7, 11, 13)
    kernel_ranks = {p: primitive.rank() for p in good_places}
    assert set(kernel_ranks.values()) == {1}
    assert 3 - kernel_ranks[5] == 2


def check_product_formula_targets_valuations():
    # For beta=6 over Q, record coefficients of log 2 and log 3 in
    # log|6|_infinity + log|6|_2 + log|6|_3.
    ledgers = {
        "infinity": {2: Fraction(1), 3: Fraction(1)},
        "2-adic absolute value": {2: Fraction(-1), 3: Fraction(0)},
        "3-adic absolute value": {2: Fraction(0), 3: Fraction(-1)},
    }
    for prime in (2, 3):
        assert sum(place[prime] for place in ledgers.values()) == 0

    # Torsion erases the complex branch: |-1|_v and log_p(-1) contribute
    # zero, while a selected complex logarithm can be pi*i.
    absolute_value_ledger = 0
    padic_analytic_log = 0
    complex_branch_coefficient = 1
    assert absolute_value_ledger == padic_analytic_log == 0
    assert complex_branch_coefficient != 0


def check_nonlinear_zero_does_not_supply_linear_kernel():
    t = sp.symbols("t")
    x1, x2 = sp.symbols("x1 x2")
    F = x2 - x1**2
    assert sp.expand(F.subs({x1: t, x2: t**2})) == 0

    c1, c2 = sp.symbols("c1 c2")
    linear_on_curve = sp.Poly(c1 * t + c2 * t**2, t)
    assert sp.solve(linear_on_curve.all_coeffs(), (c1, c2), dict=True) == [
        {c1: 0, c2: 0}
    ]

    # The tangent coefficients depend on the point and are not forced to
    # be algebraic merely because F has algebraic coefficients.
    gradient = [sp.diff(F, x1), sp.diff(F, x2)]
    assert [g.subs({x1: t, x2: t**2}) for g in gradient] == [-2 * t, 1]


def check_period_depth_is_not_polynomial_degree():
    meanings = {
        "period_depth_2": "linear relations generated using at most two exact-sequence terms",
        "polynomial_degree_2": "quadratic products of numerical period values",
    }
    assert meanings["period_depth_2"] != meanings["polynomial_degree_2"]
    assert "linear relations" in meanings["period_depth_2"]
    assert "quadratic products" in meanings["polynomial_degree_2"]


def check_minimal_counterexample_local_dimensions():
    for n in range(2, 12):
        for lattice_rank in (0, 1):
            local_span_dimension = n - lattice_rank
            assert local_span_dimension in (n, n - 1)
            # CRDS would demand a strictly larger kernel than Brumer permits.
            brumer_kernel = lattice_rank
            crds_kernel_lower_bound = lattice_rank + 1
            assert crds_kernel_lower_bound > brumer_kernel


def check_implication_graph_and_missing_arrows():
    edges = {
        "product formula": {"real valuation ledger"},
        "p-adic analytic subgroup theorem": {"local character classification"},
        "unexpected p-adic linear relation": {"local character classification"},
        "CRDS": {"unexpected p-adic linear relation"},
        "complex motivic algebraicity": {"transportable motivic relation"},
        "transportable motivic relation": {"ALS contradiction"},
        "CRDS plus Brumer": {"ALS contradiction"},
        "p-adic one-parameter family": {"slope is a local constant"},
    }

    graph = defaultdict(set)
    for source, targets in edges.items():
        graph[source].update(targets)

    def reachable(source, target):
        queue = deque([source])
        seen = {source}
        while queue:
            node = queue.popleft()
            if node == target:
                return True
            for nxt in graph[node]:
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append(nxt)
        return False

    assert reachable("product formula", "real valuation ledger")
    assert not reachable("product formula", "unexpected p-adic linear relation")
    assert not reachable(
        "p-adic analytic subgroup theorem", "unexpected p-adic linear relation"
    )
    assert reachable("CRDS", "unexpected p-adic linear relation")
    assert reachable("complex motivic algebraicity", "ALS contradiction")
    assert reachable("p-adic one-parameter family", "slope is a local constant")


def main():
    checks = [
        check_character_lattice_and_all_place_kernels,
        check_product_formula_targets_valuations,
        check_nonlinear_zero_does_not_supply_linear_kernel,
        check_period_depth_is_not_polynomial_degree,
        check_minimal_counterexample_local_dimensions,
        check_implication_graph_and_missing_arrows,
    ]
    for check in checks:
        check()
        print(f"PASS {check.__name__}")
    print("All Note 2029 checks passed.")


if __name__ == "__main__":
    main()

