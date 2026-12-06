"""Exact finite-scale height audit for the three-channel Pluecker packet."""

from math import gcd, log
from functools import reduce

import sympy as sp

from check_three_channel_pade_frame import pair, rows, x


def shifted_derivative(poly, order):
    for _ in range(order):
        poly = sp.diff(poly, x) + poly
    return sp.expand(poly)


def primitive_integer_polynomial(poly):
    polynomial = sp.Poly(poly, x, domain=sp.QQ)
    denominator = sp.ilcm(*[term.q for term in polynomial.all_coeffs()])
    coefficients = [int(term * denominator) for term in polynomial.all_coeffs()]
    content = reduce(gcd, (abs(value) for value in coefficients if value), 0)
    coefficients = [value // content for value in coefficients]
    return sp.Poly.from_list(coefficients, gens=x), denominator // content


def packet(L, m):
    N = 2 * L - m - 2
    us = [L - j for j in range(m + 3)]
    basis = [pair(u, N - u) for u in us]
    matrix = sp.Matrix([[rows(u, N, m)[r] for u in us]
                        for r in range(m + 3)])
    channels = []
    for index in range(3):
        target = sp.zeros(m + 3, 1)
        target[index] = 1
        weights = matrix.inv() * target
        channels.append(tuple(sp.expand(sum(w * pq[j]
                                             for w, pq in zip(weights, basis)))
                              for j in range(2)))
    A = [sp.Matrix([[sp.diff(P, x, k) for P, _ in channels]])
         for k in range(3)]
    B = [sp.Matrix([[shifted_derivative(Q, k) for _, Q in channels]])
         for k in range(3)]
    return [sp.expand(sp.Matrix.vstack(A[k], B[k], B[ell]).det())
            for k in range(3) for ell in range(3) if k != ell]


def main():
    print("L m log_height/(LlogL) -log|primitive_G(1)|/(LlogL)")
    for m in (0, 1, 2):
        for L in range(max(4, m + 3), 15):
            candidates = []
            for value in packet(L, m):
                if value == 0:
                    continue
                primitive, _ = primitive_integer_polynomial(value)
                coeffs = primitive.all_coeffs()
                height = log(max(abs(int(c)) for c in coeffs))
                at_one = abs(int(primitive.eval(1)))
                if at_one:
                    smallness = -log(at_one)
                    candidates.append((height, smallness))
            height, smallness = min(candidates, key=lambda item: item[0])
            scale = L * log(L)
            print(L, m, f"{height / scale:.6f}", f"{smallness / scale:.6f}")


if __name__ == "__main__":
    main()
