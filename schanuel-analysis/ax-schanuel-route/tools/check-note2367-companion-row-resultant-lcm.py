"""Check the companion adjugate content formula and row-resultant LCM."""

import math

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


T = sp.symbols("T")


def reduced_data(size):
    f = sp.Poly(sp.prod(T - 2**i for i in range(1, size + 1)), T, domain=ZZ)
    g = sp.Poly(sp.prod(1 - 3**j * T for j in range(1, size + 1)), T, domain=ZZ)
    matrix = sp.zeros(size)
    for k in range(size):
        remainder = sp.rem(sp.Poly(T**k, T) * g, f)
        for i in range(size):
            matrix[i, k] = remainder.nth(i)
    return f, g, matrix


def row_products(size):
    return [
        math.prod(2**m * 3**n - 1 for n in range(1, size + 1))
        for m in range(1, size + 1)
    ]


def lcm_many(values):
    answer = 1
    for value in values:
        answer = math.lcm(answer, value)
    return answer


def main():
    for size in range(2, 9):
        f, g, matrix = reduced_data(size)
        resultant = math.prod(row_products(size))
        inverse = sp.invert(g, f)
        q = sp.rem(sp.Poly(resultant, T, domain=ZZ) * inverse, f)
        content = abs(math.gcd(*[int(q.nth(i)) for i in range(size)]))

        smith = smith_normal_form(matrix, domain=ZZ)
        factors = [abs(int(smith[i, i])) for i in range(size)]
        assert math.prod(factors[:-1]) == content
        assert resultant // content == factors[-1]
        assert factors[-1] % lcm_many(row_products(size)) == 0
        for m, row_product in enumerate(row_products(size), start=1):
            assert abs(int(q.eval(2**m))) == resultant // row_product

    threshold = math.log(6) / 6
    records = []
    for size in (6, 8, 10, 12, 14, 16, 18, 20):
        normalized = math.log(lcm_many(row_products(size))) / size**3
        assert normalized > 2 * threshold
        records.append((size, normalized))

    print("M, log row-resultant LCM/M^3:")
    for record in records:
        print(record)
    print("PASS: companion content formula and whole-row quotient divisibility verified")


if __name__ == "__main__":
    main()
