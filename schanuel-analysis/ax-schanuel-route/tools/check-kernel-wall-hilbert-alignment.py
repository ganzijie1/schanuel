#!/usr/bin/env python3
"""Align the finite lower kernel with the Q[Q,P]rho wall module.

The full-kernel wall board and the residual Stirling shells are deliberately
reported separately: only the latter have the R(-1)+A(-1) Hilbert count.
"""

from __future__ import annotations

import argparse
import importlib.util
from collections import defaultdict
from pathlib import Path

from flint import nmod_mat
import sympy as sp


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


SHELL = load("check-residual-kernel-shell-labels.py", "hilbert_shell")
BOUNDARY = SHELL.BOUNDARY


def kernel_basis(matrix, prime):
    full, nullity = matrix.nullspace()
    return nmod_mat([[full[i, j] for j in range(nullity)]
                     for i in range(matrix.ncols())], prime)


def pivot_columns(matrix):
    reduced, rank = matrix.rref()
    return tuple(next(j for j in range(matrix.ncols()) if reduced[i, j])
                 for i in range(rank))


def full_kernel_wall_board(s: int, prime: int):
    matrix, _row_labels, source_labels = SHELL.page_data(s, 0, prime)
    B = s*s+3*s+1
    R = 2*(s+1)**2
    lower = SHELL.row_slice(matrix, 0, B*R)
    kernel = kernel_basis(lower, prime)
    F = kernel.ncols()

    wall_labels = []
    wall_rows = []
    # B layers suffice on the audited pages and keeps this an honest finite
    # coefficient extraction, rather than an infinite-series assertion.
    for q in range(B, 2*B):
        for d in range(R):
            wall_labels.append((q, d))
            wall_rows.append([
                (BOUNDARY.coefficient((a, r, v), d, q-u, prime)
                 if q >= u else 0)
                for u, a, r, v in source_labels
            ])
    evaluation = nmod_mat(wall_rows, prime)*kernel
    assert evaluation.rank() == F
    pivot_rows = pivot_columns(evaluation.transpose())
    labels = tuple(wall_labels[i] for i in pivot_rows)
    layers = defaultdict(list)
    for q, d in labels:
        layers[q-B].append(d)
    return {
        "kernel_dimension": F,
        "wall_leading_labels": labels,
        "wall_layers": {gap: tuple(ds) for gap, ds in sorted(layers.items())},
    }


def hilbert_shell_count(n: int):
    triangle = n
    half = (n+1)//2
    return triangle, half, triangle+half


def residual_shells(s: int, prime: int):
    report = SHELL.audit(s, prime)
    answer = []
    for shell in report["shells"]:
        n = shell["distance"]
        triangle, half, expected = hilbert_shell_count(n)
        answer.append({
            "distance": n,
            "rank": shell["shell_rank"],
            "hilbert_triangle": triangle,
            "hilbert_half": half,
            "hilbert_total": expected,
            "matches": shell["shell_rank"] == expected,
            "boundary_pivots": tuple(shell["boundary_pivots"]),
        })
    return tuple(answer)


def exact_page_one_identity():
    x = sp.symbols("x")
    B_D0 = (1+x)**-3
    rho = x*B_D0
    P = x**2/2
    packet_tail = -x**5/(1+x)**3
    assert sp.simplify(packet_tail + 4*P**2*rho) == 0
    return {
        "packet_tail": packet_tail,
        "rho": rho,
        "P": P,
        "identity": "packet_tail = -4*P^2*rho",
        "wall_degree": 5,
    }


def audit(s: int, primes):
    boards = [full_kernel_wall_board(s, prime) for prime in primes]
    shells = [residual_shells(s, prime) for prime in primes]
    assert all(board["wall_leading_labels"] ==
               boards[0]["wall_leading_labels"] for board in boards[1:])
    assert all(shell == shells[0] for shell in shells[1:])
    return {
        "s": s,
        "primes": primes,
        "full_kernel": boards[0],
        "residual_shells": shells[0],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[1, 2])
    parser.add_argument("--primes", nargs="+", type=int,
                        default=[1_000_003, 1_000_033])
    args = parser.parse_args()
    print(exact_page_one_identity(), flush=True)
    for page in args.pages:
        print(audit(page, tuple(args.primes)), flush=True)
    print("PASS: page-one packet is -4 P^2 rho; full wall boards and "
          "residual Hilbert shells are stable across both primes")
