#!/usr/bin/env python3
"""Exact content and high-precision energy for proportional Laguerre overlap.

Rows are I={0,...,n-1}, columns J={q,...,q+n-1}, and
    D_(n,q)(s)=det(s A_(I,J)-B_(I,J)).
The monic integral Laguerre basis is ell_j=j! L_j(-x).
"""

import argparse
from fractions import Fraction
from math import factorial, gcd

import mpmath as mp
import sympy as sp


S = sp.symbols("s")


def t_exact(m: int) -> Fraction:
    """L_m^(-1)(-1)."""
    if m == 0:
        return Fraction(1)
    ans = Fraction(0)
    for k in range(1, m + 1):
        ans += Fraction(sp.binomial(m - 1, k - 1), factorial(k))
    return ans


def connection_exact(size: int) -> sp.Matrix:
    ts = [t_exact(m) for m in range(size)]
    return sp.Matrix(size, size, lambda i, a:
                     0 if a > i else
                     sp.Rational(factorial(i), factorial(a))
                     * sp.Rational(ts[i-a].numerator, ts[i-a].denominator))


def exact_cross(n: int, q: int):
    size = q + n
    c = connection_exact(size)
    d = sp.diag(*[factorial(a)**2 for a in range(size)])
    rows = list(range(n))
    cols = list(range(q, q+n))
    return (c*d*c.T).extract(rows, cols), d.extract(rows, cols)


def polynomial_content(n: int, q: int):
    a, b = exact_cross(n, q)
    polynomial = sp.Poly((S*a-b).det(method="domain-ge"), S)
    assert all(polynomial.nth(k) == 0 for k in range(q))
    reduced = sp.Poly(sp.cancel(polynomial.as_expr()/S**q), S)
    coefficients = [abs(int(v)) for v in reduced.all_coeffs() if v]
    content = 0
    for value in coefficients:
        content = gcd(content, value)
    return reduced, content


def t_values(size: int):
    values = [mp.mpf(1)]
    for m in range(1, size):
        values.append(mp.fsum(mp.binomial(m-1, k-1)/mp.factorial(k)
                              for k in range(1, m+1)))
    return values


def normalized_cross(n: int, q: int):
    """A/(i!j!) and B/(i!j!), avoiding huge factorial entries."""
    ts = t_values(q+n)
    a = mp.matrix(n)
    b = mp.matrix(n)
    for ii in range(n):
        for jj in range(n):
            j = q + jj
            a[ii, jj] = mp.fsum(ts[ii-k]*ts[j-k]
                                for k in range(min(ii, j)+1))
            b[ii, jj] = mp.mpf(1) if ii == j else mp.mpf(0)
    return a, b


def logabs_determinant(n: int, q: int, point):
    a, b = normalized_cross(n, q)
    matrix = point*a-b
    determinant = mp.det(matrix)
    scale = (mp.fsum(mp.loggamma(i+1) for i in range(n))
             + mp.fsum(mp.loggamma(q+j+1) for j in range(n)))
    return scale + mp.log(abs(determinant)), mp.sign(determinant)


def exact_table(nmax: int, all_q: bool, selected: set[int] | None = None):
    print("# exact: n q r content content/F_n reduced_degree "
          "v2 v3 v5 v7 logcontent/n^2 reduced_primitive_energy")
    for n in range(2, nmax+1):
        if selected is not None and n not in selected:
            continue
        f_n = sp.prod(factorial(j)**2 for j in range(n))
        overlaps = (range(1, n+1) if all_q else
                    sorted(set([1, max(1, n//4), max(1, n//2),
                                max(1, 3*n//4), n])))
        for r in overlaps:
            q = n-r
            reduced, content = polynomial_content(n, q)
            quotient = sp.Rational(content, f_n)
            logabs, _ = logabs_determinant(n, q, mp.e+mp.pi)
            primitive = (logabs-q*mp.log(mp.e+mp.pi)-mp.log(content))/(n*n)
            valuations = []
            for prime in (2, 3, 5, 7):
                value, valuation = content, 0
                while value % prime == 0:
                    value //= prime
                    valuation += 1
                valuations.append(valuation)
            print(n, q, r, content, quotient, reduced.degree(),
                  *valuations,
                  mp.nstr(mp.log(content)/(n*n), 14),
                  mp.nstr(primitive, 14))


def numeric_table(nmax: int, ratios: list[mp.mpf]):
    point = mp.e + mp.pi
    print("# numeric: n rho q r logabs/n^2 sign")
    for n in range(4, nmax+1, 2):
        for rho in ratios:
            r = min(n, max(1, int(mp.nint(rho*n))))
            q = n-r
            value, sign = logabs_determinant(n, q, point)
            print(n, mp.nstr(rho, 5), q, r,
                  mp.nstr(value/(n*n), 14), int(sign))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--exact-nmax", type=int, default=8)
    parser.add_argument("--numeric-nmax", type=int, default=40)
    parser.add_argument("--precision", type=int, default=160)
    parser.add_argument("--exact-all-q", action="store_true")
    parser.add_argument("--exact-n-values", default="")
    parser.add_argument("--overlap-ratios", default="0.1,0.25,0.5,0.75,1")
    args = parser.parse_args()
    mp.mp.dps = args.precision
    ratios = [mp.mpf(v) for v in args.overlap_ratios.split(",")]
    if args.exact_nmax:
        selected = ({int(v) for v in args.exact_n_values.split(",") if v}
                    or None)
        exact_table(args.exact_nmax, args.exact_all_q, selected)
    if args.numeric_nmax:
        numeric_table(args.numeric_nmax, ratios)


if __name__ == "__main__":
    main()
