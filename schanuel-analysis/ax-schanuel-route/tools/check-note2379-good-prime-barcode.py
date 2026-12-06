import collections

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


def valuation(number, prime):
    answer = 0
    while number % prime == 0:
        number //= prime
        answer += 1
    return answer


def main():
    for size in range(3, 9):
        matrix = reduced_matrix(size)
        smith = smith_normal_form(matrix, domain=ZZ)
        factors = [abs(int(smith[i, i])) for i in range(size)]

        primes = set()
        for i in range(1, size + 1):
            for j in range(1, size + 1):
                primes.update(sp.factorint(2**i * 3**j - 1))

        for prime in primes:
            prime = int(prime)
            if sp.n_order(2, prime) <= size - 1 or sp.n_order(3, prime) <= size - 1:
                continue

            smith_bars = sorted(valuation(factor, prime) for factor in factors)
            evaluation_bars = sorted(
                sum(valuation(2**i * 3**j - 1, prime) for j in range(1, size + 1))
                for i in range(1, size + 1)
            )
            assert smith_bars == evaluation_bars

            positive = [height for height in evaluation_bars if height]
            by_bars = sum(positive[:-2]) if len(positive) > 2 else 0
            by_levels = sum(
                max(sum(height >= level for height in positive) - 2, 0)
                for level in range(1, max(positive, default=0) + 1)
            )
            assert by_bars == by_levels

            # Good-prime resonances form a matching at every level.
            edges = [
                (i, j)
                for i in range(1, size + 1)
                for j in range(1, size + 1)
                if (2**i * 3**j - 1) % prime == 0
            ]
            assert len({i for i, _ in edges}) == len(edges)
            assert len({j for _, j in edges}) == len(edges)

    print("note 2379 checks passed")


if __name__ == "__main__":
    main()
