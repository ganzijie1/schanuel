#!/usr/bin/env python3
"""Exact checks for the weight-three z=1/3 coproduct/owner audit."""

from fractions import Fraction
from itertools import combinations
from math import gcd

import sympy as sp


def s_unit_vector(q: Fraction) -> sp.Matrix:
    """Return the (v_2,v_3) vector; the sign is torsion and is discarded."""
    n = abs(q.numerator)
    d = q.denominator
    out = []
    for p in (2, 3):
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        while d % p == 0:
            d //= p
            e -= 1
        out.append(e)
    assert n == 1 and d == 1
    return sp.Matrix(out)


def boundary_coefficient(q: Fraction) -> int:
    """Coefficient of (1-q) wedge q in e_2 wedge e_3."""
    return int(sp.Matrix.hstack(s_unit_vector(1 - q), s_unit_vector(q)).det())


def smith_invariants_rank_two(matrix: sp.Matrix) -> tuple[int, int]:
    entries = [abs(int(x)) for x in matrix if x]
    d1 = 0
    for x in entries:
        d1 = gcd(d1, x)
    minors = []
    for i, j in combinations(range(matrix.rows), 2):
        minors.append(abs(int(matrix.extract([i, j], [0, 1]).det())))
    determinantal_divisor_2 = 0
    for x in minors:
        determinantal_divisor_2 = gcd(determinantal_divisor_2, x)
    return d1, determinantal_divisor_2 // d1


def main() -> None:
    z = Fraction(1, 3)
    vz = s_unit_vector(z)
    v1z = s_unit_vector(1 - z)
    assert tuple(vz) == (0, -1)
    assert tuple(v1z) == (1, -1)
    assert boundary_coefficient(z) == -1

    # delta {z}_3 = {z}_2 tensor z.  After applying the weight-two
    # boundary, its coefficient in (e2 wedge e3) tensor U is this row.
    single_cobracket_row = boundary_coefficient(z) * vz
    assert tuple(single_cobracket_row) == (0, 1)
    assert sp.Matrix([list(single_cobracket_row)]).rank() == 1

    # Classical symbol: -(1-z) tensor z tensor z.  It is a pure tensor.
    symbol = sp.MutableDenseNDimArray.zeros(2, 2, 2)
    for i in range(2):
        for j in range(2):
            for k in range(2):
                symbol[i, j, k] = -v1z[i] * vz[j] * vz[k]
    nonzero_symbol_entries = {
        (i, j, k): int(symbol[i, j, k])
        for i in range(2)
        for j in range(2)
        for k in range(2)
        if symbol[i, j, k]
    }
    assert nonzero_symbol_entries == {(0, 1, 1): -1, (1, 1, 1): 1}
    for mode in range(3):
        # Every mode flattening of a nonzero pure tensor has rank one.
        rows = 2
        cols = 4
        flat = sp.zeros(rows, cols)
        for i in range(2):
            for j in range(2):
                for k in range(2):
                    idx = (i, j, k)
                    row = idx[mode]
                    other = [idx[t] for t in range(3) if t != mode]
                    col = 2 * other[0] + other[1]
                    flat[row, col] = symbol[i, j, k]
        assert flat.rank() == 1

    # The S_3 orbit of z under permutations of {0,1,infinity}.
    orbit = [
        Fraction(1, 3),
        Fraction(2, 3),
        Fraction(3, 1),
        Fraction(3, 2),
        Fraction(-1, 2),
        Fraction(-2, 1),
    ]
    rows = []
    for q in orbit:
        rows.append(list(boundary_coefficient(q) * s_unit_vector(q)))
    orbit_matrix = sp.Matrix(rows)
    assert orbit_matrix == sp.Matrix(
        [[0, 1], [1, -1], [0, 1], [1, -1], [-1, 0], [-1, 0]]
    )
    assert orbit_matrix.rank() == 2
    assert smith_invariants_rank_two(orbit_matrix) == (1, 1)
    orbit_gram = orbit_matrix.T * orbit_matrix
    assert orbit_gram == sp.Matrix([[4, -2], [-2, 4]])
    assert sorted(orbit_gram.eigenvals()) == [2, 6]

    # Same-owner stacking below I_2 has exact normalized beta^2=3/7.
    stacked_gram = sp.eye(2) + orbit_gram
    assert sorted(stacked_gram.eigenvals()) == [3, 7]
    beta_squared = sp.Rational(3, 7)
    assert beta_squared < 1

    # A direct nonlinear contraction of the symbol gives the cubic
    # f=-(x-y)y^2.  Its Hessian is indefinite whenever log(3) != 0.
    x, y = sp.symbols("x y", real=True)
    f = -(x - y) * y**2
    hessian = sp.hessian(f, (x, y))
    assert hessian == sp.Matrix([[0, -2 * y], [-2 * y, -2 * x + 6 * y]])
    assert sp.factor(hessian.det()) == -4 * y**2

    print("PASS: single {1/3}_3 cobracket has label rank one")
    print("PASS: classical trilogarithm symbol is a rank-one pure tensor")
    print("PASS: full S3 orbit spans rank two but has same-owner beta^2=3/7")
    print("PASS: direct cubic-symbol Hessian is indefinite at log(3) != 0")
    print("T4_WEIGHT3_ONE_THIRD_COPRODUCT=PASS")


if __name__ == "__main__":
    main()
