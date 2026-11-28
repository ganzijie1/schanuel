#!/usr/bin/env python3
"""Exact checks for the stochastic-to-deterministic Gate-I audit."""

from fractions import Fraction as F
from itertools import combinations
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "STOCHASTIC-DERANDOMIZATION-GATE-I-AUDIT.md"


def mat_add(a, b):
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def mat_scale(c, a):
    return [[c * x for x in row] for row in a]


def outer(v):
    return [[x * y for y in v] for x in v]


def det(a):
    a = [row[:] for row in a]
    n = len(a)
    ans = F(1)
    for col in range(n):
        pivot = next((r for r in range(col, n) if a[r][col]), None)
        if pivot is None:
            return F(0)
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            ans = -ans
        p = a[col][col]
        ans *= p
        for r in range(col + 1, n):
            ratio = a[r][col] / p
            for j in range(col + 1, n):
                a[r][j] -= ratio * a[col][j]
    return ans


def principal_submatrix(a, inds):
    return [[a[i][j] for j in inds] for i in inds]


def positive_definite(a):
    # Exact all-principal-minor test; deliberately robust for certificate use.
    n = len(a)
    return all(det(principal_submatrix(a, inds)) > 0
               for size in range(1, n + 1)
               for inds in combinations(range(n), size))


def gram(rows, weights):
    n = len(rows[0])
    out = [[F(0) for _ in range(n)] for _ in range(n)]
    for w, row in zip(weights, rows):
        out = mat_add(out, mat_scale(w, outer(row)))
    return out


def exact_frame_demo():
    rows = [
        [F(2), F(0)],
        [F(0), F(2)],
        [F(1), F(1)],
        [F(1), F(-1)],
    ]
    probabilities = [F(1, 4)] * 4
    reference = gram(rows, probabilities)
    assert reference == [[F(3, 2), F(0)], [F(0), F(3, 2)]]

    # This integer frequency vector is the exact derandomized witness.
    frequencies = [1, 1, 1, 1]
    m = sum(frequencies)
    sampled = gram(rows, [F(k, m) for k in frequencies])
    assert sampled == reference

    epsilon = F(1, 3)
    lower = mat_add(sampled, mat_scale(-(F(1) - epsilon), reference))
    upper = mat_add(mat_scale(F(1) + epsilon, reference), mat_scale(-1, sampled))
    assert positive_definite(lower)
    assert positive_definite(upper)

    # A concentrated sample fails the lower-frame certificate exactly.
    bad = gram(rows, [F(1), F(0), F(0), F(0)])
    bad_lower = mat_add(bad, mat_scale(-(F(1) - epsilon), reference))
    assert not positive_definite(bad_lower)


def parity_path_demo():
    # Paths are represented by (name, cost, binary_weight).
    paths = [
        ("canonical", 4, 1),
        ("pair-a", 4, 1),
        ("pair-b", 4, 1),
        ("higher", 5, 1),
    ]
    leading = sum(weight for _, cost, weight in paths if cost == 4) % 2
    assert leading == 1

    involution = {"pair-a": "pair-b", "pair-b": "pair-a"}
    assert all(involution[involution[x]] == x and involution[x] != x
               for x in involution)

    # Positive real path mass cannot see F_2 cancellation.
    cancelling = [("left", 3, 1), ("right", 3, 1)]
    real_mass = sum(weight for _, _, weight in cancelling)
    parity = real_mass % 2
    assert real_mass > 0 and parity == 0


def report_contract():
    text = REPORT.read_text(encoding="utf-8")
    required = [
        "ExactRationalFrameDerandomization(N)",
        "OddMinimalPathProvider(j)",
        "FINITE SAMPLE -> EXACT RATIONAL GRAM CERTIFICATE             PROVED",
        "RANDOM FRAME CREATES A RAW->ACTUAL SAME-OBJECT MAP            FALSE",
        "POSITIVE PATH MASS IMPLIES ODD BINARY LEADING COEFFICIENT     FALSE",
        "MASULLO_940_PAGE_ROUTE                         EXCLUDED_FALSE_PROOF",
        "GATE I / SCHANUEL                                             OPEN",
    ]
    for anchor in required:
        assert anchor in text, anchor


def main():
    exact_frame_demo()
    parity_path_demo()
    report_contract()
    print("STOCHASTIC_DERANDOMIZATION_GATE_I: PASS")
    print("CRC1_GATE_I_SCHANUEL: OPEN")


if __name__ == "__main__":
    main()
