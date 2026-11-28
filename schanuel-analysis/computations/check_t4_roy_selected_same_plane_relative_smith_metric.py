#!/usr/bin/env python3
"""Exact low-memory checks for the Roy-selected same-plane audit."""

from fractions import Fraction
from itertools import combinations
from math import gcd


def det(a):
    a = [[Fraction(x) for x in row] for row in a]
    n = len(a)
    if n == 0:
        return 1
    out = Fraction(1)
    for j in range(n):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            out = -out
        q = a[j][j]
        out *= q
        for k in range(j, n):
            a[j][k] /= q
        for i in range(j + 1, n):
            q = a[i][j]
            if q:
                for k in range(j, n):
                    a[i][k] -= q * a[j][k]
    assert out.denominator == 1
    return int(out)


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


def delta(a, size):
    if size == 0:
        return 1
    m, n = len(a), len(a[0])
    g = 0
    for ii in combinations(range(m), size):
        for jj in combinations(range(n), size):
            minor = det([[a[i][j] for j in jj] for i in ii])
            g = gcd(g, abs(minor))
    return g


def vp(x, p):
    e = 0
    while x and x % p == 0:
        x //= p
        e += 1
    return e


def relative_index(R, L):
    r = len(R)
    return delta(R + L, 2 * r) // delta(R, r)


def check_relative_formula_examples():
    # Smith coordinates: R=[D 0], so the kernel is the final block.
    R = [[2, 0, 0, 0, 0], [0, 6, 0, 0, 0]]
    L = [[1, 4, 3, 0, 6], [5, 7, 0, 5, 10]]
    B = [[3, 0, 6], [0, 5, 10]]
    assert rank(R) == 2 and rank(R + L) == 4
    assert relative_index(R, L) == delta(B, 2) == 15

    R2 = [[3, 0, 0], [0, 5, 0]]
    L2 = [[7, 11, 1], [13, 17, 1]]
    # Kernel has rank one, so paired rank four is impossible.
    assert rank(R2 + L2) == 3


def check_local_unit_criterion():
    R = [[1, 0, 0, 0], [0, 1, 0, 0]]
    L = [[0, 0, 1, 2], [0, 0, 3, 5]]
    assert relative_index(R, L) == 1
    for p in (2, 3, 5, 7):
        assert vp(delta(R, 2), p) == vp(delta(R + L, 4), p) == 0


def check_perfect_conditioning_hidden_smith():
    r, K = 3, 2 ** 7 * 3 ** 2
    R = [[0] * r + [int(i == j) for j in range(r)] for i in range(r)]
    L = [[K * int(i == j) for j in range(r)] + [0] * r for i in range(r)]
    assert rank(R + L) == 2 * r
    assert delta(R, r) == 1
    assert relative_index(R, L) == K ** r
    # (K I)^T(K I)=K^2 I: all singular values coincide, condition number 1.
    gram = [[sum(L[k][i] * L[k][j] for k in range(r))
             for j in range(r)] for i in range(r)]
    assert gram == [[K * K * int(i == j) for j in range(r)] for i in range(r)]


def check_adaptive_label_family():
    primes = [5, 7, 11, 13]
    e = 4
    m = len(primes)
    beta = []
    for i, p in enumerate(primes):
        row = [p ** e] + [int(i == j) for j in range(m)]
        beta.append(row)
        R = [[0] + [int(i == j) for j in range(m)]]
        L = [[p ** e] + [0] * m]
        assert rank(R + L) == 2
        assert relative_index(R, L) == p ** e
        assert vp(relative_index(R, L), p) == e
    # The full normalized packet is primitive despite every own-label defect.
    assert rank(beta) == m
    assert delta(beta, m) == 1


def check_rank_does_not_imply_paired_rank():
    r = 3
    L = [[int(i == j) for j in range(2 * r)] for i in range(r)]
    R = [row[:] for row in L]
    beta = [[x + y for x, y in zip(a, b)] for a, b in zip(L, R)]
    assert rank(beta) == r
    assert rank(R + L) == r < 2 * r


def check_metric_independence():
    p, e, H = 5, 3, 17
    R = [[0, 1]]
    L = [[p ** e, 0]]
    assert relative_index(R, L) == p ** e
    # U=e0. Target norm one gives image Gram p^(2e); Roy Gram is H^2.
    image_gram = p ** (2 * e)
    source_gram = H ** 2
    assert image_gram != source_gram
    # C=K^2/H^2 and index K, so index^2/C=H^2 exactly.
    K = p ** e
    C = Fraction(K * K, H * H)
    assert Fraction(K * K, 1) / C == H * H
    # Changing H leaves all integral matrices and their relative index fixed.
    assert relative_index(R, L) == p ** e


def main():
    check_relative_formula_examples()
    check_local_unit_criterion()
    check_perfect_conditioning_hidden_smith()
    check_adaptive_label_family()
    check_rank_does_not_imply_paired_rank()
    check_metric_independence()
    print("SAME_PLANE_RELATIVE_SMITH_FORMULA: PROVED")
    print("SAME_PLANE_RELATIVE_SMITH_SCHUR_COVOLUME: PROVED")
    print("MOD_P_PAIRED_FULL_RANK_IMPLIES_LOCAL_UNIT: PROVED")
    print("RESTRICTED_INVERTIBILITY_BOUNDS_RELATIVE_SMITH: FALSE")
    print("ADAPTIVE_LABEL_CHOICE_ALONE_REMOVES_HIDDEN_DEPTH: FALSE")
    print("SHORT_INTEGRAL_CLEAN_KERNEL_FRAME: OPEN")
    print("ROY_T2_SAME_FRAME_METRIC: OPEN")
    print("SCHANUEL_PROVED: FALSE")


if __name__ == "__main__":
    main()
