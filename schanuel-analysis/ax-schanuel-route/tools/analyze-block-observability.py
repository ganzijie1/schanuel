#!/usr/bin/env python3
"""Modular rank profiles for the radial/tangential moment model.

Columns are t^b exp((a.nu)t).  Rows are a radial divided derivative q
and a rectangular packet of tangent frequency moments.  This is only the
generic associated-graded finite model; it is not evidence for Schanuel.
"""

from itertools import product
from math import comb


P = 1_000_000_007


def rank_mod(rows, modulus=P):
    if not rows:
        return 0
    matrix = [list(map(lambda x: x % modulus, row)) for row in rows]
    nrows, ncols = len(matrix), len(matrix[0])
    rank = 0
    for col in range(ncols):
        pivot = next((i for i in range(rank, nrows) if matrix[i][col]), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        inv = pow(matrix[rank][col], modulus - 2, modulus)
        matrix[rank] = [(x * inv) % modulus for x in matrix[rank]]
        for i in range(nrows):
            if i == rank or matrix[i][col] == 0:
                continue
            factor = matrix[i][col]
            matrix[i] = [
                (x - factor * y) % modulus
                for x, y in zip(matrix[i], matrix[rank])
            ]
        rank += 1
        if rank == nrows:
            break
    return rank


def profile(m, u_degree, v_radius, tangent_degree, max_q, radial=None, tangents=None):
    frequencies = list(product(range(-v_radius, v_radius + 1), repeat=m))
    columns = [(b, nu) for b in range(u_degree + 1) for nu in frequencies]

    # Radix-separated a makes nu -> a.nu injective on the chosen box.
    radix = 2 * v_radius + 3
    radial = radial or [radix**i for i in range(m)]
    # Independent simple tangent forms. Together with radial they form a frame.
    if tangents is None:
        tangents = []
        for j in range(m - 1):
            form = [0] * m
            form[j] = 1
            form[-1] = -(j + 1)
            tangents.append(form)

    tangent_indices = list(
        product(range(tangent_degree + 1), repeat=max(0, m - 1))
    )
    rows = []
    ranks = []
    for q in range(max_q):
        for kappa in tangent_indices:
            row = []
            for b, nu in columns:
                if q < b:
                    row.append(0)
                    continue
                lam = sum(x * y for x, y in zip(radial, nu)) % P
                value = comb(q, b) * pow(lam, q - b, P)
                for form, power in zip(tangents, kappa):
                    tangent_value = sum(x * y for x, y in zip(form, nu)) % P
                    value = value * pow(tangent_value, power, P) % P
                row.append(value)
            rows.append(row)
        ranks.append(rank_mod(rows))
    return len(columns), len(tangent_indices), ranks


def main():
    cases = [
        (2, 1, 1, 1, 12),
        (2, 2, 1, 2, 14),
        (2, 2, 2, 4, 24),
        (3, 1, 1, 1, 20),
        (3, 2, 1, 2, 20),
    ]
    for case in cases:
        source, block, ranks = profile(*case)
        increments = [ranks[0]] + [b - a for a, b in zip(ranks, ranks[1:])]
        saturation = next((i + 1 for i, rank in enumerate(ranks) if rank == source), None)
        print(
            f"m={case[0]} U={case[1]} V={case[2]} K={case[3]} "
            f"source={source} tangent_block={block} saturation_q={saturation}"
        )
        print("  increments:", increments)

    print("m=2 frame sweep, U=1 V=1 K=2, expected full q=6")
    frames = [
        ([1, 4], [[1, 0]]),
        ([1, 4], [[0, 1]]),
        ([1, 4], [[1, 1]]),
        ([2, 5], [[1, 3]]),
        ([3, 7], [[2, -1]]),
    ]
    for radial, tangents in frames:
        source, block, ranks = profile(2, 1, 1, 2, 8, radial, tangents)
        saturation = next((i + 1 for i, rank in enumerate(ranks) if rank == source), None)
        determinant = radial[0] * tangents[0][1] - radial[1] * tangents[0][0]
        print(
            f"  a={radial} v={tangents[0]} det={determinant} "
            f"source={source} block={block} saturation_q={saturation} ranks={ranks}"
        )


if __name__ == "__main__":
    main()
