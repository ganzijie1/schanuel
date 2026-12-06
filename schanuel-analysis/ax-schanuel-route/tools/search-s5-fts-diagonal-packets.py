#!/usr/bin/env python3
"""Search the actual s=5 Ferrers mask for a rational D-packet FTS certificate."""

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


C = load("check-base-fts-dual-certificates.py", "s5_fts_packets")
S = 5
B, R, _TYPES, LABELS = C.data(S)


def q(value):
    return fmpq(value.numerator, value.denominator)


def target_vector():
    # Packets must equal R_(0,2)-alpha E + L, since the certificate has -L.
    alpha = (-1)**S*(S-1)
    answer = C.row(S, B, 2)
    terminal = LABELS.index((B-1, 0, 0, S-1))
    answer[terminal] -= alpha
    C.add(answer, C.row(S, B-1, 1))
    return answer


def ferrers_packets():
    answer = []
    # Complete binomial packets only.  Their q offsets a,...,a+n must lie in
    # 0,...,s; if the endpoint is current, d=s+c <= 2s+1.
    for n in range(2, S+1):
        for a in range(S-n+1):
            for c in range(3, S+2):
                if a+n == S and S+c > 2*S+1:
                    continue
                answer.append((n, a, c))
    return answer


def solve(columns, target):
    matrix = fmpq_mat(len(target), len(columns)+1)
    for j, (n, a, c) in enumerate(columns):
        for i, label in enumerate(LABELS):
            value = C.diagonal_packet_closed_value(S, label, a, c, n)
            if value:
                matrix[i, j] = q(value)
    for i, value in enumerate(target):
        if value:
            matrix[i, len(columns)] = q(value)
    reduced, rank_augmented = matrix.rref()
    coefficient_rank = fmpq_mat(
        [[matrix[i, j] for j in range(len(columns))]
         for i in range(matrix.nrows())]).rank()
    if rank_augmented != coefficient_rank:
        return None, coefficient_rank, rank_augmented
    solution = [fmpq(0) for _ in columns]
    for i in range(rank_augmented):
        pivot = next(j for j in range(matrix.ncols()) if reduced[i, j])
        if pivot < len(columns):
            solution[pivot] = reduced[i, len(columns)]
    return solution, coefficient_rank, rank_augmented


def quotient_residual(columns, vector):
    matrix = fmpq_mat(len(vector), len(columns))
    for j, (n, a, c) in enumerate(columns):
        for i, label in enumerate(LABELS):
            value = C.diagonal_packet_closed_value(S, label, a, c, n)
            if value:
                matrix[i, j] = q(value)
    reduced, rank = matrix.rref()
    pivot_columns = [next(j for j in range(matrix.ncols())
                          if reduced[i, j]) for i in range(rank)]
    transposed, row_rank = matrix.transpose().rref()
    pivot_rows = [next(j for j in range(matrix.nrows())
                       if transposed[i, j]) for i in range(row_rank)]
    basis = fmpq_mat([[matrix[i, j] for j in pivot_columns]
                      for i in range(matrix.nrows())])
    pivot = fmpq_mat([[matrix[i, j] for j in pivot_columns]
                      for i in pivot_rows])
    column = fmpq_mat([[q(value)] for value in vector])
    values = fmpq_mat([[column[i, 0]] for i in pivot_rows])
    return column-basis*(pivot.inv()*values)


def truncated_packet(n, a, c):
    answer = [Fraction(0)]*(B*R)
    terms = []
    from math import comb
    for j in range(n+1):
        q_offset = a+j
        deficit = q_offset+c
        if q_offset < S or (q_offset == S and deficit <= 2*S+1):
            if q_offset <= S:
                C.add(answer, C.row(S, B+q_offset, deficit),
                      Fraction(comb(n, j)))
                terms.append((q_offset, deficit, comb(n, j)))
    return answer, terms


if __name__ == "__main__":
    target = target_vector()
    packets = ferrers_packets()

    # First test the old packets plus every admissible order-four packet.
    preferred = [(2, 0, 3), (3, 1, 4)]
    preferred += [packet for packet in packets if packet[0] == 4]
    preferred = list(dict.fromkeys(preferred))
    solution, rank, augmented = solve(preferred, target)
    print({"test": "old_plus_order_four", "packets": preferred,
           "rank": rank, "augmented_rank": augmented,
           "solvable": solution is not None}, flush=True)

    # If necessary enlarge only to the complete Ferrers-contained D basis.
    used = preferred
    if solution is None:
        used = packets
        solution, rank, augmented = solve(used, target)
    report = {"test": "complete_ferrers_D_basis",
              "packet_count": len(used), "rank": rank,
              "augmented_rank": augmented,
              "solvable": solution is not None}
    if solution is not None:
        support = [(used[i], str(value)) for i, value in enumerate(solution)
                   if value]
        report["support"] = support
        # Exact substitution using direct packet rows.
        check = [Fraction(0)]*(B*R)
        for (n, a, c), value in zip(used, solution):
            if not value:
                continue
            scale = Fraction(int(value.numerator), int(value.denominator))
            C.add(check, C.diagonal_packet(S, a, c, n), scale)
        assert check == target
    print(report, flush=True)
    if solution is None:
        target_residual = quotient_residual(packets, target)
        target_support = [(LABELS[i], str(target_residual[i, 0]))
                          for i in range(B*R) if target_residual[i, 0]]
        broken, terms = truncated_packet(4, 2, 3)
        broken_residual = quotient_residual(packets, broken)
        broken_support = [(LABELS[i], str(broken_residual[i, 0]))
                          for i in range(B*R) if broken_residual[i, 0]]
        print({"D_quotient_target_support": target_support,
               "smallest_broken_packet": {"parameters": (4, 2, 3),
                                            "terms": terms,
                                            "residual_support": broken_support}},
              flush=True)
