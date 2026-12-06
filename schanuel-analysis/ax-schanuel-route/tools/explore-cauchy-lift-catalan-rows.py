#!/usr/bin/env python3
"""Finite Cauchy-lift experiments with the Catalan Chebyshev rows."""

import argparse
from math import factorial, gcd, lcm

import mpmath as mp
import sympy as sp


t, y, s = sp.symbols("t y s")


def catalan_rows(n: int, g: int, h: int, c_parameter: int):
    p_rows, d_rows = [], []
    for r in range(n):
        degree = abs(r-g)
        p = sp.cancel((1-t)**h*t**(c_parameter-1)
                      * sp.chebyshevt(degree, 1/t))
        if r == g:
            d = sp.Integer(0)
        else:
            sign = 1 if r > g else -1
            d = sp.cancel(sign*(1-t)**h*t**(c_parameter-1)
                          * sp.chebyshevu(degree-1, 1/t))
        p_rows.append(sp.Poly(sp.expand(p), t, domain=sp.ZZ))
        d_rows.append(sp.Poly(sp.expand(d), t, domain=sp.ZZ))
    return p_rows, d_rows


def endpoint(poly: sp.Poly, at: int) -> int:
    if poly.is_zero:
        return 0
    expression = poly.as_expr()
    total = 0
    for order in range(poly.degree()+1):
        total += (-1)**order*sp.diff(expression, t, order).subs(t, at)
    return int(total)


def endpoint_matrices(rows, length: int):
    ua = sp.zeros(len(rows), length)
    ub = sp.zeros(len(rows), length)
    for r, row in enumerate(rows):
        for m in range(length):
            product_poly = sp.Poly(row.as_expr()*t**m, t, domain=sp.ZZ)
            ua[r, m] = endpoint(product_poly, 1)
            ub[r, m] = endpoint(product_poly, 0)
    return ua, ub


def beta_matrix(n: int, length: int, b: int, q: int):
    return sp.Matrix(length, n, lambda m, k:
                     sp.Rational(factorial(b+k+m)*factorial(q),
                                 factorial(b+k+m+q+1)))


def integral_polynomial(expression):
    polynomial = sp.Poly(sp.cancel(expression), s, domain=sp.QQ)
    denominator = 1
    for coefficient in polynomial.all_coeffs():
        denominator = lcm(denominator, int(coefficient.q))
    integer = sp.Poly(sp.expand(denominator*polynomial.as_expr()), s,
                      domain=sp.ZZ)
    content = 0
    for coefficient in integer.all_coeffs():
        content = gcd(content, abs(int(coefficient)))
    primitive = sp.Poly(integer.as_expr()/content, s, domain=sp.ZZ)
    return primitive, content, denominator


def logabs_at(polynomial: sp.Poly, point):
    value = mp.mpf(0)
    for coefficient in polynomial.all_coeffs():
        value = value*point+int(coefficient)
    return mp.log(abs(value))


def experiment(n: int, b: int, q: int, g: int, h: int,
               c_parameter: int, length: int):
    p_rows, d_rows = catalan_rows(n, g, h, c_parameter)
    pa, pb = endpoint_matrices(p_rows, length)
    da, db = endpoint_matrices(d_rows, length)
    v = beta_matrix(n, length, b, q)
    w = beta_matrix(n, length, b+1, q)

    standard = (s*pa-pb)*v
    split = s*pa*v-db*w
    two_channel = (s*pa-pb)*v + (s*da-db)*w
    outputs = []
    for name, matrix in (("P-lambda", standard), ("P-D-split", split),
                         ("P-D-two-channel-lambda", two_channel)):
        determinant = sp.cancel(matrix.det(method="domain-ge"))
        if determinant == 0:
            outputs.append((name, "ZERO", matrix.rank(), None))
            continue
        primitive, content, denominator = integral_polynomial(determinant)
        energy = logabs_at(primitive, mp.e+mp.pi)/(n*n)
        outputs.append((name, mp.nstr(energy, 14), matrix.rank(),
                        (primitive.degree(), content, denominator,
                         tuple(int(c) for c in primitive.all_coeffs()))))

    # Exact rationality ledger: delta_k clears every beta moment in column k.
    deltas = []
    for k in range(n):
        delta = 1
        for m in range(length):
            delta = lcm(delta, int(v[m, k].q), int(w[m, k].q))
        deltas.append(delta)
    print({"parameters": (n, b, q, g, h, c_parameter, length),
           "P_support": [(row.degree(), min(row.monoms())[0]) for row in p_rows],
           "D_zero_rows": [r for r, row in enumerate(d_rows) if row.is_zero],
           "column_denominators": deltas,
           "outputs": outputs})
    return outputs


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--precision", type=int, default=180)
    args = parser.parse_args()
    mp.mp.dps = args.precision
    # Ratio-preserving toys: a=b+q, L=n+a, C=L+g.
    toys = [
        (3, 1, 1, 1, 1),
        (4, 1, 1, 1, 1),
        (5, 1, 1, 1, 1),
        (6, 1, 1, 1, 1),
        (6, 2, 1, 1, 1),
        (8, 1, 1, 1, 1),
        (8, 2, 1, 1, 1),
    ]
    for n, b, q, g, h in toys:
        a = b+q
        length = n+a
        c_parameter = length+g
        experiment(n, b, q, g, h, c_parameter, length)


if __name__ == "__main__":
    main()
