#!/usr/bin/env python3
"""Two-prime screen for the smallest s=5 wall/lower FTS window."""

from __future__ import annotations

import importlib.util
from pathlib import Path

from flint import nmod_mat

HERE = Path(__file__).resolve().parent


def load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE/filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


G = load("check-general-stable-boundary-symbol.py", "s5_mod_general")
C = load("check-base-fts-dual-certificates.py", "s5_mod_chart")
S = 5
B, R, TYPES, LABELS = C.data(S)
N = B*R


def row(q, deficit, prime):
    out = [0]*N
    for u in range(max(0, q-B+1), min(B-1, q)+1):
        degree = q-u
        off = u*R
        for j, kind in enumerate(TYPES):
            value = G.coefficient(kind, deficit, degree, prime)
            if value:
                out[off+j] = value
    return out


def target(prime):
    out = [0]*N
    values = {
        (39, 1, 0, 0): (1, 30),
        (40, 2, 0, 0): (-4, 15),
        (40, 1, 0, 2): (-1, 5),
        (40, 1, 0, 3): (-1, 5),
    }
    for label, (num, den) in values.items():
        out[LABELS.index(label)] = num*pow(den, -1, prime) % prime
    return out


def screen(max_d, max_k, prime):
    columns = []
    names = []
    for q_shift in range(S):
        for d in range(2, max_d):
            if q_shift == 0 and d == 2:
                continue
            names.append(("W", q_shift, d))
            columns.append(row(B+q_shift, d, prime))
    for d in range(2, 12):
        names.append(("W", S, d))
        columns.append(row(B+S, d, prime))
    for k in range(1, max_k+1):
        for d in range(max_d):
            names.append(("L", k, d))
            columns.append(row(B-k, d, prime))
    rhs = target(prime)
    active = sorted({i for vector in columns+[rhs]
                     for i, value in enumerate(vector) if value})
    coefficient = nmod_mat([[vector[i] for vector in columns] for i in active],
                           prime)
    augmented = nmod_mat([[*(vector[i] for vector in columns), rhs[i]]
                          for i in active], prime)
    return {"window": (max_d, max_k), "prime": prime,
            "columns": len(columns), "active": len(active),
            "rank": coefficient.rank(), "augmented_rank": augmented.rank()}


def full_diagnosis(prime):
    """Locate one-coordinate extensions that absorb the residual."""
    columns = []
    for q_shift in range(S):
        for d in range(2, R):
            if q_shift == 0 and d == 2:
                continue
            columns.append(row(B+q_shift, d, prime))
    for d in range(2, 2*S+2):
        columns.append(row(B+S, d, prime))
    for q in range(B):
        for d in range(R):
            columns.append(row(q, d, prime))
    rhs = target(prime)
    active = list(range(N))
    base = nmod_mat([[vector[i] for vector in columns] for i in active], prime)
    base_rank = base.rank()
    residual_labels = ((39, 1, 0, 0), (40, 2, 0, 0),
                       (40, 1, 0, 2), (40, 1, 0, 3))
    reports = []
    for label in residual_labels:
        position = LABELS.index(label)
        extended = nmod_mat([
            [*(vector[i] for vector in columns), int(i == position), rhs[i]]
            for i in active], prime)
        reports.append({"unit": label, "rank_with_unit_and_target": extended.rank()})
    # Directly test r1-(-4)E, independent of the D-quotient representative.
    direct = row(B, 2, prime)
    terminal = LABELS.index((B-1, 0, 0, S-1))
    direct[terminal] = (direct[terminal]+4) % prime
    direct_augmented = nmod_mat([
        [*(vector[i] for vector in columns), direct[i]] for i in active], prime)
    return {"prime": prime, "base_rank": base_rank,
            "target_augmented_rank": nmod_mat([
                [*(vector[i] for vector in columns), rhs[i]] for i in active
            ], prime).rank(),
            "direct_FTS_augmented_rank": direct_augmented.rank(),
            "one_coordinate_extensions": reports}


def sparse_separating_nullvector(prime):
    """Find the sparsest standard nullspace-basis vector separating FTS."""
    rows = []
    names = []
    for q in range(B):
        for d in range(R):
            rows.append(row(q, d, prime)); names.append((q, d))
    for q_shift in range(S):
        for d in range(2, R):
            if q_shift == 0 and d == 2:
                continue
            rows.append(row(B+q_shift, d, prime)); names.append((B+q_shift, d))
    for d in range(2, 2*S+2):
        rows.append(row(B+S, d, prime)); names.append((B+S, d))
    matrix = nmod_mat(rows, prime)
    kernel, nullity = matrix.nullspace()
    direct = row(B, 2, prime)
    terminal = LABELS.index((B-1, 0, 0, S-1))
    direct[terminal] = (direct[terminal]+4) % prime
    best = None
    for j in range(nullity):
        pairing = sum(direct[i]*int(kernel[i, j]) for i in range(N)) % prime
        if not pairing:
            continue
        support = [(LABELS[i], int(kernel[i, j])) for i in range(N)
                   if kernel[i, j]]
        if best is None or len(support) < len(best["support"]):
            best = {"basis_column": j, "pairing": pairing,
                    "support": support}
    assert best is not None
    return {"prime": prime, "rank": N-nullity, "nullity": nullity,
            "best_support_size": len(best["support"]), **best}


if __name__ == "__main__":
    windows = ((12, 2), (16, 2), (24, 2), (36, 2), (48, 2), (72, 2),
               (24, 4), (36, 4), (48, 4), (72, 4),
               (36, 8), (48, 8), (72, 8), (72, 16), (72, 40))
    for window in windows:
        reports = [screen(*window, prime) for prime in (1_000_003, 1_000_033)]
        print(reports, flush=True)
        if all(report["rank"] == report["augmented_rank"]
               for report in reports):
            print({"first_two_prime_solvable_window": window}, flush=True)
            break
    print(full_diagnosis(1_000_003), flush=True)
