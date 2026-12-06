#!/usr/bin/env python3
"""Explore the block graph between fixed (beta,x) Pascal chains."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ladder", HERE / "check-primitive-wedge-unit-pivot-ladder.py")
assert SPEC is not None and SPEC.loader is not None
LADDER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(LADDER)


def strongly_connected(nodes, edges):
    index = 0
    stack = []
    on_stack = set()
    indices = {}
    low = {}
    answer = []

    def visit(v):
        nonlocal index
        indices[v] = low[v] = index
        index += 1
        stack.append(v)
        on_stack.add(v)
        for w in edges.get(v, ()):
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
            answer.append(sorted(component))

    for node in nodes:
        if node not in indices:
            visit(node)
    return answer


def audit(s):
    matrix, rows, columns = LADDER.primitive_data(s)
    m = s - 3
    nodes = {(beta, x) for beta in range(2)
             for x in range(m + 1)}
    row_chain = {}
    for column in columns:
        row, _sign = LADDER.expected_pivot(m, column)
        chain = column[1], column[3]
        previous = row_chain.setdefault(row, chain)
        assert previous == chain
    edges = {node: set() for node in nodes}
    for i, row in enumerate(rows):
        source = row_chain[row]
        for j, column in enumerate(columns):
            if int(matrix[i, j]) != 0:
                edges[source].add((column[1], column[3]))
    components = strongly_connected(nodes, edges)
    return {"s": s, "chains": len(nodes),
            "scc_sizes": sorted((len(c) for c in components), reverse=True),
            "components": components,
            "edges": {str(k): sorted(v) for k, v in edges.items()}}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[5, 6])
    args = parser.parse_args()
    for order in args.s:
        print(audit(order), flush=True)
