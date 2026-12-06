from __future__ import annotations

import sympy as sp


def check_vandermonde_packets() -> None:
    for D in range(0, 11):
        lambdas = list(range(1, D + 2))
        matrix = sp.Matrix([[lam**d for d in range(D + 1)] for lam in lambdas])
        expected = sp.prod(
            lambdas[j] - lambdas[i]
            for i in range(D + 1)
            for j in range(i + 1, D + 1)
        )
        assert matrix.det() == expected
        assert expected != 0


def check_layer_scaling() -> None:
    x, y, lam = sp.symbols("x y lam")
    layers = [
        sp.Integer(7),
        2 * x - 3 * y,
        x**2 + x * y - y**2,
        5 * x**3 - 2 * x * y**2,
    ]
    F = sum(layers)
    scaled = sp.expand(F.subs({x: lam * x, y: lam * y}, simultaneous=True))
    expected = sp.expand(sum(lam**d * layers[d] for d in range(len(layers))))
    assert scaled == expected


def check_quadratic_packet() -> None:
    matrix = sp.Matrix([[1, 1, 1], [1, 2, 4], [1, 3, 9]])
    assert matrix.det() == 2
    h0, h1, h2 = sp.symbols("h0 h1 h2")
    solution = sp.linsolve((matrix, sp.zeros(3, 1)), (h0, h1, h2))
    assert solution == {(0, 0, 0)}


def check_status_dag() -> None:
    edges = {
        "numerical_weight_descent": ["FWP_D"],
        "FWP_D": ["D_plus_1_same_polynomial_returns"],
        "D_plus_1_same_polynomial_returns": ["homogeneous_layer_vanishing"],
        "Vandermonde": ["homogeneous_layer_vanishing"],
        "Gelfond_Schneider": ["zero_homogeneous_form"],
        "homogeneous_layer_vanishing": ["zero_homogeneous_form"],
        "zero_homogeneous_form": ["WDS_D"],
        "WDS_D": [],
    }
    seen: set[str] = set()
    active: set[str] = set()

    def visit(vertex: str) -> None:
        assert vertex not in active
        if vertex in seen:
            return
        active.add(vertex)
        for target in edges[vertex]:
            visit(target)
        active.remove(vertex)
        seen.add(vertex)

    for vertex in edges:
        visit(vertex)
    assert len(seen) == len(edges)


if __name__ == "__main__":
    check_vandermonde_packets()
    check_layer_scaling()
    check_quadratic_packet()
    check_status_dag()
    print("PASS: Note 2042 finite weight-return separation")
    print("  D+1 distinct scalar returns separate D+1 homogeneous layers")
    print("  an inhomogeneous quadratic needs only the returns 1, 2, 3")
    print("  multiplication maps realize scaled periods but do not propagate a relation")

