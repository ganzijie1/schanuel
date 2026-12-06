#!/usr/bin/env python3
"""Two-prime natural-pivot audit of the actual page-three right wall.

The lower pivot is selected after ordering source columns first by source
shift ``u`` and then by the intrinsic active-chart packet filtration.  This
keeps the finite Toeplitz filtration visible.  No determinant of the full
Schur matrix is formed: target rows are reduced against the target-deleted
wall space and the surviving pivot is reported in both characteristics.
"""

from __future__ import annotations

import importlib.util
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from math import comb, factorial
from pathlib import Path

from flint import fmpq, fmpq_mat, nmod_mat


HERE = Path(__file__).resolve().parent
S = 3
B = S*S + 3*S + 1
R = 2*(S+1)**2
D = 2*S + 1
LOWER_COUNT = B*R
PRIMES = (1_000_003, 1_000_033)


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE/filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


SHELL = load("check-residual-kernel-shell-labels.py", "s3_wall_shell")
PACKETS = load("check-active-transition-packets.py", "s3_wall_packets")


def extract(matrix, rows, columns):
    return nmod_mat([[matrix[i, j] for j in columns] for i in rows],
                    matrix.modulus())


def pivots(matrix):
    reduced, rank = matrix.rref()
    return [next(j for j in range(matrix.ncols()) if reduced[i, j])
            for i in range(rank)]


def packet_map(types):
    result = {(0, 0, 0): "anchor_0", (1, 0, 0): "anchor_1"}
    packet_order = ["anchor_0", "anchor_1"]
    for name, packet in PACKETS.packets(S):
        packet_order.append(name)
        for kind in packet:
            assert kind not in result
            result[kind] = name
    assert set(result) == set(types)
    return result, packet_order


def normalized_wall(raw, level, prime):
    boundary_rows = raw.nrows()-LOWER_COUNT
    wall = extract(raw, list(range(LOWER_COUNT, raw.nrows())),
                   list(range(raw.ncols())))
    q = nmod_mat(B, B, prime)
    for u in range(B):
        for h in range(min(level, B-1-u)+1):
            q[u+h, u] = SHELL.BOUNDARY.source_stirling_multiplier(
                u, h, prime)
    inverse = q.inv()
    answer = nmod_mat(boundary_rows, B*R, prime)
    for kind in range(R):
        block = nmod_mat(boundary_rows, B, prime)
        for i in range(boundary_rows):
            for u in range(B):
                block[i, u] = wall[i, u*R+kind]
        block = block*inverse
        for i in range(boundary_rows):
            for u in range(B):
                answer[i, u*R+kind] = block[i, u]
    return answer


def signed(value, prime):
    value = int(value)
    return value if value <= prime//2 else value-prime


def reduce_target(schur, target):
    columns = list(range(schur.ncols()))
    without_rows = [i for i in range(schur.nrows()) if i != target]
    without = extract(schur, without_rows, columns)
    reduced, rank_without = without.rref()
    pivot_columns = [next(j for j in columns if reduced[i, j])
                     for i in range(rank_without)]
    residual = [schur[target, j] for j in columns]
    for i, pivot in enumerate(pivot_columns):
        value = residual[pivot]
        if value:
            for j in columns:
                residual[j] -= value*reduced[i, j]
    support = [j for j, value in enumerate(residual) if value]
    assert support
    return rank_without, pivot_columns, residual, support


def block_profile(matrix, free_labels, packet_of, packet_order):
    by_v = defaultdict(list)
    by_packet = defaultdict(list)
    for j, (_u, a, r, v) in enumerate(free_labels):
        by_v[v].append(j)
        by_packet[packet_of[(a, r, v)]].append(j)

    def rank_on(columns):
        if not columns:
            return 0
        return extract(matrix, list(range(matrix.nrows())), columns).rank()

    cumulative = []
    v_profile = []
    for v in sorted(by_v):
        cumulative += by_v[v]
        v_profile.append({"v": v, "columns": len(by_v[v]),
                          "block_rank": rank_on(by_v[v]),
                          "cumulative_rank": rank_on(cumulative)})
    cumulative = []
    packet_profile = []
    for name in packet_order:
        columns = by_packet[name]
        cumulative += columns
        packet_profile.append({"packet": name, "columns": len(columns),
                               "block_rank": rank_on(columns),
                               "cumulative_rank": rank_on(cumulative)})
    return v_profile, packet_profile


def audit_prime(prime):
    raw0, row_labels, source_labels = SHELL.page_data(S, 0, prime)
    boundary_labels = row_labels[LOWER_COUNT:]
    types = [label[1:] for label in source_labels[:R]]
    packet_of, packet_order = packet_map(types)
    packet_index = {name: i for i, name in enumerate(packet_order)}

    # u-primary order is the finite Toeplitz filtration.  The second key is
    # the intrinsic packet filtration, and the last key fixes ties exactly.
    column_order = sorted(range(B*R), key=lambda j: (
        source_labels[j][0], packet_index[packet_of[source_labels[j][1:]]],
        source_labels[j][3], source_labels[j][1], source_labels[j][2]))
    lower = extract(raw0, list(range(LOWER_COUNT)), column_order)
    local_pivots = pivots(lower)
    J = [column_order[j] for j in local_pivots]
    J_set = set(J)
    U = [j for j in column_order if j not in J_set]
    pivot_block = extract(raw0, list(range(LOWER_COUNT)), J)
    I = pivots(pivot_block.transpose())
    A = extract(raw0, I, J)
    assert A.nrows() == A.ncols() == len(J)
    correction = -(A.inv()*extract(raw0, I, U))

    Y = nmod_mat(B*R, len(U), prime)
    for j, source in enumerate(U):
        Y[source, j] = 1
    for i, source in enumerate(J):
        for j in range(len(U)):
            Y[source, j] = correction[i, j]
    assert extract(raw0, list(range(LOWER_COUNT)), list(range(B*R)))*Y == \
        nmod_mat(LOWER_COUNT, len(U), prime)

    free_labels = [source_labels[j] for j in U]
    levels = []
    for level in range(S):
        raw = raw0 if level == 0 else SHELL.page_data(S, level, prime)[0]
        wall = normalized_wall(raw, level, prime)
        schur = wall*Y
        target_label = (B+level, 2, "old")
        target = boundary_labels.index(target_label)
        rank = schur.rank()
        rank_without, deleted_pivots, residual, support = reduce_target(
            schur, target)
        assert rank == rank_without+1
        pivot = support[0]

        v_profile, packet_profile = block_profile(
            schur, free_labels, packet_of, packet_order)
        residual_v = Counter(free_labels[j][3] for j in support)
        residual_packet = Counter(packet_of[free_labels[j][1:]]
                                  for j in support)
        residual_u = Counter(free_labels[j][0] for j in support)
        levels.append({
            "level": level,
            "target": target_label,
            "schur_dimensions": [schur.nrows(), schur.ncols()],
            "rank": rank,
            "rank_without_target": rank_without,
            "rank_drop": rank-rank_without,
            "target_reduced_pivot_column": free_labels[pivot],
            "target_reduced_pivot_factor": signed(residual[pivot], prime),
            "target_reduced_support_size": len(support),
            "target_reduced_support_by_v": dict(sorted(residual_v.items())),
            "target_reduced_support_by_packet": {
                name: residual_packet[name] for name in packet_order
                if residual_packet[name]},
            "target_reduced_support_by_u": dict(sorted(residual_u.items())),
            "schur_v_profile": v_profile,
            "schur_packet_profile": packet_profile,
            "deleted_wall_pivot_count": len(deleted_pivots),
        })
    return {
        "s": S, "prime": prime,
        "lower_dimensions": [LOWER_COUNT, B*R],
        "lower_rank": len(J), "lower_nullity": len(U),
        "natural_pivot_first": [source_labels[j] for j in J[:8]],
        "natural_pivot_last": [source_labels[j] for j in J[-8:]],
        "natural_free_first": free_labels[:8],
        "free_columns_by_v": dict(sorted(Counter(x[3] for x in free_labels).items())),
        "free_columns_by_packet": {
            name: sum(packet_of[x[1:]] == name for x in free_labels)
            for name in packet_order},
        "levels": levels,
    }


def stable_projection(report):
    """Data which must be independent of the chosen good prime."""
    return {
        "lower_rank": report["lower_rank"],
        "lower_nullity": report["lower_nullity"],
        "natural_pivot_first": report["natural_pivot_first"],
        "natural_pivot_last": report["natural_pivot_last"],
        "natural_free_first": report["natural_free_first"],
        "free_columns_by_v": report["free_columns_by_v"],
        "free_columns_by_packet": report["free_columns_by_packet"],
        "levels": [{k: v for k, v in level.items()
                    if k != "target_reduced_pivot_factor"}
                   for level in report["levels"]],
    }


@lru_cache(None)
def exact_coefficient(kind, deficit, t_degree):
    a, r, v = kind
    answer = Fraction(0)
    for alpha in range(r+1):
        for ell in range(v, t_degree+1):
            beta = t_degree-r-alpha-ell
            if beta < 0 or deficit != a+r+alpha+beta+2*ell:
                continue
            if a == 0 and beta:
                continue
            negative = (1 if beta == 0 else
                        (-1)**beta*comb(a+beta-1, beta))
            answer += Fraction(comb(r, alpha)*2**(r-alpha)*negative
                               *factorial(v)*SHELL.BOUNDARY.stirling2(ell, v),
                               factorial(ell))
    return answer


@lru_cache(None)
def exact_source_multiplier(u, h):
    if u == 0:
        return Fraction(int(h == 0))
    return Fraction(factorial(u)*SHELL.BOUNDARY.stirling2(u+h, u),
                    factorial(u+h))


def fq(value):
    return fmpq(value.numerator, value.denominator)


def exact_page_zero():
    modular, row_labels, source_labels = SHELL.page_data(S, 0, PRIMES[0])
    rows = []
    for qq, d, _layer in row_labels:
        values = [fmpq(0) for _ in source_labels]
        for u in range(max(0, qq-B+1), min(B-1, qq)+1):
            k = qq-u
            for j, kind in enumerate(label[1:] for label in source_labels[:R]):
                values[u*R+j] = fq(exact_coefficient(kind, d, k))
        rows.append(values)
    return fmpq_mat(rows), row_labels, source_labels


def exact_extract(matrix, rows, columns):
    return fmpq_mat([[matrix[i, j] for j in columns] for i in rows])


def exact_level_zero_block():
    """Reconstruct only the one-dimensional natural level-zero quotient."""
    raw, row_labels, source_labels = exact_page_zero()
    types = [label[1:] for label in source_labels[:R]]
    packet_of, packet_order = packet_map(types)
    packet_index = {name: i for i, name in enumerate(packet_order)}
    column_order = sorted(range(B*R), key=lambda j: (
        source_labels[j][0], packet_index[packet_of[source_labels[j][1:]]],
        source_labels[j][3], source_labels[j][1], source_labels[j][2]))
    modular, _, _ = SHELL.page_data(S, 0, PRIMES[0])
    lower_modular = extract(modular, list(range(LOWER_COUNT)), column_order)
    J = [column_order[j] for j in pivots(lower_modular)]
    U = [j for j in column_order if j not in set(J)]
    pivot_modular = extract(modular, list(range(LOWER_COUNT)), J)
    I = pivots(pivot_modular.transpose())
    lower = exact_extract(raw, list(range(LOWER_COUNT)), list(range(B*R)))
    A = exact_extract(lower, I, J)
    correction = -(A.inv()*exact_extract(lower, I, U))
    Y = fmpq_mat(B*R, len(U))
    for j, source in enumerate(U):
        Y[source, j] = 1
    for i, source in enumerate(J):
        for j in range(len(U)):
            Y[source, j] = correction[i, j]
    assert lower*Y == fmpq_mat(LOWER_COUNT, len(U))

    schur = exact_extract(raw, list(range(LOWER_COUNT, raw.nrows())),
                          list(range(B*R)))*Y
    boundary_labels = row_labels[LOWER_COUNT:]
    target = boundary_labels.index((B, 2, "old"))
    without = exact_extract(
        schur, [i for i in range(schur.nrows()) if i != target],
        list(range(schur.ncols())))
    reduced, rank_without = without.rref()
    residual = [schur[target, j] for j in range(schur.ncols())]
    for i in range(rank_without):
        pivot = next(j for j in range(schur.ncols()) if reduced[i, j])
        value = residual[pivot]
        if value:
            for j in range(schur.ncols()):
                residual[j] -= value*reduced[i, j]
    support = [j for j, value in enumerate(residual) if value]
    assert len(support) == 1
    return {
        "level": 0,
        "rank": schur.rank(),
        "rank_without_target": rank_without,
        "quotient_dimension": 1,
        "surviving_source": source_labels[U[support[0]]],
        "exact_pivot_factor": str(residual[support[0]]),
    }


if __name__ == "__main__":
    reports = [audit_prime(prime) for prime in PRIMES]
    assert stable_projection(reports[0]) == stable_projection(reports[1])
    for report in reports:
        print(report, flush=True)
    print({"exact_minimal_natural_block": exact_level_zero_block()},
          flush=True)
    print("PASS: s=3 natural packet-filtered right wall is stable over two primes")
