"""Exact endpoint data for the true-log mixed-radix determinant."""

from math import factorial

import sympy as sp


x = sp.symbols("x")


def falling(n):
    out = sp.Integer(1)
    for r in range(n):
        out *= x - r
    return sp.expand(out)


def endpoint_matrix(D):
    L = D + 1
    shape = [(i, j) for i in range(D + 1)
             for j in range(D + 1 - i)]
    shape.sort(key=lambda ij: ij[0] * L + ij[1])
    degrees = [i * L + j for i, j in shape]
    polynomials = {n: falling(n) for n in degrees}
    matrix = sp.Matrix(
        len(shape), len(shape),
        lambda r, c: sp.diff(polynomials[degrees[r]], x, shape[c][0]).subs(
            x, shape[c][1]) / factorial(degrees[r]),
    )
    return shape, degrees, matrix


def main():
    for D in range(1, 6):
        shape, degrees, matrix = endpoint_matrix(D)
        determinant = sp.factor(matrix.det())
        numerator, denominator = sp.fraction(determinant)
        integer_det = sp.factor(determinant * sp.prod(factorial(n) for n in degrees))
        print({
            "D": D,
            "N": len(shape),
            "degrees": degrees,
            "det": determinant,
            "num_factor": sp.factorint(abs(int(numerator))),
            "den_factor": sp.factorint(int(denominator)),
            "integer_det_factor": sp.factorint(abs(int(integer_det))),
        })


if __name__ == "__main__":
    main()
