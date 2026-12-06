#!/usr/bin/env python3
"""Resolve the exact one-layer causal Schur quotient in Note 1565."""

from __future__ import annotations

from argparse import ArgumentParser
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load(name: str, filename: str):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


DIM = load("newton_defect_1565", "check-newton-morse-defect-dimension.py")


def rref(matrix: list[list[int]], p: int):
    a = [[x % p for x in row] for row in matrix]
    rows = len(a)
    cols = len(a[0]) if rows else 0
    pivots = []
    for col in range(cols):
        pivot = next((i for i in range(len(pivots), rows) if a[i][col]), None)
        if pivot is None:
            continue
        rank = len(pivots)
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, p)
        a[rank] = [(inv * x) % p for x in a[rank]]
        for i in range(rows):
            if i != rank and a[i][col]:
                scalar = a[i][col]
                a[i] = [(x - scalar * y) % p for x, y in zip(a[i], a[rank])]
        pivots.append(col)
        if len(pivots) == rows:
            break
    return a, pivots


def kernel_basis(matrix: list[list[int]], p: int, columns: int):
    if not matrix:
        return [[1 if i == j else 0 for i in range(columns)] for j in range(columns)]
    rr, pivots = rref(matrix, p)
    free = [j for j in range(columns) if j not in pivots]
    answer = []
    for j in free:
        vector = [0] * columns
        vector[j] = 1
        for i, pivot in enumerate(pivots):
            vector[pivot] = -rr[i][j] % p
        answer.append(vector)
    return answer


def submatrix(matrix, rows, columns):
    return [[matrix[i][j] for j in columns] for i in rows]


def mat_vec(matrix, vector, p):
    return [sum(x * y for x, y in zip(row, vector)) % p for row in matrix]


def transpose_columns(columns, height):
    return [[column[i] for column in columns] for i in range(height)]


def profile(D: int, p: int, a: int):
    source, target, matrix = DIM.moving_matrix(D, p)
    old_columns = [j for j, (_, v) in enumerate(source) if v <= a]
    next_columns = [j for j, (_, v) in enumerate(source) if v == a + 1]
    old_rows = [i for i, (_, w) in enumerate(target) if w < a]
    new_rows = [i for i, (_, w) in enumerate(target) if w == a]

    f_old = submatrix(matrix, old_rows, old_columns)
    kernel = kernel_basis(f_old, p, len(old_columns))
    g = submatrix(matrix, new_rows, old_columns)
    g_kernel_columns = [mat_vec(g, vector, p) for vector in kernel]
    g_kernel = transpose_columns(g_kernel_columns, len(new_rows))
    h = submatrix(matrix, new_rows, next_columns)
    combined = [left + right for left, right in zip(g_kernel, h)]

    rank_old = DIM.rank_mod(f_old, p)
    rank_gk = DIM.rank_mod(g_kernel, p)
    rank_h = DIM.rank_mod(h, p)
    rank_combined = DIM.rank_mod(combined, p)
    increment = len(new_rows) - rank_combined
    old_cokernel = len(old_rows) - rank_old
    print("D,p,a:", D, p, a)
    print("source intervals:", [(v, min(q for q, u in source if u == v),
                                  max(q for q, u in source if u == v),
                                  sum(u == v for _, u in source))
                                 for v in sorted(set(u for _, u in source))])
    print("target new interval:", [(q, v) for q, v in target if v == a])
    print("old rows/columns/kernel/cokernel:", len(old_rows), len(old_columns),
          len(kernel), old_cokernel)
    print("new rows, next columns:", len(new_rows), len(next_columns))
    print("rank Gker, rank H, rank combined, increment:",
          rank_gk, rank_h, rank_combined, increment)
    source_index = {cell: j for j, cell in enumerate(source)}
    explicit_vectors = []
    if a == 0 and D % 2 == 0:
        for j, (_, v) in enumerate(source):
            if v == 0:
                vector = [0] * len(source)
                vector[j] = 1
                explicit_vectors.append(vector)
    elif a % 2 != D % 2:
        for j, (_, v) in enumerate(source):
            if v in (a, a + 1):
                vector = [0] * len(source)
                vector[j] = 1
                explicit_vectors.append(vector)
    else:
        qs = sorted(set(q for q, v in source if v == a)
                    & set(q for q, v in source if v == a - 1))
        for q in qs:
            vector = [0] * len(source)
            vector[source_index[q, a]] = 1
            vector[source_index[q, a - 1]] = -a % p
            explicit_vectors.append(vector)
    old_full = submatrix(matrix, old_rows, list(range(len(source))))
    assert all(not any(mat_vec(old_full, vector, p)) for vector in explicit_vectors)
    new_full = submatrix(matrix, new_rows, list(range(len(source))))
    explicit_images = [mat_vec(new_full, vector, p) for vector in explicit_vectors]
    explicit_matrix = transpose_columns(explicit_images, len(new_rows))
    explicit_rank = DIM.rank_mod(explicit_matrix, p)
    print("explicit old-kernel columns/rank/cokernel:",
          len(explicit_vectors), explicit_rank, len(new_rows) - explicit_rank)
    return increment


def interval(cells, layer):
    values = [q for q, v in cells if v == layer]
    return None if not values else (min(values), max(values))


def audit_interval_geometry(through_D: int):
    worst = {"lo": (-10**9, None), "hi": (-10**9, None),
             "length": (-10**9, None)}
    for D in range(5, through_D + 1):
        source = {v: (lo, hi) for v, lo, hi in DIM.RIM.active_intervals(D)[2]}
        target = {v: (lo, hi) for v, lo, hi in DIM.RIM.active_intervals(D - 1)[2]}
        coefficient_parity = D % 2  # a_D,v nonzero iff v has this parity.
        for a, j in target.items():
            if a == 0 and D % 2 == 0:
                domain = source.get(0)
                kind = "even-endpoint"
            elif (a + 1) % 2 == coefficient_parity:
                one = source.get(a)
                two = source.get(a + 1)
                pieces = [x for x in (one, two) if x is not None]
                domain = None if not pieces else (
                    min(x[0] for x in pieces), max(x[1] for x in pieces)
                )
                kind = "same-plus-adjacent"
            else:
                one = source.get(a)
                two = source.get(a - 1)
                if one is None or two is None:
                    domain = None
                else:
                    domain = (max(one[0], two[0]), min(one[1], two[1]))
                kind = "compensated"
            if domain is None or domain[0] > domain[1]:
                continue
            quantities = {
                "lo": j[0] - (domain[0] - 1),
                "hi": j[1] - (domain[1] - 1),
                "length": (j[1] - j[0] + 1) - (domain[1] - domain[0] + 1),
            }
            for key, value in quantities.items():
                worst[key] = max(worst[key], (value, (D, a, kind, domain, j)))
    print("interval-geometry worst target-minus-shifted-domain:", worst)


def main():
    parser = ArgumentParser()
    parser.add_argument("D", type=int, nargs="?", default=16)
    parser.add_argument("p", type=int, nargs="?", default=71)
    parser.add_argument("a", type=int, nargs="?", default=5)
    parser.add_argument("--audit-through", type=int)
    args = parser.parse_args()
    if args.audit_through:
        audit_interval_geometry(args.audit_through)
    else:
        profile(args.D, args.p, args.a)


if __name__ == "__main__":
    main()
