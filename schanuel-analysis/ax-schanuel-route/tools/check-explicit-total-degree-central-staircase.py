#!/usr/bin/env python3
"""Finite audit of a non-circular total-degree central-minor staircase.

The selected node columns are defined before looking at any matrix: take the
first G columns in the order (i+j+u+v,i,j,u,v).  Thus this checker never uses
RREF to choose its minor.  Full rank is finite evidence only.
"""

from __future__ import annotations

import argparse
import importlib.util
from math import comb, factorial
from pathlib import Path

from flint import fmpz_mat, nmod_mat


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


BASE = load("check-central-minor-vandermonde-obstruction.py", "central_staircase_base")


def surplus_formula(L: int) -> int:
    m, residue = divmod(L, 4)
    return (
        11 * m * m + 2 * m if residue == 0 else
        59 * m * m + 48 * m + 9 if residue == 1 else
        43 * m * m + 54 * m + 17 if residue == 2 else
        27 * m * m + 50 * m + 23
    )


def ledger(L: int):
    B = 2 * L + 1
    Q = BASE.terminal_order(L)
    blocks, tail = divmod(Q, B)
    delta_sum = B * (3 * blocks * (blocks - 1) // 2 + blocks // 2)
    delta_sum += tail * (3 * blocks + blocks % 2)
    rows = B * Q + Q * (Q - 1) - delta_sum
    source = (L + 1) ** 2 * B ** 2
    return B, Q, rows, source - rows


def node_basis(L: int):
    B = 2 * L + 1
    return [(i, j, u, v) for i in range(L + 1) for j in range(L + 1)
            for u in range(B) for v in range(B)]


def staircase(L: int, size: int):
    return sorted(node_basis(L), key=lambda z: (sum(z),) + z)[:size]


def lower_set_failures(chosen):
    chosen_set = set(chosen)
    failures = []
    for value in chosen:
        for axis in range(4):
            if value[axis]:
                predecessor = list(value)
                predecessor[axis] -= 1
                predecessor = tuple(predecessor)
                if predecessor not in chosen_set:
                    failures.append((value, predecessor))
    return failures


def node_matrix(labels, columns, prime: int):
    """Matrix of y^(i-j)(1+x)^(i+j)exp(x(uy+v/y))."""
    matrix = nmod_mat(len(labels), len(columns), prime)
    inverse_factorial = [pow(factorial(k), -1, prime)
                         for k in range(max(q for q, _n in labels) + 1)]
    for row, (q, n) in enumerate(labels):
        for column, (i, j, u, v) in enumerate(columns):
            value = 0
            for k in range(min(i + j, q) + 1):
                remainder = q - k
                numerator = remainder + n - i + j
                if numerator & 1:
                    continue
                p = numerator // 2
                s = remainder - p
                if p < 0 or s < 0:
                    continue
                value += (comb(i + j, k) * pow(u, p, prime) * inverse_factorial[p]
                          * pow(v, s, prime) * inverse_factorial[s])
            matrix[row, column] = value % prime
    return matrix


def exact_scaled_node_matrix(labels, columns):
    """Clear the x-divided-power denominator by multiplying row q by q!."""
    matrix = fmpz_mat(len(labels), len(columns))
    for row, (q, n) in enumerate(labels):
        for column, (i, j, u, v) in enumerate(columns):
            value = 0
            for k in range(min(i + j, q) + 1):
                remainder = q - k
                numerator = remainder + n - i + j
                if numerator & 1:
                    continue
                p = numerator // 2
                s = remainder - p
                if p < 0 or s < 0:
                    continue
                value += (factorial(q) * comb(i + j, k) * u ** p * v ** s
                          // (factorial(p) * factorial(s)))
            matrix[row, column] = value
    return matrix


def audit(L: int, prime: int):
    B, Q, G, surplus = ledger(L)
    assert surplus == surplus_formula(L)
    assert 0 <= surplus <= B * B
    _basis, labels, _matrix = BASE.central_matrix(L, prime)
    assert len(labels) == G
    chosen = staircase(L, G)
    failures = lower_set_failures(chosen)
    assert not failures
    matrix = node_matrix(labels, chosen, prime)
    modular_rank = matrix.rank()
    exact_rank = exact_scaled_node_matrix(labels, chosen).rank() if L <= 2 else None
    if exact_rank is not None:
        assert exact_rank == G
    # The leading-term audit is structurally useful through L=4, but would
    # needlessly build and reduce a second 4240-square matrix at L=5.
    leading_rank = (BASE.leading_lambda_matrix(labels, chosen, prime).rank()
                    if L <= 4 else None)
    return {
        "L": L, "Q": Q, "G": G, "source_surplus": surplus,
        "lower_set_failures": len(failures), "rank_mod_p": modular_rank,
        "exact_rank": exact_rank,
        "leading_lambda_defect": G - leading_rank if leading_rank is not None else None,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3, 4])
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    for degree in range(1, max(1000, max(args.degrees)) + 1):
        B, _Q, _G, surplus = ledger(degree)
        assert surplus == surplus_formula(degree)
        assert 0 <= surplus <= B * B
    for degree in args.degrees:
        result = audit(degree, args.prime)
        print(result, flush=True)
        assert result["rank_mod_p"] == result["G"]
    print("PASS (finite audit): explicit total-degree staircase has full tested rank")
