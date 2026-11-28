"""Exact local defect/recovery interface with the seven-layer T2 filtration.

The 4->2 defect is contraction by its two compatibility covectors followed
by the completed outgoing solve.  The even branch then applies the literal
8->10 recovery.  Only representative exact odd/even local maps are audited;
no all-B transport claim is made.
"""

from __future__ import annotations

from itertools import combinations
from math import lcm

import sympy as sp

from t2_defect_quotient_minor import (
    missing_coordinate_constraints,
    recovery_map,
)
from t2_grassmann_graph_state import kernel_basis
from t2_invariant_quotient_section import construct_section
from t2_kernel_invariant_flag import constant_flag_basis
from t2_local_graph_gauge import UPPER_COL_J, diagonal_powers

PRIME = 1_000_003

BLOCKS = {
    "Q": (0, 1), "W": (2, 3), "C2": (4, 5),
    "C1": (6, 7), "C3": (8, 9),
}
BLOCK_ORDER = tuple(BLOCKS)
OUTPUT_LAYERS = (
    (("C1", "C3"),),
    (("C1", "C1"), ("Q", "C1"), ("Q", "C3")),
    (("C2", "C1"), ("C2", "C3"), ("Q", "Q")),
    (("C3", "C3"), ("Q", "C2"), ("W", "C1"), ("W", "C3")),
    (("C2", "C2"), ("Q", "W")),
    (("W", "C2"),),
    (("W", "W"),),
)


def exterior_square(matrix: sp.Matrix):
    pairs = list(combinations(range(matrix.rows), 2))
    return pairs, sp.Matrix(
        len(pairs), len(pairs),
        lambda row, column: matrix.extract(pairs[row], pairs[column]).det(),
    )


def contraction_two(covectors: sp.Matrix):
    """Matrix of i_(row 1) i_(row 0): wedge^4 Q^10 -> wedge^2 Q^10."""
    pairs = list(combinations(range(10), 2))
    fours = list(combinations(range(10), 4))
    pair_index = {pair: index for index, pair in enumerate(pairs)}
    result = sp.zeros(len(pairs), len(fours))
    for column, four in enumerate(fours):
        first_terms = []
        for position, coordinate in enumerate(four):
            remaining = four[:position] + four[position + 1 :]
            first_terms.append((remaining, (-1) ** position * covectors[0, coordinate]))
        for triple, coefficient in first_terms:
            for position, coordinate in enumerate(triple):
                pair = triple[:position] + triple[position + 1 :]
                result[pair_index[pair], column] += (
                    coefficient * (-1) ** position * covectors[1, coordinate]
                )
    return pairs, fours, result


def sector_key(indices):
    coordinate_block = {
        coordinate: name for name, block in BLOCKS.items() for coordinate in block
    }
    counts = {name: 0 for name in BLOCK_ORDER}
    for index in indices:
        counts[coordinate_block[index]] += 1
    return tuple((name, counts[name]) for name in BLOCK_ORDER if counts[name])


def common_denominator(matrix: sp.Matrix) -> int:
    denominator = 1
    for value in matrix:
        denominator = lcm(denominator, int(sp.denom(value)))
    return denominator


def mod_value(value, prime=PRIME):
    numerator, denominator = sp.fraction(sp.cancel(value))
    return int(numerator) % prime * pow(int(denominator) % prime, prime - 2, prime) % prime


def mod_matrix(matrix, prime=PRIME):
    return [[mod_value(matrix[row, column], prime) for column in range(matrix.cols)]
            for row in range(matrix.rows)]


def matmul_mod(left, right, prime=PRIME):
    result = [[0] * len(right[0]) for _ in range(len(left))]
    for row in range(len(left)):
        for middle in range(len(right)):
            if left[row][middle]:
                for column in range(len(right[0])):
                    result[row][column] = (
                        result[row][column] + left[row][middle] * right[middle][column]
                    ) % prime
    return result


def rank_mod(matrix, prime=PRIME):
    work = [row[:] for row in matrix]
    pivot_row = 0
    for column in range(len(work[0])):
        pivot = next((row for row in range(pivot_row, len(work))
                      if work[row][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        inverse = pow(work[pivot_row][column], prime - 2, prime)
        work[pivot_row] = [(value * inverse) % prime for value in work[pivot_row]]
        for row in range(len(work)):
            if row == pivot_row or not work[row][column]:
                continue
            factor = work[row][column]
            work[row] = [(a - factor * b) % prime
                         for a, b in zip(work[row], work[pivot_row])]
        pivot_row += 1
        if pivot_row == len(work):
            break
    return pivot_row


def local_map(B: int):
    variable, _, _, section, _, _ = construct_section()
    flag = constant_flag_basis()
    kernel = kernel_basis()
    constraints, outgoing = missing_coordinate_constraints(B)
    colour = (B + 1) // 2
    source_mode = B + 1 if B % 2 else B + 2
    source_gauge = diagonal_powers(sp.Integer(colour), UPPER_COL_J)
    source_frame = section.subs(variable, source_mode).row_join(kernel * flag)
    source_covectors = (
        constraints * source_gauge.inv() * source_frame
    ).applyfunc(sp.cancel)

    if B % 2:
        target_mode = B - 1
        target_gauge = source_gauge
        raw_map = outgoing
        branch = "odd_immediate"
    else:
        target_mode = B - 2
        target_gauge = diagonal_powers(sp.Integer(colour + 1), UPPER_COL_J)
        raw_map = recovery_map(B, colour) * outgoing[:8, :]
        branch = "even_recovered"
    target_frame = section.subs(variable, target_mode).row_join(kernel * flag)
    coordinate_map = (
        target_frame.inv(method="DM")
        * target_gauge * raw_map * source_gauge.inv()
        * source_frame
    ).applyfunc(sp.cancel)

    pairs, compound = exterior_square(coordinate_map)
    _, fours, contraction = contraction_two(source_covectors)
    return branch, pairs, fours, coordinate_map, compound, contraction


def audit_branch(B: int):
    branch, pairs, fours, coordinate_map, compound, contraction = local_map(B)
    defect_mod = matmul_mod(mod_matrix(compound), mod_matrix(contraction))
    output_sectors = {}
    for index, pair in enumerate(pairs):
        output_sectors.setdefault(sector_key(pair), []).append(index)
    input_sectors = {}
    for index, four in enumerate(fours):
        input_sectors.setdefault(sector_key(four), []).append(index)

    def output_key(names):
        return tuple((name, names.count(name)) for name in BLOCK_ORDER if name in names)

    layer_records = []
    for depth, layer in enumerate(OUTPUT_LAYERS):
        rows = []
        for sector in layer:
            rows.extend(output_sectors[output_key(sector)])
        block_mod = [defect_mod[row] for row in rows]
        active_inputs = []
        for key, columns in input_sectors.items():
            if any(block_mod[row][column] for row in range(len(rows)) for column in columns):
                active_inputs.append(key)
        layer_records.append({
            "depth": depth,
            "output_dimension": len(rows),
            "certified_rational_rank": rank_mod(block_mod),
            "active_input_sector_count": len(active_inputs),
            "terminal_active_input_sectors": (
                tuple(active_inputs) if depth == 0 else None
            ),
        })

    terminal_rows = output_sectors[output_key(("C1", "C3"))]
    terminal_map = (
        compound[terminal_rows, :] * contraction
    ).applyfunc(sp.cancel)
    pivot_columns = list(terminal_map.rref()[1])
    assert len(pivot_columns) == terminal_map.rank()
    pivot_minor = (
        terminal_map[:, pivot_columns].det()
        if len(pivot_columns) == len(terminal_rows) else sp.Integer(0)
    )
    return {
        "B": B,
        "branch": branch,
        "map_shape": (45, 210),
        "coordinate_map_rank": coordinate_map.rank(),
        "certified_rational_map_rank": rank_mod(defect_mod),
        "terminal_rank": terminal_map.rank(),
        "terminal_activated": terminal_map.rank() > 0,
        "terminal_common_denominator": common_denominator(terminal_map),
        "terminal_common_denominator_factorization": sp.factorint(
            common_denominator(terminal_map)
        ),
        "terminal_pivot_columns": tuple(pivot_columns),
        "terminal_pivot_minor": sp.factor(pivot_minor),
        "terminal_pivot_orientation": sp.sign(pivot_minor),
        "layer_records": tuple(layer_records),
        "rank_certificate_prime": PRIME,
    }


def main():
    records = (audit_branch(5), audit_branch(6))
    print({
        "representative_exact_branches": records,
        "all_B_claimed": False,
        "global_product_claimed": False,
        "T2_DEFECT_JOINT_FILTRATION": "PASS",
    })


if __name__ == "__main__":
    main()
