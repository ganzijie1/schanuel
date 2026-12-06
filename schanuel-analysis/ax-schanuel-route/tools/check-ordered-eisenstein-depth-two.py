#!/usr/bin/env python3
"""Source, Smith, contact and height audit for Note 1493."""

from fractions import Fraction
from math import gcd, log

from sympy import Matrix, divisor_sigma
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def coeff(n, k, c=2):
    return int(divisor_sigma(n, k-1)) - (
        c**k * int(divisor_sigma(n//c, k-1)) if n % c == 0 else 0)


def smith(M):
    S = smith_normal_form(M, domain=ZZ)
    return [abs(int(S[i, i])) for i in range(min(S.rows, S.cols))
            if S[i, i]]


def kron_rows(A, pairs):
    out = []
    for r, s in pairs:
        x, y = map(int, A.row(r-1))
        u, v = map(int, A.row(s-1))
        out.append([x*u, x*v, y*u, y*v])
    return Matrix(out)


def iterated_coeff(a, b, n):
    return sum(Fraction(a[n-s-1] * b[s-1], n*s)
               for s in range(1, n))


pairs_to_test = ((2, 4), (4, 6), (8, 10), (8, 12), (10, 14), (8, 18))
N = 8
# Reversal symmetric/antisymmetric coordinates have only the fixed
# polarization discriminant two; there is no odd trace discriminant.
reversal_split = Matrix([[1, 0, 0, 0], [0, 1, 1, 0],
                         [0, 1, -1, 0], [0, 0, 0, 1]])
assert smith(reversal_split) == [1, 1, 1, 2]
print('weights M depth1-SNF tensor-SNF target-content commutator-content '
      'unit-contact logH1/logH2 target-logH')
for k, ell in pairs_to_test:
    f = [coeff(n, k) for n in range(1, N+1)]
    g = [coeff(n, ell) for n in range(1, N+1)]
    M = 0
    for x, y in zip(f, g):
        M = gcd(M, abs(y-x))
    assert M > 0
    h = [(y-x)//M for x, y in zip(f, g)]
    assert all(x + M*z == y for x, y, z in zip(f, g, h))

    A0 = Matrix(list(map(list, zip(f, g))))
    A = Matrix(list(map(list, zip(f, h))))
    s0, ss = smith(A0), smith(A)
    assert s0 == [1, M]
    assert ss == [1, 1]

    rectangle = [(r, s) for r in range(1, N+1) for s in range(1, N+1)]
    K0 = kron_rows(A0, rectangle)
    K = kron_rows(A, rectangle)
    sk0, sk = smith(K0), smith(K)
    assert sk0 == [1, M, M, M*M]
    assert sk == [1, 1, 1, 1]

    # Old ordered basis is ff,fg,gf,gg.  In the saturated basis f,h,
    # g=f+Mh.  The symmetric logarithm-product seed and commutator become:
    target = [2, -M, -M, 0]
    commutator = [0, M, -M, 0]
    target_content = gcd(2, M)
    assert gcd(gcd(abs(target[0]), abs(target[1])), abs(target[2])) == target_content
    assert gcd(abs(commutator[1]), abs(commutator[2])) == M

    # Find the first total-degree Ferrers truncation which is already a
    # saturated rank-four ordered tensor lattice.
    unit_contact = None
    for T in range(2, 2*N+1):
        tri = [(r, s) for r in range(1, N+1) for s in range(1, N+1)
               if r+s <= T]
        KT = kron_rows(A, tri)
        if KT.rank() == 4 and smith(KT) == [1, 1, 1, 1]:
            unit_contact = T
            break
    assert unit_contact is not None

    # Ordered iterated q-integrals retain the exact symmetric shuffle seed.
    # I_uv+I_vu=I_u I_v, checked coefficientwise through q^N.
    F = [Fraction(x, n) for n, x in enumerate(f, 1)]
    G = [Fraction(x, n) for n, x in enumerate(g, 1)]
    for n in range(2, N+1):
        Iff = iterated_coeff(f, f, n)
        Ifg = iterated_coeff(f, g, n)
        Igf = iterated_coeff(g, f, n)
        product_fg = sum(Fraction(f[r-1], r) * Fraction(g[n-r-1], n-r)
                         for r in range(1, n))
        assert Ifg + Igf == product_fg
        target_iterated = 4*Iff-Ifg-Igf
        target_product = sum(2*F[r-1]*F[n-r-1]-F[r-1]*G[n-r-1]
                             for r in range(1, n))
        assert target_iterated == target_product

    H1 = max(abs(x) for row in A.tolist() for x in row)
    H2 = max(abs(x) for row in K.tolist() for x in row)
    assert H2 == H1*H1
    primitive_target_height = max(abs(x//target_content) for x in target)
    assert primitive_target_height == max(1, M//target_content)
    print((k, ell), M, s0, sk0, target_content, M, unit_contact,
          f'{log(max(H1,1)):.3f}/{log(max(H2,1)):.3f}',
          f'{log(primitive_target_height):.3f}')

print('ordered Eisenstein depth-two audit: passed')
