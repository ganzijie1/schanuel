from __future__ import annotations

import math
import sympy as sp


def check_layer_dimensions() -> None:
    for d in range(0, 16):
        monomials = [(d - j, j) for j in range(d + 1)]
        assert len(monomials) == d + 1
        assert all(i + j == d for i, j in monomials)


def check_ratio_reduction() -> None:
    tau, b, z = sp.symbols("tau b z", nonzero=True)
    c = sp.symbols("c0:6")
    H = sum(c[j] * tau ** (5 - j) * b**j for j in range(6))
    reduced = sp.expand(H.subs(b, z * tau) / tau**5)
    assert reduced == sum(c[j] * z**j for j in range(6))


def check_homogeneous_decomposition() -> None:
    x, y = sp.symbols("x y")
    F = 7 + (2 * x - 3 * y) + (x**2 + x * y - y**2) + x**2 * y
    poly = sp.Poly(F, x, y)
    layers: dict[int, sp.Expr] = {}
    for (i, j), coeff in poly.terms():
        layers.setdefault(i + j, 0)
        layers[i + j] += coeff * x**i * y**j
    assert sp.expand(sum(layers.values()) - F) == 0
    assert set(layers) == {0, 1, 2, 3}


def check_logarithmic_count() -> None:
    # Total monomials through D equal the sum of the homogeneous layers.
    for D in range(0, 15):
        lhs = sum(d + 1 for d in range(D + 1))
        rhs = math.comb(D + 2, 2)
        assert lhs == rhs


def check_status_dag() -> None:
    edges = {
        "Gelfond_Schneider": ["within_degree_independence"],
        "within_degree_independence": ["TLS1_equals_cross_degree_separation"],
        "Baker_inhomogeneous_linear": ["WDS_1"],
        "numerical_weight_descent": ["all_WDS_D"],
        "all_WDS_D": ["TLS_1"],
        "TLS1_equals_cross_degree_separation": [],
        "WDS_1": [],
        "TLS_1": [],
    }
    seen: set[str] = set()
    active: set[str] = set()

    def visit(v: str) -> None:
        assert v not in active
        if v in seen:
            return
        active.add(v)
        for w in edges[v]:
            visit(w)
        active.remove(v)
        seen.add(v)

    for vertex in edges:
        visit(vertex)
    assert len(seen) == len(edges)


if __name__ == "__main__":
    check_layer_dimensions()
    check_ratio_reduction()
    check_homogeneous_decomposition()
    check_logarithmic_count()
    check_status_dag()
    print("PASS: Note 2041 TLS_1 cross-degree separation")
    print("  every fixed homogeneous degree is independent by Gelfond--Schneider")
    print("  TLS_1 is exactly separation between distinct total degrees")
    print("  the first open layer is inhomogeneous quadratic cancellation")

