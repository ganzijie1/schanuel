#!/usr/bin/env python3
"""Exact Smith-content checks for the kernel-adapted cokernel splitting."""

from __future__ import annotations

from itertools import combinations
from math import gcd
from random import Random

import sympy as sp


def maximal_divisor(matrix: sp.Matrix, rank: int) -> int:
    if rank == 0:
        return 1
    answer = 0
    for rows in combinations(range(matrix.rows), rank):
        for columns in combinations(range(matrix.cols), rank):
            answer = gcd(answer, abs(int(matrix.extract(rows, columns).det())))
    return answer


def unimodular(size: int, rng: Random) -> sp.Matrix:
    matrix = sp.eye(size)
    if size == 1:
        return matrix if rng.randrange(2) else -matrix
    for _ in range(5 * size + 3):
        i, j = rng.sample(range(size), 2)
        matrix[i, :] = matrix[i, :] + rng.choice((-2, -1, 1, 2)) * matrix[j, :]
        if rng.randrange(3) == 0:
            matrix.row_swap(i, j)
    assert abs(int(matrix.det())) == 1
    return matrix


def check_case(k: int, w: int, extra: int, seed: int) -> None:
    rng = Random(seed)
    n = k + w + extra
    diagonal = [rng.randint(1, 6) for _ in range(k)]
    top_smith = sp.zeros(k, n)
    for i, value in enumerate(diagonal):
        top_smith[i, i] = value

    lower_left = sp.Matrix(w, k, lambda _i, _j: rng.randint(-4, 4))
    lower_kernel = sp.Matrix(w, n - k, lambda _i, _j: rng.randint(-4, 4))
    while lower_kernel.rank() < w:
        lower_kernel = sp.Matrix(w, n - k, lambda _i, _j: rng.randint(-4, 4))
    bottom_smith = lower_left.row_join(lower_kernel)
    full_smith = top_smith.col_join(bottom_smith)

    row_top = unimodular(k, rng)
    row_bottom = unimodular(w, rng)
    column = unimodular(n, rng)
    row = sp.diag(row_top, row_bottom)
    full = row * full_smith * column
    top = full[:k, :]

    # A saturated integral basis of ker(top) is obtained by transporting
    # the final n-k standard vectors through the inverse column transform.
    kernel_basis = column.inv()[:, k:]
    assert all(value.q == 1 for value in kernel_basis)
    assert top * kernel_basis == sp.zeros(k, n - k)
    bottom_on_kernel = full[k:, :] * kernel_basis

    delta_full = maximal_divisor(full, k + w)
    delta_top = maximal_divisor(top, k)
    delta_kernel = maximal_divisor(bottom_on_kernel, w)
    assert delta_full == delta_top * delta_kernel


for k in range(1, 4):
    for w in range(1, 4):
        for extra in range(0, 3):
            for seed in range(4):
                check_case(k, w, extra, 1000 * k + 100 * w + 10 * extra + seed)

print("PASS: Note 2163 exact maximal-minor/cokernel content splitting")
