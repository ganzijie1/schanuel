#!/usr/bin/env python3
"""Minimal integral degree-one target for the evaluated actual endpoint.

This checker constructs the rank-one target complex Z --3--> Z for the
componentwise scalar evaluation of the actual conormal/four-face endpoint.
It verifies the chain equations, primitive images, the detected order-three
class, and literal adjacent-window naturality.
"""

from __future__ import annotations

from math import gcd

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from crc_wmtt_four_face_totalization import four_face_completion
from t4_actual_evaluation_row_intertwining import evaluation_row
from t4_actual_labelled_multigenerator_four_face import (
    production_conormal_complex,
    signed_total_differential,
)
from t4_production_conormal_window_embedding import target_labels


def content(row: sp.MatrixBase) -> int:
    values = [abs(int(value)) for value in row if value]
    return gcd(*values) if values else 0


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.rows, normal.cols))
        if normal[i, i]
    )


def endpoint(q: int, with_d2: bool = True) -> dict[str, object]:
    rows = target_labels(q, ordinary_order=1, colours=1)
    labels, phi, (a1, a2, a3) = production_conormal_complex(q, rows)
    dk1, dk2, _, _, _, _, _ = four_face_completion()
    kdiff = {1: sp.SparseMatrix(dk1), 2: sp.SparseMatrix(dk2)}
    kdims = [dk1.rows, dk1.cols, dk2.cols]
    adiff = {1: a1, 2: a2, 3: a3}
    adims = [a1.rows, a1.cols, a2.cols, a3.cols]
    d1 = signed_total_differential(kdiff, adiff, kdims, adims, 1)
    d2 = (
        signed_total_differential(kdiff, adiff, kdims, adims, 2)
        if with_d2
        else None
    )

    lambda_raw = evaluation_row(rows, 3, 0, 0)
    rho0 = lambda_raw.row_join(sp.zeros(1, d1.rows - len(rows)))
    composite = rho0 * d1
    assert content(composite) == 3
    rho1 = composite.applyfunc(lambda value: int(value) // 3)
    assert content(rho0) == 1
    assert content(rho1) == 1
    assert 3 * rho1 == composite
    if d2 is not None:
        assert d1 * d2 == sp.zeros(d1.rows, d2.cols)
        assert rho1 * d2 == sp.zeros(1, d2.cols)

    # The first relation column is three times an explicit order-three class.
    torsion_class = sp.zeros(d1.rows, 1)
    torsion_class[: len(rows), 0] = phi[:, 0]
    assert d1[:, 0] == 3 * torsion_class
    assert rho0 * torsion_class == sp.Matrix([[1]])
    assert rho1[0, 0] == 1

    return {
        "q": q,
        "rows": rows,
        "labels": labels,
        "a0_rank": a1.rows,
        "a1_rank": a1.cols,
        "k0_rank": dk1.rows,
        "k1_rank": dk1.cols,
        "d1": d1,
        "d2": d2,
        "rho0": rho0,
        "rho1": rho1,
        "rho0_content": content(rho0),
        "rho1_content": content(rho1),
        "delta_smith": smith_factors(sp.Matrix([[3]])),
    }


def sparse_inclusion(target, source) -> sp.SparseMatrix:
    target_index = {label: index for index, label in enumerate(target)}
    return sp.SparseMatrix(
        len(target),
        len(source),
        {(target_index[label], column): 1 for column, label in enumerate(source)},
    )


def block_diag(left: sp.MatrixBase, right: sp.MatrixBase) -> sp.SparseMatrix:
    entries = dict(sp.SparseMatrix(left).todok())
    for (row, column), value in sp.SparseMatrix(right).todok().items():
        entries[(left.rows + row, left.cols + column)] = value
    return sp.SparseMatrix(left.rows + right.rows, left.cols + right.cols, entries)


def check_adjacent(left: dict[str, object], right: dict[str, object]) -> None:
    row_inclusion = sparse_inclusion(right["rows"], left["rows"])
    label_inclusion = sparse_inclusion(right["labels"], left["labels"])
    a1_inclusion = sp.kronecker_product(label_inclusion, sp.eye(6))
    c0_inclusion = sp.kronecker_product(sp.eye(left["k0_rank"]), row_inclusion)
    c1_inclusion = block_diag(
        sp.kronecker_product(sp.eye(left["k0_rank"]), a1_inclusion),
        sp.kronecker_product(sp.eye(left["k1_rank"]), row_inclusion),
    )

    assert c0_inclusion * left["d1"] == right["d1"] * c1_inclusion
    assert right["rho0"] * c0_inclusion == left["rho0"]
    assert right["rho1"] * c1_inclusion == left["rho1"]


def main() -> None:
    # q=2 is the requested 144 x 1164 endpoint. q=0,1 supply two literal
    # adjacent-window naturality squares without building unnecessary d2's.
    windows = [endpoint(q, with_d2=(q == 2)) for q in range(3)]
    check_adjacent(windows[0], windows[1])
    check_adjacent(windows[1], windows[2])
    central = windows[2]

    assert central["d1"].shape == (144, 1164)
    assert central["rho1"] * central["d2"] == sp.zeros(1, central["d2"].cols)
    print(
        {
            "actual_endpoint_shape": central["d1"].shape,
            "target_complex": "Z --3--> Z",
            "target_differential_smith": central["delta_smith"],
            "rho0_primitive": central["rho0_content"] == 1,
            "rho1_primitive": central["rho1_content"] == 1,
            "rho0_d1_equals_3_rho1": True,
            "rho1_d2_zero": True,
            "detected_source_order_three_class_maps_to": "1 mod 3",
            "adjacent_windows_checked": ((0, 1), (1, 2)),
            "single_rank_one_target_is_minimal": True,
            "orbit_copies_required": False,
            "torsion_free_actual_coordinate_rho_claimed": False,
        }
    )
    print("T4_ACTUAL_CONORMAL_MINIMAL_DEGREE1_TARGET=PASS")


if __name__ == "__main__":
    main()
