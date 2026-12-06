"""Exact checks for Note 1719's local residue-kernel lifting."""

from __future__ import annotations

from itertools import combinations

import sympy as sp


THETA = sp.symbols("Theta")


def valuation_at_zero(expr):
    expr = sp.cancel(expr)
    if expr == 0:
        return sp.oo
    numerator, denominator = sp.fraction(expr)
    numerator = sp.Poly(numerator, THETA)
    denominator = sp.Poly(denominator, THETA)
    nval = min(m[0] for m, coefficient in numerator.terms()
               if coefficient != 0)
    dval = min(m[0] for m, coefficient in denominator.terms()
               if coefficient != 0)
    return nval - dval


def matrix_min_valuation(matrix):
    return min(valuation_at_zero(entry) for entry in matrix)


def leading_residue(matrix, value):
    return matrix.applyfunc(
        lambda entry: sp.cancel(entry / THETA**value).subs(THETA, 0)
        if entry != 0 else sp.Integer(0)
    )


def kernel_then_complement(residue):
    """Return U=[basis ker(residue), complement], exactly over QQ."""
    width = residue.cols
    kernel = residue.nullspace()
    columns = list(kernel)
    current = sp.Matrix.hstack(*columns) if columns else sp.zeros(width, 0)
    for index in range(width):
        candidate = sp.eye(width).col(index)
        trial = current.row_join(candidate)
        if trial.rank() > current.rank():
            columns.append(candidate)
            current = trial
        if len(columns) == width:
            break
    U = sp.Matrix.hstack(*columns)
    assert U.det() != 0
    return U, residue.rank()


def residue_lift(Q):
    """Construct X with {x:Q*x integral}=X*O^L."""
    width = Q.cols
    X = sp.eye(width)
    rank_increments = []
    history = []
    while matrix_min_valuation(Q * X) < 0:
        value = matrix_min_valuation(Q * X)
        residue = leading_residue(Q * X, value)
        U, rank = kernel_then_complement(residue)
        J = sp.diag(*([1] * (width - rank) + [THETA] * rank))
        old_X = X
        X = (X * U * J).applyfunc(sp.cancel)
        history.append((old_X, value, residue, U, J, X))
        rank_increments.append(rank)
        assert len(rank_increments) <= 100
    return X, rank_increments, history


def determinantal_divisor(matrix, size):
    minors = []
    for rows in combinations(range(matrix.rows), size):
        for columns in combinations(range(matrix.cols), size):
            minor = sp.expand(matrix.extract(rows, columns).det())
            if minor != 0:
                minors.append(sp.Poly(minor, THETA, domain=sp.QQ))
    result = minors[0]
    for minor in minors[1:]:
        result = sp.gcd(result, minor)
    return sp.monic(result).as_expr()


def check_coupled_family(q):
    B = sp.diag(1, THETA**q)
    G = sp.Matrix([[0, 0], [1, THETA**(q - 1)]])
    A = B.row_join(G)
    Q = B.inv() * G
    X, increments, history = residue_lift(Q)

    assert matrix_min_valuation(Q * X) >= 0
    assert sum(increments) == q
    assert len(increments) == q
    assert valuation_at_zero(X.det()) == q
    assert determinantal_divisor(A, 2) == 1
    assert valuation_at_zero(B.det()) == q

    expected = sp.Matrix([[-THETA**(q - 1), THETA**q], [1, 0]])
    # Bases may differ by a local unimodular matrix.  Their transition has
    # determinant a unit and integral entries in both directions.
    transition = X.inv() * expected
    reverse = expected.inv() * X
    assert matrix_min_valuation(transition) >= 0
    assert matrix_min_valuation(reverse) >= 0
    assert valuation_at_zero(transition.det()) == 0

    kernel_basis = (-Q * X).col_join(X)
    assert A * kernel_basis == sp.zeros(2, 2)
    assert valuation_at_zero(kernel_basis[2:, :].det()) == q

    independent = sp.diag(THETA**q, THETA)
    assert matrix_min_valuation(Q * independent) >= 0
    assert valuation_at_zero(independent.det()) == q + 1

    # Every refinement imposes exactly the current lowest residue condition.
    for old_X, value, residue, U, J, new_X in history:
        assert value < 0
        nullity = U.cols - residue.rank()
        assert residue * U[:, :nullity] == sp.zeros(residue.rows, nullity)
        assert new_X == old_X * U * J


def check_nontrivial_old_divisor():
    # Here D=Theta^3 and Delta_2(A)=Theta^2, so the free lattice must
    # have determinant valuation one rather than the whole chart valuation.
    B = sp.diag(THETA**2, THETA)
    G = sp.diag(THETA, THETA)
    A = B.row_join(G)
    Q = B.inv() * G
    X, increments, _ = residue_lift(Q)
    delta = determinantal_divisor(A, 2)
    assert valuation_at_zero(B.det()) == 3
    assert valuation_at_zero(delta) == 2
    assert sum(increments) == 1
    assert valuation_at_zero(X.det()) == 1
    assert matrix_min_valuation(Q * X) >= 0


if __name__ == "__main__":
    for pole_order in range(2, 7):
        check_coupled_family(pole_order)
    check_nontrivial_old_divisor()
    print("Note 1719 checks passed: residue lifting allocates local Smith layers.")
