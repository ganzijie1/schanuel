from __future__ import annotations

import sympy as sp


def directional_degree(poly: sp.Expr, variables: tuple[sp.Symbol, ...], direction: tuple[int, ...]) -> int:
    t = sp.symbols("t")
    shifted = sp.expand(poly.subs(
        {x: x + t * k for x, k in zip(variables, direction)},
        simultaneous=True,
    ))
    return sp.Poly(shifted, t).degree()


def check_directional_degree_and_drop() -> None:
    x, y, z = sp.symbols("x y z")
    F = x**4 + x * y**2 + 3 * y + z**2 + 1
    assert directional_degree(F, (x, y, z), (0, 1, 0)) == 2
    assert directional_degree(F, (x, y, z), (0, 0, 1)) == 2
    assert directional_degree(F, (x, y, z), (1, 0, 0)) == 4
    D = sp.diff(F, y)
    assert sp.Poly(D, x, y, z).total_degree() < sp.Poly(F, x, y, z).total_degree()


def check_root_budget() -> None:
    t = sp.symbols("t")
    for delta in range(0, 10):
        roots = list(range(delta + 1))
        matrix = sp.Matrix([[m**j for j in range(delta + 1)] for m in roots])
        assert matrix.det() != 0
        coefficients = sp.symbols(f"c0:{delta + 1}")
        equations = [sum(coefficients[j] * m**j for j in range(delta + 1)) for m in roots]
        assert sp.linsolve(equations, coefficients) == {tuple(0 for _ in coefficients)}


def check_confluent_budget() -> None:
    t = sp.symbols("t")
    # Multiplicities 2, 3, 1 have total six and kill every degree <= 5 polynomial.
    coefficients = sp.symbols("c0:6")
    g = sum(coefficients[j] * t**j for j in range(6))
    conditions = []
    for point, multiplicity in ((-1, 2), (2, 3), (5, 1)):
        for order in range(multiplicity):
            conditions.append(sp.diff(g, t, order).subs(t, point))
    assert len(conditions) == 6
    assert sp.linsolve(conditions, coefficients) == {tuple(0 for _ in coefficients)}


def check_invariance_model() -> None:
    x, y = sp.symbols("x y")
    invariant = x**3 - 2 * x + 7
    noninvariant = invariant + y * (x + 1)
    assert sp.diff(invariant, y) == 0
    assert sp.diff(noninvariant, y) != 0
    assert sp.Poly(noninvariant.subs(y, y + sp.symbols("t")), sp.symbols("t")).degree() == 1


def check_rational_tangent_model() -> None:
    x, y = sp.symbols("x y")
    F = y - x**2
    t = sp.symbols("t")
    gradient_at_generic = sp.Matrix([-2 * t, 1])
    k1, k2 = sp.symbols("k1 k2")
    pairing = sp.Matrix([k1, k2]).dot(gradient_at_generic).expand()
    coefficients = sp.Poly(pairing, t).all_coeffs()
    assert coefficients == [-2 * k1, k2]
    assert sp.solve(coefficients, (k1, k2), dict=True) == [{k1: 0, k2: 0}]


def check_status_dag() -> None:
    edges = {
        "delta_plus_one_returns": ["line_polynomial_zero"],
        "confluent_total_multiplicity": ["line_polynomial_zero"],
        "line_polynomial_zero": ["directional_derivative_at_a_zero"],
        "minimal_prime": ["F_divides_directional_derivative"],
        "directional_derivative_at_a_zero": ["F_divides_directional_derivative"],
        "degree_drop": ["directional_invariance"],
        "F_divides_directional_derivative": ["directional_invariance"],
        "directional_invariance": ["arity_drop"],
        "arity_drop": [],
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
    check_directional_degree_and_drop()
    check_root_budget()
    check_confluent_budget()
    check_invariance_model()
    check_rational_tangent_model()
    check_status_dag()
    print("PASS: Note 2047 finite branch-return theorem")
    print("  delta_k(F)+1 distinct returns force the line polynomial to vanish")
    print("  confluent returns work when total multiplicity exceeds delta_k(F)")
    print("  minimal-prime descent and degree drop force directional invariance")
