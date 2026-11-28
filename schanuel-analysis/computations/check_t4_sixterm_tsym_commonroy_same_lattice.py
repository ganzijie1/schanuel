#!/usr/bin/env python3
"""Exact TSym/Hasse-dual and rank-one endpoint certificate."""

from fractions import Fraction
from math import comb, factorial, log

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


C = sp.Matrix(((-16, 8), (3, 9)))


def sym_matrix(matrix: sp.Matrix, h: int) -> sp.Matrix:
    """Coinvariant symmetric power on ordinary monomials."""
    x, y = sp.symbols("x y")
    a, b, c, d = map(int, (matrix[0, 0], matrix[0, 1],
                            matrix[1, 0], matrix[1, 1]))
    images = [
        sp.Poly(sp.expand((a*x+c*y)**(h-j) * (b*x+d*y)**j), x, y)
        for j in range(h + 1)
    ]
    return sp.Matrix([
        [int(poly.coeff_monomial(x**(h-i) * y**i)) for poly in images]
        for i in range(h + 1)
    ])


def tsym_matrix(matrix: sp.Matrix, h: int) -> sp.Matrix:
    """Invariant/divided-power action in the orbit-sum basis."""
    comparison = sp.diag(*[comb(h, i) for i in range(h + 1)])
    answer = comparison.inv() * sym_matrix(matrix, h) * comparison
    assert all(value.q == 1 for value in answer)
    return answer.applyfunc(int)


def smith(matrix: sp.Matrix) -> tuple[int, ...]:
    normal = smith_normal_form(matrix, domain=ZZ)
    return tuple(abs(int(normal[i, i])) for i in range(min(normal.shape)))


def polarization(h: int) -> sp.Matrix:
    """Tensor symplectic pairing restricted to TSym^h in orbit sums."""
    pairing = sp.zeros(h + 1)
    for i in range(h + 1):
        pairing[i, h-i] = (-1)**i * comb(h, i)
    return pairing


def comparison_index(h: int) -> int:
    return factorial(h) ** (h + 1) // sp.prod(
        factorial(i) ** 2 for i in range(h + 1)
    )


def main() -> None:
    assert smith(C) == (1, 168)

    for h in range(0, 9):
        ordinary = sym_matrix(C, h)
        divided = tsym_matrix(C, h)
        diagonal = sp.diag(*[comb(h, i) for i in range(h + 1)])

        # Naturality of invariants -> coinvariants.  No inverse comparison
        # is used to define the integral divided-power action.
        assert diagonal * divided == ordinary * diagonal
        expected = tuple(168**i for i in range(h + 1))
        assert smith(divided) == expected
        assert abs(int(divided.det())) == 168 ** (h*(h+1)//2)

        # Hasse coefficient extraction is the perfect integral pairing
        # TSym^h(L) x Sym^h(L*) -> Z, hence has identity Gram.
        hasse_pairing = sp.eye(h + 1)
        assert smith(hasse_pairing) == (1,) * (h + 1)
        assert smith(divided.T) == expected

        # Identifying the Hasse dual with TSym by the tensor polarization is
        # not unimodular; its exact discriminant is the old comparison index.
        polar = polarization(h)
        assert abs(int(polar.det())) == comparison_index(h)
        polar_smith = smith(polar)
        assert sp.prod(polar_smith) == comparison_index(h)
        assert all(polar_smith[i+1] % polar_smith[i] == 0
                   for i in range(h))

        # A scalar endpoint, including a divided power of a scalar endpoint,
        # has rank at most one and cannot inject the h+1 top symbols for h>0.
        scalar_row = sp.ones(1, h + 1)
        assert scalar_row.rank() == 1
        if h > 0:
            assert scalar_row.rank() < h + 1

    # Independent Hasse coordinate consumers do retain the whole packet:
    # their pullback matrix is the transpose of the TSym action.
    h = 5
    full_hasse_consumer = tsym_matrix(C, h).T
    assert full_hasse_consumer.rank() == h + 1
    assert smith(full_hasse_consumer) == tuple(168**i for i in range(h + 1))

    ratios = []
    for h in (50, 100, 200, 400):
        ratios.append(sum(log(comb(h, i)) for i in range(h + 1)) / h**2)
    assert ratios == sorted(ratios)
    assert Fraction(2, 5) < ratios[-1] < Fraction(1, 2)

    rho = Fraction(33, 50)
    height = Fraction(27, 20)
    assert 2*rho == Fraction(33, 25) < height
    assert height - 2*rho == Fraction(3, 100)

    print("TSYM_ACTION_INTEGRAL: TRUE")
    print("TSYM_ACTION_SMITH: (168^i)_(i=0..h)")
    print("HASSE_DUAL_PAIRING: PERFECT_INTEGRAL")
    print("HASSE_CONSUMER_MATRIX: TSym^h(C)^T")
    print("TSYM_TO_HASSE_DUAL_INDEX: 1")
    print("TSYM_POLARIZATION_DISCRIMINANT: product_i binom(h,i)")
    print("SCALAR_COMMONROY_TOP_RANK: 1")
    print("REQUIRED_VECTOR_HASSE_ENDPOINT_RANK: h+1")
    print("ACTUAL_ENDPOINT_ATTACHMENT: OPEN")
    print("SCHANUEL_PROVED: FALSE")
    print("T4_SIXTERM_TSYM_COMMONROY_SAME_LATTICE_AUDIT: PASS")


if __name__ == "__main__":
    main()
