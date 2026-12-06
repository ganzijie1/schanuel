"""Check rank-two quotient divisibility and the two-row LCM energy."""

import math

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


T = sp.symbols("T")


def reduced_matrix(size):
    f = sp.Poly(sp.prod(T - 2**i for i in range(1, size + 1)), T, domain=ZZ)
    g = sp.Poly(sp.prod(1 - 3**j * T for j in range(1, size + 1)), T, domain=ZZ)
    matrix = sp.zeros(size)
    for k in range(size):
        remainder = sp.rem(sp.Poly(T**k, T) * g, f)
        for i in range(size):
            matrix[i, k] = remainder.nth(i)
    return matrix


def row_products(size):
    return [
        math.prod(2**m * 3**n - 1 for n in range(1, size + 1))
        for m in range(1, size + 1)
    ]


def pair_lcm(values):
    answer = 1
    for i in range(len(values)):
        for j in range(i + 1, len(values)):
            answer = math.lcm(answer, values[i] * values[j])
    return answer


def main():
    for size in range(2, 9):
        smith = smith_normal_form(reduced_matrix(size), domain=ZZ)
        factors = [abs(int(smith[i, i])) for i in range(size)]
        lower_bound = pair_lcm(row_products(size))
        assert factors[-2] * factors[-1] % lower_bound == 0
        for i in range(size):
            for j in range(i + 1, size):
                assert factors[-2] * factors[-1] % (
                    row_products(size)[i] * row_products(size)[j]
                ) == 0

    threshold = math.log(6) / 6
    records = []
    for size in (10, 12, 16, 20, 24, 30, 36, 40):
        normalized = math.log(pair_lcm(row_products(size))) / size**3
        assert normalized > 2.5 * threshold if size >= 24 else normalized > threshold
        records.append((size, normalized, normalized / threshold))

    print("M, two-row LCM energy/M^3, ratio to threshold:")
    for record in records:
        print(record)
    print("PASS: every two-row resultant is retained by the top-two Smith product")


if __name__ == "__main__":
    main()
