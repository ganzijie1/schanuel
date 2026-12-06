#!/usr/bin/env python3
"""Exact checks for Note 2010's branch/conormal threshold."""

import sympy as sp


def translated_parabola():
    tau, p = sp.symbols("tau p")
    k1, k2 = sp.symbols("k1 k2", integer=True)
    x1, x2 = sp.symbols("x1 x2")
    F = x2-x1**2
    shifted = sp.expand(F.subs({x1: tau+p*k1, x2: tau**2+p*k2}))
    assert shifted == p*k2-2*p*k1*tau-p**2*k1**2
    assert shifted.subs({k1: 0, k2: 1}) == p
    gradient = [sp.diff(F, x1).subs(x1, tau), sp.diff(F, x2)]
    assert gradient == [-2*tau, 1]
    assert sp.Matrix(gradient).jacobian([tau]).rank() == 1


def integer_grid_interpolation():
    for variables in range(1, 5):
        for degree in range(0, 6):
            V = sp.Matrix([
                [sp.Integer(point)**power for power in range(degree+1)]
                for point in range(degree+1)
            ])
            assert V.det() != 0
            tensor_det = V.det() ** (
                variables * (degree+1)**(variables-1))
            assert tensor_det != 0


def primitive_cofactor_normal():
    for n in range(2, 9):
        K = sp.zeros(n, n-1)
        for i in range(n-1):
            K[i, i] = i+1
            K[n-1, i] = i+2
        assert K.rank() == n-1
        cofactors = []
        for i in range(n):
            minor = K.copy()
            minor.row_del(i)
            cofactors.append((-1)**i * minor.det())
        c = sp.Matrix(cofactors)
        assert c != sp.zeros(n, 1)
        assert K.T*c == sp.zeros(n-1, 1)
        assert len(K.T.nullspace()) == 1


def rank_threshold():
    for n in range(2, 10):
        for r in range(n+1):
            dimension = n-r
            if r < n-1:
                assert dimension-1 > 0
            elif r == n-1:
                assert dimension == 1
            else:
                assert dimension == 0


def full_periodicity_kills_polynomial():
    x = sp.symbols("x")
    for degree in range(1, 8):
        coeffs = sp.symbols(f"c0:{degree+1}")
        f = sum(coeffs[j]*x**j for j in range(degree+1))
        difference = sp.Poly(sp.expand(f.subs(x, x+1)-f), x)
        solution = sp.solve(difference.all_coeffs(), coeffs[1:], dict=True)
        assert solution == [{c: 0 for c in coeffs[1:]}]


def main():
    translated_parabola()
    integer_grid_interpolation()
    primitive_cofactor_normal()
    rank_threshold()
    full_periodicity_kills_polynomial()
    print("Note 2010 branch/conormal audit: PASS")


if __name__ == "__main__":
    main()
