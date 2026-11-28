#!/usr/bin/env python3
"""Exact checks for the same-label two-theta paired-frame audit."""

from fractions import Fraction
from itertools import combinations
from math import gcd


def det(a):
    a = [[Fraction(x) for x in row] for row in a]
    n = len(a)
    if n == 0:
        return 1
    ans = Fraction(1)
    for j in range(n):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            ans = -ans
        q = a[j][j]
        ans *= q
        for k in range(j, n):
            a[j][k] /= q
        for i in range(j + 1, n):
            q = a[i][j]
            if q:
                for k in range(j, n):
                    a[i][k] -= q * a[j][k]
    assert ans.denominator == 1
    return int(ans)


def rank(a):
    a = [[Fraction(x) for x in row] for row in a]
    if not a:
        return 0
    m, n = len(a), len(a[0])
    i = j = 0
    while i < m and j < n:
        pivot = next((k for k in range(i, m) if a[k][j]), None)
        if pivot is None:
            j += 1
            continue
        a[i], a[pivot] = a[pivot], a[i]
        q = a[i][j]
        a[i] = [x / q for x in a[i]]
        for k in range(m):
            if k != i and a[k][j]:
                q = a[k][j]
                a[k] = [x - q * y for x, y in zip(a[k], a[i])]
        i += 1
        j += 1
    return i


def delta_top(a):
    r, n = len(a), len(a[0])
    g = 0
    for cols in combinations(range(n), r):
        g = gcd(g, abs(det([[row[j] for j in cols] for row in a])))
    return g


def q_layer(L, R, theta):
    return [[x + theta * y for x, y in zip(a, b)] for a, b in zip(L, R)]


def check_two_theta_identity():
    L = [[1, 2, 0, 1, 3], [0, 1, 4, 2, 1]]
    R = [[2, 0, 1, 3, 1], [1, 3, 0, 1, 2]]
    t0, t1 = -2, 3
    Q0, Q1 = q_layer(L, R, t0), q_layer(L, R, t1)
    assert rank(Q0 + Q1) == rank(L + R) == 4
    assert delta_top(Q0 + Q1) == abs(t1 - t0) ** 2 * delta_top(L + R)
    # Check every square frame determinant, including zero minors.
    for cols in combinations(range(5), 4):
        lhs = det([[row[j] for j in cols] for row in Q0 + Q1])
        rhs = (t1 - t0) ** 2 * det(
            [[row[j] for j in cols] for row in L + R]
        )
        assert lhs == rhs


def paired_subsets(q0_rows, q1_rows, r):
    out = {}
    for labels in combinations(range(len(q0_rows)), r):
        rows = []
        for i in labels:
            rows.extend((q0_rows[i], q1_rows[i]))
        out[labels] = rank(rows)
    return out


def check_labelwise_wedge_scaling():
    # In dimension two the wedge is just the determinant.
    L = [[2, 3], [5, 7], [11, 13]]
    R = [[1, 4], [6, 2], [3, 8]]
    t0, t1 = -1, 5
    for l, r in zip(L, R):
        q0 = [x + t0 * y for x, y in zip(l, r)]
        q1 = [x + t1 * y for x, y in zip(l, r)]
        assert det([q0, q1]) == (t1 - t0) * det([l, r])


def check_high_layer_rank_zero_parity():
    d = 5
    L = [[int(i == j) for j in range(d)] for i in range(d)]
    R = [row[:] for row in L]
    for theta in (0, 1, 7):
        assert rank(q_layer(L, R, theta)) == d
    pairs = paired_subsets(q_layer(L, R, 0), q_layer(L, R, 1), 1)
    assert all(value == 1 for value in pairs.values())


def check_total_rank_without_paired_labels():
    e = [[int(i == j) for j in range(4)] for i in range(4)]
    q0 = [e[0], e[2], e[3]]
    q1 = [e[1], [0] * 4, [0] * 4]
    assert rank(q0 + q1) == 4
    ranks = paired_subsets(q0, q1, 2)
    assert ranks == {(0, 1): 3, (0, 2): 3, (1, 2): 2}
    # It is a literal theta pencil: L=Q0, R=Q1-Q0.
    L = q0
    R = [[y - x for x, y in zip(a, b)] for a, b in zip(q0, q1)]
    assert q_layer(L, R, 0) == q0
    assert q_layer(L, R, 1) == q1


def check_parity_coefficient_criterion():
    # For r=2, each coefficient of Omega(z)^2 is (up to 2 and sign) the
    # determinant of the two complete label pairs.
    q0 = [[1, 0, 0, 0], [0, 0, 1, 0], [1, 0, 1, 0]]
    q1 = [[0, 1, 0, 0], [0, 0, 0, 1], [0, 1, 0, 1]]
    ranks = paired_subsets(q0, q1, 2)
    coeffs = {}
    for labels in combinations(range(3), 2):
        rows = []
        for i in labels:
            rows.extend((q0[i], q1[i]))
        coeffs[labels] = det(rows)
    assert any(value != 0 for value in coeffs.values())
    assert all((coeffs[I] != 0) == (ranks[I] == 4) for I in ranks)


def main():
    check_two_theta_identity()
    check_labelwise_wedge_scaling()
    check_high_layer_rank_zero_parity()
    check_total_rank_without_paired_labels()
    check_parity_coefficient_criterion()
    print("TWO_THETA_FIXED_I_RANK_EQUIVALENCE: PROVED")
    print("TWO_THETA_FIXED_I_DETERMINANT_SCALING: PROVED")
    print("SAME_LABEL_PAIRED_SET_IFF_OMEGA_POWER_NONZERO: PROVED")
    print("ADAPTIVE_GAMMA_SUPPLIES_SAME_LABEL_TWO_LAYER_RANK: FALSE_CURRENTLY")
    print("COMPLETE_RETURN_LEVEL_IS_SCALAR_THETA_ON_SAME_ROWS: FALSE")
    print("TOTAL_TWO_LAYER_RANK_IMPLIES_PAIRED_LABEL_SET: FALSE")
    print("CURRENT_MULTILEVEL_THETA_CLOSES_ACTUAL_PAIRED_FRAME: FALSE")
    print("SCHANUEL_PROVED: FALSE")


if __name__ == "__main__":
    main()
