"""Exact same-object totalization of four faces with p=(V-U^2).

This finite prototype completes the four-face translation window to a split
integral complex and totalizes it, with Koszul signs, against the WMTT
relation sequence.  The endpoint matrix contains the total boundary and the
same lifted Roy columns.  All Smith, augmentation, evaluation, and prototype
Gram calculations therefore refer to one literal based matrix.

This is not an all-parameter T2 estimate and not an arbitrary-prime result.
"""

from __future__ import annotations

from itertools import product

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from common_roy_certificate_prototype import (
    determinantal_divisor,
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
    entries = [int(entry * denominator) for entry in vector]
    content = sp.igcd(*entries)
    return sp.Matrix([entry // abs(content) for entry in entries])


def four_face_completion():
    """Return a split complex K2 -> K1 -> K0 with four named faces."""
    window = tuple(product(range(2), repeat=2))
    channels = ("multiplier", "jet")
    c0 = [("constant", None)] + [
        (channel, cell) for channel in channels for cell in window
    ]
    c1_window = [(channel, cell) for channel in channels for cell in window]
    i0 = {cell: i for i, cell in enumerate(c0)}

    # Truncated translation differential: shift by +1 in the active index.
    d_window = sp.zeros(len(c0), len(c1_window))
    for column, (channel, (m, j)) in enumerate(c1_window):
        target = (m + 1, j) if channel == "multiplier" else (m, j + 1)
        if target in window:
            d_window[i0[(channel, target)], column] = 1

    lower_faces = [
        ("multiplier", (0, 0)),
        ("multiplier", (0, 1)),
        ("jet", (0, 0)),
        ("jet", (1, 0)),
    ]
    upper_faces = [
        ("multiplier", (1, 0)),
        ("multiplier", (1, 1)),
        ("jet", (0, 1)),
        ("jet", (1, 1)),
    ]

    # Lower face generators fill the four missing C0 coordinates.  Degree-2
    # upper generators kill the four zero columns in the truncated window.
    lower_inclusion = sp.zeros(len(c0), len(lower_faces))
    for column, cell in enumerate(lower_faces):
        lower_inclusion[i0[cell], column] = 1
    d1 = d_window.row_join(lower_inclusion)

    d2 = sp.zeros(len(c1_window) + len(lower_faces), len(upper_faces))
    c1_index = {cell: i for i, cell in enumerate(c1_window)}
    for column, cell in enumerate(upper_faces):
        d2[c1_index[cell], column] = 1

    assert d1 * d2 == sp.zeros(d1.rows, d2.cols)
    assert d1.rank() == 8 and d2.rank() == 4
    assert set(smith_factors(d1)) == {1}
    assert set(smith_factors(d2)) == {1}

    # Literal integral contraction onto the constant coordinate.
    pi = sp.zeros(len(c0), len(c0))
    pi[0, 0] = 1
    h0 = sp.zeros(d1.cols, d1.rows)
    for row in range(1, len(c0)):
        column = next(j for j in range(d1.cols) if d1[row, j] == 1)
        h0[column, row] = 1
    h1 = sp.zeros(d2.cols, d1.cols)
    for column in range(d2.cols):
        row = next(i for i in range(d2.rows) if d2[i, column] == 1)
        h1[column, row] = 1
    assert d1 * h0 + pi == sp.eye(len(c0))
    assert h0 * d1 + d2 * h1 == sp.eye(d1.cols)
    assert h1 * d2 == sp.eye(d2.cols)
    return d1, d2, pi, h0, h1, lower_faces, upper_faces


def wmtt_relation(ambient_basis):
    """Return L -> P -> R for the finite V-U^2 WMTT relation window."""
    degrees = sorted({a + 2 * b for a, b in ambient_basis})
    rho = sp.zeros(len(degrees), len(ambient_basis))
    for column, (a, b) in enumerate(ambient_basis):
        rho[degrees.index(a + 2 * b), column] = 1

    ambient_index = {monomial: i for i, monomial in enumerate(ambient_basis)}
    drel = sp.zeros(len(ambient_basis), 2)
    drel[ambient_index[(0, 1)], 0] = 1
    drel[ambient_index[(2, 0)], 0] = -1
    drel[ambient_index[(0, 2)], 1] = 1
    drel[ambient_index[(2, 1)], 1] = -1

    chosen = [
        next(i for i, (a, b) in enumerate(ambient_basis) if a + 2 * b == degree)
        for degree in degrees
    ]
    section = sp.zeros(len(ambient_basis), len(degrees))
    for column, row in enumerate(chosen):
        section[row, column] = 1
    decomposition = section.row_join(drel)
    assert abs(int(decomposition.det())) == 1
    inverse = decomposition.inv()
    hrel = inverse[len(degrees) :, :]
    pirel = section * rho
    assert rho * drel == sp.zeros(rho.rows, drel.cols)
    assert drel * hrel + pirel == sp.eye(len(ambient_basis))
    assert hrel * drel == sp.eye(drel.cols)
    return degrees, rho, drel, section, pirel, hrel


def main() -> None:
    phi_free, ambient_basis, constant_ambient = relation_free_system()
    d_k1, d_k2, pi_k, h_k0, h_k1, lower, upper = four_face_completion()
    degrees, rho, drel, section, pi_rel, hrel = wmtt_relation(ambient_basis)

    k0, k1, k2 = d_k1.rows, d_k1.cols, d_k2.cols
    p, ell, r = len(ambient_basis), drel.cols, rho.rows
    ip, il = sp.eye(p), sp.eye(ell)

    # Total differential d(x tensor y)=d_K x tensor y+(-1)^deg(x)x tensor d_rel y.
    d1 = (sp.kronecker_product(d_k1, ip)).row_join(
        sp.kronecker_product(sp.eye(k0), drel)
    )
    d2 = sp.Matrix.vstack(
        sp.Matrix.hstack(
            sp.kronecker_product(d_k2, ip),
            -sp.kronecker_product(sp.eye(k1), drel),
        ),
        sp.Matrix.hstack(
            sp.zeros(k0 * ell, k2 * p),
            sp.kronecker_product(d_k1, il),
        ),
    )
    d3 = sp.Matrix.vstack(
        sp.kronecker_product(sp.eye(k2), drel),
        sp.kronecker_product(d_k2, il),
    )
    assert d1 * d2 == sp.zeros(d1.rows, d2.cols)
    assert d2 * d3 == sp.zeros(d2.rows, d3.cols)

    expected_ranks = (k0 * p - r, d2.cols - d3.cols, d3.cols)
    assert (d1.rank(), d2.rank(), d3.rank()) == expected_ranks
    assert set(smith_factors(d1)) == {1}
    assert set(smith_factors(d2)) == {1}
    assert set(smith_factors(d3)) == {1}

    # The split contractions also totalize integrally.  They prove SL-5 on
    # this complete finite object and internal SL-4 label compatibility.  A
    # single window cannot prove SL-4's adjacent-window identity clause.
    h0 = sp.Matrix.vstack(
        sp.kronecker_product(h_k0, ip),
        sp.kronecker_product(pi_k, hrel),
    )
    h1 = sp.diag(
        sp.kronecker_product(h_k1, ip),
        sp.kronecker_product(h_k0, il),
    )
    h2 = sp.Matrix.hstack(
        sp.zeros(k2 * ell, k2 * p),
        sp.kronecker_product(h_k1, il),
    )
    total_projection = sp.kronecker_product(pi_k, pi_rel)
    assert d1 * h0 + total_projection == sp.eye(k0 * p)
    assert h0 * d1 + d2 * h1 == sp.eye(d1.cols)
    assert h1 * d2 + d3 * h2 == sp.eye(d2.cols)
    assert h2 * d3 == sp.eye(d3.cols)

    # One endpoint matrix: complete total boundary plus the original Roy
    # columns lifted into the constant K-coordinate.  Reduction of this exact
    # matrix is literally rho*phi_free, not a separately chosen isomorphic map.
    k_constant = sp.zeros(k0, 1)
    k_constant[0, 0] = 1
    roy_lift = sp.kronecker_product(k_constant, phi_free)
    phi = d1.row_join(roy_lift)
    phi_reduced = sp.kronecker_product(sp.Matrix([[1] + [0] * (k0 - 1)]), rho) * phi
    assert phi_reduced[:, : d1.cols] == sp.zeros(r, d1.cols)
    assert phi_reduced[:, d1.cols :] == rho * phi_free

    # Evaluation is one augmentation on T0 and kills the entire total boundary.
    eval_p = sp.Matrix([[sp.Integer(2) ** a * sp.Integer(4) ** b for a, b in ambient_basis]])
    eval_r = sp.Matrix([[sp.Integer(2) ** degree for degree in degrees]])
    eval_k = sp.Matrix([[1] + [0] * (k0 - 1)])
    evaluation = sp.kronecker_product(eval_k, eval_p)
    quotient = sp.kronecker_product(eval_k, rho)
    assert eval_r * rho == eval_p
    assert evaluation * d1 == sp.zeros(1, d1.cols)
    assert eval_r * quotient * phi == evaluation * phi

    # Smith charge and Gram are taken once from this same 81-row matrix.
    constant_row = constant_ambient
    b_rows = [i for i in range(phi.rows) if i != constant_row]
    b_matrix = phi[b_rows, :]
    delta_a = determinantal_divisor(phi)
    delta_b = determinantal_divisor(b_matrix)
    assert delta_a == delta_b == 1584
    positive_generator = delta_a // delta_b
    assert positive_generator == 1

    # Emit the actual oriented source representative, including the relation
    # correction in the total boundary block.  This makes the snake consumer
    # a map from this endpoint, rather than an inference from determinant data.
    phi_w = rho * phi_free
    nonconstant_r = [i for i in range(r) if i != 0]
    line_vectors = [
        primitive_integer_vector(vector)
        for vector in phi_w[nonconstant_r, :].nullspace()
    ]
    certificate_w = -1139 * line_vectors[0] + 490 * line_vectors[1]
    e_p = sp.zeros(p, 1)
    e_p[constant_ambient, 0] = 1
    residual = phi_free * certificate_w - e_p
    assert rho * residual == sp.zeros(r, 1)
    relation_correction = -hrel * residual
    assert drel * relation_correction + phi_free * certificate_w == e_p

    certificate_total = sp.zeros(phi.cols, 1)
    relation_offset = k1 * p
    certificate_total[
        relation_offset : relation_offset + ell, 0
    ] = relation_correction
    certificate_total[d1.cols :, 0] = certificate_w
    e_total = sp.zeros(phi.rows, 1)
    e_total[constant_row, 0] = 1
    assert phi * certificate_total == e_total
    assert evaluation * phi * certificate_total == sp.Matrix([[1]])

    # The snake endpoint is explicit here but degenerate: n |-> n mod 1.
    # It proves compatibility of the maps, not control of a nontrivial
    # S-primary obstruction or the all-parameter a_N.
    snake_modulus = positive_generator
    assert snake_modulus == 1

    gram_a = phi * phi.T
    gram_b = b_matrix * b_matrix.T
    covolume_squared = sp.Rational(delta_a**2, delta_b**2) * gram_b.det() / gram_a.det()
    assert covolume_squared > 0

    print(
        {
            "relation": "(V-U^2)",
            "four_faces": {
                "lower_multiplier": 2,
                "upper_multiplier": 2,
                "lower_jet": 2,
                "upper_jet": 2,
            },
            "completed_face_complex_ranks_K2_K1_K0_H0": (k2, k1, k0, 1),
            "total_complex_ranks_T3_T2_T1_T0_H0": (
                d3.cols,
                d2.cols,
                d1.cols,
                d1.rows,
                r,
            ),
            "signed_total_d_squared_zero": True,
            "integral_total_contraction": True,
            "all_nonzero_total_smith_factors_unit": True,
            "single_endpoint_matrix_shape": phi.shape,
            "evaluation_augmentation": True,
            "evaluation_point": (2, 4),
            "endpoint_determinantal_divisors": (delta_b, delta_a),
            "positive_generator": positive_generator,
            "explicit_oriented_source_certificate": True,
            "sl4_internal_relation_face_label_compatibility": True,
            "sl4_adjacent_actual_window_identity": False,
            "sl5_complete_finite_object": True,
            "sl6_snake_consumer": "n -> n mod 1 in Z/1Z (explicit but trivial)",
            "prototype_covolume_squared": covolume_squared,
            "crc6_column_identity": True,
            "crc6_roy_smallness": False,
            "crc7_same_matrix_prototype_gram": True,
            "crc7_actual_t2_metric": False,
            "arbitrary_prime_claimed": False,
            "gate_i_closed": False,
        }
    )


if __name__ == "__main__":
    main()
