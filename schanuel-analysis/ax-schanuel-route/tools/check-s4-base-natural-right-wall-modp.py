#!/usr/bin/env python3
"""Two-prime certificate for the actual s=4, level-zero right wall.

Only the base wall is built.  Rows other than the target are reduced in the
natural source order (source shift u, active-chart packet, then v,a,r).  The
target quotient is one-dimensional, so its surviving coordinate and scalar
are read directly without constructing a kernel basis or a giant minor.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent
S, B, R = 4, 29, 50
LOWER_COUNT = B*R
PRIMES = (1_000_003, 1_000_033)


def load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE/filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


SHELL = load("check-residual-kernel-shell-labels.py", "s4_base_shell")
PACKETS = load("check-active-transition-packets.py", "s4_base_packets")


def extract(matrix, rows, columns):
    return nmod_mat([[matrix[i, j] for j in columns] for i in rows],
                    matrix.modulus())


def signed(value, prime):
    value = int(value)
    return value if value <= prime//2 else value-prime


def natural_order(source_labels):
    packet_of = {(0, 0, 0): "anchor_0", (1, 0, 0): "anchor_1"}
    packet_order = ["anchor_0", "anchor_1"]
    for name, packet in PACKETS.packets(S):
        packet_order.append(name)
        for kind in packet:
            assert kind not in packet_of
            packet_of[kind] = name
    assert set(packet_of) == set(label[1:] for label in source_labels[:R])
    packet_index = {name: i for i, name in enumerate(packet_order)}
    columns = sorted(range(LOWER_COUNT), key=lambda j: (
        source_labels[j][0],
        packet_index[packet_of[source_labels[j][1:]]],
        source_labels[j][3], source_labels[j][1], source_labels[j][2]))
    return columns, packet_of


def audit(prime):
    raw, row_labels, source_labels = SHELL.page_data(S, 0, prime)
    columns, packet_of = natural_order(source_labels)
    boundary_labels = row_labels[LOWER_COUNT:]
    target_label = (B, 2, "old")
    target = boundary_labels.index(target_label)

    lower = extract(raw, list(range(LOWER_COUNT)), columns)
    lower_rank = lower.rank()
    without_rows = (list(range(LOWER_COUNT)) +
                    [LOWER_COUNT+i for i in range(len(boundary_labels))
                     if i != target])
    without = extract(raw, without_rows, columns)
    reduced, rank_without = without.rref()

    residual = [raw[LOWER_COUNT+target, j] for j in columns]
    for i in range(rank_without):
        pivot = next(j for j in range(LOWER_COUNT) if reduced[i, j])
        value = residual[pivot]
        if value:
            for j in range(LOWER_COUNT):
                residual[j] -= value*reduced[i, j]
    support = [j for j, value in enumerate(residual) if value]
    assert len(support) == 1
    position = support[0]
    source = source_labels[columns[position]]
    factor = signed(residual[position], prime)
    assert source == (B-1, 0, 0, S-1)
    assert packet_of[source[1:]] == "transition_3s"
    assert factor == 3

    return {
        "s": S, "level": 0, "prime": prime,
        "matrix_dimensions": [raw.nrows(), raw.ncols()],
        "lower_rank": lower_rank,
        "lower_nullity": LOWER_COUNT-lower_rank,
        "rank_without_target": rank_without,
        "rank_with_target": rank_without+1,
        "wall_schur_rank": rank_without+1-lower_rank,
        "wall_schur_rank_without_target": rank_without-lower_rank,
        "target": target_label,
        "quotient_support_size": 1,
        "surviving_source": source,
        "surviving_packet": packet_of[source[1:]],
        "pivot_factor_mod_prime": factor,
    }


if __name__ == "__main__":
    reports = [audit(prime) for prime in PRIMES]
    structural = [{k: v for k, v in report.items()
                   if k not in ("prime", "pivot_factor_mod_prime")}
                  for report in reports]
    assert structural[0] == structural[1]
    residues = [report["pivot_factor_mod_prime"] for report in reports]
    assert residues == [3, 3]
    # Since |3| < min(p1,p2)/2, the common small-integer/CRT reconstruction
    # is unambiguously 3.  In particular it is not the conjectured 6.
    for report in reports:
        print(report, flush=True)
    print({"crt_small_integer_reconstruction": 3,
           "factorial_candidate": 6,
           "factorial_candidate_holds": False}, flush=True)
    print("PASS: s=4 base target is a coloop; two-prime small CRT factor is +3, not +6")
