#!/usr/bin/env python3
"""Finite checks for Note 1448's relative Yoneda/Hasse interface."""

from math import factorial, gcd

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def valuation(n, prime):
    n = abs(int(n))
    out = 0
    while n and n % prime == 0:
        n //= prime
        out += 1
    return out


def triangle(D):
    L = D + 1
    return sorted(((i, j) for i in range(D + 1) for j in range(D + 1 - i)),
                  key=lambda z: z[0] * L + z[1])


def integer_hasse_matrix(D):
    x = sp.symbols("x")
    L = D + 1
    rows = triangle(D)
    cols = triangle(D)
    data = []
    for i, j in rows:
        k = i * L + j
        falling = sp.prod(x - a for a in range(k))
        data.append([sp.diff(falling, x, p).subs(x, q) for p, q in cols])
    return sp.Matrix(data)


def confluent_vandermonde(D):
    multiplicity = [D - q + 1 for q in range(D + 1)]
    within = sp.prod(factorial(a) for m in multiplicity for a in range(m))
    across = sp.prod(
        (r - q) ** (multiplicity[q] * multiplicity[r])
        for q in range(D + 1) for r in range(q + 1, D + 1)
    )
    return int(within * across)


def main():
    p, mu, c = sp.symbols("p mu c")
    Q = sp.Matrix([[mu, -c], [0, p]])
    assert sp.factor(Q.det()) == p * mu
    assert set(Q) - {0} == {p, mu, -c}  # generators of Fitt_1

    # DVR Smith exponents: d1=min(r,s,h), d1+d2=r+s.
    prime = 2
    for r, s, h in [(2, 5, 0), (2, 5, 1), (2, 5, 4), (4, 3, 8)]:
        M = sp.Matrix([[prime**s, -(prime**h)], [0, prime**r]])
        S = smith_normal_form(M, domain=ZZ)
        diagonal = [abs(int(S[i, i])) for i in range(2)]
        exponents = sorted(valuation(z, prime) for z in diagonal)
        assert exponents == sorted([min(r, s, h), r + s - min(r, s, h)])
        assert sum(exponents) == r + s

    # In Z, (a):(b)=(a/gcd(a,b)); cancel the paid p exactly once.
    paid, residual = 12, 35
    total = paid * residual
    assert total // gcd(total, paid) == residual
    for cv in [1, 6, 10]:
        first_fitting_gcd = gcd(gcd(paid, residual), cv)
        transmitted_gcd = paid * first_fitting_gcd
        assert transmitted_gcd // gcd(transmitted_gcd, paid) == first_fitting_gcd

    # The integer Hasse matrix has determinant V_D Psi_D.
    expected_psi = {1: 1, 2: 11, 3: 2030316}
    for D, psi in expected_psi.items():
        B = integer_hasse_matrix(D)
        V = confluent_vandermonde(D)
        assert abs(int(B.det())) == V * psi
        assert abs(int(B.det())) // gcd(abs(int(B.det())), V) == psi

    # First-order chain-map identity over dual numbers.
    q0, n = sp.symbols("q0 n")
    B = sp.eye(2)
    Q0 = sp.diag(q0, n)
    N = sp.Matrix([[0, -1], [0, 0]])
    U0, V0 = Q0, sp.eye(2)
    U1, V1 = N, sp.zeros(2)
    assert B * U0 == V0 * Q0
    assert B * U1 - V1 * Q0 == V0 * N

    # A concrete two-sided Schur identity.
    b, q, x, y = sp.symbols("b q x y", nonzero=True)
    bordered = sp.Matrix([[b, x], [y, q]])
    schur = q - y * (1 / b) * x
    assert sp.simplify(bordered.det() - b * schur) == 0
    assert sp.Matrix([[b]]).adjugate()[0, 0] == 1

    print("Q_c keeps det/Fitt_0 fixed while Fitt_1 records the Yoneda entry")
    print("DVR Smith exponents redistribute but preserve their total")
    print("relative colon cancellation removes the paid principal factor once")
    print("B_D has residual Psi_D for D=1,2,3")
    print("first-order chain-map and Schur-complement identities verified")


if __name__ == "__main__":
    main()
