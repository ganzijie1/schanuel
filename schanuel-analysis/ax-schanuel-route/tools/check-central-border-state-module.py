#!/usr/bin/env python3
"""Audit the smallest multiplication-stable enlargement of central rows.

The calculation is deliberately limited to L=1,2.  Rank assertions are
finite-field certificates.  The boundary-depth formula is checked exactly
as an integer identity and exhibits the uniform obstruction to fixed width.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent
PRIME = 1_000_003


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


STAIR = load("check-explicit-total-degree-central-staircase.py", "border_stair")
BASE = STAIR.BASE


def vertical(mats: list[nmod_mat]) -> nmod_mat:
    cols = mats[0].ncols()
    out = nmod_mat(sum(m.nrows() for m in mats), cols, PRIME)
    offset = 0
    for mat in mats:
        assert mat.ncols() == cols
        for i in range(mat.nrows()):
            for j in range(cols):
                out[offset + i, j] = mat[i, j]
        offset += mat.nrows()
    return out


def shifted_observation(matrix: nmod_mat, columns, axis: int, bound: int):
    """Matrix f |-> Obs(s*f) in the truncated source box."""
    lookup = {value: index for index, value in enumerate(columns)}
    out = nmod_mat(matrix.nrows(), matrix.ncols(), PRIME)
    for old, value in enumerate(columns):
        if value[axis] == bound:
            continue
        successor = list(value)
        successor[axis] += 1
        new = lookup[tuple(successor)]
        for row in range(matrix.nrows()):
            out[row, old] = matrix[row, new]
    return out


def cvalue(L: int, q: int) -> int:
    return (3 * (q // (2 * L + 1)) + 1) // 2


def bounds(L: int, q: int):
    c = cvalue(L, q)
    return -L - q + c, L + q - c


def exit_depth(L: int, label):
    q, n = label
    left, right = bounds(L, q)
    if n < left:
        return "lower", left - n
    if n > right:
        return "upper", n - right
    return "interior", 0


def recurrence_exits(L: int, labels, generator: str):
    accessed = set()
    for q, n in labels:
        if generator == "A":
            accessed.add((q, n - 1))
            if q:
                accessed.add((q - 1, n - 1))
        elif generator == "B":
            accessed.add((q, n + 1))
            if q:
                accessed.add((q - 1, n + 1))
        elif generator == "Z":
            accessed.update((q - r, n - r) for r in range(q + 1))
        elif generator == "W":
            accessed.update((q - r, n + r) for r in range(q + 1))
        else:
            raise ValueError(generator)
    exits = {label for label in accessed if exit_depth(L, label)[0] != "interior"}
    lower = sorted(label for label in exits if exit_depth(L, label)[0] == "lower")
    upper = sorted(label for label in exits if exit_depth(L, label)[0] == "upper")
    maximum = max((exit_depth(L, label)[1] for label in exits), default=0)
    return len(accessed), len(lower), len(upper), maximum


def audit(L: int):
    columns = STAIR.node_basis(L)
    _basis, labels, _ = BASE.central_matrix(L, PRIME)
    obs = STAIR.node_matrix(labels, columns, PRIME)
    source_dim = len(columns)
    central_rank = obs.rank()
    assert central_rank == len(labels)
    shifted = []
    reports = {}
    for axis, generator in enumerate("ABZW"):
        bound = (L, L, 2 * L, 2 * L)[axis]
        move = shifted_observation(obs, columns, axis, bound)
        shifted.append(move)
        one_step_rank = vertical([obs, move]).rank()
        accessed, lower, upper, depth = recurrence_exits(L, labels, generator)
        reports[generator] = {
            "rank_after_one_generator": one_step_rank,
            "new_states": one_step_rank - central_rank,
            "accessed_labels": accessed,
            "lower_exit_labels": lower,
            "upper_exit_labels": upper,
            "max_exit_depth": depth,
        }
        assert one_step_rank == source_dim
    all_rank = vertical([obs] + shifted).rank()
    assert all_rank == source_dim

    Q = BASE.terminal_order(L)
    q = Q - 1
    # At the lower central endpoint, the r=q term in Z reads (0,left(q)-q).
    # Its depth below the q=0 central interval is exactly 2q-c(q).
    left, _right = bounds(L, q)
    z_far = (0, left - q)
    predicted = 2 * q - cvalue(L, q)
    assert exit_depth(L, z_far) == ("lower", predicted)
    return {
        "L": L,
        "Q": Q,
        "source_dimension": source_dim,
        "central_rank": central_rank,
        "central_kernel_dimension": source_dim - central_rank,
        "stable_enlargement_rank": all_rank,
        "stable_kernel_dimension": source_dim - all_rank,
        "ZW_last_cutoff_depth": predicted,
        "generators": reports,
    }


if __name__ == "__main__":
    for degree in (1, 2):
        print(audit(degree), flush=True)
    # Uniform growth check: the required Z/W halo at q grows without bound.
    for L in range(1, 101):
        previous = -1
        for q in range(0, 20 * L + 1):
            depth = 2 * q - cvalue(L, q)
            assert depth >= previous
            previous = depth
    print("PASS: one multiplication saturates L=1,2; Z/W border depth is unbounded")
