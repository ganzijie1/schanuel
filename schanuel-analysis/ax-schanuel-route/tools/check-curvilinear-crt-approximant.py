"""Exact checks for Note 1712's curvilinear CRT and approximant module."""

from __future__ import annotations

import sympy as sp


X, Y, THETA = sp.symbols('X Y Theta')


def truncated_branch(alpha, centre, order):
    z = X / centre - 1
    return sp.expand(sum(sp.binomial(alpha, k) * z**k
                         for k in range(order)))


def hermite_crt(nodes, branches, order):
    degree = len(nodes) * order
    coefficients = sp.symbols(f'h0:{degree}')
    candidate = sum(coefficients[k] * X**k for k in range(degree))
    equations = []
    for node, branch in zip(nodes, branches):
        for derivative in range(order):
            equations.append(sp.Eq(
                sp.diff(candidate - branch, X, derivative).subs(X, node),
                0,
            ))
    solution = sp.solve(equations, coefficients, dict=True)[0]
    return sp.expand(candidate.subs(solution))


def check_local_and_global_ideals():
    alpha = sp.Rational(3, 2)
    nodes = [sp.Integer(1), sp.Integer(2)]
    order = 3
    local_branches = [
        THETA**n * truncated_branch(alpha, node, order)
        for n, node in enumerate(nodes)
    ]
    H = hermite_crt(nodes, local_branches, order)
    P = sp.prod((X - node)**order for node in nodes)
    assert sp.degree(H, X) < len(nodes) * order
    for node, branch in zip(nodes, local_branches):
        remainder = sp.rem(sp.Poly(H - branch, X, domain=sp.QQ.frac_field(THETA)),
                           sp.Poly((X - node)**order, X,
                                   domain=sp.QQ.frac_field(THETA)))
        assert remainder.is_zero
    # Both global generators vanish in every local jet quotient.
    for node, branch in zip(nodes, local_branches):
        modulus = sp.Poly((X - node)**order, X,
                          domain=sp.QQ.frac_field(THETA))
        assert sp.rem(sp.Poly(P, X, domain=sp.QQ), modulus).is_zero
        assert sp.rem(sp.Poly(H - branch, X,
                              domain=sp.QQ.frac_field(THETA)), modulus).is_zero
    return H, P


def check_euler_matrix_equals_approximant_kernel():
    # A small balanced box: S=2, T=2, r=3.
    alpha = sp.Rational(3, 2)
    b = sp.Integer(2)
    nodes = [sp.Integer(1), b]
    order, r = 2, 3
    branches = [
        THETA**n * truncated_branch(alpha, node, order)
        for n, node in enumerate(nodes)
    ]
    H = hermite_crt(nodes, branches, order)
    P = sp.expand(sp.prod((X - node)**order for node in nodes))
    columns = [(i, j) for j in range(r) for i in range(r)]

    # Raw Euler jets D^t X^iY^j=(i+alpha*j)^t X^iY^j.
    euler = sp.Matrix([
        [sp.expand((i + alpha*j)**t * b**(i*n) * THETA**(j*n))
         for i, j in columns]
        for n in range(2) for t in range(order)
    ])

    # Coefficients of X^i H^j modulo P in the monomial quotient basis.
    quotient_columns = []
    field = sp.QQ.frac_field(THETA)
    modulus = sp.Poly(P, X, domain=field)
    for i, j in columns:
        remainder = sp.rem(sp.Poly(X**i * H**j, X, domain=field), modulus)
        quotient_columns.append([
            remainder.nth(k) for k in range(2 * order)
        ])
    approximant = sp.Matrix(2 * order, len(columns),
                            lambda row, col: quotient_columns[col][row])

    # The two maps differ by an invertible target-basis change, so stacking
    # them does not increase row rank and their nullspaces coincide.
    assert euler.rank() == 2 * order
    assert approximant.rank() == 2 * order
    assert euler.col_join(approximant).rank() == 2 * order

    # Verify (4.2) on an explicit relation from the common nullspace.
    relation = euler.nullspace()[0]
    assert (approximant * relation).applyfunc(sp.cancel) == sp.zeros(2 * order, 1)
    polynomial = sum(relation[k] * X**i * Y**j
                     for k, (i, j) in enumerate(columns))
    substituted = sp.Poly(sp.expand(polynomial.subs(Y, H)), X, domain=field)
    assert sp.rem(substituted, modulus).is_zero


if __name__ == '__main__':
    check_local_and_global_ideals()
    check_euler_matrix_equals_approximant_kernel()
    print('Note 1712 checks passed: curvilinear CRT and box approximant module.')
