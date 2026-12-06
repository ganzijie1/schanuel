"""Finite exact checks for Note 781; diagnostics, not a universal proof."""

from math import gcd
from random import Random

import sympy as sp


z = sp.symbols("z")


def pade_polynomial(n: int) -> sp.Poly:
    expression = sum(
        sp.factorial(2 * n - j) // sp.factorial(n) * sp.binomial(n, j) * z**j
        for j in range(n + 1)
    )
    return sp.Poly(expression, z, domain=sp.ZZ)


def resultant_formula(n: int) -> int:
    return 2 ** (n * (n + 1)) * sp.prod(
        (2 * j - 1) ** (2 * j - 1) for j in range(1, n + 1)
    )


def homogenized_value(poly: sp.Poly, a: int, q: int) -> int:
    n = poly.degree()
    return int(sum(coefficient * a**j * q ** (n - j)
                   for (j,), coefficient in poly.terms()))


def main() -> None:
    for n in range(1, 11):
        current = pade_polynomial(n)
        previous = pade_polynomial(n - 1)
        opposite = sp.Poly(current.as_expr().subs(z, -z), z)
        wronskian = sp.expand(
            current.as_expr() * previous.as_expr().subs(z, -z)
            - opposite.as_expr() * previous.as_expr()
        )
        assert wronskian == 2 * (-1) ** (n + 1) * z ** (2 * n - 1)
        assert abs(int(sp.resultant(current.as_expr(), opposite.as_expr(), z))) == resultant_formula(n)

    random = Random(781)
    for n in range(1, 8):
        positive = pade_polynomial(n)
        negative = sp.Poly(positive.as_expr().subs(z, -z), z)
        resultant = int(resultant_formula(n))
        for _ in range(100):
            q = random.randint(1, 80)
            a = random.randint(-160, 160)
            if gcd(a, q) != 1:
                continue
            left = homogenized_value(positive, a, q)
            right = homogenized_value(negative, a, q)
            assert resultant % gcd(abs(left), abs(right)) == 0

    print("checked adjacent identities, opposite resultants, and rational-centre gcd divisibility")


if __name__ == "__main__":
    main()

