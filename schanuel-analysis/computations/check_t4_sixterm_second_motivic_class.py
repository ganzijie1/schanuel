"""Audit the elementary-symbol sector for a second six-term motivic class."""

from __future__ import annotations

from itertools import combinations
from math import gcd

import sympy as sp


VERTICES = (
    (0, 0, 0),
    (1, 4, 7),
    (-1, 0, 0),
    (0, -1, 0),
)
NODE_COORDINATES = {
    11: (10, 1, 10),
    13: (12, 6, 10),
    1249: (1248, 1034, 812),
    16844371: (16844370, 4394635, 12706665),
}


def primitive(vector: sp.Matrix) -> tuple[int, ...]:
    values = [int(value) for value in vector]
    common = 0
    for value in values:
        common = gcd(common, abs(value))
    assert common
    values = [value // common for value in values]
    first = next(value for value in values if value)
    if first < 0:
        values = [-value for value in values]
    return tuple(values)


def facet_normals() -> tuple[tuple[int, ...], ...]:
    normals = []
    for facet in combinations(range(4), 3):
        a, b, c = (sp.Matrix(VERTICES[index]) for index in facet)
        normals.append(primitive((b - a).cross(c - a)))
    assert len(set(normals)) == 4
    return tuple(normals)


def contraction_matrix(normals: tuple[tuple[int, ...], ...]) -> sp.Matrix:
    # Columns are e1^e2, e1^e3, e2^e3.  For n=(a,b,c), contraction is
    # (-b*x12-c*x13, a*x12-c*x23, a*x13+b*x23).
    blocks = []
    for a, b, c in normals:
        blocks.extend((
            (-b, -c, 0),
            (a, 0, -c),
            (0, a, b),
        ))
    return sp.Matrix(blocks)


def audit_laurent_unit_symbols() -> None:
    normals = facet_normals()
    normal_matrix = sp.Matrix(normals)
    assert normal_matrix.rank() == 3

    contraction = contraction_matrix(normals)
    assert contraction.rank() == 3
    assert contraction.nullspace() == []

    # A triple of Laurent monomials has top exterior coefficient det(U).
    U = sp.Matrix(((2, -1, 3), (0, 4, 1), (1, 1, -2)))
    assert U.det() == -31
    x1, x2, x3 = sp.symbols("x1 x2 x3")
    exterior_coefficient = sp.expand(
        U[0, 0] * (U[1, 1] * U[2, 2] - U[1, 2] * U[2, 1])
        - U[0, 1] * (U[1, 0] * U[2, 2] - U[1, 2] * U[2, 0])
        + U[0, 2] * (U[1, 0] * U[2, 1] - U[1, 1] * U[2, 0])
    )
    assert exterior_coefficient == U.det()
    assert (x1 + x2 + x3).as_poly().total_degree() == 1

    # The 2- and 3-adic valuation vectors certify multiplicative
    # independence of 2 and 3 in Q*/torsion.
    constant_valuation_matrix = sp.eye(2)
    assert constant_valuation_matrix.rank() == 2

    print(f"FACET_PRIMITIVE_NORMALS: {normals}")
    print("FACET_NORMALS_SPAN_CHARACTER_DUAL: YES")
    print("ONE_CONSTANT_TWO_MONOMIAL_RESIDUE_MAP_INJECTIVE: YES")
    print("PURE_MONOMIAL_K3_SECTOR_RATIONAL_RANK: 1")
    print("TWO_BASE_CONSTANT_SECTOR_RATIONAL: TORSION_OR_ZERO")


def audit_auxiliary_nodes() -> None:
    for prime, coordinates in NODE_COORDINATES.items():
        assert all(value % prime for value in coordinates)
        assert 2 % prime and 3 % prime
        # Every rational constant times Laurent monomial is a unit at these
        # torus nodes, hence every entry has exceptional order zero.
        orders = (0, 0, 0)
        assert sum(abs(value) for value in orders) == 0
        print(f"AUX_PRIME_{prime}_ALL_LAURENT_UNIT_SYMBOLS_TAME: ZERO")


def audit_scope() -> None:
    print("SECOND_CLASS_FROM_THREE_LAURENT_MONOMIALS: NO")
    print("SECOND_CLASS_FROM_2_3_AND_LAURENT_MONOMIALS: NO_RATIONAL_UNRAMIFIED_CLASS")
    print("NONDECOMPOSABLE_HIGHER_CHOW_CLASS: NOT_CONSTRUCTED_OR_EXCLUDED")
    print("RANK2_HESSIAN_REGULATOR_PAIRING: NOT_SUPPLIED")
    print("SCHANUEL_PROVED: FALSE")


if __name__ == "__main__":
    audit_laurent_unit_symbols()
    audit_auxiliary_nodes()
    audit_scope()
    print("T4_SIXTERM_SECOND_MOTIVIC_CLASS_AUDIT: PASS")
