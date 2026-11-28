"""Reduce the central 4 x 4 determinant to a pairing in ker(Q).

For a four-plane U on which A=QG has rank two, choose N spanning ker(AU)
and L with AU L=I.  In the basis [N,L], block elimination gives

    det([K;A]U) det([N,L]) = det(K U N).

Thus defect transversality is exactly a two-plane/two-covector pairing in the
eight-dimensional fixed quotient kernel.  The script verifies the identity,
audits the 28 Cauchy-Binet summands, and scans whether the actual vertical
Plucker states lie in a smaller constant linear space.
"""

from __future__ import annotations

import argparse
from itertools import combinations

import sympy as sp

from t2_boundary_signed_cone import boundary_data
from t2_defect_exterior_module import IncrementalRank, residue
from t2_defect_quotient_minor import (
    QUOTIENT,
    missing_coordinate_constraints,
)
from t2_grassmann_graph_state import KERNEL_ROWS, kernel_basis
from t2_local_graph_gauge import UPPER_COL_J, diagonal_powers
from t2_q_initial_state_transfer import propagate_regular


PAIRS = list(combinations(range(8), 2))


def nullspace_matrix(matrix):
    return sp.Matrix.hstack(*matrix.nullspace())


def right_inverse(matrix):
    """A canonical 4 x 2 right inverse of a full-row-rank 2 x 4 matrix."""
    pivot_columns = list(matrix.rref()[1])
    square = matrix[:, pivot_columns]
    result = sp.zeros(matrix.cols, matrix.rows)
    inverse = square.inv(method="DM")
    for local, ambient in enumerate(pivot_columns):
        result[ambient, :] = inverse[local, :]
    assert matrix * result == sp.eye(matrix.rows)
    return result


def sign(value):
    return 1 if value > 0 else -1 if value < 0 else 0


def vertical_data(state, quotient_rows):
    quotient_coordinates = quotient_rows * state
    assert quotient_coordinates.rank() == 2
    null_basis = nullspace_matrix(quotient_coordinates)
    lift = right_inverse(quotient_coordinates)
    change = null_basis.row_join(lift)
    assert change.det() != 0
    vertical = state * null_basis
    return null_basis, lift, change, vertical


def plucker28(vertical_coordinates):
    return [
        sp.factor(vertical_coordinates.extract(pair, range(2)).det())
        for pair in PAIRS
    ]


def immediate_audit(B):
    data = boundary_data(B)
    state = data["pre_defect"]
    constraints, defect_outgoing = missing_coordinate_constraints(B)
    color = (B + 1) // 2
    gauge = diagonal_powers(sp.Integer(color), UPPER_COL_J)
    quotient_rows = QUOTIENT * gauge
    null_basis, _, change, vertical = vertical_data(state, quotient_rows)
    pairing = sp.factor((constraints * vertical).det())
    four_by_four = sp.factor(
        (constraints.col_join(quotient_rows) * state).det()
    )
    assert sp.factor(four_by_four * change.det() - pairing) == 0

    normalized_vertical = gauge * vertical
    coordinates = normalized_vertical.extract(KERNEL_ROWS, range(2))
    assert kernel_basis() * coordinates == normalized_vertical
    kernel_covectors = constraints * gauge.inv() * kernel_basis()
    products = []
    for pair in PAIRS:
        products.append(sp.factor(
            kernel_covectors[:, pair].det()
            * coordinates.extract(pair, range(2)).det()
        ))
    assert sp.factor(sum(products) - pairing) == 0

    result = {
        "B": B,
        "kernel_pairing_nonzero": pairing != 0,
        "cauchy_binet_signs": {
            "positive": sum(sign(value) == 1 for value in products),
            "negative": sum(sign(value) == -1 for value in products),
            "zero": sum(value == 0 for value in products),
        },
    }

    if B % 2 == 0:
        recovery_gauge = diagonal_powers(sp.Integer(color + 1), UPPER_COL_J)
        recovered_quotient_rows = QUOTIENT * recovery_gauge * defect_outgoing
        recovered_null, _, recovered_change, recovered_vertical = vertical_data(
            state, recovered_quotient_rows
        )
        recovered_pairing = sp.factor(
            (constraints * recovered_vertical).det()
        )
        recovered_four = sp.factor(
            (constraints.col_join(recovered_quotient_rows) * state).det()
        )
        assert sp.factor(
            recovered_four * recovered_change.det() - recovered_pairing
        ) == 0
        result.update({
            "recovered_kernel_pairing_nonzero": recovered_pairing != 0,
            "recovered_kernel_pairing_sign": sign(recovered_pairing),
        })
    return result


def vertical_orbit(B):
    """Normalized vertical two-planes before every pre-defect regular step."""
    data = boundary_data(B)
    state = data["top"]
    defect_color = data["defect_color"]
    records = []
    for color in range(2, defect_color + 1):
        gauge = diagonal_powers(sp.Integer(color), UPPER_COL_J)
        quotient_rows = QUOTIENT * gauge
        _, _, _, vertical = vertical_data(state, quotient_rows)
        normalized = gauge * vertical
        coordinates = normalized.extract(KERNEL_ROWS, range(2))
        records.append((color, plucker28(coordinates)))
        if color < defect_color:
            state = propagate_regular(color, 2 * (B - color), state)
    return records


def modular_vertical_rank(values):
    aggregate = IncrementalRank(len(PAIRS))
    records = []
    for B in values:
        orbit = vertical_orbit(B)
        path = IncrementalRank(len(PAIRS))
        new = 0
        for _, vector in orbit:
            modular = [residue(value) for value in vector]
            path.add(modular)
            new += int(aggregate.add(modular))
        records.append({
            "B": B,
            "path_length": len(orbit),
            "path_rank": path.rank,
            "new_aggregate_directions": new,
            "aggregate_rank": aggregate.rank,
        })
    return {"ambient_dimension": len(PAIRS), "rank": aggregate.rank,
            "records": records}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-B", type=int, default=20)
    args = parser.parse_args()
    print({
        "pairing_audit": [immediate_audit(B) for B in range(5, args.max_B + 1)]
    }, flush=True)
    print({
        "odd_vertical_orbit": modular_vertical_rank(
            range(5, args.max_B + 1, 2)
        )
    }, flush=True)
    print({
        "even_vertical_orbit": modular_vertical_rank(
            range(6, args.max_B + 1, 2)
        )
    }, flush=True)


if __name__ == "__main__":
    main()
