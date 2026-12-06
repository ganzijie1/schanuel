import itertools
import math

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


T = sp.symbols("T")


def multiplication_matrix(f, g):
    size = f.degree()
    matrix = sp.zeros(size)
    for k in range(size):
        remainder = sp.rem(sp.Poly(T**k, T) * g, f)
        for i in range(size):
            matrix[i, k] = remainder.nth(i)
    return matrix


def quadratic_subresultant(f, g):
    return sp.Poly(
        [h for h in sp.subresultants(f, g, T) if sp.degree(h, T) <= 2][0],
        T,
        domain=ZZ,
    )


def coefficients(poly):
    return [int(poly.nth(i)) for i in range(3)]


def main():
    threshold = math.log(6) / 3
    for size in range(3, 11):
        f2 = sp.Poly(sp.prod(T - 2**i for i in range(1, size + 1)), T, domain=ZZ)
        g3 = sp.Poly(sp.prod(1 - 3**j * T for j in range(1, size + 1)), T, domain=ZZ)
        f3 = sp.Poly(sp.prod(T - 3**j for j in range(1, size + 1)), T, domain=ZZ)
        g2 = sp.Poly(sp.prod(1 - 2**i * T for i in range(1, size + 1)), T, domain=ZZ)

        sx = smith_normal_form(multiplication_matrix(f2, g3), domain=ZZ)
        sy = smith_normal_form(multiplication_matrix(f3, g2), domain=ZZ)
        factors_x = [abs(int(sx[i, i])) for i in range(size)]
        factors_y = [abs(int(sy[i, i])) for i in range(size)]
        assert factors_x == factors_y
        bottom = math.prod(factors_x[:-2])

        cx = coefficients(quadratic_subresultant(f2, g3))
        cy = coefficients(quadratic_subresultant(f3, g2))
        six_content = math.gcd(*(abs(value) for value in cx + cy))
        assert six_content % bottom == 0

        # In this exact range a single cross pair already realizes the content.
        cross_gcds = [math.gcd(abs(x), abs(y)) for x in cx for y in cy]
        assert min(cross_gcds) == six_content

    # The simple discriminant bound is already above threshold at size 12.
    size = 12
    f2 = sp.Poly(sp.prod(T - 2**i for i in range(1, size + 1)), T, domain=ZZ)
    g3 = sp.Poly(sp.prod(1 - 3**j * T for j in range(1, size + 1)), T, domain=ZZ)
    qx = quadratic_subresultant(f2, g3)
    c, b, a = coefficients(qx)
    discriminant = b * b - 4 * a * c
    assert math.log(abs(discriminant)) / (2 * size**3) > threshold

    print("note 2382 checks passed")


if __name__ == "__main__":
    main()
