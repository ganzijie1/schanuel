#!/usr/bin/env python3
"""Test greedy disjoint local bases and their assembled global minor."""

from __future__ import annotations

import argparse
import math
from collections import Counter, defaultdict

from flint import nmod_mat


def cutoff(degree: int) -> int:
    return (8 * degree * degree + 11 * degree + 4) // 4


def phi_powers(maximum_c: int, order: int, prime: int):
    phi = [pow(math.factorial(index + 1), -1, prime) for index in range(order + 1)]
    powers = [[0] * (order + 1) for _ in range(maximum_c + 1)]
    powers[0][0] = 1
    for exponent in range(1, maximum_c + 1):
        for left, value in enumerate(powers[exponent - 1]):
            if not value:
                continue
            for right in range(order - left + 1):
                powers[exponent][left + right] = (
                    powers[exponent][left + right] + value * phi[right]
                ) % prime
    return powers


def columns_by_collision_fibre(degree: int):
    groups = defaultdict(list)
    for c in range(2 * degree + 1):
        for d in range(2 * degree + 1):
            for i in range(1, degree + 1):
                for j in range(degree + 1):
                    difference = i - j
                    p = degree + 2 * c + difference
                    q = degree + 2 * d - difference
                    groups[(p, q)].append((i, j, c, d))
    return groups


def coefficient(column, row, degree: int, powers, prime: int) -> int:
    i, j, c, d = column
    radial, a_exponent = row
    difference = i - j
    amplitude = i + j
    base_a = degree + 2 * c + difference
    base_b = degree + 2 * d - difference
    b_exponent = 2 * (degree + radial) - a_exponent
    value = 0
    for h in range(amplitude + 1):
        delta_a = a_exponent - base_a - h
        delta_b = b_exponent - base_b - h
        if delta_a < 0 or delta_b < 0 or delta_a % 2 or delta_b % 2:
            continue
        value += (
            powers[c][delta_a // 2]
            * powers[d][delta_b // 2]
            * math.comb(amplitude, h)
        )
    return value % prime


def pivot_columns(matrix):
    reduced, rank = matrix.rref()
    pivots = []
    for row in range(rank):
        pivots.append(
            next(column for column in range(reduced.ncols()) if reduced[row, column])
        )
    return pivots


def local_matrix(columns, rows, degree: int, powers, prime: int):
    # Transposing makes pivot columns correspond to independent global rows.
    return nmod_mat(
        [
            [coefficient(column, row, degree, powers, prime) for row in rows]
            for column in columns
        ],
        prime,
    )


def greedy_allocation(degree: int, prime: int):
    order = cutoff(degree)
    powers = phi_powers(2 * degree, order, prime)
    rows = [
        (radial, a_exponent)
        for radial in range(order)
        for a_exponent in range(2 * (degree + radial) + 1)
    ]
    groups = columns_by_collision_fibre(degree)

    def group_key(item):
        (p, q), columns = item
        layer = (p + q - 2 * degree) // 2
        angular = (p - q) // 2
        return layer, -len(columns), abs(angular), angular

    used = set()
    selected = []
    layer_summary = defaultdict(lambda: [0, -1])
    failure = None
    for (p, q), columns in sorted(groups.items(), key=group_key):
        available = [row for row in rows if row not in used]
        pivots = pivot_columns(local_matrix(columns, available, degree, powers, prime))
        if len(pivots) != len(columns):
            failure = {
                "base": (p, q),
                "layer": (p + q - 2 * degree) // 2,
                "fibre_size": len(columns),
                "local_rank": len(pivots),
            }
            break
        chosen = [available[index] for index in pivots]
        used.update(chosen)
        selected.extend(chosen)
        layer = (p + q - 2 * degree) // 2
        layer_summary[layer][0] += len(chosen)
        layer_summary[layer][1] = max(layer_summary[layer][1], *(row[0] for row in chosen))

    return {
        "degree": degree,
        "cutoff": order,
        "powers": powers,
        "groups": groups,
        "selected": selected,
        "failure": failure,
        "layer_summary": dict(sorted(layer_summary.items())),
    }


def assembled_rank(data, prime: int):
    degree = data["degree"]
    columns = [
        column
        for _base, fibre in sorted(data["groups"].items())
        for column in fibre
    ]
    selected = data["selected"]
    if len(selected) != len(columns):
        return None
    matrix = nmod_mat(
        [
            [coefficient(column, row, degree, data["powers"], prime) for column in columns]
            for row in selected
        ],
        prime,
    )
    return matrix.rank()


def report(degree: int, prime: int, verify_global: bool):
    data = greedy_allocation(degree, prime)
    expected = degree * (degree + 1) * (2 * degree + 1) ** 2
    if data["failure"]:
        print(f"L={degree} FAIL {data['failure']}", flush=True)
        return
    maximum_radial = max(row[0] for row in data["selected"])
    histogram = Counter(row[0] for row in data["selected"])
    print(
        f"L={degree} LOCAL_SUCCESS rows={len(data['selected'])}/{expected} "
        f"max_q={maximum_radial} target={2 * degree * (degree + 1)} "
        f"Q={data['cutoff']}",
        flush=True,
    )
    print(
        "  layer_max="
        + ",".join(
            f"{layer}:{maximum}"
            for layer, (_count, maximum) in data["layer_summary"].items()
        ),
        flush=True,
    )
    print(
        "  radial_tail="
        + ",".join(
            f"{radial}:{histogram[radial]}"
            for radial in range(maximum_radial - min(5, maximum_radial), maximum_radial + 1)
        ),
        flush=True,
    )
    if verify_global:
        rank = assembled_rank(data, prime)
        print(
            f"  GLOBAL rank={rank}/{expected} full={rank == expected}",
            flush=True,
        )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3, 4])
    parser.add_argument("--prime", type=int, default=1_000_003)
    parser.add_argument("--global-rank", action="store_true")
    args = parser.parse_args()
    for degree in args.degrees:
        report(degree, args.prime, args.global_rank)


if __name__ == "__main__":
    main()
