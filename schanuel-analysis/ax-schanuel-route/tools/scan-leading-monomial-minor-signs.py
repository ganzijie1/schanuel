#!/usr/bin/env python3
"""Sample exact maximal-minor signs of the Note 1917 monomial matrix."""

import argparse
import random
from math import comb, factorial

from flint import fmpz_mat


def derangements(limit):
    values = [0] * (limit + 1)
    values[0] = 1
    if limit:
        values[1] = 0
    for index in range(2, limit + 1):
        values[index] = (index - 1) * (values[index - 1] + values[index - 2])
    return values


def matrix(scale):
    n, g, h = 48 * scale, 4 * scale, 2 * scale
    length, c_parameter = 59 * scale, 63 * scale
    p_count = n - g
    limit = length + c_parameter + h + 2
    facts = [factorial(index) for index in range(limit)]
    ders = derangements(limit)

    def f_moment(index):
        return sum(comb(h, ell) * facts[index + ell] for ell in range(h + 1))

    def g_moment(index):
        return sum(comb(h, ell) * ders[index + ell] for ell in range(h + 1))

    rows = []
    for exponent in range(p_count):
        shift = c_parameter - 1 - exponent
        rows.append([(-1) ** (r + shift) * g_moment(r + shift)
                     for r in range(length + 1)])
    for exponent in range(g):
        shift = c_parameter - 2 - exponent
        rows.append([0] + [(-1) ** (r + shift) * f_moment(r + shift)
                           for r in range(1, length + 1)])
    return n, length, rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--samples", type=int, default=40)
    parser.add_argument("--seed", type=int, default=1917)
    args = parser.parse_args()
    n, length, rows = matrix(1)
    rng = random.Random(args.seed)
    subsets = [tuple(range(start, start + n)) for start in range(length + 2 - n)]
    subsets += [tuple(sorted(rng.sample(range(length + 1), n)))
                for _ in range(args.samples)]
    signs = []
    for columns in subsets:
        determinant = fmpz_mat([[row[column] for column in columns]
                                for row in rows]).det()
        signs.append((columns, (determinant > 0) - (determinant < 0)))
    counts = {sign: sum(value == sign for _, value in signs) for sign in (-1, 0, 1)}
    print({"n": n, "columns": length + 1, "counts": counts})
    for columns, sign in signs:
        if sign != signs[0][1]:
            print({"first_opposite": columns, "sign": sign,
                   "baseline": signs[0][1]})
            break


if __name__ == "__main__":
    main()
