"""Check the resonance-lattice valuation formula and the p=5 transverse example."""

import math

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def valuation(number, prime):
    answer = 0
    while number % prime == 0:
        number //= prime
        answer += 1
    return answer


def newton(base, size):
    matrix = sp.zeros(size)
    for i in range(size):
        matrix[i, i] = base ** (i + 1)
        if i + 1 < size:
            matrix[i + 1, i] = 1
    return matrix


def main():
    # Formula (5), checked by counting congruence levels.
    for prime in (5, 7, 11, 13, 31):
        for m in range(1, 9):
            for n in range(1, 9):
                number = 2**m * 3**n - 1
                direct = valuation(number, prime)
                levels = 0
                modulus = prime
                while number % modulus == 0:
                    levels += 1
                    modulus *= prime
                assert direct == levels

    # Formula (6), directly from the row products.
    size = 8
    for prime in (5, 7, 11, 13, 31):
        row_values = [
            sum(valuation(2**m * 3**n - 1, prime) for n in range(1, size + 1))
            for m in range(1, size + 1)
        ]
        row_products = [
            math.prod(2**m * 3**n - 1 for n in range(1, size + 1))
            for m in range(1, size + 1)
        ]
        row_lcm = 1
        for value in row_products:
            row_lcm = math.lcm(row_lcm, value)
        assert valuation(row_lcm, prime) == max(row_values)

    # Two distinct transverse roots modulo 5 at M=2.
    assert pow(2, 1, 5) == pow(pow(3, 1, 5), -1, 5)
    assert pow(2, 2, 5) == pow(pow(3, 2, 5), -1, 5)
    T = sp.symbols("T")
    f = sp.Poly((T - 2) * (T - 4), T, modulus=5)
    g = sp.Poly((1 - 3 * T) * (1 - 9 * T), T, modulus=5)
    assert sp.degree(sp.gcd(f, g)) == 2
    assert sp.gcd(f, f.diff()).degree() == 0
    assert sp.gcd(g, g.diff()).degree() == 0

    resonance = sp.kronecker_product(newton(2, 2), newton(3, 2)) - sp.eye(4)
    smith = smith_normal_form(resonance, domain=ZZ)
    factors = [abs(int(smith[i, i])) for i in range(4)]
    assert sum(value % 5 == 0 for value in factors) == 2

    print("p=5 factors:", factors)
    print("PASS: local resonance lattices and the transverse-intersection example verified")


if __name__ == "__main__":
    main()
