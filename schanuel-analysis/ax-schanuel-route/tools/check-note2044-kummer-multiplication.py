#!/usr/bin/env python3
"""Exact checks for Note 2044's Kummer multiplication ledger."""

from __future__ import annotations

import sympy as sp


def check_comparison_squares() -> None:
    b, tau, m = sp.symbols("b tau m", nonzero=True)
    pi_alpha = sp.Matrix([[1, 0], [b, tau]])
    pi_power = sp.Matrix([[1, 0], [m * b, tau]])

    p = sp.diag(1, m)
    q = sp.diag(m, 1)

    assert p * pi_alpha == pi_power * p
    assert q * pi_power == pi_alpha * q
    assert p * q == m * sp.eye(2)
    assert q * p == m * sp.eye(2)

    # Standard target coordinates retain a primitive Tate loop.
    assert pi_power[1, 0] == m * b
    assert pi_power[1, 1] == tau
    # The image framing under p uses the m-fold loop.
    image_framing = pi_power * p
    assert image_framing[1, 0] == m * b
    assert image_framing[1, 1] == m * tau


def check_transported_polynomial_changes() -> None:
    x, y, m = sp.symbols("x y m", nonzero=True)
    F = 7 + 2 * x - 3 * y + 5 * x**2 + 11 * x * y - y**3

    standard_target = sp.expand(F.subs(y, y / m))
    assert sp.expand(standard_target.subs(y, m * y) - F) == 0

    scaled_target = sp.expand(F.subs({x: x / m, y: y / m}, simultaneous=True))
    assert sp.expand(
        scaled_target.subs({x: m * x, y: m * y}, simultaneous=True) - F
    ) == 0
    assert sp.expand(F.subs({x: m * x, y: m * y}, simultaneous=True) - F) != 0


def check_tensor_degree_scaling() -> None:
    x, y, m = sp.symbols("x y m")
    layers = [
        sp.Integer(7),
        2 * x - 3 * y,
        x**2 + 5 * x * y - y**2,
        11 * x**2 * y - 2 * y**3,
    ]
    F = sum(layers)
    scaled = sp.expand(F.subs({x: m * x, y: m * y}, simultaneous=True))
    assert scaled == sp.expand(sum(m**d * layer for d, layer in enumerate(layers)))

    for D in range(0, 9):
        eigenvalues = [m**d for d in range(D + 1)]
        assert len(eigenvalues) == D + 1
        if D >= 1:
            assert eigenvalues[0] != eigenvalues[1]


def check_annihilator_is_not_stable() -> None:
    m = sp.symbols("m")
    coefficient_row = sp.Matrix([[1, 1]])
    comparison_vector = sp.Matrix([1, -1])
    degree_operator = sp.diag(1, m)
    assert (coefficient_row * comparison_vector)[0] == 0
    assert (coefficient_row * degree_operator * comparison_vector)[0] == 1 - m


def check_single_isogeny_packet() -> None:
    for D in range(0, 9):
        for m in (2, 3, 5):
            scalars = [m**j for j in range(D + 1)]
            matrix = sp.Matrix([[lam**d for d in range(D + 1)] for lam in scalars])
            expected = sp.prod(
                scalars[j] - scalars[i]
                for i in range(D + 1)
                for j in range(i + 1, D + 1)
            )
            assert matrix.det() == expected
            assert expected != 0


def check_sparse_return_packet() -> None:
    # Three distinct degrees need only three well-chosen returns.
    degrees = [0, 2, 5]
    scalars = [1, 2, 3]
    matrix = sp.Matrix([[lam**d for d in degrees] for lam in scalars])
    assert matrix.det() != 0
    assert matrix.rank() == len(degrees)


def check_status_dag() -> None:
    edges = {
        "Kummer_morphisms": ["scaled_matrix_coefficients"],
        "scaled_matrix_coefficients": [],
        "period_functoriality": ["changed_polynomial_relation"],
        "changed_polynomial_relation": [],
        "same_polynomial_return": ["Vandermonde_separation"],
        "SIKS_D": ["same_polynomial_return"],
        "Vandermonde_separation": ["homogeneous_layer_vanishing"],
        "Gelfond_Schneider": ["zero_homogeneous_layer"],
        "homogeneous_layer_vanishing": ["zero_homogeneous_layer"],
        "zero_homogeneous_layer": ["WDS_D"],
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
    assert "same_polynomial_return" not in edges["period_functoriality"]
    assert "same_polynomial_return" not in edges["Kummer_morphisms"]


if __name__ == "__main__":
    check_comparison_squares()
    check_transported_polynomial_changes()
    check_tensor_degree_scaling()
    check_annihilator_is_not_stable()
    check_single_isogeny_packet()
    check_sparse_return_packet()
    check_status_dag()
    print("PASS: Note 2044 Kummer multiplication ledger")
    print("  complementary 1-motive morphisms satisfy both comparison squares")
    print("  standard target periods are (tau, m*b); m*tau uses an image loop")
    print("  tensor degree d scales by m^d, so numerical relations do not propagate")
    print("  one stable isogeny dilation would give a geometric Vandermonde packet")

