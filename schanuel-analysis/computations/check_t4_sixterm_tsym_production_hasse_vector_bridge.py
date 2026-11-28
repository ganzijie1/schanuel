#!/usr/bin/env python3
"""Exact TSym-to-production-Hasse vector bridge certificate."""

from math import comb

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


C = sp.Matrix(((-16, 8), (3, 9)))


def sym_matrix(matrix: sp.Matrix, h: int) -> sp.Matrix:
    """Coinvariant action on homogeneous polynomial monomials."""
    u, v = sp.symbols("u v")
    a, b, c, d = map(int, (matrix[0, 0], matrix[0, 1],
                            matrix[1, 0], matrix[1, 1]))
    images = [
        sp.Poly(sp.expand((a*u+c*v)**(h-j) * (b*u+d*v)**j), u, v)
        for j in range(h + 1)
    ]
    return sp.Matrix([
        [int(poly.coeff_monomial(u**(h-i) * v**i)) for poly in images]
        for i in range(h + 1)
    ])


def tsym_matrix(matrix: sp.Matrix, h: int) -> sp.Matrix:
    """Invariant/divided-power action in the orbit-sum basis."""
    comparison = sp.diag(*[comb(h, i) for i in range(h + 1)])
    answer = comparison.inv() * sym_matrix(matrix, h) * comparison
    assert all(value.q == 1 for value in answer)
    return answer.applyfunc(int)


def hasse_translation(h: int, tau: int) -> sp.Matrix:
    """Coefficients of the divided derivatives of F(1,T) at T=tau."""
    return sp.Matrix(h + 1, h + 1, lambda k, i:
                     comb(i, k) * tau**(i-k) if k <= i else 0)


def smith(matrix: sp.Matrix) -> tuple[int, ...]:
    normal = smith_normal_form(matrix, domain=ZZ)
    return tuple(abs(int(normal[i, i])) for i in range(min(normal.shape)))


def main() -> None:
    for h in range(0, 10):
        action = tsym_matrix(C, h)
        endpoint = hasse_translation(h, 3)

        # Taylor translation is integral and unimodular; translation by -3
        # is its exact inverse.
        assert endpoint.det() == 1
        assert endpoint.inv() == hasse_translation(h, -3)

        # Homogeneous bivariate coefficients and the dehomogenized
        # univariate coefficients have the same ordered integral dual basis.
        expected = tuple(168**i for i in range(h + 1))
        vector_pullback = endpoint * action
        assert vector_pullback.rank() == h + 1
        assert smith(vector_pullback) == expected

        # The old scalar endpoint is the first Hasse coordinate.  It is a
        # primitive projection of the vector endpoint, but has rank one.
        scalar = sp.zeros(1, h + 1)
        scalar[0, 0] = 1
        scalar_row = scalar * endpoint
        assert sp.gcd_list(list(map(int, scalar_row))) == 1
        assert scalar_row.rank() == 1
        if h > 0:
            assert scalar_row.rank() < h + 1

    print("TSYM_TO_UNIVARIATE_COEFFICIENT_LATTICE: INTEGRAL_IDENTITY")
    print("SINGLE_NODE_HASSE_TRANSLATION: UNIMODULAR")
    print("VECTOR_ENDPOINT_RANK: h+1")
    print("VECTOR_ENDPOINT_SMITH: (168^i)_(i=0..h)")
    print("SCALAR_DESCENT: PRIMITIVE_RANK_ONE_PROJECTION")
    print("SAME_ROY_OBJECT_ATTACHMENT: OPEN")
    print("ARBITRARY_RELATION_TOTALIZATION: OPEN")
    print("SCHANUEL_PROVED: FALSE")
    print("T4_SIXTERM_TSYM_PRODUCTION_HASSE_VECTOR_BRIDGE: PASS")


if __name__ == "__main__":
    main()
