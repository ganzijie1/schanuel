"""Exact checks for Note 1722: Toeplitz residues and the optimal chart."""

from __future__ import annotations

import importlib.util
import itertools
from pathlib import Path

import sympy as sp


THETA = sp.symbols("Theta")


def load_lifting():
    path = Path(__file__).with_name("check-residue-kernel-smith-allocation.py")
    spec = importlib.util.spec_from_file_location("residue_lifting", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def coefficient_matrix(matrix, exponent):
    return matrix.applyfunc(
        lambda entry: sp.series(entry, THETA, 0, exponent + 1)
        .removeO().expand().coeff(THETA, exponent)
    )


def check_truncated_toeplitz_identity():
    q = 3
    Q = sp.Matrix([
        [THETA**-2, THETA**-1],
        [0, THETA**-3 + 2*THETA**-1],
    ])
    blocks = {
        exponent: coefficient_matrix(Q, exponent)
        for exponent in range(-q, 0)
    }
    TQ = sp.zeros(q * Q.rows, q * Q.cols)
    # Output block a records exponent -q+a; input block t records x_t.
    for a in range(q):
        output_exponent = -q + a
        for t in range(q):
            source_exponent = output_exponent - t
            if source_exponent in blocks:
                TQ[a*Q.rows:(a+1)*Q.rows,
                   t*Q.cols:(t+1)*Q.cols] = blocks[source_exponent]

    symbols = sp.symbols(f"x0:{q*Q.cols}")
    digits = [
        sp.Matrix(symbols[t*Q.cols:(t+1)*Q.cols])
        for t in range(q)
    ]
    x = sum((THETA**t * digits[t] for t in range(q)),
            sp.zeros(Q.cols, 1))
    negative = []
    for exponent in range(-q, 0):
        negative.extend(coefficient_matrix(Q*x, exponent))
    assert sp.Matrix(negative) == TQ * sp.Matrix(symbols)


def valuation(poly):
    poly = sp.Poly(sp.expand(poly), THETA)
    return min(monomial[0] for monomial, coefficient in poly.terms()
               if coefficient != 0)


def full_box_matrix(T=4, r=3):
    alpha, b = sp.Rational(7, 3), sp.Integer(2)
    columns = [(i, j) for j in range(r) for i in range(r)]

    def vector(column):
        i, j = column
        beta = sp.Rational(i) + alpha*j
        return [beta**t for t in range(T)] + [
            b**i * beta**t * THETA**j for t in range(T)
        ]

    A = sp.Matrix.hstack(*(sp.Matrix(vector(c)) for c in columns))
    low = columns[:T]
    high = columns[-T:]
    chart = high + low
    chart_indices = [columns.index(c) for c in chart]
    free_indices = [k for k in range(len(columns)) if k not in chart_indices]
    return A, chart_indices, free_indices


def check_real_optimal_packet():
    lifting = load_lifting()
    A, chart, free = full_box_matrix()
    B = A[:, chart]
    G = A[:, free]
    D = sp.expand(B.det())
    kappa = valuation(D)

    maximal_valuations = []
    for selected in itertools.combinations(range(A.cols), A.rows):
        minor = sp.expand(A[:, selected].det())
        if minor != 0:
            maximal_valuations.append(valuation(minor))
    assert kappa == 1
    assert min(maximal_valuations) == kappa

    Q = B.inv() * G
    assert lifting.matrix_min_valuation(Q) >= 0
    X, increments, history = lifting.residue_lift(Q)
    assert X == sp.eye(len(free))
    assert increments == []
    assert history == []

    # The normalized polynomial circuit is integral after removing Theta^kappa.
    # Reuse Q: adj(B)G=DQ.  Forming the symbolic 8 by 8 adjugate directly
    # is much more expensive and checks exactly the same divisibility.
    normalized_pivot = (D * Q / THETA**kappa).applyfunc(sp.cancel)
    normalized_free = sp.cancel(D / THETA**kappa)
    for entry in normalized_pivot:
        assert sp.denom(entry) == 1
    assert sp.denom(normalized_free) == 1
    assert normalized_free.subs(THETA, 0) != 0


if __name__ == "__main__":
    check_truncated_toeplitz_identity()
    check_real_optimal_packet()
    print("Note 1722 checks passed: optimal chart has an empty residue tower.")
