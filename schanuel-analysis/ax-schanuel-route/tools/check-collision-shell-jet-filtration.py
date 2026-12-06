#!/usr/bin/env python3
"""Finite jet filtrations of individual Newton collision shells.

For fixed q0=r+u+v, all selected transformed columns start in row degree q0.
Stacking the central rows of degrees q0,...,q0+m computes the relations in
that *fixed* column shell which survive m correction coefficients.  This is
an intrinsic vertical-jet calculation, but it is not the full coupled Smith
spectral sequence: corrected representatives may also use other q0 shells.
"""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import fmpz_mat, nmod_mat

HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


NEWTON = load("check-newton-amplitude-central-staircase.py", "shell_jet_newton")


def central_labels(L: int):
    """Closed central-band labels, avoiding construction of the huge source."""
    Q = NEWTON.STAIR.BASE.terminal_order(L)
    labels = []
    for q in range(Q):
        left, right = NEWTON.STAIR.BASE.central_bounds(L, q)
        labels.extend((q, n) for n in range(left, right + 1))
    return labels


def shell_report(L: int, q0: int, prime: int):
    _B, _Q, size, _surplus = NEWTON.STAIR.ledger(L)
    labels = central_labels(L)
    assert len(labels) == size
    columns = NEWTON.STAIR.staircase(L, size)
    shell = [c for c in columns if min(c[0], c[1]) + c[2] + c[3] == q0]
    if not shell:
        return None
    stirling = NEWTON.stirling2_table(max(q for q, _n in labels))
    active_rows = []
    jets = []
    previous_rank = 0
    for q in range(q0, max(q for q, _n in labels) + 1):
        active_rows.extend((q1, n) for q1, n in labels if q1 == q)
        matrix = nmod_mat(len(active_rows), len(shell), prime)
        for row, (degree, spectral) in enumerate(active_rows):
            for column, value in enumerate(shell):
                entry = NEWTON.scaled_entry(degree, spectral, value, stirling)
                if entry:
                    matrix[row, column] = entry % prime
        rank = matrix.rank()
        jets.append({
            "through_q": q,
            "new_rank": rank - previous_rank,
            "rank": rank,
            "residual": len(shell) - rank,
        })
        previous_rank = rank
        if rank == len(shell):
            break
    return {"q0": q0, "columns": len(shell), "jets": jets,
            "closed": bool(jets and jets[-1]["residual"] == 0)}


def audit(L: int, prime: int):
    _B, Q, _size, _surplus = NEWTON.STAIR.ledger(L)
    reports = []
    for q0 in range(Q):
        report = shell_report(L, q0, prime)
        if report is not None:
            reports.append(report)
    return {"L": L, "prime": prime, "shells": reports}


def q1_certificate(L: int):
    """Exact square minor proving fixed q0=1 injectivity for L>=3."""
    assert L >= 3
    _B, _Q, size, _surplus = NEWTON.STAIR.ledger(L)
    columns = [c for c in NEWTON.STAIR.staircase(L, size)
               if min(c[0], c[1]) + c[2] + c[3] == 1]
    rows = ([(1, n) for n in range(-L - 1, L + 2)]
            + [(2, n) for n in range(-L, L + 1)]
            + [(3, n) for n in range(-L, L - 3)])
    assert len(rows) == len(columns) == 6 * L + 1
    stirling = NEWTON.stirling2_table(3)
    matrix = fmpz_mat([
        [NEWTON.scaled_entry(q, n, column, stirling) for column in columns]
        for q, n in rows
    ])
    determinant = int(matrix.det())
    predicted = (-1) ** (L - 3) * 2 ** (2 * L + 1) * 3 ** (L - 3)
    assert determinant == predicted
    return {"L": L, "size": len(columns), "determinant": determinant,
            "ratio_from_previous": None if L == 3 else -12}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3, 4])
    parser.add_argument("--primes", nargs="*", type=int,
                        default=[1_000_003, 1_000_033])
    parser.add_argument("--q0", type=int)
    parser.add_argument("--q1-certificates-through", type=int, default=0)
    args = parser.parse_args()
    for L in args.degrees:
        signatures = []
        for prime in args.primes:
            if args.q0 is None:
                report = audit(L, prime)
                signature = [(s["q0"], s["columns"],
                              [(j["new_rank"], j["residual"]) for j in s["jets"]])
                             for s in report["shells"]]
            else:
                report = shell_report(L, args.q0, prime)
                signature = report
            signatures.append(signature)
        assert all(value == signatures[0] for value in signatures[1:])
        print({"L": L, "result": signatures[0]}, flush=True)
    if args.q1_certificates_through:
        certificates = [q1_certificate(L)
                        for L in range(3, args.q1_certificates_through + 1)]
        assert all(b["determinant"] == -12 * a["determinant"]
                   for a, b in zip(certificates, certificates[1:]))
        print({"q0=1_exact_certificates": certificates}, flush=True)
    print("PASS: fixed-shell vertical jet filtrations agree at all audited primes")
