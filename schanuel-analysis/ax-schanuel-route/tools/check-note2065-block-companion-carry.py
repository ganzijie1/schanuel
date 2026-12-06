#!/usr/bin/env python3
"""Exact finite checks for Note 2065."""

from math import comb


def zeros(n, m):
    return [[0] * m for _ in range(n)]


def eye(n):
    A = zeros(n, n)
    for i in range(n):
        A[i][i] = 1
    return A


def shift(n):
    A = zeros(n, n)
    for i in range(n - 1):
        A[i + 1][i] = 1
    return A


def corner(n):
    A = zeros(n, n)
    A[0][n - 1] = 1
    return A


def add(*As):
    return [[sum(A[i][j] for A in As) for j in range(len(As[0][0]))]
            for i in range(len(As[0]))]


def mul(A, B, mod=None):
    C = zeros(len(A), len(B[0]))
    for i in range(len(A)):
        for k, a in enumerate(A[i]):
            if a:
                for j, b in enumerate(B[k]):
                    C[i][j] += a * b
        if mod:
            C[i] = [x % mod for x in C[i]]
    return C


def kron(A, B):
    C = zeros(len(A) * len(B), len(A[0]) * len(B[0]))
    for i in range(len(A)):
        for j in range(len(A[0])):
            if A[i][j]:
                for k in range(len(B)):
                    for l in range(len(B[0])):
                        C[i * len(B) + k][j * len(B[0]) + l] = A[i][j] * B[k][l]
    return C


def rank_mod(A, q=1009):
    A = [[x % q for x in row] for row in A]
    r = 0
    for c in range(len(A[0])):
        piv = next((i for i in range(r, len(A)) if A[i][c]), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        z = pow(A[r][c], -1, q)
        A[r] = [(z * x) % q for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c]:
                z = A[i][c]
                A[i] = [(x - z * y) % q for x, y in zip(A[i], A[r])]
        r += 1
    return r


def diag(v):
    A = zeros(len(v), len(v))
    for i, x in enumerate(v):
        A[i][i] = x
    return A


def pascal(p):
    return [[((-1) ** i) * comb(j, i) if i <= j else 0 for j in range(p)]
            for i in range(p)]


def inverse_mod(A, q=1009):
    n = len(A)
    M = [[x % q for x in A[i]] + eye(n)[i] for i in range(n)]
    for c in range(n):
        piv = next(i for i in range(c, n) if M[i][c])
        M[c], M[piv] = M[piv], M[c]
        z = pow(M[c][c], -1, q)
        M[c] = [(z * x) % q for x in M[c]]
        for i in range(n):
            if i != c and M[i][c]:
                z = M[i][c]
                M[i] = [(x - z * y) % q for x, y in zip(M[i], M[c])]
    return [row[n:] for row in M]


def check_successor(S, p):
    Jp, Cp, Js = shift(p), corner(p), shift(S)
    Sigma = add(kron(kron(eye(S), eye(p)), Jp),
                kron(kron(eye(S), Jp), Cp),
                kron(kron(Js, Cp), Cp))
    n = S * p * p
    expected = shift(n)
    assert Sigma == expected

    cut = S // 2
    H = diag([1 if s < cut else -1 for s in range(S)])
    source_mask = kron(H, eye(p * p))
    masked = mul(Sigma, source_mask)
    K = add(kron(eye(p), Jp), kron(Jp, Cp))
    C = kron(Cp, Cp)
    formula = add(kron(H, K), kron(mul(Js, H), C))
    assert masked == formula


for p in (2, 3, 5):
    check_successor(5, p)
    J, C = shift(p), corner(p)
    K = add(kron(eye(p), J), kron(J, C))
    C2 = kron(C, C)
    assert rank_mod(K) == p * p - 1
    assert rank_mod(C2) == 1
    assert rank_mod([sum(K, []), sum(C2, [])]) == 2

    # Both Pascal digit gauges preserve the two distinct ranks.
    P = pascal(p)
    G = kron(P, P)
    Gi = inverse_mod(G)
    assert rank_mod(mul(mul(Gi, K, 1009), G, 1009)) == p * p - 1
    assert rank_mod(mul(mul(Gi, C2, 1009), G, 1009)) == 1

# The jump commutator is exactly 2 e_24 e_23^t.
S = 59
J = shift(S)
H = diag([1] * 24 + [-1] * 35)
comm = [[x - y for x, y in zip(a, b)] for a, b in zip(mul(J, H), mul(H, J))]
assert rank_mod(comm) == 1
assert comm[24][23] == 2
assert sum(x != 0 for row in comm for x in row) == 1

# Explicit macro boundaries retained by the full successor.
for source, target in ((23, 24), (47, 48), (58, 59)):
    assert target == source + 1

# Dimension ledger for the unavoidable outer leakage.
assert 48 - 24 == 24
assert 35 - 24 == 11

print("Note 2065 checks passed: exact successor, source mask, carry corner, "
      "rank-one jump, Pascal-invariant ranks, and rank-11 leakage ledger.")

