"""Audit the reduced resultant presentation and the two finite no-go tests."""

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
    return f, g, matrix


def axis_return(size):
    return math.prod(2**k - 1 for k in range(1, size + 1)) * math.prod(
        3**k - 1 for k in range(1, size + 1)
    )


def main():
    records = []
    for size in range(2, 11):
        f, g, matrix = reduced_matrix(size)
        smith = smith_normal_form(matrix, domain=ZZ)
        factors = [abs(int(smith[i, i])) for i in range(size)]
        resultant = math.prod(2**m * 3**n - 1 for m in range(1, size + 1) for n in range(1, size + 1))
        assert math.prod(factors) == resultant

        smaller = math.prod(factors[:-1])
        if size <= 5:
            assert smaller <= axis_return(size)
        if size == 6:
            assert smaller > axis_return(size)

        disc_gcd = math.gcd(
            abs(int(sp.discriminant(f.as_expr(), T))),
            abs(int(sp.discriminant(g.as_expr(), T))),
        )
        assert disc_gcd % smaller != 0
        records.append(
            (
                size,
                math.log(factors[-1]) / size**3,
                math.log(smaller) / size**3,
            )
        )

    threshold = math.log(6) / 6
    assert all(largest > threshold for _, largest, _ in records)
    print("M, log largest/M^3, log remaining product/M^3:")
    for record in records:
        print(record)
    print("PASS: reduced resultant spectrum and both finite no-go tests verified")


if __name__ == "__main__":
    main()
