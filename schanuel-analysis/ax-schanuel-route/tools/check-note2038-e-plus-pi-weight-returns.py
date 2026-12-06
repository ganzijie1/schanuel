#!/usr/bin/env python3
"""Exact audits for Note 2038's e+pi mixed kernel and weight returns."""

import math

import mpmath as mp
import sympy as sp


def derangement(n):
    return int(sp.subfactorial(n))


def moment(k, S):
    return (-1) ** k * (derangement(k) * S - math.factorial(k))


def mixed_identity_audit():
    x = sp.symbols("x", real=True)
    for k in range(8):
        A = sp.integrate(x**k * sp.exp(x - 1), (x, -sp.oo, 1))
        B = sp.integrate(x**k * sp.exp(x), (x, -sp.oo, 0))
        assert sp.simplify(A - (-1)**k * sp.subfactorial(k)) == 0
        assert sp.simplify(B - (-1)**k * sp.factorial(k)) == 0
        lhs = (sp.E + sp.pi) * A - B
        rhs = (sp.pi / sp.E) * sp.integrate(x**k * sp.exp(x),
                                            (x, -sp.oo, 1)) \
              + sp.integrate(x**k * sp.exp(x), (x, 0, 1))
        assert sp.simplify(lhs - rhs) == 0


def determinant_and_integer_audit(max_n=10):
    S = sp.symbols("S")
    contents = []
    for N in range(1, max_n + 1):
        H = sp.Matrix([[moment(i + j, S) for j in range(N)]
                       for i in range(N)])
        Delta = sp.Poly(sp.expand(H.det()), S)
        assert Delta.degree() == N
        factorial_core = math.prod(math.factorial(j) ** 2 for j in range(N))
        assert Delta.LC() == factorial_core
        assert Delta.TC() == (-1) ** N * factorial_core
        content = abs(sp.polys.polytools.terms_gcd(Delta.as_expr(), clear=False).as_coeff_Mul()[0])
        # Direct integer coefficient gcd is less representation-dependent.
        coeff_content = 0
        for coefficient in Delta.all_coeffs():
            coeff_content = math.gcd(coeff_content, abs(int(coefficient)))
        predicted = math.prod(math.factorial(j // 2) ** 2 for j in range(N))
        assert coeff_content == predicted
        contents.append((N, coeff_content, factorial_core))
    return contents


def positive_weight_return_audit(max_n=8):
    mp.mp.dps = 80
    Sval = mp.e + mp.pi
    for N in range(1, max_n + 1):
        factorial_core = mp.mpf(math.prod(math.factorial(j) ** 2
                                          for j in range(N)))
        for m in (1, 2, 3):
            H = mp.matrix(N)
            for i in range(N):
                for j in range(N):
                    k = i + j
                    H[i, j] = (-1)**k * (derangement(k) * m * Sval
                                          - math.factorial(k))
            determinant = mp.det(H)
            assert determinant > 0
            assert determinant >= (m * mp.pi) ** N * factorial_core


def same_polynomial_ledger():
    U, V, S = sp.symbols("U V S")
    # Addition collapses distinct bivariate polynomials to the same univariate
    # restriction, so it cannot recover or propagate an arbitrary F(U,V).
    F1 = U
    F2 = V
    assert sp.expand(F1.subs({U: S, V: 0}) - F2.subs({U: 0, V: S})) == 0

    # One zero at weight one does not algebraically force weights two and three.
    z = sp.symbols("z")
    G = z - S
    assert G.subs(z, S) == 0
    assert sp.expand(G.subs(z, 2 * S)) == S
    assert sp.expand(G.subs(z, 3 * S)) == 2 * S

    vandermonde = sp.Matrix([[1, 1, 1], [1, 2, 4], [1, 3, 9]])
    assert vandermonde.det() == 2


def main():
    mixed_identity_audit()
    contents = determinant_and_integer_audit()
    positive_weight_return_audit()
    same_polynomial_ledger()
    print("PASS: Note 2038 e+pi mixed-kernel/weight-return audit")
    print("  exact endpoint and positive-measure identities verified")
    print("  integral determinant polynomials and endpoint factors verified")
    print("  finite content formula verified through N=10")
    print("  Delta_N(m(e+pi)) >= (m*pi)^N prod(j!^2) for m=1,2,3")
    print("  addition collapse does not imply same-polynomial weight returns")
    print("  final audited content row:", contents[-1])


if __name__ == "__main__":
    main()
