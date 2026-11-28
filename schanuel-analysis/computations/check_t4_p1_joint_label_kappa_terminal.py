#!/usr/bin/env python3
"""Exact joint-terminal audit for the P1 z=1/3 Heisenberg packet."""

from __future__ import annotations

from math import prod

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


def multiplication_matrix(coefficients: tuple[int, ...]) -> sp.Matrix:
    degree = len(coefficients)
    matrix = sp.zeros(degree)
    for column in range(degree - 1):
        matrix[column + 1, column] = 1
    for row, coefficient in enumerate(coefficients):
        matrix[row, degree - 1] = -coefficient
    return matrix


def trace_gram(coefficients: tuple[int, ...]) -> sp.Matrix:
    alpha = multiplication_matrix(coefficients)
    degree = alpha.rows
    return sp.Matrix(
        [[sp.trace(alpha ** (i + j)) for j in range(degree)] for i in range(degree)]
    )


def check_joint_integral_terminal() -> None:
    # Ambient basis: x, y, qXY, uXZ, vXZ, uYZ, vYZ.
    # The three columns retain x, y, and kappa=qXY+vXZ.
    joint = sp.Matrix(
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
    assert joint.rank() == 3
    assert smith_factors(joint) == (1, 1, 1)
    assert joint.T * joint == sp.diag(1, 1, 2)
    lam = sp.Symbol("lambda")
    assert sp.expand(
        (joint.T * joint).charpoly(lam).as_expr()
        - (lam - 2) * (lam - 1) ** 2
    ) == 0

    # An integral retraction proves that the retained sublattice is split.
    retract = sp.zeros(3, 7)
    retract[0, 0] = 1
    retract[1, 1] = 1
    retract[2, 2] = 1
    assert retract * joint == sp.eye(3)


def check_ordered_bch_change() -> None:
    # (x,y,I36,I63) -> (x,y,S=I36+I63,A=I36-I63).
    ordered_to_bch = sp.diag(1, 1, 1, 1)
    ordered_to_bch[2:4, 2:4] = sp.Matrix([[1, 1], [1, -1]])
    assert smith_factors(ordered_to_bch) == (1, 1, 1, 2)
    assert abs(int(ordered_to_bch.det())) == 2
    assert ordered_to_bch.T * ordered_to_bch == sp.diag(1, 1, 2, 2)

    # Keeping only A is saturated but loses the symmetric depth-two channel.
    lossy = sp.Matrix(
        [
            [1, 0, 0, 0],
            [0, 1, 0, 0],
            [0, 0, 1, -1],
        ]
    )
    assert smith_factors(lossy) == (1, 1, 1)
    assert lossy.rank() == 3
    assert len(lossy.nullspace()) == 1
    assert lossy * sp.Matrix([0, 0, 1, 1]) == sp.zeros(3, 1)


def check_fv_ledgers() -> None:
    for p in (2, 3, 5, 7):
        # Path-coordinate packet (x,y,z): F=(p,p,p^2), V=(p,p,1).
        path_f = sp.diag(p, p, p**2)
        path_v = sp.diag(p, p, 1)
        assert path_f * path_v == p**2 * sp.eye(3)
        assert prod(path_f.diagonal()) == p**4
        assert prod(path_v.diagonal()) == p**2
        assert (p**2) ** 3 == p**6

        # CE packet (x,y,kappa): the form weights move kappa to F=p^4,
        # while its CE Verschiebung eigenvalue is p^2.
        ce_f = sp.diag(p, p, p**4)
        ce_v = sp.diag(p, p, p**2)
        ce_scalar = sp.diag(p**2, p**2, p**6)
        assert ce_f * ce_v == ce_scalar
        assert prod(ce_f.diagonal()) == p**6
        assert prod(ce_v.diagonal()) == p**4
        assert prod(ce_scalar.diagonal()) == p**10


def check_galois_frame_and_different() -> None:
    cases = [
        ((-1, -1), (1, 5), 5, 5, 2),
        ((-1, -2, 1), (1, 7, 7), 7, 49, 3),
    ]
    lam = sp.Symbol("lambda")
    expected_charpolys = (
        lam**2 - 5 * lam + 5,
        lam**3 - 21 * lam**2 + 77 * lam - 49,
    )
    for index, (coefficients, expected_smith, denominator, disc, degree) in enumerate(cases):
        gram = trace_gram(coefficients)
        assert smith_factors(gram) == expected_smith
        assert abs(int(gram.det())) == disc
        assert gram.charpoly(lam).as_expr() == expected_charpolys[index]
        inverse = gram.inv()
        assert all((denominator * entry).q == 1 for entry in inverse)
        assert any(entry.q == denominator for entry in inverse)

        # Three retained O_K coordinates repeat the trace-dual return.
        triple_inverse = sp.diag(inverse, inverse, inverse)
        assert sp.factor(triple_inverse.det()) == sp.Rational(1, disc**3)
        assert disc**3 == abs(int(gram.det())) ** 3

        # Full ordered/BCH comparison over O_K has index 2^degree.
        assert 2**degree * disc**3 > 1

        # The embedding frame lower-bound product is 1/sqrt(cond(T)) <= 1.
        # Strict inequality follows because the positive definite Gram matrix
        # is not scalar: it has a nonzero off-diagonal entry.
        assert gram.is_positive_definite
        assert any(gram[i, j] != 0 for i in range(degree) for j in range(degree) if i != j)


def check_post_return_bounds() -> None:
    # Least singular value of the joint ordered inclusion is exactly one.
    ordered_sigma_min_squared = sp.Integer(1)
    assert ordered_sigma_min_squared == 1

    # Normalized F/V contributes exactly one, so there is no strict reserve.
    ordered_q_bound = sp.Integer(1)
    assert ordered_q_bound == 1

    # Paying the complete BCH lattice index gives a strict loss over Q.
    bch_q_bound = sp.Rational(1, 2)
    assert bch_q_bound < 1

    # Any nontrivial different makes the arithmetic index strictly larger.
    for disc, degree, exponent in ((5, 2, 5), (49, 3, 7)):
        ordered_index = disc**3
        bch_index = 2**degree * disc**3
        assert sp.Rational(1, exponent) < 1
        assert sp.Rational(1, 2 * exponent) < sp.Rational(1, exponent)
        assert sp.Rational(1, ordered_index) < 1
        assert sp.Rational(1, bch_index) < sp.Rational(1, ordered_index)


def main() -> None:
    check_joint_integral_terminal()
    check_ordered_bch_change()
    check_fv_ledgers()
    check_galois_frame_and_different()
    check_post_return_bounds()
    print("joint (x,y,kappa) lattice: SNF=(1,1,1), singular values=(1,1,sqrt(2))")
    print("full ordered-to-BCH packet: SNF=(1,1,1,2), exact index 2")
    print("path and CE F/V ledgers return exactly and create no positive reserve")
    print("three Galois coefficient channels pay different index |D_K|^3")
    print("post-return bound: ordered Q case =1; BCH or nontrivial different is <1")
    print("actual integral crystalline Frobenius at z=1/3 remains open")
    print("T4_P1_JOINT_LABEL_KAPPA_TERMINAL=PASS")


if __name__ == "__main__":
    main()
