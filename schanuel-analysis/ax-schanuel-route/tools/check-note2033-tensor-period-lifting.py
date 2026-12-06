#!/usr/bin/env python3
"""Exact structural checks for Note 2033's tensor-period ledger."""

from collections import defaultdict, deque
from math import comb

import sympy as sp


def check_monomial_counts_and_hockey_stick():
    for n in range(1, 9):
        for d in range(0, 9):
            exact = [comb(n + k - 1, k) for k in range(d + 1)]
            assert sum(exact) == comb(n + d, d)
            assert exact[d] == comb(n + d - 1, d)


def check_polynomial_relation_is_linear_in_tensor_coordinates():
    x, y = sp.symbols("x y")
    monomials = sp.Matrix([1, x, y, x**2, x * y, y**2])
    coefficients = sp.Matrix([7, -3, 5, 11, -2, 13])
    F = 7 - 3 * x + 5 * y + 11 * x**2 - 2 * x * y + 13 * y**2
    assert sp.expand((coefficients.T * monomials)[0] - F) == 0
    assert len(monomials) == comb(2 + 2, 2)


def check_tensor_weights_leave_one_motives():
    one_motive_weights = {0, -1, -2}
    for k in range(1, 8):
        tensor_weights = {-2 * j for j in range(k + 1)}
        assert min(tensor_weights) == -2 * k
        if k == 1:
            assert tensor_weights <= one_motive_weights
        else:
            assert -4 in tensor_weights
            assert not tensor_weights <= one_motive_weights


def check_galois_and_selected_dimension_ledgers():
    for n in range(1, 12):
        for lattice_rank in (0, 1):
            r = n - lattice_rank
            motivic_galois_dimension = r + 1
            linear_period_space_dimension = r + 2
            selected_log_dimension = n
            tensor_object_galois_dimension = motivic_galois_dimension

            assert motivic_galois_dimension == n + 1 - lattice_rank
            assert linear_period_space_dimension == n + 2 - lattice_rank
            assert tensor_object_galois_dimension == motivic_galois_dimension
            assert selected_log_dimension == n

            for d in range(1, 7):
                coordinate_count = comb(n + d, d)
                assert coordinate_count >= selected_log_dimension + 1
                if d >= 2:
                    assert coordinate_count > motivic_galois_dimension


def check_veronese_dimension_is_not_linear_dependence():
    x, y = sp.symbols("x y")
    z0, z10, z01, z20, z11, z02 = sp.symbols(
        "z0 z10 z01 z20 z11 z02"
    )
    coordinates = [1, x, y, x**2, x * y, y**2]

    gram = []
    for expression in coordinates:
        poly = sp.Poly(expression, x, y)
        gram.append(poly.monoms())
    assert len({monom for row in gram for monom in row}) == len(coordinates)

    substitution = {
        z0: 1,
        z10: x,
        z01: y,
        z20: x**2,
        z11: x * y,
        z02: y**2,
    }
    quadrics = [
        z0 * z20 - z10**2,
        z0 * z11 - z10 * z01,
        z0 * z02 - z01**2,
        z20 * z02 - z11**2,
    ]
    assert all(sp.expand(q.subs(substitution)) == 0 for q in quadrics)


def check_degree_two_guardrails():
    theorem = {
        "coefficient_field": "Q",
        "homogeneous": True,
        "degree": 2,
        "field_transcendence_degree": 1,
    }
    desired_general_dtp2 = {
        "coefficient_field": "Qbar",
        "homogeneous": False,
        "degree": 2,
        "field_transcendence_degree": "unrestricted",
    }
    assert theorem != desired_general_dtp2
    assert theorem["coefficient_field"] != desired_general_dtp2["coefficient_field"]
    assert theorem["homogeneous"] != desired_general_dtp2["homogeneous"]


def check_implication_graph_and_missing_arrows():
    edges = {
        "full GPC": {"DTP_d"},
        "DTP_d": {"no relation of degree at most d"},
        "all DTP_d": {"ALS"},
        "ALS": {"all DTP_d"},
        "Huber-Wuestholz": {"DTP_1"},
        "Roy-Waldschmidt guarded quadratic theorem": {
            "rational homogeneous quadratic, trdeg one"
        },
        "least relation has degree d": {"DTP_(d-1) numerically holds"},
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

    assert reachable("full GPC", "no relation of degree at most d")
    assert reachable("all DTP_d", "ALS")
    assert reachable("ALS", "all DTP_d")
    assert reachable("Huber-Wuestholz", "DTP_1")
    assert not reachable("Huber-Wuestholz", "DTP_d")
    assert not reachable("Huber-Wuestholz", "DTP_2")
    assert not reachable("Roy-Waldschmidt guarded quadratic theorem", "DTP_2")


def main():
    checks = [
        check_monomial_counts_and_hockey_stick,
        check_polynomial_relation_is_linear_in_tensor_coordinates,
        check_tensor_weights_leave_one_motives,
        check_galois_and_selected_dimension_ledgers,
        check_veronese_dimension_is_not_linear_dependence,
        check_degree_two_guardrails,
        check_implication_graph_and_missing_arrows,
    ]
    for check in checks:
        check()
        print(f"PASS {check.__name__}")
    print("All Note 2033 checks passed.")


if __name__ == "__main__":
    main()

