#!/usr/bin/env python3
"""Exact small-D checks for Note 1465's Hermite-cardinal inverse bounds."""

from math import comb, factorial

import sympy as sp


def coefficient_l1(poly, x, degree):
    p = sp.Poly(sp.expand(poly), x, domain=sp.QQ)
    return sum(abs(p.nth(q)) for q in range(degree + 1))


def cardinal_data(D, j, x):
    m = D + 1
    z = sp.symbols("z")
    M = sp.prod((x - h) ** m for h in range(D + 1) if h != j)
    a = sp.expand(M).subs(x, j)
    R = sp.cancel(M / a)
    U = sp.prod(
        (1 + z / sp.Integer(j - h)) ** (-m)
        for h in range(D + 1)
        if h != j
    )
    Useries = sp.series(U, z, 0, m).removeO()
    return R, [sp.expand(Useries).coeff(z, s) for s in range(m)]


def cardinal_polynomial(D, j, k, x, data):
    m = D + 1
    R, ucoeff = data
    trunc = sum(ucoeff[s] * (x - j) ** s for s in range(m - k))
    return sp.Poly(sp.expand(R * (x - j) ** k / factorial(k) * trunc), x,
                   domain=sp.QQ).as_expr()


def check_D(D):
    m = D + 1
    r = m * m
    labels = [(j, k) for j in range(m) for k in range(m)]
    A = sp.Matrix([
        [0 if q < k else factorial(q) // factorial(q - k) * j ** (q - k)
         for j, k in labels]
        for q in range(r)
    ])
    Ainv = A.inv()
    Cinv = Ainv * sp.diag(*[factorial(q) for q in range(r)])
    x = sp.symbols("x")
    data = {j: cardinal_data(D, j, x) for j in range(m)}

    for row, (j, k) in enumerate(labels):
        H_from_inverse = sum(Ainv[row, q] * x ** q for q in range(r))
        H_from_crt = cardinal_polynomial(D, j, k, x, data[j])
        assert sp.expand(H_from_inverse - H_from_crt) == 0
        for h in range(m):
            for ell in range(m):
                value = sp.diff(H_from_crt, x, ell).subs(x, h)
                assert value == int(h == j and ell == k)

    max_A = max(abs(v) for v in Ainv)
    max_C = max(abs(v) for v in Cinv)
    central = comb(D + 1, (D + 1) // 2)
    U_A = central ** (D + 1) * (D + 1) * comb(r - 2, D) * (D + 1) ** D
    assert max_A <= U_A
    assert max_C <= factorial(r - 1) * U_A

    endpoint = abs(Cinv[labels.index((0, D)), r - 1])
    witness = sp.Rational(factorial(r - 1), factorial(D) * factorial(D) ** (D + 1))
    assert endpoint == witness

    max_cardinal_l1 = max(
        coefficient_l1(sum(Ainv[row, q] * x ** q for q in range(r)), x, r - 1)
        for row in range(r)
    )
    assert max_cardinal_l1 <= U_A
    max_C_row_sum = max(sum(abs(Cinv[row, q]) for q in range(r))
                        for row in range(r))
    assert max_C_row_sum <= factorial(r - 1) * U_A
    print(
        f"D={D}, r={r}, max|A^-1|={max_A}, "
        f"max|C^-1|={max_C}, endpoint={endpoint}"
    , flush=True)


def main():
    for D in range(1, 5):
        check_D(D)
    print("PASS: Hermite cardinal inverse and quadratic-logarithmic bound")


if __name__ == "__main__":
    main()
