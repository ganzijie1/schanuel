#!/usr/bin/env python3
"""Measure one-shell unisolvence of missing-edge collision fibres."""

from __future__ import annotations

import argparse
import math
from collections import Counter, defaultdict

from flint import nmod_mat


def collision_groups(degree: int):
    groups = defaultdict(list)
    for i in range(1, degree + 1):
        for j in range(degree + 1):
            for c in range(2 * degree + 1):
                for d in range(2 * degree + 1):
                    p = degree + 2 * c + i - j
                    q = degree + 2 * d - i + j
                    groups[(p, q)].append((i, j, c, d))
    return groups


def phi_powers(maximum_c: int, order: int, prime: int):
    phi = [pow(math.factorial(index + 1), -1, prime) for index in range(order + 1)]
    powers = [[0] * (order + 1) for _ in range(maximum_c + 1)]
    powers[0][0] = 1
    for exponent in range(1, maximum_c + 1):
        previous = powers[exponent - 1]
        current = powers[exponent]
        for left in range(order + 1):
            if not previous[left]:
                continue
            for right in range(order - left + 1):
                current[left + right] = (
                    current[left + right] + previous[left] * phi[right]
                ) % prime
    return powers


def shell_matrix(points, radial_increment: int, powers, prime: int):
    matrix = nmod_mat(2 * radial_increment + 1, len(points), prime)
    for column, (i, j, c, d) in enumerate(points):
        amplitude = i + j
        for row, angular_increment in enumerate(
            range(-radial_increment, radial_increment + 1)
        ):
            delta_p = radial_increment + angular_increment
            delta_q = radial_increment - angular_increment
            value = 0
            for h in range(amplitude + 1):
                if delta_p < h or delta_q < h:
                    continue
                if (delta_p - h) % 2 or (delta_q - h) % 2:
                    continue
                alpha = (delta_p - h) // 2
                beta = (delta_q - h) // 2
                value += (
                    powers[c][alpha]
                    * powers[d][beta]
                    * math.comb(amplitude, h)
                )
            matrix[row, column] = value % prime
    return matrix


def profile(degree: int, prime: int):
    groups = collision_groups(degree)
    largest = max(len(points) for points in groups.values())
    # A shell has 2n+1 rows, so no fibre needs testing below this bound.
    maximum_order = largest + 2 * degree
    powers = phi_powers(2 * degree, maximum_order, prime)
    minima = []
    failures = []
    for label, points in groups.items():
        first = (len(points) - 1 + 1) // 2
        found = None
        for order in range(first, maximum_order + 1):
            matrix = shell_matrix(points, order, powers, prime)
            if matrix.rank() == len(points):
                found = order
                break
        if found is None:
            failures.append((label, len(points)))
        else:
            minima.append((found, label, len(points)))
    histogram = Counter(order for order, _label, _size in minima)
    worst = max(minima) if minima else None
    return {
        "degree": degree,
        "prime": prime,
        "groups": len(groups),
        "largest_fibre": largest,
        "maximum_minimal_shell": worst[0] if worst else None,
        "worst_label": worst[1] if worst else None,
        "worst_size": worst[2] if worst else None,
        "histogram": dict(sorted(histogram.items())),
        "failures": failures,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3, 4])
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    for degree in args.degrees:
        print(profile(degree, args.prime), flush=True)


if __name__ == "__main__":
    main()
