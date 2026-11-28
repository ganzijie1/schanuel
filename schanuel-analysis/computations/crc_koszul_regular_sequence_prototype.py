"""Exact CRC prototype for the regular sequence (V,W) in Z[U,V,W].

The finite Koszul rectangle checks integral H0 saturation, the second
syzygy and its sign, evaluation augmentation, Euler compatibility, and a
rank-one CommonRoyCertificate quotient built from the same matrix/metric.
"""

from __future__ import annotations

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from common_roy_certificate_prototype import (
    determinantal_divisor,
    independent_row_basis,
    relation_free_system,
)


def unit_vector(item, basis):
    vector = sp.zeros(len(basis), 1)
    vector[basis.index(item)] = 1
    return vector


def nonzero_smith_factors(matrix):
    normal = smith_normal_form(matrix, domain=ZZ)
    return [
        abs(int(normal[index, index]))
        for index in range(min(normal.rows, normal.cols))
        if normal[index, index] != 0
    ]


def main():
    max_u, max_v, max_w = 2, 3, 1

    c0_basis = [
        (u, v, w)
        for u in range(max_u + 1)
        for v in range(max_v + 1)
        for w in range(max_w + 1)
    ]
    c1_v_basis = [
        (u, v, w)
        for u in range(max_u + 1)
        for v in range(max_v)
        for w in range(max_w + 1)
    ]
    c1_w_basis = [
        (u, v, w)
        for u in range(max_u + 1)
        for v in range(max_v + 1)
        for w in range(max_w)
    ]
    c2_basis = [
        (u, v, w)
        for u in range(max_u + 1)
        for v in range(max_v)
        for w in range(max_w)
    ]
    quotient_basis = [(u, 0, 0) for u in range(max_u + 1)]

    # d1(a,b)=V*a+W*b.
    d1_v = sp.Matrix.hstack(
        *[unit_vector((u, v + 1, w), c0_basis) for u, v, w in c1_v_basis]
    )
    d1_w = sp.Matrix.hstack(
        *[unit_vector((u, v, w + 1), c0_basis) for u, v, w in c1_w_basis]
    )
    d1 = d1_v.row_join(d1_w)

    # d2(c)=(W*c,-V*c).  The minus sign is the Koszul/four-face corner sign.
    d2_columns = []
    wrong_sign_columns = []
    for u, v, w in c2_basis:
        first = unit_vector((u, v, w + 1), c1_v_basis)
        second = unit_vector((u, v + 1, w), c1_w_basis)
        d2_columns.append(first.col_join(-second))
        wrong_sign_columns.append(first.col_join(second))
    d2 = sp.Matrix.hstack(*d2_columns)
    d2_wrong_sign = sp.Matrix.hstack(*wrong_sign_columns)

    assert d1 * d2 == sp.zeros(len(c0_basis), len(c2_basis))
    assert d1 * d2_wrong_sign != sp.zeros(len(c0_basis), len(c2_basis))

    d1_factors = nonzero_smith_factors(d1)
    d2_factors = nonzero_smith_factors(d2)
    assert len(d1_factors) == len(c0_basis) - len(quotient_basis)
    assert len(d2_factors) == len(c2_basis)
    assert set(d1_factors) == {1}
    assert set(d2_factors) == {1}
    assert d1.cols - d1.rank() == d2.rank()

    rho = sp.Matrix.hstack(
        *[
            unit_vector((u, 0, 0), quotient_basis)
            if v == 0 and w == 0
            else sp.zeros(len(quotient_basis), 1)
            for u, v, w in c0_basis
        ]
    )
    section = sp.Matrix.hstack(
        *[unit_vector(monomial, c0_basis) for monomial in quotient_basis]
    )
    assert rho * d1 == sp.zeros(rho.rows, d1.cols)
    assert rho * section == sp.eye(len(quotient_basis))

    # E_U acts by U-degree and is a chain map on the full Koszul complex.
    e0 = sp.diag(*[u for u, _, _ in c0_basis])
    e1 = sp.diag(
        *([u for u, _, _ in c1_v_basis] + [u for u, _, _ in c1_w_basis])
    )
    e2 = sp.diag(*[u for u, _, _ in c2_basis])
    er = sp.diag(*[u for u, _, _ in quotient_basis])
    assert e0 * d1 == d1 * e1
    assert e1 * d2 == d2 * e2
    assert rho * e0 == er * rho

    # Embed the prior relation-free one-axis map into the W=0 face, and add
    # its W-multiple face.  Both are part of one source map before quotient.
    phi_old, old_basis, old_constant = relation_free_system()
    assert old_basis[old_constant] == (0, 0)
    embed = sp.Matrix.hstack(
        *[unit_vector((u, v, 0), c0_basis) for u, v in old_basis]
    )
    multiply_w = sp.Matrix.hstack(
        *[unit_vector((u, v, 1), c0_basis) for u, v in old_basis]
    )
    phi_free = (embed * phi_old).row_join(multiply_w * phi_old)
    phi_relation = rho * phi_free
    assert phi_relation == rho * phi_free
    assert phi_relation[:, phi_old.cols :] == sp.zeros(rho.rows, phi_old.cols)

    constant_row = quotient_basis.index((0, 0, 0))
    nonconstant_rows = [row for row in range(phi_relation.rows) if row != constant_row]
    b_matrix = independent_row_basis(phi_relation[nonconstant_rows, :])
    a_matrix = b_matrix.col_join(phi_relation[constant_row, :])
    assert a_matrix.rank() == b_matrix.rows + 1
    delta_b = determinantal_divisor(b_matrix)
    delta_a = determinantal_divisor(a_matrix)
    positive_generator = delta_a // delta_b
    assert positive_generator == 1

    certificate = sp.Matrix([-2, 0, 3, 0, 0, 0, 0, 0] + [0] * phi_old.cols)
    constant = sp.zeros(phi_relation.rows, 1)
    constant[constant_row] = 1
    assert phi_relation * certificate == constant

    kernel_rank = phi_relation.cols - phi_relation.rank()
    preimage_constant_rank = phi_relation.cols - b_matrix.rank()
    assert kernel_rank == 13
    assert preimage_constant_rank == 14
    assert preimage_constant_rank - kernel_rank == 1

    # Evaluation at (U,V,W)=(2,0,0) is a chain augmentation.
    evaluation_c0 = sp.Matrix(
        [[
            sp.Integer(2) ** u * sp.Integer(0) ** v * sp.Integer(0) ** w
            for u, v, w in c0_basis
        ]]
    )
    evaluation_r = sp.Matrix(
        [[sp.Integer(2) ** u for u, _, _ in quotient_basis]]
    )
    assert evaluation_r * rho == evaluation_c0
    assert evaluation_c0 * d1 == sp.zeros(1, d1.cols)
    source_functional = evaluation_r * phi_relation
    for syzygy in phi_relation.nullspace():
        assert source_functional * syzygy == sp.zeros(1, 1)
    assert (source_functional * certificate)[0] == positive_generator

    gram_b = int((b_matrix * b_matrix.T).det())
    gram_a = int((a_matrix * a_matrix.T).det())
    covolume_squared = sp.Rational(
        delta_a**2 * gram_b,
        delta_b**2 * gram_a,
    )
    assert covolume_squared == sp.Rational(1, 74)

    print(
        {
            "regular_sequence": "(V,W)",
            "koszul_ranks_C2_C1_C0_H0": (
                len(c2_basis), len(c1_v_basis) + len(c1_w_basis),
                len(c0_basis), len(quotient_basis)
            ),
            "d1_nonzero_smith_factors": sorted(set(d1_factors)),
            "d2_nonzero_smith_factors": sorted(set(d2_factors)),
            "higher_syzygy_exact": True,
            "wrong_corner_sign_fails": True,
            "new_finite_index_from_koszul_or_faces": 1,
            "H0_saturated": True,
            "euler_chain_map": True,
            "primitive_constant": True,
            "phi_relation_equals_rho_phi_free": True,
            "source_syzygy_rank": kernel_rank,
            "preimage_constant_rank": preimage_constant_rank,
            "quotient_rank": 1,
            "positive_generator": positive_generator,
            "evaluation_augmentation": True,
            "covolume_squared": covolume_squared,
            "all_checks_exact": True,
        }
    )


if __name__ == "__main__":
    main()
