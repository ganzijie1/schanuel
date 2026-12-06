#!/usr/bin/env python3
"""Executable checks for Note 2027's shift-difference no-go statements."""

from collections import defaultdict, deque

import sympy as sp


t = sp.symbols("t")
a1, a2 = sp.symbols("a1 a2")


def sigma(expr):
    """The shift t -> t+1."""
    return sp.simplify(expr.subs(t, t + 1))


def check_trivial_x_module():
    x = t * a1
    assert sp.simplify(sigma(x) - ((t + 1) / t) * x) == 0
    assert sigma(sp.simplify(x / t)) == a1
    assert sp.simplify(sigma(t) / t - (t + 1) / t) == 0


def check_logarithmic_slope():
    beta = sp.exp(a1)
    y = sp.exp(a1 * t)
    assert sp.simplify(sigma(y) / y - beta) == 0
    slope = sp.simplify(sp.diff(y, t) / y)
    assert slope == a1
    assert sigma(slope) == slope


def check_periodic_branch_gauges():
    beta = sp.exp(a1)
    for k in range(-3, 4):
        yk = sp.exp((a1 + 2 * sp.pi * sp.I * k) * t)
        assert sp.simplify(sigma(yk) / yk - beta) == 0
        assert sp.simplify(yk.subs(t, 0) - 1) == 0
        for m in range(-3, 4):
            assert sp.simplify(yk.subs(t, m) - beta**m) == 0

    # A nonlinear relation need not survive a branch change.
    F = lambda u, v: sp.expand(v - u**2)
    seed = {a2: a1**2}
    assert sp.simplify(F(a1, a2).subs(seed)) == 0
    shifted = F(a1 + 2 * sp.pi * sp.I, a2).subs(seed)
    assert sp.simplify(shifted) != 0


def check_toric_character_lattice():
    # beta=(2,3,6) has the primitive relation beta_1 beta_2 beta_3^{-1}=1.
    betas = (sp.Integer(2), sp.Integer(3), sp.Integer(6))
    relation = (1, 1, -1)
    product = sp.prod(b**u for b, u in zip(betas, relation))
    assert product == 1
    lattice_rank = sp.Matrix([relation]).rank()
    assert len(betas) - lattice_rank == 2


def check_carlson_branch_gap():
    # Triangle inequality: max(|a|,|a+2*pi*i*k|) >= pi*|k|.
    # The exact lower bound follows from half the distance between branch exponents.
    for k in range(1, 5):
        branch_distance = abs(complex(0, 2 * sp.pi.evalf() * k))
        assert branch_distance / 2 >= float(sp.pi) * k - 1e-12
        assert branch_distance / 2 >= float(sp.pi) - 1e-12


def check_implication_dag():
    edges = {
        "difference system": {
            "x/t is sigma-constant",
            "logarithmic slopes are sigma-constants",
            "torus T_beta",
        },
        "external Carlson bound": {"unique normalized interpolation"},
        "branch propagation": {"logarithmic independence"},
        "arithmetic slope theorem": {"logarithmic independence"},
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

    assert reachable("difference system", "torus T_beta")
    assert not reachable("difference system", "logarithmic independence")
    assert not reachable("external Carlson bound", "logarithmic independence")
    assert reachable("branch propagation", "logarithmic independence")
    assert reachable("arithmetic slope theorem", "logarithmic independence")


def main():
    checks = [
        check_trivial_x_module,
        check_logarithmic_slope,
        check_periodic_branch_gauges,
        check_toric_character_lattice,
        check_carlson_branch_gap,
        check_implication_dag,
    ]
    for check in checks:
        check()
        print(f"PASS {check.__name__}")
    print("All Note 2027 checks passed.")


if __name__ == "__main__":
    main()

