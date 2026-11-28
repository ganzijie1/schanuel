#!/usr/bin/env python3
"""Audit the primitive owner split through relation and production layers."""

from __future__ import annotations

import sys
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from check_t4_actual_endpoint_finite_ski_audit import (  # noqa: E402
    COEFFICIENTS,
    build_endpoint,
)
from crc_wmtt_four_face_totalization import four_face_completion  # noqa: E402
from t4_arbitrary_resolution_hasse_prolongation import prolong  # noqa: E402
from t4_global_resolution_production_attachment import (  # noqa: E402
    total_differential,
)
from t4_production_conormal_window_embedding import (  # noqa: E402
    production_matrix,
    source_labels,
    target_labels,
)


def coordinate_column(size: int, index: int = 0) -> sp.Matrix:
    result = sp.zeros(size, 1)
    result[index, 0] = 1
    return result


def coordinate_row(size: int, index: int = 0) -> sp.Matrix:
    return coordinate_column(size, index).T


def main() -> None:
    # Bare principal relation-Hasse boundary.  Lowest-jet rows and owners are
    # literally retained under every cutoff inclusion.
    x, y = sp.symbols("x y")
    relation = sp.Matrix([[y - 1 - x]])
    point = {x: 0, y: 1}
    previous_lambda = None
    for order in range(6):
        j = sp.Matrix(prolong(relation, order).subs(point))
        owner = coordinate_column(j.rows)
        lam = coordinate_row(j.rows)
        assert lam * j == sp.zeros(1, j.cols)
        assert lam * owner == sp.ones(1, 1)

        graph = j.col_join(sp.eye(j.cols))
        graph_lam = lam.row_join(sp.zeros(1, j.cols))
        graph_owner = owner.col_join(sp.zeros(j.cols, 1))
        assert graph_lam * graph == sp.zeros(1, j.cols)
        assert graph_lam * graph_owner == sp.ones(1, 1)
        if previous_lambda is not None:
            assert lam[:, : previous_lambda.cols] == previous_lambda
            assert all(value == 0 for value in lam[:, previous_lambda.cols :])
        previous_lambda = lam

    # Split four-face boundary: tensor augmentations kill the total boundary.
    d_k1, _, *_ = four_face_completion()
    order = 2
    j = sp.Matrix(prolong(relation, order).subs(point))
    lam_k = coordinate_row(d_k1.rows)
    lam_f = coordinate_row(j.rows)
    assert lam_k * d_k1 == sp.zeros(1, d_k1.cols)
    face_relation_boundary = sp.kronecker_product(d_k1, sp.eye(j.rows)).row_join(
        sp.kronecker_product(sp.eye(d_k1.rows), j)
    )
    face_lam = sp.kronecker_product(lam_k, lam_f)
    face_owner = sp.kronecker_product(
        coordinate_column(d_k1.rows), coordinate_column(j.rows)
    )
    assert face_lam * face_relation_boundary == sp.zeros(
        1, face_relation_boundary.cols
    )
    assert face_lam * face_owner == sp.ones(1, 1)
    # Appending a genuine owner column immediately destroys scalar augmentation.
    assert face_lam * face_relation_boundary.row_join(face_owner) != sp.zeros(
        1, face_relation_boundary.cols + 1
    )

    # Production-Hasse layer: lowest Hasse is a chain map back to Phi, not a
    # scalar augmentation.  The universal six-term vector maps to the same E.
    for q in range(5):
        rows = target_labels(q, ordinary_order=1, colours=1)
        labels = source_labels(q, modes=2, orders=3)
        phi = sp.Matrix(production_matrix(rows, labels))
        fibre = j.rows
        total = sp.Matrix(
            total_differential(phi, [fibre, fibre], {1: j}, 1)
        )
        a0 = sp.kronecker_product(sp.eye(len(rows)), lam_f)
        a1 = sp.zeros(len(labels), len(rows) * fibre).row_join(
            sp.kronecker_product(sp.eye(len(labels)), lam_f)
        )
        assert a0 * total == phi * a1

        constant_index = rows.index((0, 0, 0))
        ell = coordinate_row(len(rows), constant_index)
        scalar_lam = ell * a0
        owner_total = coordinate_column(len(rows) * fibre, constant_index * fibre)
        assert scalar_lam * owner_total == sp.ones(1, 1)
        assert scalar_lam * total != sp.zeros(1, total.cols)

        prod_vector = sp.zeros(len(labels), 1)
        for index, coefficient in enumerate(COEFFICIENTS):
            prod_vector[index, 0] = coefficient
        production_owner = coordinate_column(len(rows), constant_index)
        assert phi * prod_vector == production_owner
        source_total = sp.zeros(total.cols, 1)
        source_offset = len(rows) * fibre
        for index, coefficient in enumerate(prod_vector):
            source_total[source_offset + index * fibre, 0] = coefficient
        assert total * source_total == owner_total

    # Complete actual endpoints: 3E is in the image in every scanned window,
    # so no target row can both kill M and take E to one.
    scanned_shapes = {}
    for q in range(5):
        rows, labels, _, _, _, endpoint = build_endpoint(q)
        constant_index = rows.index((0, 0, 0))
        owner = sp.SparseMatrix(endpoint.rows, 1, {(constant_index, 0): 1})
        z = sp.SparseMatrix(
            endpoint.cols,
            1,
            {
                (6 * index, 0): coefficient
                for index, coefficient in enumerate(COEFFICIENTS)
                if coefficient
            },
        )
        assert endpoint * z == 3 * owner
        constant_row = sp.Matrix(endpoint[constant_index, :])
        assert constant_row * z == sp.Matrix([[3]])
        scanned_shapes[q] = endpoint.shape

    report = (
        ROOT / "T4-ACTUAL-ARBITRARY-RELATION-PRIMITIVE-OWNER-SPLIT-AUDIT.md"
    ).read_text(encoding="utf-8")
    required = (
        "BARE RELATION-HASSE LOWEST-JET OWNER SPLIT              PROVED",
        "PRODUCTION-HASSE LOWEST-JET MAP                         VECTOR-VALUED CHAIN MAP",
        "ACTUAL ALL-WINDOW M_q OWNER-SPLIT AUGMENTATION           IMPOSSIBLE",
        "DROC SMITH GATE ON ACTUAL ARBITRARY ENDPOINT             OPEN",
        "M_q z_q=3E_q",
    )
    for marker in required:
        assert marker in report, marker

    print("T4_ACTUAL_ARBITRARY_RELATION_PRIMITIVE_OWNER_SPLIT=PASS")
    print("BARE_RELATION_HASSE_OWNER_SPLIT=True")
    print("GRAPH_CONORMAL_OWNER_SPLIT=True")
    print("FINITE_SPLIT_FOUR_FACE_BOUNDARY_OWNER_SPLIT=True")
    print("PRODUCTION_HASSE_LOWEST_JET_MAP=VECTOR_VALUED_CHAIN_MAP")
    print("PRODUCTION_HASSE_SCALAR_SAME_E_AUGMENTATION=False")
    print("ACTUAL_ENDPOINT_OWNER_SPLIT_AUGMENTATION=IMPOSSIBLE")
    print(f"ACTUAL_WINDOWS_SCANNED={tuple(scanned_shapes)}")
    print("RELATIVE_DROC_WITH_PRODUCTION_COLUMNS=NOT_EMITTED")
    print("ARBITRARY_PRIME_INTEGRAL_ALL_WINDOW_SATURATION=OPEN")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
