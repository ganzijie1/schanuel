#!/usr/bin/env python3
"""Audit the fixed-j unit shear and two-Stirling parity formula of Note 1293."""

from math import comb, factorial


def stirling2(maximum):
    table = [[0] * (maximum + 1) for _ in range(maximum + 1)]
    table[0][0] = 1
    for n in range(1, maximum + 1):
        for k in range(1, n + 1):
            table[n][k] = table[n - 1][k - 1] + k * table[n - 1][k]
    return table


def T(table, p, u):
    if p < 0 or u < 0 or u > p:
        return 0
    return factorial(u) * table[p][u]


def term(table, q, p, s, u, v):
    if min(p, s) < 0 or p + s != q:
        return 0
    return (factorial(q) * T(table, p, u) * T(table, s, v)
            // (factorial(p) * factorial(s)))


def shifted_term(table, q, p, s, u, v):
    if min(p, s) < 0:
        return 0
    return (factorial(q) * T(table, p, u) * T(table, s, v)
            // (factorial(p) * factorial(s)))


def raw_entry(table, L, q, D, j, u, v, sign):
    answer = 0
    # Original orientation e=-j.
    for h in range(j + 1):
        numerator = D - L - j - h
        if numerator % 2 == 0:
            s = numerator // 2
            answer += comb(j, h) * shifted_term(
                table, q, q - h - s, s, u, v)
        # Reflected orientation e=+j, with u and v exchanged.
        numerator = D - L + j - h
        if numerator % 2 == 0:
            s = numerator // 2
            answer += sign * comb(j, h) * shifted_term(
                table, q, q - h - s, s, v, u)
    return answer


def normalized_entry(table, L, q, D, j, u, v, sign):
    numerator = D - L - j
    if numerator % 2:
        return 0
    k = numerator // 2
    return (term(table, q, q - k, k, u, v)
            + sign * term(table, q, q - k - j, k + j, v, u))


def audit(maximum=18):
    table = stirling2(maximum)
    checks = 0
    for L in range(2, 8):
        for j in (1, 2):
            for u in range(5):
                for v in range(5):
                    for sign in (-1, 1):
                        for q in range(maximum + 1):
                            for D in range(0, 2 * L + 9):
                                convolved = 0
                                for h in range(j + 1):
                                    if q >= h:
                                        convolved += (
                                            comb(j, h) * factorial(q)
                                            // factorial(q - h)
                                            * normalized_entry(
                                                table, L, q - h, D - h,
                                                j, u, v, sign))
                                assert raw_entry(
                                    table, L, q, D, j, u, v, sign
                                ) == convolved
                                checks += 1
    return checks


if __name__ == "__main__":
    count = audit()
    print(f"PASS: {count} fixed-j parity/shear identities")
