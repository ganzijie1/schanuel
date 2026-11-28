"""Same-object CommonRoyCertificate audit for a non-coordinate WMTT slice.

The relation p=(V-U**2) is weighted homogeneous for wt(U,V)=(1,2),
monic triangular, and tangent to the weighted Euler field.  The checker
reduces the existing finite one-axis Roy/Macaulay matrix through this exact
relation complex and computes the rank-one quotient, Smith generator,
evaluation, and Euclidean Gram ledger on that one reduced matrix.

This is a finite algebraic same-object certificate.  It does not assert the
global T2 small-value estimate or identify the Euclidean metric below with
the actual all-parameter T2 weighted metric.
"""

from __future__ import annotations

import math

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from common_roy_certificate_prototype import (
    determinantal_divisor,
    independent_row_basis,
    relation_free_system,
)


def smith_factors(matrix: sp.Matrix) -> list[int]:
    normal = smith_normal_form(matrix, domain=ZZ)
    return [
        abs(int(normal[i, i]))
        for i in range(min(normal.rows, normal.cols))
        if normal[i, i] != 0
    ]


def primitive_integer_vector(vector: sp.Matrix) -> sp.Matrix:
    denominator = sp.ilcm(*[int(sp.denom(entry)) for entry in vector])
    integral = [int(entry * denominator) for entry in vector]
    content = sp.igcd(*integral)
    return sp.Matrix([entry // abs(content) for entry in integral])


def main() -> None:
    phi_free, ambient_basis, constant_row_free = relation_free_system()
    assert ambient_basis[constant_row_free] == (0, 0)

    # Normal form modulo V-U^2 sends U^a V^b to U^(a+2b).
    quotient_degrees = sorted({a + 2 * b for a, b in ambient_basis})
    quotient_basis = [(degree, 0) for degree in quotient_degrees]
    rho = sp.zeros(len(quotient_basis), len(ambient_basis))
    for column, (a, b) in enumerate(ambient_basis):
        rho[quotient_degrees.index(a + 2 * b), column] = 1

    # The two collisions in this finite target window are literal multiples
    # g and Vg of g=V-U^2.  They form the complete relation boundary here.
    ambient_index = {monomial: i for i, monomial in enumerate(ambient_basis)}
    d_relation = sp.zeros(len(ambient_basis), 2)
    d_relation[ambient_index[(0, 1)], 0] = 1
    d_relation[ambient_index[(2, 0)], 0] = -1
    d_relation[ambient_index[(0, 2)], 1] = 1
    d_relation[ambient_index[(2, 1)], 1] = -1
    assert rho * d_relation == sp.zeros(rho.rows, d_relation.cols)

    # Choose one ambient monomial above each quotient degree.  Together with
    # the two relation columns this must be an integral basis, not just a
    # rational decomposition.
    chosen_columns = []
    for degree in quotient_degrees:
        chosen_columns.append(
            next(i for i, (a, b) in enumerate(ambient_basis) if a + 2 * b == degree)
        )
    section = sp.zeros(len(ambient_basis), len(quotient_basis))
    for column, row in enumerate(chosen_columns):
        section[row, column] = 1
    based_decomposition = section.row_join(d_relation)
    assert based_decomposition.shape == (9, 9)
    assert abs(int(based_decomposition.det())) == 1
    assert rho * section == sp.eye(len(quotient_basis))
    assert set(smith_factors(rho)) == {1}
    assert set(smith_factors(d_relation)) == {1}

    # The weighted Euler connection E=U*d_U+2V*d_V satisfies E(g)=2g.
    euler_ambient = sp.diag(*[a + 2 * b for a, b in ambient_basis])
    euler_quotient = sp.diag(*quotient_degrees)
    euler_relation = sp.diag(2, 4)  # E(g)=2g and E(Vg)=4Vg.
    assert rho * euler_ambient == euler_quotient * rho
    assert euler_ambient * d_relation == d_relation * euler_relation

    # CRC-1: there is only one reduced map in every subsequent calculation.
    phi = rho * phi_free
    constant_row = quotient_degrees.index(0)
    nonconstant_rows = [i for i in range(phi.rows) if i != constant_row]
    b_matrix = independent_row_basis(phi[nonconstant_rows, :])
    a_matrix = b_matrix.col_join(phi[constant_row, :])
    assert phi.rank() == 7
    assert b_matrix.rank() == 6
    assert a_matrix.rank() == 7

    # CRC-2/3 and the finite part of CRC-7.
    delta_b = determinantal_divisor(b_matrix)
    delta_a = determinantal_divisor(a_matrix)
    positive_generator = delta_a // delta_b
    assert delta_a == delta_b == 1584
    assert positive_generator == 1
    assert len(phi.nullspace()) == 1
    assert len(phi[nonconstant_rows, :].nullspace()) == 2

    constant_line_vectors = [
        primitive_integer_vector(vector)
        for vector in phi[nonconstant_rows, :].nullspace()
    ]
    images = [int((phi * vector)[constant_row]) for vector in constant_line_vectors]
    assert images == [-1319, -3066]
    assert math.gcd(*[abs(value) for value in images]) == positive_generator

    # -1139*(-1319)+490*(-3066)=1.  This is an integral representative
    # of the oriented generator of Lambda/ker(phi).
    certificate = -1139 * constant_line_vectors[0] + 490 * constant_line_vectors[1]
    constant = sp.zeros(phi.rows, 1)
    constant[constant_row] = 1
    assert phi * certificate == constant
    kernel = primitive_integer_vector(phi.nullspace()[0])
    assert phi * kernel == sp.zeros(phi.rows, 1)
    assert sp.Matrix.hstack(kernel, certificate).rank() == 2

    # CRC-4/5 and the finite column identity in CRC-6.  Evaluation at the
    # relation point (U,V)=(2,4) factors through normal form exactly.
    evaluation_free = sp.Matrix(
        [[sp.Integer(2) ** a * sp.Integer(4) ** b for a, b in ambient_basis]]
    )
    evaluation_quotient = sp.Matrix(
        [[sp.Integer(2) ** degree for degree in quotient_degrees]]
    )
    assert evaluation_quotient * rho == evaluation_free
    assert evaluation_free * d_relation == sp.zeros(1, d_relation.cols)
    assert evaluation_quotient[0, constant_row] == 1
    source_values = evaluation_quotient * phi
    assert source_values == evaluation_free * phi_free
    assert source_values * kernel == sp.zeros(1, 1)
    assert (source_values * certificate)[0] == positive_generator

    # Prototype archimedean ledger, computed from exactly the same phi.  It
    # is deliberately not labelled as the global weighted T2 metric.
    gram_b = int((b_matrix * b_matrix.T).det())
    gram_a = int((a_matrix * a_matrix.T).det())
    covolume_squared = sp.Rational(
        delta_a**2 * gram_b,
        delta_b**2 * gram_a,
    )
    assert covolume_squared == sp.Rational(13288342, 959402501)

    print(
        {
            "relation": "(V-U^2)",
            "wmtt_noncoordinate": True,
            "relation_complex_ranks": (2, 9, 7),
            "relation_complex_split_exact_over_Z": True,
            "weighted_euler_chain_connection": True,
            "single_integral_map_shape": phi.shape,
            "primitive_constant": True,
            "rank_one_quotient": True,
            "positive_generator": positive_generator,
            "relation_finite_divisor": 1,
            "evaluation_point": (2, 4),
            "evaluation_descends": True,
            "evaluation_column_identity": True,
            "prototype_euclidean_covolume_squared": covolume_squared,
            "actual_global_t2_metric_proved": False,
            "roy_smallness_proved": False,
            "gate_i_closed": False,
            "all_claimed_checks_exact": True,
        }
    )


if __name__ == "__main__":
    main()
