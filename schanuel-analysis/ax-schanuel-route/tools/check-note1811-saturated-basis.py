#!/usr/bin/env python3
"""Exact finite audits for Note 1811.

The HNF computations are exact.  Rows returned by LLL are checked exactly,
but they are only short-vector candidates, not certified shortest vectors.
"""

from functools import lru_cache
from fractions import Fraction
from itertools import product
from math import comb, factorial, gcd, log

from flint import fmpz_mat
import sympy as sp


@lru_cache(None)
def stirling1(n: int, k: int) -> int:
    if n == k == 0:
        return 1
    if n == 0 or k < 0 or k > n:
        return 0
    return stirling1(n - 1, k - 1) - (n - 1) * stirling1(n - 1, k)


@lru_cache(None)
def stirling2(n: int, k: int) -> int:
    if n == k == 0:
        return 1
    if n == 0 or k < 0 or k > n:
        return 0
    return stirling2(n - 1, k - 1) + k * stirling2(n - 1, k)


def derivative_entry(r: int, column: tuple[int, int, int]) -> int:
    """D^r(z^k exp(i*z) log(1+z)^j)|_0 for alpha=gamma=1."""
    i, j, k = column
    if r < k:
        return 0
    m = r - k
    core = factorial(j) * sum(
        comb(m, n) * stirling1(n, j) * i ** (m - n)
        for n in range(j, m + 1)
    )
    return factorial(r) // factorial(m) * core


def matrix(columns: list[tuple[int, int, int]], rows: int) -> fmpz_mat:
    return fmpz_mat(
        [[derivative_entry(r, column) for column in columns] for r in range(rows)]
    )


def multiply_series(a: list[Fraction], b: list[Fraction], order: int) -> list[Fraction]:
    answer = [Fraction(0) for _ in range(order)]
    for p, ap in enumerate(a):
        for q, bq in enumerate(b[: order - p]):
            answer[p + q] += ap * bq
    return answer


def audit_entry_formula() -> None:
    """Compare (2.1) with independent truncated formal-series arithmetic."""
    order = 9
    logarithm = [Fraction(0)] + [Fraction((-1) ** (n + 1), n) for n in range(1, order)]
    for i in range(3):
        exponential = [Fraction(i**n, factorial(n)) for n in range(order)]
        for j in range(3):
            log_power = [Fraction(1)] + [Fraction(0) for _ in range(order - 1)]
            for _ in range(j):
                log_power = multiply_series(log_power, logarithm, order)
            core = multiply_series(exponential, log_power, order)
            for k in range(3):
                for r in range(order):
                    direct = 0 if r < k else factorial(r) * core[r - k]
                    assert direct.denominator == 1
                    assert int(direct) == derivative_entry(r, (i, j, k))


def saturated_kernel(A: fmpz_mat) -> fmpz_mat:
    """A Z-basis of ker_Q(A) intersect Z^N, obtained by row HNF of A^t."""
    H, T = A.transpose().hnf(transform=True)
    rank = A.rank()
    nullity = A.ncols() - rank
    assert H == T * A.transpose()
    assert abs(int(T.det())) == 1
    assert H.rank() == rank
    assert all(int(H[a, b]) == 0 for a in range(rank, A.ncols()) for b in range(A.nrows()))
    B = fmpz_mat(nullity, A.ncols())
    for a in range(nullity):
        for b in range(A.ncols()):
            B[a, b] = T[rank + a, b]
    assert A * B.transpose() == fmpz_mat(A.nrows(), nullity)
    return B


def same_row_lattice(B1: fmpz_mat, B2: fmpz_mat) -> bool:
    """Certify equality by an explicit unimodular change of row basis."""
    if B1.nrows() != B2.nrows() or B1.ncols() != B2.ncols():
        return False
    M1 = sp.Matrix([[int(B1[a, b]) for b in range(B1.ncols())] for a in range(B1.nrows())])
    M2 = sp.Matrix([[int(B2[a, b]) for b in range(B2.ncols())] for a in range(B2.nrows())])
    pivots = M1.rref()[1]
    if len(pivots) != B1.nrows():
        return False
    X = M2[:, pivots] * M1[:, pivots].inv()
    if any(not entry.is_Integer for entry in X):
        return False
    return abs(int(X.det())) == 1 and X * M1 == M2


def row_height(B: fmpz_mat, row: int) -> int:
    return max(abs(int(B[row, b])) for b in range(B.ncols()))


def smith_maximal_minor_gcd(A: fmpz_mat) -> int:
    S = A.snf()
    answer = 1
    for a in range(A.rank()):
        answer *= abs(int(S[a, a]))
    return answer


def audit_row_changes() -> None:
    columns = [(i, j, k) for i in range(3) for j in range(3) for k in range(2)]
    M = 10
    A = matrix(columns, M)

    # Euler jets delta^m, delta=(1+z)D, are a unimodular Stirling row change.
    U = fmpz_mat(M, M)
    V = fmpz_mat(M, M)
    for m in range(M):
        for r in range(m + 1):
            U[m, r] = stirling2(m, r)
            V[m, r] = stirling1(m, r)
    assert U.det() == 1 and V * U == fmpz_mat(M, M, [int(a == b) for a in range(M) for b in range(M)])
    E = U * A
    assert E.rank() == A.rank()
    assert smith_maximal_minor_gcd(E) == smith_maximal_minor_gcd(A)
    # HNF may return different Z-bases for the same kernel.  Compare them by
    # constructing and checking an explicit GL_q(Z) transition instead of
    # relying on a rectangular-HNF canonicalization convention.
    assert same_row_lattice(saturated_kernel(E), saturated_kernel(A))

    # The i-binomial column change produces (exp(z)-1)^a and is unimodular.
    N = len(columns)
    index = {column: n for n, column in enumerate(columns)}
    C = fmpz_mat(N, N)
    Cinv = fmpz_mat(N, N)
    for a in range(3):
        for j in range(3):
            for k in range(2):
                new = index[(a, j, k)]
                for i in range(a + 1):
                    C[index[(i, j, k)], new] = (-1) ** (a - i) * comb(a, i)
                old = index[(a, j, k)]
                for u in range(a + 1):
                    Cinv[index[(u, j, k)], old] = comb(a, u)
    assert C.det() == 1 and C * Cinv == fmpz_mat(N, N, [int(a == b) for a in range(N) for b in range(N)])
    Anew = A * C
    for r in range(M):
        for a, j, k in columns:
            if r < a + j + k:
                assert Anew[r, index[(a, j, k)]] == 0


def audit_codimension_one() -> None:
    expected = {
        1: 1,
        2: 282,
        3: 57_951_510,
        4: 208_007_475_499_692_576,
        5: 11_546_000_553_693_610_617_697_002_384_080_640,
    }
    for D, wanted in expected.items():
        columns = [(i, j, k) for i in range(2) for j in range(2) for k in range(D)]
        A = matrix(columns, len(columns) - 1)
        assert A.rank() == A.nrows()
        B = saturated_kernel(A)
        assert B.nrows() == 1
        common = 0
        for b in range(B.ncols()):
            common = gcd(common, abs(int(B[0, b])))
        assert common == 1 and row_height(B, 0) == wanted


def no_height_one_vector(A: fmpz_mat) -> bool:
    """Exhaustive certificate for tiny matrices only."""
    for vector in product((-1, 0, 1), repeat=A.ncols()):
        if not any(vector):
            continue
        if all(sum(int(A[r, c]) * vector[c] for c in range(A.ncols())) == 0 for r in range(A.nrows())):
            return False
    return True


def experimental_row(name: str, columns: list[tuple[int, int, int]]) -> tuple:
    M = len(columns) // 2
    A = matrix(columns, M)
    B = saturated_kernel(A)
    reduced = B.lll()
    heights = [row_height(reduced, a) for a in range(reduced.nrows())]
    candidate = min(heights)
    assert A * reduced.transpose() == fmpz_mat(A.nrows(), reduced.nrows())
    return (name, len(columns), M, A.rank(), smith_maximal_minor_gcd(A), candidate)


def main() -> None:
    audit_entry_formula()
    audit_row_changes()
    audit_codimension_one()

    rows = []
    for L in (1, 2):
        box = [(i, j, k) for i in range(L + 1) for j in range(L + 1) for k in range(L + 1)]
        rows.append(experimental_row(f"box L={L}", box))
    for L in (1, 2, 3, 4):
        simplex = [
            (i, j, k)
            for i in range(L + 1)
            for j in range(L + 1 - i)
            for k in range(L + 1 - i - j)
        ]
        rows.append(experimental_row(f"simplex L={L}", simplex))

    # For simplex L=2, the LLL candidate has height 2, and exhaustive search
    # of {-1,0,1}^10 proves that 2 is the exact l-infinity minimum.
    simplex2 = [(i, j, k) for i in range(3) for j in range(3 - i) for k in range(3 - i - j)]
    A2 = matrix(simplex2, len(simplex2) // 2)
    assert no_height_one_vector(A2)
    assert [row[-1] for row in rows if row[0] == "simplex L=2"] == [2]

    print("Note 1811 saturated-basis audit: PASS")
    print("name, N, M, rank, gcd(maximal minors), verified LLL-candidate height (upper bound)")
    for row in rows:
        print(row)
    print("simplex L=2: exact shortest l-infinity height = 2")
    print("Warning: all other multi-nullity LLL heights are upper bounds, not SVP certificates.")


if __name__ == "__main__":
    main()
