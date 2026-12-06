#!/usr/bin/env python3
"""Perfect matchings and DM packets of corrected-WI relative minors."""

from __future__ import annotations

import argparse
import importlib.util
import itertools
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


WI = load("check-corrected-wi-relative-blocks.py", "wi_matching_blocks")


def parity(permutation):
    inversions = sum(permutation[i] > permutation[j]
                     for i in range(len(permutation))
                     for j in range(i+1, len(permutation)))
    return -1 if inversions % 2 else 1


def perfect_matchings(matrix, prime):
    n = len(matrix)
    answer = []
    total = 0
    for permutation in itertools.permutations(range(n)):
        if not all(matrix[i][permutation[i]] for i in range(n)):
            continue
        sign = parity(permutation)
        product = sign
        for i in range(n):
            product = product*matrix[i][permutation[i]] % prime
        answer.append({"permutation": permutation, "sign": sign,
                       "signed_term": product})
        total = (total+product) % prime
    return answer, total


def strongly_connected_components(graph):
    index = 0
    stack = []
    on_stack = set()
    indices = {}
    low = {}
    result = []

    def visit(v):
        nonlocal index
        indices[v] = low[v] = index
        index += 1
        stack.append(v)
        on_stack.add(v)
        for w in graph[v]:
            if w not in indices:
                visit(w)
                low[v] = min(low[v], low[w])
            elif w in on_stack:
                low[v] = min(low[v], indices[w])
        if low[v] == indices[v]:
            component = []
            while True:
                w = stack.pop()
                on_stack.remove(w)
                component.append(w)
                if w == v:
                    break
            result.append(tuple(sorted(component)))

    for v in graph:
        if v not in indices:
            visit(v)
    return tuple(sorted(result, key=lambda c: (min(c), len(c))))


def dm_packets(matrix, matching):
    """SCC packets after orienting all edges relative to one matching."""
    n = len(matrix)
    inverse = {matching[row]: row for row in range(n)}
    graph = {row: set() for row in range(n)}
    for row in range(n):
        for column, value in enumerate(matrix[row]):
            if value:
                graph[row].add(inverse[column])
    components = strongly_connected_components(graph)
    return tuple({
        "rows": component,
        "columns": tuple(sorted(matching[row] for row in component)),
        "size": len(component),
    } for component in components)


def local_minor(matrix, packet, prime):
    rows, columns = packet["rows"], packet["columns"]
    if len(rows) == 1:
        return matrix[rows[0]][columns[0]] % prime
    local = nmod_mat([[matrix[i][j] for j in columns] for i in rows], prime)
    return int(local.det())


def audit(s, n, prime):
    report = WI.audit(s, n, prime, allow_pivot_fallback=True)
    matrix = report["relative_minor"]
    matchings, expansion = perfect_matchings(matrix, prime)
    assert matchings and expansion == report["det"]
    packets = dm_packets(matrix, matchings[0]["permutation"])
    packet_reports = []
    for packet in packets:
        packet = dict(packet)
        packet["row_labels"] = tuple(
            report["row_labels_triangle_then_half"][i]
            for i in packet["rows"])
        packet["source_labels"] = tuple(
            report["source_pivots_triangle_then_half"][j]
            for j in packet["columns"])
        packet["local_minor"] = local_minor(
            matrix, packet, prime)
        packet_reports.append(packet)
    answer = {
        "s": s, "n": n, "prime": prime,
        "coordinate_kind": report["row_coordinate_kind"],
        "row_labels": report["row_labels_triangle_then_half"],
        "source_labels": report["source_pivots_triangle_then_half"],
        "zero_graph": tuple(tuple(j for j, value in enumerate(row) if value)
                            for row in matrix),
        "matching_count": len(matchings),
        "matchings": tuple(matchings),
        "dm_packets": tuple(packet_reports),
        "dm_packet_sizes": tuple(sorted(packet["size"]
                                        for packet in packet_reports)),
        "det": report["det"],
    }
    if (s, n) == (4, 3):
        # The irreducible component has rows 0..3 and columns 1..4.
        # Interleave its columns as 1,3,2,4; then row supports are the
        # intervals [1,3],[1,4],[1,3],[3,4].
        rows = (0, 1, 2, 3)
        columns = (1, 3, 2, 4)
        ladder = [[matrix[i][j] for j in columns] for i in rows]
        a, b, c, _ = ladder[0]
        d, e, f, g = ladder[1]
        h, i, j, _ = ladder[2]
        _, _, k, ell = ladder[3]
        A3 = nmod_mat([ladder[r][:3] for r in range(3)], prime)
        A2 = nmod_mat([[a, b], [h, i]], prime)
        local = nmod_mat(ladder, prime)
        branch_three = ell*int(A3.det()) % prime
        branch_two = g*k*int(A2.det()) % prime
        assert (branch_three+branch_two) % prime == int(local.det())
        answer["central_ladder_4x4"] = {
            "row_support_intervals": ((1, 3), (1, 4), (1, 3), (3, 4)),
            "interleaved_columns": columns,
            "matrix": tuple(tuple(row) for row in ladder),
            "det": int(local.det()),
            "recurrence": "det(M)=ell*det(A3)+g*k*det(A2)",
            "branch_3x3": branch_three,
            "branch_2x2": branch_two,
            "observed_branch_3x3_vanishes": branch_three == 0,
        }
    return answer


def symbolic_ladder_identity():
    a, b, c, d, e, f, g, h, i, j, k, ell = sp.symbols(
        "a b c d e f g h i j k ell")
    matrix = sp.Matrix([[a, b, c, 0], [d, e, f, g],
                        [h, i, j, 0], [0, 0, k, ell]])
    A3 = matrix[:3, :3]
    A2 = sp.Matrix([[a, b], [h, i]])
    assert sp.expand(matrix.det()-ell*A3.det()-g*k*A2.det()) == 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--primes", nargs="+", type=int,
                        default=[1_000_003, 1_000_033])
    parser.add_argument("--max-s", type=int, default=4)
    args = parser.parse_args()
    symbolic_ladder_identity()
    stable = {}
    for prime in args.primes:
        for s in range(2, args.max_s+1):
            for n in range(1, s+1):
                report = audit(s, n, prime)
                key = (s, n)
                signature = (report["coordinate_kind"], report["zero_graph"],
                             report["matching_count"],
                             report["dm_packet_sizes"])
                assert key not in stable or stable[key] == signature
                stable[key] = signature
                print(report, flush=True)
    assert stable[(3, 3)][3] == (1, 1, 1, 2)
    assert stable[(4, 3)][3] == (1, 4)
    for prime in args.primes:
        ladder = audit(4, 3, prime)["central_ladder_4x4"]
        assert ladder["branch_3x3"] == 0
        assert ladder["branch_2x2"] != 0
    print("PASS: interleaved perfect matchings and DM packets are stable")
    print("ZERO-GRAPH WARNING: s=4,n=3 has a 4x4 irreducible DM packet")
    print("COEFFICIENT CANCELLATION: its 3x3 recurrence branch vanishes over "
          "both primes, leaving scalar*scalar*2x2")
