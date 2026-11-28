"""Low-memory discovery of the varying-B actual post-frame Pluecker span.

This is deliberately a discovery script.  The compact witness it emits is
copied into the audited checker; use this script to reconstruct that witness
from the literal boundary maps.
"""

from __future__ import annotations

import gc
import sys
from itertools import combinations
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "computations"))

from t2_boundary_signed_cone import boundary_data
from t2_defect_quotient_minor import missing_coordinate_constraints, recovery_map
from t2_defect_seven_layer_plucker_reduction import LAYERS, layer_rows


PRIME = 1_000_003
PAIRS = tuple(combinations(range(10), 2))


def modq(value: sp.Rational) -> int:
    numerator = int(sp.numer(value)) % PRIME
    denominator = int(sp.denom(value)) % PRIME
    assert denominator
    return numerator * pow(denominator, PRIME - 2, PRIME) % PRIME


def line(matrix: sp.Matrix) -> list[int]:
    return [
        modq(matrix[i, 0] * matrix[j, 1] - matrix[j, 0] * matrix[i, 1])
        for i, j in PAIRS
    ]


def rref_witness(matrix: list[list[int]]) -> tuple[int, tuple[int, ...]]:
    work = [row[:] for row in matrix]
    rows = len(work)
    columns = len(work[0]) if rows else 0
    pivot_columns = []
    pivot_row = 0
    for column in range(columns):
        selected = next(
            (row for row in range(pivot_row, rows) if work[row][column]), None
        )
        if selected is None:
            continue
        work[pivot_row], work[selected] = work[selected], work[pivot_row]
        inverse = pow(work[pivot_row][column], PRIME - 2, PRIME)
        work[pivot_row] = [value * inverse % PRIME for value in work[pivot_row]]
        for row in range(rows):
            if row != pivot_row and work[row][column]:
                scalar = work[row][column]
                work[row] = [
                    (left - scalar * right) % PRIME
                    for left, right in zip(work[row], work[pivot_row])
                ]
        pivot_columns.append(column)
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row, tuple(pivot_columns)


def determinant(matrix: list[list[int]]) -> int:
    work = [row[:] for row in matrix]
    result = 1
    for column in range(len(work)):
        selected = next(
            (row for row in range(column, len(work)) if work[row][column]), None
        )
        if selected is None:
            return 0
        if selected != column:
            work[column], work[selected] = work[selected], work[column]
            result = -result
        pivot = work[column][column]
        result = result * pivot % PRIME
        inverse = pow(pivot, PRIME - 2, PRIME)
        for row in range(column + 1, len(work)):
            scalar = work[row][column] * inverse % PRIME
            for local_column in range(column, len(work)):
                work[row][local_column] = (
                    work[row][local_column]
                    - scalar * work[column][local_column]
                ) % PRIME
    return result % PRIME


def exterior_basis(frame: sp.Matrix) -> list[list[int]]:
    assert frame.cols == 8
    source_pairs = tuple(combinations(range(8), 2))
    return [
        [
            modq(
                frame[i, left] * frame[j, right]
                - frame[j, left] * frame[i, right]
            )
            for left, right in source_pairs
        ]
        for i, j in PAIRS
    ]


def defect_frame(B: int) -> sp.Matrix:
    constraints, outgoing = missing_coordinate_constraints(B)
    if B % 2:
        kernel = sp.Matrix.hstack(*constraints.nullspace())
        frame = outgoing * kernel
    else:
        frame = recovery_map(B, (B + 1) // 2)
    assert frame.shape == (10, 8) and frame.rank() == 8
    return frame


def main() -> None:
    columns = []
    own_membership = []
    for B in range(5, 33):
        data = boundary_data(B)
        frame = (
            data["recovered_post_defect"]
            if data["recovered_post_defect"] is not None
            else data["post_defect"]
        )
        vector = line(frame)
        columns.append(vector)

        defect = exterior_basis(defect_frame(B))
        rank_defect, _ = rref_witness(defect)
        rank_joined, _ = rref_witness([
            defect_row + [vector[row]] for row, defect_row in enumerate(defect)
        ])
        own_membership.append(rank_defect == rank_joined == 28)
        del data, frame, defect
        gc.collect()

    ambient = [[columns[column][row] for column in range(28)] for row in range(45)]
    rank, pivot_columns = rref_witness(ambient)
    transpose_rank, pivot_rows = rref_witness([list(row) for row in zip(*ambient)])
    assert rank == transpose_rank == 28
    assert pivot_columns == tuple(range(28))
    ambient_minor = [[ambient[row][column] for column in pivot_columns]
                     for row in pivot_rows]

    pair_index = {pair: index for index, pair in enumerate(PAIRS)}
    layer_witnesses = []
    for layer in LAYERS:
        rows = tuple(layer_rows(layer, pair_index))
        projected = [ambient[row] for row in rows]
        layer_rank, layer_columns = rref_witness(projected)
        assert layer_rank == len(rows)
        minor = [[ambient[row][column] for column in layer_columns] for row in rows]
        layer_witnesses.append((rows, layer_columns, determinant(minor)))

    intersections = {}
    membership_counts = {}
    for B in (5, 6):
        defect = exterior_basis(defect_frame(B))
        joined = [ambient[row] + defect[row] for row in range(45)]
        joined_rank, _ = rref_witness(joined)
        intersections[B] = 56 - joined_rank
        count = 0
        for column in range(28):
            augmented = [defect[row] + [ambient[row][column]] for row in range(45)]
            augmented_rank, _ = rref_witness(augmented)
            count += augmented_rank == 28
        membership_counts[B] = count

    print({
        "prime": PRIME,
        "B_columns": tuple(range(5, 33)),
        "ambient_rank": rank,
        "ambient_pivot_rows": pivot_rows,
        "ambient_minor_residue": determinant(ambient_minor),
        "layer_witnesses": tuple(layer_witnesses),
        "own_defect_membership_all": all(own_membership),
        "fixed_defect_intersection_dimensions": intersections,
        "fixed_defect_membership_counts": membership_counts,
    })


if __name__ == "__main__":
    main()
