#!/usr/bin/env python3
"""Structural checks for Note 2040's p-adic TLS boundary."""

from collections import defaultdict, deque

import sympy as sp


def check_uniformizer_valuation_transcendence():
    # A polynomial over the residue/scalar field has coefficients of
    # B_dR-valuation zero. Distinct t-powers therefore have distinct valuations.
    for degree in range(1, 10):
        support = list(range(degree + 1))
        valuations = {j: j for j in support}
        assert len(set(valuations.values())) == len(support)
        minimum = min(valuations.values())
        assert list(valuations.values()).count(minimum) == 1


def check_scalar_log_valuation_and_tate_are_different():
    objects = {
        "complex_tate": ("C", "2*pi*i"),
        "fontaine_tate": ("B_dR", "t_p"),
        "padic_log": ("Qpbar", "log_p(beta)"),
        "valuation": ("Q", "v_p(beta)"),
    }
    assert len(set(objects.values())) == 4
    assert objects["fontaine_tate"][0] != objects["padic_log"][0]
    assert objects["padic_log"][0] != objects["valuation"][0]


def check_B2_cannot_test_polynomial_independence():
    t = sp.symbols("t")
    quotient_relation = sp.rem(t**2, t**2, domain=sp.QQ)
    assert quotient_relation == 0
    assert t**2 != 0  # in the polynomial ring / full B_dR analogue


def check_complex_and_padic_evaluation_kernels_need_not_match():
    x = sp.symbols("x")
    formal = sp.Poly(x - 1, x)
    complex_point = {x: 1}
    padic_point_model = {x: 2}
    assert formal.as_expr().subs(complex_point) == 0
    assert formal.as_expr().subs(padic_point_model) != 0


def check_kummer_shadow_loses_data():
    # Model kappa -> scalar log as a projection with a Tate-direction kernel.
    scalar_log, t_direction = sp.symbols("scalar_log t_direction")
    kappa = scalar_log + t_direction
    projection = {t_direction: 0}
    assert sp.expand(kappa.subs(projection)) == scalar_log
    assert sp.expand((kappa + t_direction).subs(projection)) == scalar_log
    assert kappa + t_direction != kappa


def check_implication_graph_and_missing_arrows():
    edges = {
        "complex numerical relation": set(),
        "CMD": {"formal motivic zero"},
        "formal motivic zero": {"zero in every realization"},
        "zero in every realization": {"full p-adic Kummer relation"},
        "PKG": {"no unexpected full p-adic Kummer relation"},
        "B_dR valuation": {"scalar p-adic TLS"},
        "depth-two 1-motive theorem": {"linear relations in B2"},
        "Howe-Klevdal": {"local admissible-pair transcendence"},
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

    assert reachable("CMD", "full p-adic Kummer relation")
    assert reachable("B_dR valuation", "scalar p-adic TLS")
    assert not reachable("complex numerical relation", "full p-adic Kummer relation")
    assert not reachable("B_dR valuation", "no unexpected full p-adic Kummer relation")
    assert not reachable("depth-two 1-motive theorem", "PKG")
    assert not reachable("Howe-Klevdal", "full p-adic Kummer relation")


def main():
    checks = [
        check_uniformizer_valuation_transcendence,
        check_scalar_log_valuation_and_tate_are_different,
        check_B2_cannot_test_polynomial_independence,
        check_complex_and_padic_evaluation_kernels_need_not_match,
        check_kummer_shadow_loses_data,
        check_implication_graph_and_missing_arrows,
    ]
    for check in checks:
        check()
        print(f"PASS {check.__name__}")
    print("All Note 2040 checks passed.")


if __name__ == "__main__":
    main()

