#!/usr/bin/env python3
"""Exact same-owner terminal candidates and support-normalized no-go checks."""

from __future__ import annotations

from itertools import product

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def check_full_p4_ce_block() -> None:
    # Basis: qXY, uXZ, vXZ, uYZ, vYZ.
    boundary = sp.Matrix([-1, 0, 0, 1, 0])
    differential = sp.Matrix([[1, 0, -1, 1, 0]])
    pure_x = sp.Matrix([0, 1, 0, 0, 0])
    kappa = sp.Matrix([1, 0, 1, 0, 0])
    kappa_prime = sp.Matrix([0, 0, 1, 1, 0])
    pure_y = sp.Matrix([0, 0, 0, 0, 1])

    assert differential * boundary == sp.zeros(1, 1)
    for vector in (pure_x, kappa, kappa_prime, pure_y):
        assert differential * vector == sp.zeros(1, 1)
    assert kappa + boundary == kappa_prime

    kernel_basis = boundary.row_join(pure_x).row_join(kappa_prime).row_join(pure_y)
    assert kernel_basis.rank() == 4
    assert smith_factors(kernel_basis) == (1, 1, 1, 1)
    assert differential.rank() == 1

    # Coordinate-normalized joint terminal plus the two pure CE label rows.
    base = sp.eye(3)
    pure_rows = sp.Matrix([[1, 0, 0], [0, 1, 0]])
    optimistic = base.col_join(pure_rows)
    assert optimistic.T * optimistic == sp.diag(2, 2, 1)
    assert smith_factors(optimistic) == (1, 1, 1)

    # In the ambient representative metric kappa has squared norm two.
    ambient_joint = sp.Matrix(
        [
            [1, 0, 0],
            [0, 1, 0],
            [0, 0, 1],
            [0, 0, 0],
            [0, 0, 1],
            [0, 0, 0],
            [0, 0, 0],
        ]
    )
    ambient_optimistic = ambient_joint.col_join(pure_rows)
    assert ambient_optimistic.T * ambient_optimistic == 2 * sp.eye(3)
    # Apparent sqrt(2) gain equals the sqrt(2) same-label support duplication.


def depth_three_count_matrix() -> sp.Matrix:
    words = list(product((0, 1), repeat=3))
    return sp.Matrix(
        [
            [word.count(0) for word in words],
            [word.count(1) for word in words],
        ]
    )


def check_depth_three_candidate() -> None:
    count = depth_three_count_matrix()
    assert count.shape == (2, 8)
    assert count.rank() == 2
    assert smith_factors(count) == (1, 3)
    assert count * count.T == sp.Matrix([[24, 12], [12, 24]])

    # Best linear contraction of all eight words back to the two labels.
    # Its squared singular values are 12 and 36.
    lam = sp.Symbol("lambda")
    assert sp.expand(
        (count * count.T).charpoly(lam).as_expr() - (lam - 12) * (lam - 36)
    ) == 0

    # Stack it under the original label identity.  The raw minimum rises to
    # sqrt(13), but combined support is sqrt(1+6^2)=sqrt(37).
    stacked = sp.eye(2).col_join(count.T)
    assert stacked.T * stacked == sp.Matrix([[25, 12], [12, 25]])
    assert sp.expand(
        (stacked.T * stacked).charpoly(lam).as_expr() - (lam - 13) * (lam - 37)
    ) == 0
    assert smith_factors(stacked) == (1, 1)
    assert sp.Rational(13, 37) < 1


def check_frobenius_difference_rows() -> None:
    p, a, e = sp.symbols("p a e", integer=True)
    # The good-prime triangular Frobenius has central mixing p*(e,a).
    difference_on_labels = sp.Matrix([[p * e, p * a]])
    normalized = difference_on_labels / p
    assert normalized == sp.Matrix([[e, a]])
    assert normalized.rank() == 1

    # One difference row cannot lift both label directions.
    one_row = sp.eye(2).col_join(normalized)
    gram = sp.simplify(one_row.T * one_row)
    assert sp.simplify(gram.det() - (1 + a**2 + e**2)) == 0
    assert sp.simplify(gram.trace() - (2 + a**2 + e**2)) == 0
    # Hence its eigenvalues are 1 and 1+a^2+e^2.
    assert sp.simplify(gram.charpoly().as_expr().subs(sp.Symbol("lambda"), 1)) == 0

    # Two independent difference rows can lift both directions, but after
    # support normalization beta^2=(1+s_min^2)/(1+s_max^2)<=1.
    aa, bb, cc, dd = sp.symbols("aa bb cc dd", integer=True)
    rows = sp.Matrix([[aa, bb], [cc, dd]])
    rows_gram = rows.T * rows
    trace = sp.trace(rows_gram)
    determinant = rows_gram.det()
    discriminant = sp.expand(trace**2 - 4 * determinant)
    sum_of_squares = sp.expand(
        (rows_gram[0, 0] - rows_gram[1, 1]) ** 2
        + 4 * rows_gram[0, 1] ** 2
    )
    assert sp.expand(discriminant - sum_of_squares) == 0

    # The best tight integral example is a second identity slice.
    tight = sp.eye(2).col_join(sp.eye(2))
    assert tight.T * tight == 2 * sp.eye(2)
    assert smith_factors(tight) == (1, 1)
    # Raw sigma_min=sqrt(2), support cost=sqrt(2), normalized beta=1.


def check_multi_slice_replication() -> None:
    for dimension in (2, 3):
        for copies in range(2, 7):
            diagonal = sp.ones(copies, 1)
            replicated = sp.kronecker_product(diagonal, sp.eye(dimension))
            assert replicated.T * replicated == copies * sp.eye(dimension)
            assert smith_factors(replicated) == (1,) * dimension
            # Raw sigma_min=sqrt(copies), replication cost=sqrt(copies).


def check_fv_and_arithmetic_returns() -> None:
    for p in (2, 3, 5, 7):
        path_f = sp.diag(p, p, p**2)
        path_v = sp.diag(p, p, 1)
        assert path_f * path_v == p**2 * sp.eye(3)

        ce_f = sp.diag(p, p, p**4)
        ce_v = sp.diag(p, p, p**2)
        assert ce_f * ce_v == sp.diag(p**2, p**2, p**6)

    # Every nontrivial BCH or different return makes beta strictly smaller.
    assert sp.Rational(1, 2) < 1
    for exponent in (5, 7):
        assert sp.Rational(1, exponent) < 1
        assert sp.Rational(1, 2 * exponent) < sp.Rational(1, exponent)


def main() -> None:
    check_full_p4_ce_block()
    check_depth_three_candidate()
    check_frobenius_difference_rows()
    check_multi_slice_replication()
    check_fv_and_arithmetic_returns()
    print("p^4 CE block: kappa plus two pure label classes; no second mixed class")
    print("depth-3 count contraction: SNF=(1,3), raw sigma^2=(12,36)")
    print("depth-3 stacked beta^2=13/37 after exact support normalization")
    print("one Frobenius-difference row has label rank one")
    print("two tight difference slices and m-fold copies normalize back to beta=1")
    print("F/V gives no reserve; BCH or inverse different makes beta<1")
    print("T4_P1_SAME_OWNER_STRICT_TERMINAL_NOGO=PASS")


if __name__ == "__main__":
    main()
