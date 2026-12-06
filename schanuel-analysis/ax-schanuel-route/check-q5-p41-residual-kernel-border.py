"""Diagnose and border the Q=5, p=41, K=48 vertical residual.

The first Bockstein matrix has rank 23 modulo 41.  This checker records its
left/right kernels, its C_20 character spectrum, and the maximal-minor
Fitting content after adjoining canonical kernel-detecting borders.
"""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
PRIME = 41
SIZE = 24
PERIOD = 20
TRACE = 2
STEP_MULTIPLIER = TRACE**3  # 6*t_p=3*(p-1), hence (D^p=a_p D)^3.


def load_module(name, filename):
    spec = spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def nullspace_mod(rows, prime):
    matrix = [[int(value) % prime for value in row] for row in rows]
    row_count = len(matrix)
    column_count = len(matrix[0])
    pivots = []
    pivot_row = 0
    for column in range(column_count):
        pivot = next(
            (
                row for row in range(pivot_row, row_count)
                if matrix[row][column]
            ),
            None,
        )
        if pivot is None:
            continue
        matrix[pivot_row], matrix[pivot] = matrix[pivot], matrix[pivot_row]
        inverse = pow(matrix[pivot_row][column], -1, prime)
        matrix[pivot_row] = [value * inverse % prime for value in matrix[pivot_row]]
        for row in range(row_count):
            if row != pivot_row and matrix[row][column]:
                multiplier = matrix[row][column]
                matrix[row] = [
                    (left - multiplier * right) % prime
                    for left, right in zip(matrix[row], matrix[pivot_row])
                ]
        pivots.append(column)
        pivot_row += 1
        if pivot_row == row_count:
            break

    free_columns = [
        column for column in range(column_count) if column not in pivots
    ]
    basis = []
    for free in free_columns:
        vector = [0] * column_count
        vector[free] = 1
        for row, pivot in enumerate(pivots):
            vector[pivot] = -matrix[row][free] % prime
        basis.append(vector)
    return pivot_row, basis


def remove_column(rows, removed):
    return [row[:removed] + row[removed + 1:] for row in rows]


def main():
    base = load_module("division_rank", "check-primitive-eisenstein-division-rank.py")
    smith = load_module("higher_smith", "check-q5-higher-bockstein-smith.py")

    packets = [
        base.packet_polynomial(5, torsion_x)
        for torsion_x in base.TWO_TORSION_X
    ]
    values = base.eisenstein_polynomials(92)
    raw_matrix = base.coefficient_matrix(
        packets[0] * packets[2], 48, SIZE, values
    ).tolist()

    bockstein = raw_matrix[:PERIOD]
    for residue in range(SIZE - PERIOD):
        bockstein.append([
            sp.cancel(
                (raw_matrix[residue + PERIOD][column]
                 - STEP_MULTIPLIER * raw_matrix[residue][column]) / PRIME
            )
            for column in range(SIZE)
        ])

    reduced = [
        [smith.rational_mod(value, PRIME) for value in row]
        for row in bockstein
    ]
    rank, right_basis = nullspace_mod(reduced, PRIME)
    left_rank, left_basis = nullspace_mod(list(map(list, zip(*reduced))), PRIME)
    assert rank == left_rank == 23
    assert len(right_basis) == len(left_basis) == 1
    right = right_basis[0]
    left = left_basis[0]

    expected_right = [
        27, 28, 36, 19, 18, 34, 0, 27, 1, 35, 10, 7,
        40, 27, 21, 38, 20, 17, 14, 24, 29, 30, 2, 1,
    ]
    expected_left = [
        16, 26, 37, 28, 24, 7, 35, 38, 23, 20, 26, 7,
        8, 23, 2, 1, 3, 32, 11, 3, 34, 18, 38, 1,
    ]
    assert right == expected_right
    assert left == expected_left
    assert smith.smith_valuations(bockstein, PRIME) == [0] * 23 + [1]
    left_pairing = sum(value * value for value in left) % PRIME
    right_pairing = sum(value * value for value in right) % PRIME
    assert left_pairing == 9
    assert right_pairing == 30

    # The first 20 left-kernel entries live on the h=0 residue classes.
    # The element 2 has order 20 in F_41, so this is their exact C_20 DFT.
    omega = 2
    assert pow(omega, 20, PRIME) == 1 and pow(omega, 10, PRIME) == -1 % PRIME
    character_spectrum = [
        sum(
            left[residue] * pow(omega, -character * residue, PRIME)
            for residue in range(PERIOD)
        ) % PRIME
        for character in range(PERIOD)
    ]
    character_support = [
        index for index, value in enumerate(character_spectrum) if value
    ]
    assert character_support == [
        0, 1, 2, 3, 4, 5, 6, 7, 8, 9,
        11, 12, 13, 14, 15, 16, 17, 18, 19,
    ]

    # Adjoin the primitive cokernel vector as a column.  Compute every one
    # of the 25 maximal minors, indexed by the deleted column.
    column_bordered = [row + [left[index]] for index, row in enumerate(bockstein)]
    column_minor_valuations = [
        sum(smith.smith_valuations(remove_column(column_bordered, deleted), PRIME))
        for deleted in range(SIZE + 1)
    ]
    assert column_minor_valuations == [
        0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1,
    ]

    # Dually adjoin the primitive right-kernel vector as a row.
    row_bordered = bockstein + [[sp.Integer(value) for value in right]]
    row_minor_valuations = [
        sum(
            smith.smith_valuations(
                row_bordered[:deleted] + row_bordered[deleted + 1:], PRIME
            )
        )
        for deleted in range(SIZE + 1)
    ]
    assert row_minor_valuations == [0] * 24 + [1]

    # With both borders the 25 by 25 completion is already a unit matrix in
    # determinant line: it restores the missing pivot rather than retaining
    # the residual p-factor.
    double_bordered = column_bordered + [
        [sp.Integer(value) for value in right] + [sp.Integer(0)]
    ]
    double_profile = smith.smith_valuations(double_bordered, PRIME)
    assert double_profile == [0] * 25

    print(f"left kernel  = {left}")
    print(f"  h=0 blocks = {left[:PERIOD]}")
    print(f"  h=1 blocks = {left[PERIOD:]}")
    print(f"right kernel = {right}")
    print(f"border pairings: left.left={left_pairing}, right.right={right_pairing}")
    print(f"C20 DFT      = {character_spectrum}")
    print(f"DFT support  = {character_support} (19 characters)")
    print(f"column-border minor valuations = {column_minor_valuations}")
    print(f"row-border minor valuations    = {row_minor_valuations}")
    print(f"double-border Smith profile    = {double_profile}")
    print("Both one-sided maximal-minor Fitting ideals are units at p=41.")


if __name__ == "__main__":
    main()
