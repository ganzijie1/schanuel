"""Exact small scans of the primitive selected-row index.

The polynomial equation H(U)x(U)=D e is linearized over Z.  Deleting the
target constant equation gives B; adjoining it gives A.  The quotient of
their top determinantal divisors is exactly the positive generator of the
target row on the saturated integral kernel of B.

This deliberately computes only small cases.  FLINT's fraction-free Smith
form avoids enumerating minors and keeps the memory footprint bounded.
"""

from math import factorial, gcd
from flint import fmpz_mat


def h_coeff(A, B, m, k, j, r, udeg):
    """Coefficient of U^udeg in the ordinary-jet selector entry."""
    # udeg=r-a in
    # 2^(mj) binom(k,a) j^(k-a) r!/(r-a)! m^(r-a) U^(r-a).
    a = r - udeg
    if a < 0 or a > min(k, r):
        return 0
    from math import comb

    return (
        2 ** (m * j)
        * comb(k, a)
        * j ** (k - a)
        * factorial(r) // factorial(r - a)
        * m ** (r - a)
    )


def linearized(A, B, L, K, q, target=None):
    if target is None:
        target = (B, A)
    unknowns = [(m, k, h) for m in range(L) for k in range(K) for h in range(q + 1)]
    equations = [
        (j, r, t)
        for j in range(B + 1)
        for r in range(A + 1)
        for t in range(A + q + 1)
    ]
    target_eq = (target[0], target[1], 0)

    rows = []
    for j, r, t in equations:
        row = []
        for m, k, h in unknowns:
            row.append(h_coeff(A, B, m, k, j, r, t - h))
        rows.append(row)
    idx = equations.index(target_eq)
    full = fmpz_mat(rows)
    rest = fmpz_mat(rows[:idx] + rows[idx + 1 :])
    return full, rest


def determinant_divisor(M):
    S = M.snf()
    diag = []
    for i in range(min(S.nrows(), S.ncols())):
        x = abs(int(S[i, i]))
        if x:
            diag.append(x)
    prod = 1
    for x in diag:
        prod *= x
    return len(diag), prod, (diag[-1] if diag else 1)


def factor(n):
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            out.append((p, e))
        p += 1 if p == 2 else 2
    if n > 1:
        out.append((n, 1))
    return out


def structural_radical(A, B):
    z = factorial(A)
    for d in range(1, B + 1):
        z *= 2**d - 1
    return z


def run_case(A, B, L, q, target=None, K=None):
    if K is None:
        K = A + 1
    full, rest = linearized(A, B, L, K, q, target)
    rb, db, eb = determinant_divisor(rest)
    ra, da, ea = determinant_divisor(full)
    index = da // db if ra == rb + 1 and da % db == 0 else None
    factorial_bound = factorial(A) * factorial(B) ** 2
    support_excess = None if index is None else index // gcd(index, structural_radical(A, B) ** max(1, A + 1))
    print(
        dict(
            A=A,
            B=B,
            L=L,
            K=K,
            q=q,
            target=target or (B, A),
            shape=(full.nrows(), full.ncols()),
            ranks=(ra, rb),
            primitive_index=index,
            factors=None if index is None else factor(index),
            divides_Afact_Bfact2=(index is not None and factorial_bound % index == 0),
            largest_smith=(ea, eb),
            support_excess=support_excess,
        )
    )


if __name__ == "__main__":
    # Constant-factor oversampling L=2(B+1), at the observed degree bound.
    for args in [
        (1, 1, 4, 0),
        (1, 2, 6, 0),
        (2, 1, 4, 1),
        (2, 2, 6, 1),
        (3, 1, 4, 1),
        (3, 2, 6, 1),
    ]:
        run_case(*args)
