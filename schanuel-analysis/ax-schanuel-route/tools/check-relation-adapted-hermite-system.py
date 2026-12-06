#!/usr/bin/env python3
"""Exact finite checks for Note 1823."""

import math
from functools import reduce

import sympy as sp


z, x, y = sp.symbols("z x y")
E = sp.exp(z)
G = sp.log(1 + z)


def vanishing_order(expr, limit=30):
    s = sp.series(expr, z, 0, limit).removeO().expand()
    for k in range(limit):
        if sp.expand(s).coeff(z, k) != 0:
            return k
    raise AssertionError("order exceeds check limit")


def lcm_denominators(poly):
    denoms = [sp.denom(c) for c in sp.Poly(poly, x).all_coeffs()]
    return reduce(sp.ilcm, denoms, 1)


def sylvester_resultant(f, g):
    """Direct determinant with f-shift rows followed by g-shift rows."""
    F, Gp = sp.Poly(f, x), sp.Poly(g, x)
    m, n = F.degree(), Gp.degree()
    fc, gc = F.all_coeffs(), Gp.all_coeffs()
    rows = []
    for i in range(n):
        rows.append([0] * i + fc + [0] * (n - 1 - i))
    for i in range(m):
        rows.append([0] * i + gc + [0] * (m - 1 - i))
    return sp.factor(sp.Matrix(rows).det())


def check_case(P, expected_mu, T):
    p = P.subs({x: E, y: G})
    mu = vanishing_order(p)
    assert mu == expected_mu
    B = y**mu
    q = sp.series(B.subs(y, G) / p, z, 0, T).removeO()

    # H(X) is the degree < T Taylor polynomial of -q(log X) at X=1.
    phi = sp.series(q.subs(z, sp.log(x)), x, 1, T).removeO()
    H = -sp.expand(phi)
    A_on_curve = B.subs(y, G) + p * H.subs(x, E)
    assert vanishing_order(A_on_curve, mu + T + 2) >= mu + T

    # The quotient norm is B^r.  The raw Sylvester resultant also contains
    # the leading-X coefficient of P to the new X-degree of A.
    A = sp.expand(B + P * H)
    r = sp.degree(P, x)
    dA = sp.degree(A, x)
    lc = sp.LC(sp.Poly(P, x))
    expected = sp.expand(lc**dA * B**r)
    direct = sylvester_resultant(P, A)
    assert sp.simplify(direct / expected) == 1
    # SymPy 1.13.1 returns the opposite orientation in these deg(P)=1
    # samples.  Record that convention explicitly rather than hiding it.
    sympy_ratio = sp.simplify(sp.resultant(P, A, x) / direct)
    assert sympy_ratio in (1, -1)
    return mu, sp.degree(H, x), lcm_denominators(H)


def check_mixed_kernel(P, mu, T=4, I=4, J=3, K=3):
    """Check ambient IJ mixed columns and the quotient by H-only kernels."""
    p = P.subs({x: E, y: G})
    hcols = [E**i * G**j for i in range(I) for j in range(J)]
    bcols = [sp.series(G**(mu + v) / p, z, 0, T).removeO()
             for v in range(K)]

    def jet_column(expr):
        ser = sp.series(expr, z, 0, T).removeO().expand()
        return [sp.factorial(t) * ser.coeff(z, t) for t in range(T)]

    Hmat = sp.Matrix.hstack(*[sp.Matrix(jet_column(c)) for c in hcols])
    Full = sp.Matrix.hstack(Hmat, *[sp.Matrix(jet_column(c)) for c in bcols])
    M = I * J
    assert Hmat.rank() == T
    assert Full.rank() == T
    assert M - Hmat.rank() == M - T
    assert M + K - Full.rank() == M + K - T

    ns = Full.nullspace()
    projected = sp.Matrix.hstack(*[v[M:, :] for v in ns])
    assert projected.rank() == K
    # For K=1 this says explicitly that an affine/nonhomogeneous lift with
    # scalar c != 0 exists, rather than merely an H-only kernel vector.


def check_rank_and_content(T):
    V = sp.Matrix([[i**t for i in range(T)] for t in range(T)])
    assert V.rank() == T
    expected = math.prod(math.factorial(k) for k in range(T))
    assert abs(int(V.det())) == expected

    # Falling-factorial rows turn V into a triangular matrix with k! diagonal.
    W = sp.Matrix(
        [[math.prod(range(i - k + 1, i + 1)) if i >= k else 0
          for i in range(T)] for k in range(T)]
    )
    assert W.det() == expected


def main():
    samples = [
        (x + y + 1, 0),             # P(1,0) != 0
        (x - 1 + y, 1),             # simple zero at (1,0)
        (x - 1 - y, 2),             # linear terms cancel along the curve
    ]
    records = []
    for P, mu in samples:
        for T in (3, 5, 7):
            records.append((P, T, check_case(P, mu, T)))
        check_mixed_kernel(P, mu)
        check_mixed_kernel(P, mu, K=1)
        # A genuinely mixed finite sample with T>I but T<IJ.  This is
        # diagnostic only; Note 1823 does not extrapolate it to all sizes.
        check_mixed_kernel(P, mu, T=8, I=3, J=3, K=2)
    # Nonmonic leading-X coefficient: the direct Sylvester determinant
    # contains lc(P)^deg(A), whereas the quotient norm is B^r.
    check_case((y + 2) * x + y + 1, 0, 5)
    for T in range(1, 9):
        check_rank_and_content(T)

    for P, T, (mu, degree, denominator) in records:
        print(f"P={P}, T={T}: mu={mu}, deg(H)={degree}, denom={denominator}")
    print("PASS: mu-splitting, mixed quotient ranks, content, and resultant normalization.")


if __name__ == "__main__":
    main()
