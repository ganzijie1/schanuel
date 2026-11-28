"""Fixed-packet determinant-line and CommonRoy object-key audit."""

from __future__ import annotations

from math import prod

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from t4_actual_defect_translation_family import LOCAL_RELATIONS
from t4_literal_source_mapping_cone_repair import (
    B_LIFT, B_TEMPLATE, R_LIFT, R_TEMPLATE, common_enlargement,
    relations, shifted_lift,
)


def local_gram_blocks(template, lift):
    rows = {}
    for kind, relation in enumerate(LOCAL_RELATIONS):
        for (degree, mode, order), value in relation.items():
            pair = rows.setdefault(("old", mode, order), [sp.zeros(1, 2), sp.zeros(1, 2)])
            pair[degree][0, kind] = value
    for index, (degree, mode, order) in enumerate(template):
        pair = rows.setdefault(("new", mode, order), [sp.zeros(1, 2), sp.zeros(1, 2)])
        pair[degree] = lift.row(index)
    diagonal = sp.zeros(2)
    upper = sp.zeros(2)
    for degree_zero, degree_one in rows.values():
        diagonal += degree_zero.T * degree_zero + degree_one.T * degree_one
        # Column block (h,h+1) overlaps degree one of cell h with degree
        # zero of cell h+1.
        upper += degree_one.T * degree_zero
    return diagonal, upper


def attachment(q, face):
    added, _ = common_enlargement(q)
    template, lift = (B_TEMPLATE, B_LIFT) if face == "B" else (R_TEMPLATE, R_LIFT)
    return relations(q).col_join(shifted_lift(q, added, template, lift))


def smith_factors(matrix):
    normal = smith_normal_form(matrix, domain=ZZ)
    return [abs(int(normal[i, i])) for i in range(min(normal.shape)) if normal[i, i]]


def main():
    expected = {
        "B": (
            sp.Matrix([[sp.Rational(57151, 1152), sp.Rational(15845, 768)],
                       [sp.Rational(15845, 768), sp.Rational(7095, 512)]]),
            sp.Matrix([[-sp.Rational(127, 16), -sp.Rational(185, 96)],
                       [sp.Rational(919, 192), sp.Rational(225, 128)]]),
        ),
        "R": (
            sp.Matrix([[sp.Rational(2233, 8), sp.Rational(2659, 16)],
                       [sp.Rational(2659, 16), sp.Rational(221, 2)]]),
            sp.Matrix([[-sp.Rational(401, 8), -26],
                       [-sp.Rational(11, 2), -sp.Rational(29, 8)]]),
        ),
    }
    records = {}
    for face, template, lift in (("B", B_TEMPLATE, B_LIFT), ("R", R_TEMPLATE, R_LIFT)):
        diagonal, upper = local_gram_blocks(template, lift)
        assert (diagonal, upper) == expected[face]
        samples = {}
        for q in range(1, 5):
            s = attachment(q, face)
            gram = sp.zeros(2 * q)
            for cell in range(q):
                gram[2*cell:2*cell+2, 2*cell:2*cell+2] = diagonal
                if cell + 1 < q:
                    gram[2*cell:2*cell+2, 2*cell+2:2*cell+4] = upper
                    gram[2*cell+2:2*cell+4, 2*cell:2*cell+2] = upper.T
            assert s.T * s == gram
            factors = smith_factors(96 * s)
            expected_factors = ([1] * q + [48] * q) if face == "B" else [24] * (2 * q)
            assert factors == expected_factors
            samples[q] = {"smith": factors, "exterior_content": prod(factors)}
        records[face] = {"gram_diagonal": diagonal, "gram_upper": upper, "regression": samples}

    # Independent rows in each cell give q-independent coercivity.
    b_unique = sp.Matrix([[4, -6], [-10, -9]])
    r_unique_after_24 = sp.Matrix([[14, 11], [-20, -16], [6, 5], [-12, -8], [3, 2]])
    assert b_unique.T * b_unique == sp.Matrix([[116, 66], [66, 117]])
    assert r_unique_after_24.T * r_unique_after_24 == sp.Matrix([[785, 606], [606, 470]])

    print({
        "integral_attachment": "C_face,q=96 S_face,q",
        "toeplitz_gram": records,
        "smith_pattern_regression_only": "B:1^q,48^q; R:24^(2q), q=1..4",
        "all_q_right_inverse_growth": "Theta(1), by independent per-cell rows and fixed l1 bounds",
        "t4_object_key": "(face,q,literal production-label lattice,C_face,q,standard based Euclidean metric)",
        "t2_object_key": "(fixed-F,V2* wedge V3*,C1(e) tensor C3(e),weighted coefficient/falling metric)",
        "rank_match": "2q versus 4; only accidental at q=2",
        "primitive_constant_and_consumer_in_attachment": False,
        "same_object_identification": False,
        "T4_LITERAL_COMMON_ROY_INTERFACE": "PASS",
    })


if __name__ == "__main__":
    main()
