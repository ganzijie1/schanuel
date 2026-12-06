#!/usr/bin/env python3
"""Explore reverse nested alternation of the Note 1929 ensemble at N=1."""

import itertools
import math


def determinant(matrix):
    n = len(matrix)
    total = 0.0
    for permutation in itertools.permutations(range(n)):
        inversions = sum(permutation[i] > permutation[j]
                         for i in range(n) for j in range(i + 1, n))
        term = -1.0 if inversions % 2 else 1.0
        for i in range(n):
            term *= matrix[i][permutation[i]]
        total += term
    return total


def rising(x, count):
    out = 1.0
    for j in range(count):
        out *= x + j
    return out


def audit():
    n_scale = 1
    h, g, length, s = 2, 4, 59, 7
    row_values = [[sum(math.comb(h, ell) * rising(r + length, k + ell)
                       for ell in range(h + 1))
                   for r in range(1, length + 1)] for k in range(g)]
    # A central normalization avoids both underflow at the first nodes and
    # overflow at the final nodes; it is common to every selected node.
    top_factorial = math.factorial((length + s) // 2)
    weights = [math.factorial(r + s) / (r + length) / top_factorial
               for r in range(1, length + 1)]

    current = {}
    for nodes in itertools.combinations(range(1, length + 1), g):
        matrix = [[row_values[k][r - 1] for r in nodes] for k in range(g)]
        row_det = determinant(matrix)
        vandermonde = math.prod(nodes[j] - nodes[i]
                                for i in range(g) for j in range(i + 1, g))
        value = row_det * vandermonde
        for r in nodes:
            value *= weights[r - 1]
        current[nodes] = value

    original = current
    legal_ratios = []
    legal_witness = None
    legal_minimum = float("inf")
    for nodes, value in original.items():
        for i in range(g):
            if nodes[i] >= length or (i + 1 < g and nodes[i] + 1 >= nodes[i + 1]):
                continue
            moved = nodes[:i] + (nodes[i] + 1,) + nodes[i + 1:]
            ratio = original[moved] / value
            if ratio < legal_minimum:
                legal_minimum = ratio
                legal_witness = (nodes, i, moved)
            legal_ratios.append(ratio)
    print({
        "all_legal_move_min_ratio": legal_minimum,
        "all_legal_move_witness": legal_witness,
        "all_legal_moves_increase": legal_minimum > 1,
    })

    reports = []
    for prefix_length in range(g - 1, -1, -1):
        fibers = {}
        for nodes, value in current.items():
            prefix = nodes[:prefix_length]
            fibers.setdefault(prefix, []).append((nodes[prefix_length], value))
        adjacent_ratios = []
        for values in fibers.values():
            values.sort()
            for (_, left), (_, right) in zip(values, values[1:]):
                adjacent_ratios.append(right / left)
        grouped = {}
        absolute = {}
        upper = length - (g - (prefix_length + 1))
        for nodes, value in current.items():
            prefix = nodes[:prefix_length]
            r = nodes[prefix_length]
            grouped[prefix] = grouped.get(prefix, 0.0) + (-1.0) ** r * value
            absolute[prefix] = absolute.get(prefix, 0.0) + abs(value)
        normalized = {prefix: (-1.0) ** upper * value
                      for prefix, value in grouped.items()}
        positives = sum(value > 0 for value in normalized.values())
        min_margin = min(value / absolute[prefix]
                         for prefix, value in normalized.items())
        reports.append((prefix_length, len(normalized), positives, min_margin,
                        min(adjacent_ratios) if adjacent_ratios else float("inf")))
        current = normalized

    for report in reports:
        print({
            "prefix_length": report[0],
            "states": report[1],
            "positive_states": report[2],
            "min_signed_over_absolute": report[3],
            "min_adjacent_ratio_before_sum": report[4],
        })


if __name__ == "__main__":
    audit()
