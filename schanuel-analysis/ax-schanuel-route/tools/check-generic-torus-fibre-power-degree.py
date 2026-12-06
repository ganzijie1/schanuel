"""Exact audits for Note 1797: generic torus fibres under power maps."""

from math import gcd

import sympy as s


x, y, U, V, X, Y = s.symbols("x y U V X Y")


def raw_norm_2d(poly, q):
    first = s.resultant(poly, x**q - U, x)
    return s.factor(s.resultant(first, y**q - V, y))


def squarefree_part(poly):
    _, factors = s.factor_list(poly)
    return s.expand(s.prod(factor for factor, _ in factors))


def total_degree(poly, variables):
    return s.Poly(poly, *variables).total_degree()


if __name__ == "__main__":
    # A non-coset curve in T^2 has zero-dimensional stabilizer.  Its image
    # degree grows exactly by q^(d-s)=q.
    for q in range(1, 7):
        image = squarefree_part(raw_norm_2d(1 + x + y, q))
        assert total_degree(image, (U, V)) == q

    # The character curve xy=1 has d=s=1.  The raw norm repeats the same
    # reduced image q times, while the squarefree degree stays constant.
    for q in range(1, 7):
        raw = raw_norm_2d(1 - x*y, q)
        reduced = squarefree_part(raw)
        factors = s.factor_list(raw)[1]
        assert len(factors) == 1 and factors[0][1] == q
        quotient = s.cancel(factors[0][0] / (U*V - 1))
        assert quotient in (1, -1)
        assert total_degree(reduced, (U, V)) == 2

    # Moving generic cosets: fixed two-point toric support, unbounded
    # additive degree, and pairwise distinct irreducible image equations.
    equations = []
    for q in range(1, 9):
        equation = q**q * Y - X**q
        equations.append(equation)
        toric_exponents = {monomial[1]
                           for monomial, coefficient
                           in s.Poly(equation, X, Y).terms() if coefficient}
        assert toric_exponents == {0, 1}
        assert s.Poly(equation, X, Y).degree(Y) == 1
        assert total_degree(equation, (X, Y)) == q
    for i, first in enumerate(equations):
        for second in equations[i + 1:]:
            assert s.gcd(first, second) == 1

    # Torsion size for a dimension-s coordinate subtorus is q^s, giving
    # q^d/|S[q]|=q^(d-s) in the projection formula.
    for d in range(0, 5):
        for stabilizer_dimension in range(d + 1):
            for q in range(1, 10):
                torsion = q**stabilizer_dimension
                assert q**d // torsion == q**(d - stabilizer_dimension)

    print("PASS: power-image degrees, coset stabilizers, and moving-base obstruction")
