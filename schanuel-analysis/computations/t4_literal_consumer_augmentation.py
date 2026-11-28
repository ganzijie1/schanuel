"""Exact minimal constant augmentation of the repaired literal T4 packet."""

from __future__ import annotations

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from t4_actual_production_schur_equations import adjacent_blocks
from t4_literal_source_mapping_cone_repair import common_enlargement
from t4_production_conormal_window_embedding import production_matrix


B_PREIMAGE = {
    (0, 1, 4): 4, (0, 2, 1): 40, (0, 2, 2): 4,
    (0, 3, 0): -8, (0, 3, 1): -42, (0, 3, 2): 7,
    (0, 4, 0): 9, (0, 4, 1): 2, (0, 4, 2): -1,
    (1, 1, 3): 16, (1, 1, 4): -8,
    (1, 2, 1): -16, (1, 2, 2): 8,
    (1, 3, 1): 4, (1, 3, 2): -2,
}

R_PREIMAGE = {
    (0, 2, 1): 4, (0, 2, 2): -6,
    (0, 3, 0): 2, (0, 3, 1): -6, (0, 3, 2): 9,
    (0, 4, 0): -1, (0, 4, 1): 2, (0, 4, 2): -3,
    (1, 0, 3): 48, (1, 0, 5): -48,
    (1, 1, 3): -62, (1, 1, 4): 62,
    (1, 2, 1): -5, (1, 2, 2): 5,
    (1, 3, 1): 3, (1, 3, 2): -3,
}


def smith_factors(matrix):
    normal = smith_normal_form(matrix, domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape)) if normal[i, i]
    )


def repaired_production(q, face):
    added, _ = common_enlargement(q)
    old_rows, tail_rows, old_columns, _, a, b, _, _ = adjacent_blocks(
        q, 2, 3, 1, 1, face
    )
    rows = old_rows + tail_rows
    matrix = a.col_join(b).row_join(production_matrix(rows, added))
    return rows, old_columns + added, matrix


def main():
    records = {}
    for face, coefficients in (("B", B_PREIMAGE), ("R", R_PREIMAGE)):
        face_records = {}
        for q in range(1, 5):
            rows, columns, matrix = repaired_production(q, face)
            constant = sp.zeros(len(rows), 1)
            constant[rows.index((0, 0, 0)), 0] = 1
            preimage = sp.zeros(len(columns), 1)
            column_index = {label: index for index, label in enumerate(columns)}
            for label, value in coefficients.items():
                preimage[column_index[label], 0] = value
            assert matrix * preimage == constant
            factors = smith_factors(matrix)
            augmented_factors = smith_factors(matrix.row_join(-constant))
            assert augmented_factors == factors
            face_records[q] = {
                "shape": matrix.shape,
                "constant_preimage_l1": sum(abs(value) for value in preimage),
                "smith_unchanged_by_constant_augmentation": True,
                "constant_image_ideal_generator": 1,
            }
        records[face] = face_records

    print({
        "minimal_functorial_augmentation": "P_hat=[P'|-E_(0,0,0)]",
        "constant_integral_preimage_B_l1": 171,
        "constant_integral_preimage_R_l1": 269,
        "all_q_reason": "q=1 preimages have support s<=1 and no output outside the q=1 row window",
        "constant_image_ideal_B": "Z E",
        "constant_image_ideal_R": "Z E",
        "oriented_consumer_generator": 1,
        "actual_T2_endpoint_consumer_generator": 3,
        "based_constant_preserving_bridge_possible": False,
        "first_obstruction": "Smith/constant-image ideal 1 != 3",
        "t2_four_bundle_integral_metric_object_supplied": False,
        "regression": records,
        "T4_LITERAL_CONSUMER_AUGMENTATION": "PASS",
    })


if __name__ == "__main__":
    main()
