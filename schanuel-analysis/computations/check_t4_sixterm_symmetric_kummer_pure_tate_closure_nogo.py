"""Exact checks for symmetric Kummer pure-Tate closure candidates."""

from __future__ import annotations

import sympy as sp


def symmetric_power_unipotent(degree: int, n: sp.Expr) -> sp.Matrix:
    """Action f(X,Y)->f(X+nY,Y) on X^(d-j)Y^j."""
    X, Y = sp.symbols("X Y")
    basis = [X ** (degree - j) * Y**j for j in range(degree + 1)]
    columns = []
    for monomial in basis:
        image = sp.Poly(sp.expand(monomial.subs(X, X + n * Y)), X, Y)
        columns.append(
            [image.coeff_monomial(target) for target in basis]
        )
    return sp.Matrix.hstack(*(sp.Matrix(column) for column in columns))


def check_rank_two() -> None:
    L, tau, n = sp.symbols("L tau n", nonzero=True)
    P = sp.Matrix([[1, L], [0, tau]])
    U = sp.Matrix([[1, n], [0, 1]])
    assert P.det() == tau
    assert U.det() == 1
    assert U * P == sp.Matrix([[1, L + n * tau], [0, tau]])

    c0, c1 = P[:, 0], P[:, 1]
    assert sp.det(sp.Matrix.hstack(c1, c0)) == -tau
    # The raw coordinate vector e1 gives L, but is not transported by P.
    e1 = sp.Matrix([0, 1])
    assert sp.det(sp.Matrix.hstack(c1, e1)) == L


def check_rank_four_end_and_poincare() -> None:
    L, tau, n = sp.symbols("L tau n", nonzero=True)
    P = sp.Matrix([[1, L], [0, tau]])
    Pdual = P.inv().T
    Pend = sp.kronecker_product(P, Pdual)
    expected_end = sp.Matrix(
        [
            [1, 0, L, 0],
            [-L / tau, 1 / tau, -(L**2) / tau, L / tau],
            [0, 0, tau, 0],
            [0, 0, -L, 1],
        ]
    )
    assert Pend == expected_end
    assert sp.simplify(Pend.det()) == 1

    U = sp.Matrix([[1, n], [0, 1]])
    Uend = sp.kronecker_product(U, U.inv().T)
    expected_uend = sp.Matrix(
        [[1, 0, n, 0], [-n, 1, -(n**2), n], [0, 0, 1, 0], [0, 0, -n, 1]]
    )
    assert Uend == expected_uend

    trace = sp.Matrix([[1, 0, 0, 1]])
    tate = sp.Matrix([[0, 0, 1, 0]])
    assert trace * Uend == trace
    assert tate * Uend == tate
    assert trace * Pend == trace
    assert tate * Pend == sp.Matrix([[0, 0, tau, 0]])

    x = sp.symbols("x0:4")
    row = sp.Matrix(1, 4, x)
    equations = list(sp.expand(row * (Uend - sp.eye(4))))
    solution = sp.solve(equations, x, dict=True)
    assert solution == [{x[0]: x[3], x[1]: 0}]

    Q = tau * Pdual
    assert sp.simplify(P.T * Q) == tau * sp.eye(2)
    Ppoincare = sp.kronecker_product(P, Q)
    assert trace * Ppoincare == tau * trace
    assert sp.simplify(Ppoincare.det()) == tau**4


def check_symmetric_integrality() -> None:
    n = sp.symbols("n", integer=True)
    for degree in range(0, 8):
        S = symmetric_power_unipotent(degree, n)
        assert sp.expand(S.det()) == 1
        assert sp.simplify(S.subs(n, -n) * S) == sp.eye(degree + 1)
        for entry in S:
            assert sp.Poly(entry, n).domain == sp.ZZ


def check_homogenization_and_invariants() -> None:
    L, tau, n = sp.symbols("L tau n", nonzero=True)
    X, Y = sp.symbols("X Y")
    q = 2 - 3 * X + 5 * X**2
    H = 3
    degree = 2 * H
    homogeneous = sp.expand(Y**degree * q.subs(X, X / Y) ** H)
    value = sp.expand(homogeneous.subs({X: L, Y: tau}))
    assert value == sp.expand(tau**degree * q.subs(X, L / tau) ** H)
    translated = sp.expand(value.subs(L, L + n * tau) - value)
    assert translated != 0

    # Bounded-degree invariant-ring check: translation invariance forces all
    # positive L-degree coefficients to vanish.
    max_degree = 6
    coeffs = sp.symbols(f"a0:{max_degree + 1}")
    F = sum(coeffs[j] * L**j for j in range(max_degree + 1))
    delta = sp.Poly(sp.expand(F.subs(L, L + n * tau) - F), L, n)
    equations = list(delta.coeffs())
    solved = sp.solve(equations, coeffs[1:], dict=True)
    assert solved == [{coefficient: 0 for coefficient in coeffs[1:]}]


def main() -> None:
    check_rank_two()
    check_rank_four_end_and_poincare()
    check_symmetric_integrality()
    check_homogenization_and_invariants()
    print("PASS: rank-2 determinant and pure projections discard L")
    print("PASS: rank-4 natural contractions yield only pure 1 and tau")
    print("PASS: symmetric monodromy is integral unimodular")
    print("PASS: tau homogenization remains branch-sensitive")
    print("PASS: polynomial branch invariants are independent of L")


if __name__ == "__main__":
    main()
