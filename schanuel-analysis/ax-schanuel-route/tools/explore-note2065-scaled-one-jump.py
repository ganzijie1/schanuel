#!/usr/bin/env python3
"""Direct modular ranks of the exact scaled one-jump S-endpoint packet."""

import sys
from math import comb

import numpy as np


MOD = 1_000_003


def poly_add(a, b, scale=1):
    n = max(len(a), len(b))
    c = [0] * n
    for i, x in enumerate(a):
        c[i] = x
    for i, x in enumerate(b):
        c[i] = (c[i] + scale * x) % MOD
    return c


def z_times(a, scale=1):
    return [0] + [(scale * x) % MOD for x in a]


def chebyshev(maxd):
    T = [[1], [0, 1]]
    U = [[1], [0, 2]]
    for _ in range(2, maxd + 1):
        T.append(poly_add(z_times(T[-1], 2), T[-2], -1))
        U.append(poly_add(z_times(U[-1], 2), U[-2], -1))
    return T, U


def transformed(poly_z, h, Cminus1, sign=1):
    # t^(C-1) (1-t)^h poly_z(1/t)
    out = [0] * (Cminus1 + h + 1)
    for ez, c in enumerate(poly_z):
        for i in range(h + 1):
            e = Cminus1 - ez + i
            assert e >= 0
            out[e] = (out[e] + sign * c * (-1) ** i * comb(h, i)) % MOD
    while out and out[-1] == 0:
        out.pop()
    return out


def rank_mod(A):
    A = np.asarray(A, dtype=np.int64) % MOD
    rows, cols = A.shape
    rank = 0
    det = 1
    for col in range(cols):
        nz = np.flatnonzero(A[rank:, col])
        if len(nz) == 0:
            continue
        piv = rank + int(nz[0])
        if piv != rank:
            A[[rank, piv]] = A[[piv, rank]]
            det = -det
        z = int(A[rank, col])
        det = det * z % MOD
        inv = pow(z, -1, MOD)
        A[rank] = A[rank] * inv % MOD
        factors = A[rank + 1:, col].copy()
        # Chunking keeps int64 dot-free arithmetic below overflow.
        A[rank + 1:] = (A[rank + 1:] - factors[:, None] * A[rank]) % MOD
        rank += 1
        if rank == rows:
            break
    return rank, det % MOD if rank == rows == cols else None


def packet(N):
    n, g, h, C, L, b, q = (48*N, 4*N, 2*N, 63*N, 59*N, 7*N, 4*N)
    maxd = max(g, n - 1 - g)
    T, U = chebyshev(maxd)

    max_exp = C - 1 + h
    max_moment = max_exp + L - 1
    der = [1, 0]
    for k in range(2, max_moment + 1):
        der.append((k - 1) * (der[-1] + der[-2]) % MOD)
    moments = np.array([((-1) ** k * der[k]) % MOD
                        for k in range(max_moment + 1)], dtype=np.int64)

    Pvals = np.zeros((n, L), dtype=np.int64)
    Dvals = np.zeros((n, L), dtype=np.int64)
    for r in range(n):
        d = abs(r - g)
        pp = transformed(T[d], h, C - 1)
        eps = 0 if d == 0 else (-1 if r < g else 1)
        dd = [] if d == 0 else transformed(U[d - 1], h, C - 1, eps)
        for m in range(L):
            Pvals[r, m] = sum(c * int(moments[e + m]) for e, c in enumerate(pp)) % MOD
            if dd:
                Dvals[r, m] = sum(c * int(moments[e + m]) for e, c in enumerate(dd)) % MOD

    top = L - 1 + (b + 1) + (n - 1) + q + 1
    fac = [1] * (top + 1)
    for k in range(1, top + 1):
        fac[k] = fac[k - 1] * k % MOD
    qfac = fac[q]
    V = np.zeros((L, n), dtype=np.int64)
    W = np.zeros((L, n), dtype=np.int64)
    for m in range(L):
        for k in range(n):
            x = m + b + k
            V[m, k] = fac[x] * qfac % MOD * pow(fac[x + q + 1], -1, MOD) % MOD
            x += 1
            W[m, k] = fac[x] * qfac % MOD * pow(fac[x + q + 1], -1, MOD) % MOD

    eta = np.array([1 if m < 24*N else MOD - 1 for m in range(L)], dtype=np.int64)
    # Each dot product has fewer than 600 terms, safely inside int64 here.
    M = (Pvals @ V + (Dvals * eta[None, :]) @ W) % MOD
    return rank_mod(M)


if __name__ == "__main__":
    scales = [int(x) for x in sys.argv[1:]] or [1, 4, 9]
    for N in scales:
        rank, det = packet(N)
        print(f"N={N}: size={48*N}, rank={rank}, det_mod_{MOD}={det}")
