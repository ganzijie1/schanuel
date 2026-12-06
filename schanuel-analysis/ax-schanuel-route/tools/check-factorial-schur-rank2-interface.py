#!/usr/bin/env python3
"""Exact Smith/adjugate/compound audit for Note 1450."""

from itertools import combinations
from math import gcd

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


x = sp.symbols("x")


def remainder_matrix(D):
    N = (D + 1) * (D + 2) // 2
    P = sp.Poly(1, x, domain=ZZ)
    for q in range(D + 1):
        P *= sp.Poly(x - q, x, domain=ZZ) ** (D - q + 1)

    transform = sp.zeros(N)
    remainders = []
    falling = sp.Poly(1, x, domain=ZZ)
    maximum = D * (D + 1)
    for k in range(maximum + 1):
        if k < N:
            for degree in range(N):
                transform[degree, k] = falling.nth(degree)
        remainders.append(falling.rem(P))
        falling *= sp.Poly(x - k, x, domain=ZZ)
    inverse = transform.inv()

    degrees = sorted(i * (D + 1) + j for i in range(D + 1)
                     for j in range(D + 1 - i))
    columns = []
    for degree in degrees:
        monomial = sp.Matrix([remainders[degree].nth(k) for k in range(N)])
        column = inverse * monomial
        assert all(value.q == 1 for value in column)
        columns.append(column)
    return sp.Matrix.hstack(*columns)


def smith_diagonal(matrix):
    normal = smith_normal_form(matrix, domain=ZZ)
    return [abs(int(normal[k, k])) for k in range(normal.rows)]


def rank_mod_prime(matrix, prime):
    return sp.polys.matrices.DomainMatrix.from_list_sympy(
        matrix.rows, matrix.cols,
        [[int(value) % prime for value in matrix.row(i)]
         for i in range(matrix.rows)]
    ).convert_to(sp.GF(prime)).rank()


def gcd_entries(matrix):
    value = 0
    for entry in matrix:
        value = gcd(value, abs(int(entry)))
    return value


def selected_second_compound(matrix):
    """All 2-minors for D<=3; exact determinantal divisor is enough at D=4."""
    pairs = list(combinations(range(matrix.rows), 2))
    return sp.Matrix([[matrix.extract(rows, columns).det()
                       for columns in pairs] for rows in pairs])


def main():
    expected = {
        1: [1, 1, 1],
        2: [1, 1, 1, 1, 1, 11],
        3: [1, 1, 1, 1, 1, 1, 1, 1, 1, 2030316],
        4: [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1,
            4, 783454018531576229568],
    }
    expected_primes = {
        2: [11],
        3: [2, 3, 71, 2383],
        4: [2, 3, 127, 677, 48449, 36280337],
    }

    for D in range(1, 5):
        C = remainder_matrix(D)
        diagonal = smith_diagonal(C)
        assert diagonal == expected[D]
        assert abs(int(C.det())) == sp.prod(diagonal)

        # Determinantal divisors governing second cofactors and adjugate.
        delta_n_minus_2 = sp.prod(diagonal[:-2])
        delta_n_minus_1 = sp.prod(diagonal[:-1])
        assert delta_n_minus_2 == 1
        adjugate_content = gcd_entries(C.adjugate())
        assert adjugate_content == delta_n_minus_1

        # The second compound is primitive in every checked case.  Building
        # it in the small cases also checks the compound convention directly.
        if D <= 3:
            compound = selected_second_compound(C)
            assert gcd_entries(compound) == sp.prod(diagonal[:2]) == 1

        if D >= 2:
            factors = sp.factorint(abs(int(C.det())))
            assert sorted(factors) == expected_primes[D]
            for prime in factors:
                corank = C.rows - rank_mod_prime(C, prime)
                predicted = sum(value % prime == 0 for value in diagonal)
                assert corank == predicted
                adj_rank = rank_mod_prime(C.adjugate(), prime)
                assert adj_rank == (1 if corank == 1 else 0)
                if corank >= 2:
                    assert D == 4 and prime == 2 and corank == 2

        print(f"D={D}: SNF={diagonal}, adj-content={adjugate_content}, "
              f"Delta_(N-2)={delta_n_minus_2}")

    print("PASS: no canonical rank-2 Yoneda carrier appears through D=4")


if __name__ == "__main__":
    main()
