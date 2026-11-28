"""Exact CommonRoyCertificate prototype with a principal prime relation.

The relation is (V) in Z[U,V].  It is preserved by E_U=U*d/dU, so the
finite relation resolution, target reduction, evaluation, and the existing
relation-free Spencer differential are compatible on the same window.
"""

from __future__ import annotations

import sympy as sp

from common_roy_certificate_prototype import (
    determinantal_divisor,
    independent_row_basis,
    relation_free_system,
)


def coordinate_vector(monomial, basis):
    vector = sp.zeros(len(basis), 1)
    vector[basis.index(monomial)] = 1
    return vector


def primitive_integer_vector(vector):
    denominator = sp.ilcm(*[int(sp.denom(entry)) for entry in vector])
    integral = [int(entry * denominator) for entry in vector]
    content = sp.igcd(*integral)
    if content == 0:
        content = 1
    return sp.Matrix([entry // abs(content) for entry in integral])


def main():
    phi_free, ambient_basis, constant_row_free = relation_free_system()
    assert ambient_basis[constant_row_free] == (0, 0)

    # The principal relation is q=V.  The quotient has the U-monomials in
    # the current finite target window as an integral normal-form basis.
    quotient_basis = [monomial for monomial in ambient_basis if monomial[1] == 0]
    relation_multiplier_basis = [
        (u_degree, v_degree - 1)
        for u_degree, v_degree in ambient_basis
        if v_degree > 0
    ]

    rho = sp.Matrix.hstack(
        *[
            coordinate_vector(monomial, quotient_basis)
            if monomial[1] == 0
            else sp.zeros(len(quotient_basis), 1)
            for monomial in ambient_basis
        ]
    )
    section = sp.Matrix.hstack(
        *[coordinate_vector(monomial, ambient_basis) for monomial in quotient_basis]
    )
    d_relation = sp.Matrix.hstack(
        *[
            coordinate_vector((u_degree, v_degree + 1), ambient_basis)
            for u_degree, v_degree in relation_multiplier_basis
        ]
    )

    # This is a split exact finite slice of
    # 0 -> Z[U,V] --times V--> Z[U,V] -> Z[U] -> 0.
    assert rho * d_relation == sp.zeros(rho.rows, d_relation.cols)
    assert rho * section == sp.eye(len(quotient_basis))
    based_decomposition = section.row_join(d_relation)
    assert abs(int(based_decomposition.det())) == 1
    assert d_relation.rank() == d_relation.cols
    assert len(rho.nullspace()) == d_relation.cols

    # E_U is diagonal on monomials and preserves the principal relation.
    euler_ambient = sp.diag(*[u_degree for u_degree, _ in ambient_basis])
    euler_quotient = sp.diag(*[u_degree for u_degree, _ in quotient_basis])
    euler_relation = sp.diag(
        *[u_degree for u_degree, _ in relation_multiplier_basis]
    )
    assert rho * euler_ambient == euler_quotient * rho
    assert euler_ambient * d_relation == d_relation * euler_relation

    # Target reduction is a literal chain map from the relation-free
    # Macaulay system to the relation quotient.
    phi_relation = rho * phi_free
    assert phi_relation == rho * phi_free
    constant_row = quotient_basis.index((0, 0))

    nonconstant_rows = [row for row in range(phi_relation.rows) if row != constant_row]
    b_matrix = independent_row_basis(phi_relation[nonconstant_rows, :])
    a_matrix = b_matrix.col_join(phi_relation[constant_row, :])
    assert a_matrix.rank() == b_matrix.rows + 1
    delta_b = determinantal_divisor(b_matrix)
    delta_a = determinantal_divisor(a_matrix)
    positive_generator = delta_a // delta_b
    assert positive_generator == 1

    # The constant certificate is nontrivial: no selected column is the
    # constant, but this primitive combination is exactly one modulo (V).
    certificate = sp.Matrix([-2, 0, 3, 0, 0, 0, 0, 0])
    constant = sp.zeros(phi_relation.rows, 1)
    constant[constant_row] = 1
    assert phi_relation * certificate == constant

    kernel = [primitive_integer_vector(vector) for vector in phi_relation.nullspace()]
    preimage_constant_rank = phi_relation.cols - b_matrix.rank()
    assert len(kernel) == 5
    assert preimage_constant_rank == 6
    assert sp.Matrix.hstack(*kernel, certificate).rank() == 6

    # Evaluation at (U,V)=(2,0) kills every relation boundary and commutes
    # with normal-form reduction.
    evaluation_free = sp.Matrix(
        [[sp.Integer(2) ** u_degree * sp.Integer(0) ** v_degree
          for u_degree, v_degree in ambient_basis]]
    )
    evaluation_relation = sp.Matrix(
        [[sp.Integer(2) ** u_degree for u_degree, _ in quotient_basis]]
    )
    assert evaluation_relation * rho == evaluation_free
    assert evaluation_free * d_relation == sp.zeros(1, d_relation.cols)
    assert evaluation_relation[constant_row] == 1

    source_functional = evaluation_relation * phi_relation
    for syzygy in kernel:
        assert source_functional * syzygy == sp.zeros(1, 1)
    assert (source_functional * certificate)[0] == positive_generator

    # Primitive constant and exact archimedean quotient invariant.
    assert section[:, constant_row][constant_row_free] == 1
    gram_b = int((b_matrix * b_matrix.T).det())
    gram_a = int((a_matrix * a_matrix.T).det())
    covolume_squared = sp.Rational(
        delta_a**2 * gram_b,
        delta_b**2 * gram_a,
    )
    assert covolume_squared == sp.Rational(1, 74)

    print(
        {
            "principal_relation": "(V)",
            "relation_complex_ranks": (d_relation.cols, len(ambient_basis), len(quotient_basis)),
            "relation_complex_split_exact_over_Z": True,
            "euler_preserves_relation_complex": True,
            "phi_relation_equals_rho_phi_free": True,
            "primitive_constant": True,
            "source_syzygy_rank": len(kernel),
            "preimage_constant_rank": preimage_constant_rank,
            "quotient_rank": preimage_constant_rank - len(kernel),
            "positive_generator": positive_generator,
            "evaluation_point": (2, 0),
            "evaluation_kills_relation_boundaries": True,
            "evaluation_kills_source_syzygies": True,
            "covolume_squared": covolume_squared,
            "all_checks_exact": True,
        }
    )


if __name__ == "__main__":
    main()
