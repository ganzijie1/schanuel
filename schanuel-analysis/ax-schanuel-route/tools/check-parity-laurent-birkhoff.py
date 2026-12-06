#!/usr/bin/env python3
"""Check the exact two-channel Laurent--Birkhoff decomposition.

This is a structural identity checker, not a proof of the central rank.
It compares the literal node-column coefficient with the even/odd Laurent
symbol formula and records a small obstruction to naive lexicographic total
positivity.
"""

from __future__ import annotations

from math import comb, factorial


def literal_entry(q, ell, i, j, u, v):
    value = 0
    for k in range(i + j + 1):
        p_num = q - k + ell - i + j
        s_num = q - k - ell + i - j
        if p_num & 1 or s_num & 1:
            continue
        p, s = p_num // 2, s_num // 2
        if p < 0 or s < 0:
            continue
        value += (factorial(q) * comb(i + j, k) * u**p * v**s
                  // (factorial(p) * factorial(s)))
    return value


def laurent_entry(q, ell, i, j, u, v):
    n = i + j
    odd = (q + ell) & 1
    if odd:
        P, S = (q + ell + 1) // 2, (q - ell + 1) // 2
        coefficients = ((h, comb(n, 2 * h + 1))
                        for h in range((n - 1) // 2 + 1))
    else:
        P, S = (q + ell) // 2, (q - ell) // 2
        coefficients = ((h, comb(n, 2 * h))
                        for h in range(n // 2 + 1))
    value = 0
    for h, coefficient in coefficients:
        p, s = P - i + h, S - j + h
        if p < 0 or s < 0:
            continue
        value += (factorial(q) * coefficient * u**p * v**s
                  // (factorial(p) * factorial(s)))
    return value


def symbol(n, odd):
    return [comb(n, 2 * h + odd)
            for h in range((n - odd) // 2 + 1)]


def add(a, b):
    result = [0] * max(len(a), len(b))
    for index, value in enumerate(a):
        result[index] += value
    for index, value in enumerate(b):
        result[index] += value
    return result


def audit(max_L=6):
    tested = 0
    for L in range(1, max_L + 1):
        B = 2 * L + 1
        # This box includes and substantially exceeds all low-degree central
        # rows needed for an identity audit.
        node_samples = sorted({0, 1, L, B - 1})
        for q in range(3 * L + 5):
            for ell in range(-L - q, L + q + 1):
                for i in range(L + 1):
                    for j in range(L + 1):
                        for u in node_samples:
                            for v in node_samples:
                                lhs = literal_entry(q, ell, i, j, u, v)
                                rhs = laurent_entry(q, ell, i, j, u, v)
                                assert lhs == rhs, (L, q, ell, i, j, u, v, lhs, rhs)
                                tested += 1

    # E_{n+1}=E_n+z^{-1}O_n and O_{n+1}=O_n+E_n.
    for n in range(0, 100):
        even, odd = symbol(n, 0), symbol(n, 1)
        shifted_odd = [0] + odd
        assert symbol(n + 1, 0) == add(even, shifted_odd)
        assert symbol(n + 1, 1) == add(odd, even)

    # All four entries are positive.  With the natural row and lexicographic
    # column orders, both signs already occur among 2x2 minors for L=1.
    rows = ((0, -1), (1, -2))
    positive_columns = ((0, 1, 0, 1), (0, 1, 0, 2))
    negative_columns = ((0, 1, 0, 2), (0, 1, 1, 1))

    def minor(columns):
        a = literal_entry(*rows[0], *columns[0])
        b = literal_entry(*rows[0], *columns[1])
        c = literal_entry(*rows[1], *columns[0])
        d = literal_entry(*rows[1], *columns[1])
        assert min(a, b, c, d) > 0
        return a * d - b * c, ((a, b), (c, d))

    positive = minor(positive_columns)
    negative = minor(negative_columns)
    assert positive[0] == 1 and negative[0] == -1
    return tested, positive, negative


if __name__ == "__main__":
    tested, positive, negative = audit()
    print({
        "coefficient_identities": tested,
        "Pascal_symbol_recurrences": 100,
        "positive_lex_minor": positive,
        "negative_lex_minor": negative,
    })
    print("PASS: exact parity-Laurent Birkhoff decomposition")
