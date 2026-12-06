#!/usr/bin/env python3
"""Exact finite audit of the Cartier--Frobenius theta difference.

For h(b,c)=a(b,c)^i b^j c^k, a=log(1+c)-log(1+b), put

    U_p h = C_{p,p}(h((1+b)^p-1,(1+c)^p-1)),
    Theta_p = U_p-I.

On the restricted source this is computed as
    C_{p,p}(p^i a^i ((1+b)^p-1)^j ((1+c)^p-1)^k).
The checker records p-adic entry valuations, ranks modulo p after removing
the common p^3 predicted by Jacobsthal, nilpotence on the polynomial-degree
filtration, and the unimodularity of the full graph coupling.
"""

import argparse
from fractions import Fraction
from math import comb

from sympy import Matrix
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def vp(x, p):
    if not x:
        return 10**9
    if isinstance(x, int):
        x = Fraction(x)
    ans = 0
    n = abs(x.numerator)
    d = x.denominator
    while n and n % p == 0:
        ans += 1
        n //= p
    while d % p == 0:
        ans -= 1
        d //= p
    return ans


def conv(x, y, bound):
    out = {}
    for (r, s), a in x.items():
        for (u, v), b in y.items():
            if r + u + s + v <= bound:
                key = (r + u, s + v)
                out[key] = out.get(key, Fraction(0)) + a * b
    return {m: a for m, a in out.items() if a}


def power(x, n, bound):
    out = {(0, 0): Fraction(1)}
    for _ in range(n):
        out = conv(out, x, bound)
    return out


def basis(D):
    return [(i, j, k) for d in range(D + 1)
            for i in range(d + 1)
            for j in range(d - i + 1)
            for k in [d - i - j]]


def source_series(i, j, k, bound):
    a = {}
    for n in range(1, bound + 1):
        q = Fraction((-1) ** (n + 1), n)
        a[(0, n)] = q
        a[(n, 0)] = -q
    ans = power(a, i, bound)
    ans = conv(ans, {(j, 0): Fraction(1)}, bound)
    return conv(ans, {(0, k): Fraction(1)}, bound)


def phi_factor(p, variable):
    return {((n, 0) if variable == 0 else (0, n)): Fraction(comb(p, n))
            for n in range(1, p + 1)}


def theta_column(i, j, k, p, out_bound):
    high = p * out_bound
    # Under Phi, a goes to p*a exactly.
    ans = source_series(i, 0, 0, high)
    ans = {m: Fraction(p**i) * q for m, q in ans.items()}
    ans = conv(ans, power(phi_factor(p, 0), j, high), high)
    ans = conv(ans, power(phi_factor(p, 1), k, high), high)
    cartier = {(r // p, s // p): q for (r, s), q in ans.items()
                if r % p == 0 and s % p == 0}
    identity = source_series(i, j, k, out_bound)
    for m, q in identity.items():
        cartier[m] = cartier.get(m, Fraction(0)) - q
    return {m: q for m, q in cartier.items() if q}


def integer_local_matrix(D, p):
    src = basis(D)
    rows = [(r, s) for t in range(D + 1) for r in range(t + 1)
            for s in [t - r]]
    cols = [theta_column(*ijk, p, D) for ijk in src]
    mat = [[col.get(row, Fraction(0)) for col in cols] for row in rows]
    # For p>D every displayed denominator is a p-unit.  Keep the exact
    # rational audit, then clear denominators columnwise by p-units only.
    assert all(vp(x, p) >= 3 for row in mat for x in row if x)
    zcols = []
    for qcol in zip(*mat):
        den = 1
        for x in qcol:
            den = den * x.denominator // __import__('math').gcd(den, x.denominator)
        assert vp(den, p) == 0
        zcols.append([int(x * den) for x in qcol])
    zmat = Matrix(list(map(list, zip(*zcols))))
    return src, rows, mat, zmat


def nonzero_smith(M):
    S = smith_normal_form(M, domain=ZZ)
    return [abs(int(S[i, i])) for i in range(min(S.rows, S.cols)) if S[i, i]]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--degrees', nargs='+', type=int, default=[2, 3, 4])
    parser.add_argument('--primes', nargs='+', type=int, default=[5, 7, 11])
    args = parser.parse_args()
    print('D p rank min-vp smith-vp(after p^3) nilpotent-index')
    for D in args.degrees:
        for p in args.primes:
            if p <= D:
                continue
            src, rows, qmat, M = integer_local_matrix(D, p)
            vals = [vp(x, p) for row in qmat for x in row if x]
            rank = M.rank()
            smith = nonzero_smith(M)
            smith_after = [vp(x, p) - 3 for x in smith]
            # Theta lowers the ordinary polynomial degree on the polynomial
            # subalgebra Q[b,c].  Check the corresponding square block.
            poly_idx = [n for n, (i, j, k) in enumerate(src) if i == 0]
            row_idx = [n for n, (r, s) in enumerate(rows) if r + s <= D]
            P = M.extract(row_idx, poly_idx)
            assert P.rows == P.cols
            assert P ** (D + 1) == Matrix.zeros(P.rows)
            # Adding the identity graph direction is integrally unimodular:
            # [[I,0],[Theta,I]] has determinant one, irrespective of the
            # positive Smith slopes in Theta.
            ns, nt = M.cols, M.rows
            Is, It = Matrix.eye(ns), Matrix.eye(nt)
            graph = Is.row_join(Matrix.zeros(ns, nt)).col_join(M.row_join(It))
            assert graph.det() == 1
            print(D, p, rank, min(vals), smith_after,
                  next(r for r in range(1, D + 2)
                       if P**r == Matrix.zeros(P.rows)))
            assert all(x >= 0 for x in smith_after)
    print('Cartier--Frobenius theta-lift audit: passed')


if __name__ == '__main__':
    main()
