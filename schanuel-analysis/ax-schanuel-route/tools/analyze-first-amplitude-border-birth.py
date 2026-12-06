#!/usr/bin/env python3
"""Finite border-birth charts for the first multilevel amplitude carry."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


TOWER = load("check-multilevel-amplitude-tower.py", "border_birth_tower")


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


def log_shift(kernel, L: int, axis: str, prime: int):
    B = 2 * L + 1
    faces = (L + 1) ** 2 - 1
    shifted = nmod_mat(kernel.nrows(), kernel.ncols(), prime)
    for face in range(faces):
        offset = face * B * B
        for a in range(B):
            for b in range(B):
                source = offset + a * B + b
                maximum = B - 1 - (a if axis == "X" else b)
                for step in range(1, maximum + 1):
                    target_a = a + step if axis == "X" else a
                    target_b = b if axis == "X" else b + step
                    target = offset + target_a * B + target_b
                    scalar = ((-1) ** (step + 1) * pow(step, -1, prime)) % prime
                    for column in range(kernel.ncols()):
                        shifted[target, column] = (
                            int(shifted[target, column])
                            + scalar * int(kernel[source, column])
                        ) % prime
    return shifted


def audit(L: int, prime: int):
    B = 2 * L + 1
    _B, Q, rows, _surplus = TOWER.STAIR.ledger(L)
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
    raw_kernel, nullity = matrix.nullspace()
    if nullity == 0:
        return {
            "L": L, "B": B, "Q": Q, "rows": rows,
            "non_top_nullity": 0, "birth": {},
        }
    kernel = submatrix(
        raw_kernel, list(range(len(non_top))), list(range(nullity)), prime
    )
    coordinate_pivots = pivot_columns(kernel.transpose())
    corner = submatrix(kernel, coordinate_pivots, list(range(nullity)), prime)
    normalized = kernel * corner.inv()

    birth = {}
    for axis in ("X", "Y"):
        image = matrix * log_shift(normalized, L, axis, prime)
        row_pivots = pivot_columns(image.transpose())
        rank_jumps = []
        old_rank = 0
        for q in range(Q):
            prefix = [row for row, label in enumerate(labels) if label[0] <= q]
            rank = submatrix(image, prefix, list(range(nullity)), prime).rank()
            if rank != old_rank:
                rank_jumps.append((q, old_rank, rank))
                old_rank = rank
        birth[axis] = {
            "rank": image.rank(),
            "pivot_rows": [labels[row] for row in row_pivots],
            "rank_jumps": rank_jumps,
        }
    return {
        "L": L,
        "B": B,
        "Q": Q,
        "rows": rows,
        "non_top_nullity": nullity,
        "normalizing_source_labels": [non_top[index] for index in coordinate_pivots],
        "birth": birth,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3, 4])
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    for degree in args.degrees:
        print(audit(degree, args.prime), flush=True)
    print("PASS (finite audit): first amplitude border-birth charts")
