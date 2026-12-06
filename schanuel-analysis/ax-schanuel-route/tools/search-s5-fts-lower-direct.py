#!/usr/bin/env python3
"""Direct exact-Q sparse search for an s=5 lower FTS correction."""

from __future__ import annotations

import importlib.util
from fractions import Fraction
from pathlib import Path

from flint import fmpq, fmpq_mat

HERE = Path(__file__).resolve().parent


def load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE/filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


S5 = load("search-s5-fts-diagonal-packets.py", "s5_direct_base")
C, S, B, R, LABELS = S5.C, S5.S, S5.B, S5.R, S5.LABELS


def fq(value):
    return fmpq(value.numerator, value.denominator)


def target():
    values = {
        (39, 1, 0, 0): Fraction(1, 30),
        (40, 2, 0, 0): Fraction(-4, 15),
        (40, 1, 0, 2): Fraction(-1, 5),
        (40, 1, 0, 3): Fraction(-1, 5),
    }
    out = [Fraction(0)]*(B*R)
    for label, value in values.items():
        out[LABELS.index(label)] = value
    return out


def solve(columns, rhs):
    active = sorted(set(
        i for _name, vector in columns for i, value in enumerate(vector) if value
    ) | {i for i, value in enumerate(rhs) if value})
    index = {value: i for i, value in enumerate(active)}
    matrix = fmpq_mat(len(active), len(columns)+1)
    for j, (_name, vector) in enumerate(columns):
        for i, value in enumerate(vector):
            if value:
                matrix[index[i], j] = fq(value)
    for i, value in enumerate(rhs):
        if value:
            matrix[index[i], len(columns)] = fq(value)
    reduced, augmented = matrix.rref()
    pivots = [next(j for j in range(matrix.ncols()) if reduced[i, j])
              for i in range(augmented)]
    inconsistent = bool(pivots and pivots[-1] == len(columns))
    rank = augmented-int(inconsistent)
    if inconsistent:
        return None, rank, augmented, len(active)
    solution = [fmpq(0)]*len(columns)
    for i in range(augmented):
        pivot = pivots[i]
        if pivot < len(columns):
            solution[pivot] = reduced[i, len(columns)]
    return solution, rank, augmented, len(active)


def verify(columns, solution, rhs):
    check = [Fraction(0)]*(B*R)
    for (_name, vector), scale in zip(columns, solution):
        if not scale:
            continue
        scale = Fraction(int(scale.numerator), int(scale.denominator))
        C.add(check, vector, scale)
    assert check == rhs


if __name__ == "__main__":
    rhs = target()
    # The actual finite interface has R=72 deficits on lower and old-wall
    # layers; only the current layer is cut off at D=11.
    for max_d, max_k in ((12, 2), (16, 2), (24, 2), (24, 4),
                         (36, 4), (36, 8), (48, 8), (72, 8),
                         (72, 16), (72, 40)):
        wall = []
        for q_shift in range(S):
            for d in range(2, max_d):
                if q_shift == 0 and d == 2:
                    continue
                wall.append((f"W(q={q_shift},d={d})",
                             C.row(S, B+q_shift, d)))
        for d in range(2, 12):
            wall.append((f"W(q={S},d={d})", C.row(S, B+S, d)))
        lower = [(f"L(k={k},d={d})", C.row(S, B-k, d))
                 for k in range(1, max_k+1) for d in range(max_d)]
        columns = wall+lower
        print({"starting": (max_d, max_k), "columns": len(columns)},
              flush=True)
        solution, rank, augmented, active = solve(columns, rhs)
        support = None if solution is None else [
            (columns[i][0], str(value)) for i, value in enumerate(solution)
            if value]
        print({"max_d": max_d, "max_k": max_k,
               "columns": len(columns), "active": active,
               "rank": rank, "augmented_rank": augmented,
               "support": support}, flush=True)
        if solution is not None:
            verify(columns, solution, rhs)
            print("PASS: direct original coefficient equality over Q", flush=True)
            break
