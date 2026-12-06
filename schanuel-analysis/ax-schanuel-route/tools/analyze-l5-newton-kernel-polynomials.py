#!/usr/bin/env python3
"""Resolve the L=5 non-top kernel into Newton coefficient polynomials."""

from __future__ import annotations

import argparse
import importlib.util
from collections import Counter
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


TOWER = load("check-multilevel-amplitude-tower.py", "l5_kernel_tower")


def submatrix(matrix, rows, columns, prime: int):
    return nmod_mat(
        [[matrix[row, column] for column in columns] for row in rows],
        prime,
    )


def pivot_columns(matrix):
    reduced, rank = matrix.rref()
    pivots = []
    previous = -1
    for row in range(rank):
        for column in range(previous + 1, reduced.ncols()):
            if reduced[row, column]:
                pivots.append(column)
                previous = column
                break
    assert len(pivots) == rank
    return pivots


def centered(value: int, prime: int) -> int:
    value = int(value) % prime
    return value if value <= prime // 2 else value - prime


def polynomial_summary(coefficients, B: int, prime: int):
    support = [
        (a, b, centered(coefficients[a * B + b], prime))
        for a in range(B)
        for b in range(B)
        if coefficients[a * B + b]
    ]
    if not support:
        return {"support": 0}

    grid = [[int(coefficients[a * B + b]) % prime for b in range(B)]
            for a in range(B)]

    def divide_at_minus_one(current, axis):
        result = [[0] * B for _ in range(B)]
        if axis == 0:
            for b in range(B):
                degree = max((a for a in range(B) if current[a][b]), default=-1)
                if degree <= 0:
                    if degree == 0:
                        return None
                    continue
                quotient = [0] * B
                quotient[degree - 1] = current[degree][b]
                for a in range(degree - 1, 0, -1):
                    quotient[a - 1] = (current[a][b] - quotient[a]) % prime
                if (current[0][b] - quotient[0]) % prime:
                    return None
                for a in range(B):
                    result[a][b] = quotient[a]
        else:
            transposed = [[current[a][b] for a in range(B)] for b in range(B)]
            divided = divide_at_minus_one(transposed, 0)
            if divided is None:
                return None
            return [[divided[b][a] for b in range(B)] for a in range(B)]
        return result

    multiplicities = []
    for axis in (0, 1):
        current = grid
        multiplicity = 0
        while True:
            divided = divide_at_minus_one(current, axis)
            if divided is None:
                break
            multiplicity += 1
            current = divided
        multiplicities.append(multiplicity)
    return {
        "support": len(support),
        "a_range": (min(a for a, _b, _v in support),
                    max(a for a, _b, _v in support)),
        "b_range": (min(b for _a, b, _v in support),
                    max(b for _a, b, _v in support)),
        "total_range": (min(a + b for a, b, _v in support),
                        max(a + b for a, b, _v in support)),
        "edge_support": {
            "a=0": sum(1 for a, _b, _v in support if a == 0),
            "a=B-1": sum(1 for a, _b, _v in support if a == B - 1),
            "b=0": sum(1 for _a, b, _v in support if b == 0),
            "b=B-1": sum(1 for _a, b, _v in support if b == B - 1),
        },
        "linear_factor_multiplicity": {
            "1+U": multiplicities[0],
            "1+V": multiplicities[1],
        },
    }


def audit(prime: int):
    L, B = 5, 11
    _B, _Q, G, _surplus = TOWER.STAIR.ledger(L)
    _basis, labels, _unused = TOWER.STAIR.BASE.central_matrix(L, prime)
    non_top = [
        (i, j, a, b)
        for i in range(L + 1)
        for j in range(L + 1)
        if (i, j) != (L, L)
        for a in range(B)
        for b in range(B)
    ]
    matrix = TOWER.newton_matrix(labels, non_top, prime)
    kernel, nullity = matrix.nullspace()
    assert nullity == 3
    kernel = submatrix(
        kernel, list(range(len(non_top))), list(range(nullity)), prime
    )
    assert (matrix * kernel).rank() == 0

    corner_labels = [
        (5, 4, 10, 8),
        (5, 4, 10, 9),
        (5, 4, 10, 10),
    ]
    indices = [non_top.index(label) for label in corner_labels]
    corner = submatrix(kernel, indices, list(range(nullity)), prime)
    assert corner.rank() == nullity
    normalized = kernel * corner.inv()
    normalized_corner = submatrix(
        normalized, indices, list(range(nullity)), prime
    )
    assert normalized_corner == nmod_mat(
        [[1 if row == column else 0 for column in range(nullity)]
         for row in range(nullity)],
        prime,
    )

    selected_faces = {(4, 3), (4, 5), (5, 2), (5, 3), (5, 4)}
    summaries = []
    for relation in range(nullity):
        face_data = []
        for face_number, face in enumerate(
            (face for face in [(i, j) for i in range(L + 1)
                               for j in range(L + 1)] if face != (L, L))
        ):
            offset = face_number * B * B
            coefficients = [
                normalized[offset + cell, relation] for cell in range(B * B)
            ]
            if face in selected_faces:
                face_data.append((face, polynomial_summary(coefficients, B, prime)))
        summaries.append({
            "corner_label": corner_labels[relation],
            "selected_faces": face_data,
        })

    boundary_images = {}
    for operator in ("U", "V", "X=log(1+U)", "Y=log(1+V)"):
        shifted = nmod_mat(len(non_top), nullity, prime)
        for face_number in range(35):
            offset = face_number * B * B
            for a in range(B):
                for b in range(B):
                    source = offset + a * B + b
                    is_u = operator in ("U", "X=log(1+U)")
                    is_log = "log" in operator
                    maximum_shift = (B - 1 - a) if is_u else (B - 1 - b)
                    shifts = range(1, maximum_shift + 1) if is_log else range(1, 2)
                    for shift in shifts:
                        target_a = a + shift if is_u else a
                        target_b = b if is_u else b + shift
                        if target_a >= B or target_b >= B:
                            continue
                        target = offset + target_a * B + target_b
                        scalar = 1
                        if is_log:
                            scalar = ((-1) ** (shift + 1) * pow(shift, -1, prime)) % prime
                        for relation in range(nullity):
                            shifted[target, relation] = (
                                int(shifted[target, relation])
                                + scalar * int(normalized[source, relation])
                            ) % prime
        image = matrix * shifted
        active_rows = [
            row for row in range(image.nrows())
            if any(image[row, column] for column in range(nullity))
        ]
        q_counts = Counter(labels[row][0] for row in active_rows)
        pivot_rows = pivot_columns(image.transpose())
        rank_jumps = []
        previous_rank = 0
        for q in sorted(q_counts):
            prefix_rows = [row for row, label in enumerate(labels) if label[0] <= q]
            prefix_rank = submatrix(
                image, prefix_rows, list(range(nullity)), prime
            ).rank()
            if prefix_rank != previous_rank:
                rank_jumps.append((q, previous_rank, prefix_rank))
                previous_rank = prefix_rank
        boundary_images[operator] = {
            "rank": image.rank(),
            "pivot_row_labels": [labels[row] for row in pivot_rows],
            "rank_jumps": rank_jumps,
            "active_rows": len(active_rows),
            "q_range": (min(q_counts), max(q_counts)),
            "q_counts": sorted(q_counts.items()),
            "n_range": (
                min(labels[row][1] for row in active_rows),
                max(labels[row][1] for row in active_rows),
            ),
        }
    return {
        "L": L,
        "prime": prime,
        "rows": G,
        "columns": len(non_top),
        "nullity": nullity,
        "normalized_corner": corner_labels,
        "relations": summaries,
        "boundary_images": boundary_images,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    print(audit(args.prime), flush=True)
    print("PASS: normalized L=5 Newton-kernel polynomials extracted")
