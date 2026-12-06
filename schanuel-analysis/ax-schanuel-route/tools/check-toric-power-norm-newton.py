"""Exact audits for Note 1792: toric power norms and Newton polytopes."""

from itertools import product
from math import gcd

import sympy as s


x, y, U, V = s.symbols("x y U V")


def support(poly, variables):
    return {tuple(monomial) for monomial, coefficient
            in s.Poly(s.expand(poly), *variables).terms() if coefficient}


def vertices_2d(points):
    """Andrew hull, sufficient for the exact two-variable packets."""
    points = sorted(set(points))
    if len(points) <= 1:
        return tuple(points)

    def cross(o, a, b):
        return ((a[0] - o[0]) * (b[1] - o[1])
                - (a[1] - o[1]) * (b[0] - o[0]))

    lower = []
    for point in points:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], point) <= 0:
            lower.pop()
        lower.append(point)
    upper = []
    for point in reversed(points):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], point) <= 0:
            upper.pop()
        upper.append(point)
    return tuple(lower[:-1] + upper[:-1])


def scaled_hull(poly, variables, scale):
    return set((scale * a, scale * b) for a, b in vertices_2d(support(poly, variables)))


def raw_norm_2d(poly, q):
    first = s.resultant(poly, x**q - U, x)
    return s.factor(s.resultant(first, y**q - V, y))


def squarefree_part(poly):
    _, factors = s.factor_list(poly)
    return s.expand(s.prod(factor for factor, _ in factors))


def stabilizer_count(exponents, q):
    return sum(all(sum(z[i] * exponent[i] for i in range(len(z))) % q == 0
                   for exponent in exponents)
               for z in product(range(q), repeat=len(exponents[0])))


if __name__ == "__main__":
    # Smith-form stabilizer counts, including nonsaturated support lattices.
    packets = [
        ([(1, 0), (0, 1)], 2, (1, 1)),
        ([(2, 0), (0, 2)], 2, (2, 2)),
        ([(2, 0), (0, 3)], 2, (2, 3)),
        ([(1, 1)], 1, (1,)),
    ]
    for exponents, rank, invariants in packets:
        n = len(exponents[0])
        for q in range(1, 13):
            predicted = q**(n - rank)
            for invariant in invariants:
                predicted *= gcd(q, invariant)
            assert stabilizer_count(exponents, q) == predicted

    examples = [
        # F, support-difference rank, Smith invariants.
        (1 + x + y, 2, (1, 1)),
        (1 + x**2 + y**2, 2, (2, 2)),
        (1 - x*y, 1, (1,)),
    ]
    for F, rank, invariants in examples:
        P_vertices = set(vertices_2d(support(F, (x, y))))
        for q in (2, 3):
            G = raw_norm_2d(F, q)
            radical = squarefree_part(G)
            h = q**(2 - rank)
            for invariant in invariants:
                h *= gcd(q, invariant)

            # Raw norm: Newt(G)=q^(n-1) Newt(F), here n=2.
            assert set(vertices_2d(support(G, (U, V)))) \
                == {(q * a, q * b) for a, b in P_vertices}

            # The raw factor multiplicity is exactly the deck stabilizer.
            factor_data = s.factor_list(G)[1]
            assert len(factor_data) == 1
            assert factor_data[0][1] == h
            assert s.expand(radical - factor_data[0][0]) == 0

            # Squarefree scaling q^(n-1)/h, allowing a rational scale whose
            # product with this particular polytope is integral.
            square_vertices = set(vertices_2d(support(radical, (U, V))))
            assert {(h * a, h * b) for a, b in square_vertices} \
                == {(q * a, q * b) for a, b in P_vertices}

    # Diagnostic explicit identities.
    assert raw_norm_2d(1 + x**2 + y**2, 2) == (1 + U + V)**4
    assert raw_norm_2d(1 - x*y, 2) == (U*V - 1)**2
    assert raw_norm_2d(1 - x*y, 3) == (U*V - 1)**3

    print("PASS: raw norms, stabilizer multiplicities, and squarefree Newton scaling")
