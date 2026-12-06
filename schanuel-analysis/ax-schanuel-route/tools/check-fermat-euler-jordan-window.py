#!/usr/bin/env python3
"""Exact regression checks for Note 1495.

The proofs in the note are general.  This script checks the formulas and
Smith statements on small integral Jordan/contact lattices.
"""

from __future__ import annotations

import argparse
from math import comb

from flint import fmpz_mat


def jordan_data(s: int, m: int):
    size = (s + 1) * m
    D = fmpz_mat(size, size)
    N = fmpz_mat(size, size)
    for j in range(s + 1):
        off = j * m
        for a in range(m):
            D[off + a, off + a] = j
            if a:
                # Columns are images of basis vectors.
                D[off + a - 1, off + a] = 1
                N[off + a - 1, off + a] = 1
    return D, N


def jet_row(s: int, m: int, n: int):
    values = []
    for j in range(s + 1):
        for a in range(m):
            values.append(0 if a > n else comb(n, a) * j ** (n - a))
    return values


def contact_matrix(s: int, m: int, T: int):
    return fmpz_mat([jet_row(s, m, n) for n in range(T)])


def saturated_kernel(A: fmpz_mat):
    rank = A.rank()
    _, U = A.transpose().hnf(transform=True)
    basis = fmpz_mat([[U[i, j] for j in range(U.ncols())]
                      for i in range(rank, U.nrows())])
    assert A * basis.transpose() == fmpz_mat(A.nrows(), basis.nrows())
    return basis


def rank_mod_p(M: fmpz_mat, p: int):
    a = [[int(M[i, j]) % p for j in range(M.ncols())]
         for i in range(M.nrows())]
    rank = 0
    for col in range(M.ncols()):
        pivot = next((i for i in range(rank, M.nrows()) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, p)
        a[rank] = [(x * inv) % p for x in a[rank]]
        for i in range(M.nrows()):
            if i != rank and a[i][col]:
                q = a[i][col]
                a[i] = [(x - q * y) % p for x, y in zip(a[i], a[rank])]
        rank += 1
        if rank == M.nrows():
            break
    return rank


def nonzero_smith(M: fmpz_mat):
    rank = M.rank()
    S = M.snf()
    return [abs(int(S[i, i])) for i in range(rank)]


def band_matrix(L: int, h: int):
    C = fmpz_mat(max(0, L - h), L)
    for a in range(L - h):
        C[a, a] = -1
        C[a, a + h] = 1
    return C


def check_case(s: int, m: int, T: int, p: int):
    assert p > s and p >= m and T >= p
    D, N = jordan_data(s, m)
    Q = D ** p - D
    assert all((int(Q[i, j] + N[i, j]) % p) == 0
               for i in range(Q.nrows()) for j in range(Q.ncols()))
    assert rank_mod_p(Q, p) == (s + 1) * (m - 1)

    A = contact_matrix(s, m, T)
    Krows = saturated_kernel(A)
    K = Krows.transpose()
    # Exact jets agree with powers of the integral Jordan matrix.
    e0 = fmpz_mat(1, (s + 1) * m)
    for j in range(s + 1):
        e0[0, j * m] = 1
    for n in range(T + p + 2):
        assert list(e0 * (D ** n)) == jet_row(s, m, n)

    # Homogenized Q row on K is exactly the next raw jet.
    lhs = e0 * (D ** (T - p)) * Q * K
    rhs = e0 * (D ** T) * K
    assert lhs == rhs
    # First genuine retained difference.
    assert e0 * (D ** (T - 1)) * Q * K == (
        e0 * (D ** (T + p - 1)) - e0 * (D ** T)) * K

    # Smith unit count equals mod-p rank.  For the actual contact kernel,
    # the first s+1 Vandermonde rows kill the entire semisimple exception.
    restricted = Q * K
    invariants = nonzero_smith(restricted) if restricted.ncols() else []
    unit_count = sum(x % p != 0 for x in invariants)
    mod_rank = rank_mod_p(N * K, p)
    assert unit_count == mod_rank
    assert K.ncols() - mod_rank <= s + 1
    assert T >= s + 1
    assert mod_rank == K.ncols()
    return K.ncols(), unit_count


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()

    max_p = 11 if args.full else 7
    primes = [q for q in (2, 3, 5, 7, 11) if q <= max_p]
    band_checks = 0
    for p in primes:
        h = p - 1
        for L in range(h + 1, h + (9 if args.full else 5)):
            C = band_matrix(L, h)
            assert C.rank() == L - h
            assert nonzero_smith(C) == [1] * (L - h)
            band_checks += 1

    cases = 0
    summaries = []
    for p in primes[1:]:  # leave room for nontrivial s,m and contact kernel
        for s in range(1, min(p - 1, 4 if args.full else 3)):
            for m in range(2, min(p, 5 if args.full else 4) + 1):
                dim = (s + 1) * m
                T = max(p, dim // 2)
                if T >= dim:
                    continue
                summaries.append((s, m, T, p, *check_case(s, m, T, p)))
                cases += 1

    # Top partial-fraction coefficients have p-unit denominators for p>s;
    # their nonzero top amplitudes make Nf nonzero modulo p.
    for p in primes[1:]:
        for s in range(1, p):
            denoms = []
            for j in range(s + 1):
                d = 1
                for ell in range(s + 1):
                    if ell != j:
                        d *= (j - ell) ** min(p, 4)
                denoms.append(d)
            assert all(d % p for d in denoms)

    print(f"PASS: {band_checks} forest-band Smith checks")
    print(f"PASS: {cases} saturated contact/Jordan Smith checks")
    for row in summaries[:8]:
        print("  s=%d m=%d T=%d p=%d: kernel rank=%d, p-unit factors=%d" % row)


if __name__ == "__main__":
    main()
