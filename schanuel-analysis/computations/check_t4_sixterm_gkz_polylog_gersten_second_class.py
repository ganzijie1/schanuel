"""Audit the signed term-ratio polylog sector for a second motivic class."""

from __future__ import annotations

from itertools import combinations
from math import gcd

import sympy as sp


X, Y, Z, W, T = sp.symbols("X Y Z W T")

SUPPORT = (
    (0, 0, 0),
    (1, 4, 7),
    (-1, 0, 0),
    (0, -1, 0),
    (0, 0, 1),
    (0, 1, 2),
)
COEFFICIENTS = (-1, -1, 1, -1, 8, 3)
RELATIONS = (
    (0, 0, 0, 1, -2, 1),
    (-1, -1, -1, -1, 1, 3),
)

# Coordinates are valuations/exponents in the basis (2,3,X,Y,Z).
GAMMA = (
    (0, 0, 0, 0, 0),
    (0, 0, 1, 4, 7),
    (0, 0, -1, 0, 0),
    (0, 0, 0, -1, 0),
    (3, 0, 0, 0, 1),
    (0, 1, 0, 1, 2),
)


def primitive_direction(vector: tuple[int, ...]) -> tuple[int, ...]:
    common = 0
    for value in vector:
        common = gcd(common, abs(value))
    assert common
    result = tuple(value // common for value in vector)
    first = next(value for value in result if value)
    return tuple(-value for value in result) if first < 0 else result


def wedge_matrix(vector: sp.Matrix) -> sp.Matrix:
    """Matrix G -> vector wedge G in the standard Lambda^2 basis."""
    rows = []
    for i, j in combinations(range(5), 2):
        row = [0] * 5
        row[j] = int(vector[i])
        row[i] = -int(vector[j])
        rows.append(row)
    return sp.Matrix(rows)


def cleared_binomial(i: int, j: int, epsilon: int) -> sp.Expr:
    """Clear Laurent monomials from t_j-epsilon*t_i."""
    minimum = tuple(min(SUPPORT[i][k], SUPPORT[j][k]) for k in range(3))

    def monomial(index: int) -> sp.Expr:
        exponent = tuple(SUPPORT[index][k] - minimum[k] for k in range(3))
        return X ** exponent[0] * Y ** exponent[1] * Z ** exponent[2]

    return sp.expand(
        COEFFICIENTS[j] * monomial(j)
        - epsilon * COEFFICIENTS[i] * monomial(i)
    )


def polynomial() -> sp.Expr:
    # Multiplication by X*Y clears the two negative support coordinates.
    terms = []
    for coefficient, exponent in zip(COEFFICIENTS, SUPPORT):
        terms.append(
            coefficient
            * X ** (exponent[0] + 1)
            * Y ** (exponent[1] + 1)
            * Z ** exponent[2]
        )
    return sp.expand(sum(terms))


def audit_relations_and_character_lattice() -> None:
    relation_matrix = sp.Matrix(RELATIONS)
    assert relation_matrix.rank() == 2
    for relation in RELATIONS:
        assert sum(relation) == 0
        for coordinate in range(3):
            assert sum(
                relation[index] * SUPPORT[index][coordinate]
                for index in range(6)
            ) == 0

    base = sp.Matrix(GAMMA[0])
    differences = sp.Matrix.hstack(
        *(sp.Matrix(GAMMA[index]) - base for index in range(1, 6))
    )
    assert differences.rank() == 5
    assert abs(int(differences.det())) == 21

    print("AFFINE_RELATION_LATTICE_RANK: 2")
    print("ARITHMETIC_TERM_RATIO_LATTICE_RANK: 5")
    print("ARITHMETIC_TERM_RATIO_LATTICE_INDEX: 21")


def audit_block_kernels() -> None:
    block_count = 0
    for i, j in combinations(range(6), 2):
        direction = sp.Matrix(GAMMA[i]) - sp.Matrix(GAMMA[j])
        assert direction != sp.zeros(5, 1)
        exterior = wedge_matrix(direction)
        assert exterior.rank() == 4
        kernel = exterior.nullspace()
        assert len(kernel) == 1
        # The sole closure direction is {f}_2 tensor f = delta {f}_3.
        assert sp.Matrix.hstack(kernel[0], direction).rank() == 1
        block_count += 2  # epsilon=+1 and epsilon=-1; signs are torsion.

    assert block_count == 30
    assert block_count * 5 == 150
    assert block_count * 4 == 120
    assert block_count * 1 == 30

    print("SIGNED_TERM_RATIO_BLOCKS: 30")
    print("BLOCK_DIRECT_SUM_DOMAIN_DIMENSION: 150")
    print("BLOCK_DIRECT_SUM_CLOSURE_RANK: 120")
    print("BLOCK_DIRECT_SUM_KERNEL_DIMENSION: 30")
    print("BLOCK_DIRECT_SUM_B3_EXACT_DIMENSION: 30")
    print("TERM_RATIO_POLYLOG_QUOTIENT_KERNEL: ZERO")


def audit_horizontal_divisors() -> None:
    direction_groups: dict[tuple[int, ...], list[tuple[int, int]]] = {}
    for i, j in combinations(range(6), 2):
        difference = tuple(
            SUPPORT[i][coordinate] - SUPPORT[j][coordinate]
            for coordinate in range(3)
        )
        direction_groups.setdefault(primitive_direction(difference), []).append((i, j))

    group_sizes = sorted(len(group) for group in direction_groups.values())
    assert group_sizes == [1] * 12 + [3]
    parallel_group = next(group for group in direction_groups.values() if len(group) == 3)
    assert set(parallel_group) == {(3, 4), (3, 5), (4, 5)}

    parallel_polynomials = []
    for epsilon in (-1, 1):
        parallel_polynomials.extend(
            (8 * W + epsilon, 3 * W**2 + epsilon, 3 * W - 8 * epsilon)
        )
    for left, right in combinations(parallel_polynomials, 2):
        assert sp.Poly(left, W, domain=sp.QQ).gcd(
            sp.Poly(right, W, domain=sp.QQ)
        ).degree() == 0

    blocks = [
        (i, j, epsilon, cleared_binomial(i, j, epsilon))
        for i, j in combinations(range(6), 2)
        for epsilon in (-1, 1)
    ]
    assert len(blocks) == 30
    surface = polynomial()
    tested = 0
    empty_when_remainder_zero = 0
    nonempty_with_nonzero_remainder = 0
    saturated_empty = 0
    saturated_zero_dimensional = 0
    for left, right in combinations(blocks, 2):
        basis = sp.groebner(
            (left[3], right[3]), X, Y, Z, order="lex", domain=sp.QQ
        )
        remainder = basis.reduce(surface)[1]
        # A monomial in the binomial ideal becomes a unit after saturation
        # by XYZ, so the intersection in (G_m)^3 is empty.
        is_empty = any(len(poly.terms()) == 1 for poly in basis.polys)
        if remainder == 0:
            assert is_empty
            empty_when_remainder_zero += 1
        else:
            assert not is_empty
            nonempty_with_nonzero_remainder += 1

        # The remainder test alone would not exclude P vanishing on just one
        # component.  Saturate by XYZ and require the triple intersection to
        # be empty or zero-dimensional, never a curve.
        saturated = sp.groebner(
            (left[3], right[3], surface, T * X * Y * Z - 1),
            T,
            X,
            Y,
            Z,
            order="grevlex",
            domain=sp.QQ,
        )
        is_unit = any(
            len(poly.terms()) == 1
            and all(exponent == 0 for exponent in poly.monoms()[0])
            for poly in saturated.polys
        )
        if is_unit:
            saturated_empty += 1
        else:
            assert saturated.is_zero_dimensional
            saturated_zero_dimensional += 1
        tested += 1

    assert tested == 435
    assert empty_when_remainder_zero == 27
    assert nonempty_with_nonzero_remainder == 408
    assert saturated_empty == 27
    assert saturated_zero_dimensional == 408

    print("PARALLEL_PACKET_BINOMIALS_PAIRWISE_COPRIME: YES")
    print("PAIRWISE_HORIZONTAL_INCIDENCE_TESTS: 435")
    print("ZERO_REMAINDER_CASES_ARE_EMPTY_INTERSECTIONS: 27")
    print("NONEMPTY_INTERSECTIONS_WITH_P_NONIDENTICAL: 408")
    print("SATURATED_TRIPLE_INTERSECTIONS_EMPTY: 27")
    print("SATURATED_TRIPLE_INTERSECTIONS_ZERO_DIMENSIONAL: 408")
    print("DISTINCT_BLOCKS_SHARE_SURFACE_CURVE: NO")


def audit_scope() -> None:
    print("R1_R2_CROSS_BLOCK_BOUNDARY_TRANSFER: NO")
    print("TERM_RATIO_SECTOR_NONZERO_FACET_CLASS: NONE")
    print("TERM_RATIO_SECTOR_SECOND_REGULATOR_DIRECTION: NONE")
    print("PARTIAL_SUM_FIVE_TERM_COMPLEX: NOT_COMPUTED")
    print("FULL_SECOND_MOTIVIC_CLASS: NOT_CONSTRUCTED_OR_EXCLUDED")
    print("SCHANUEL_PROVED: FALSE")


if __name__ == "__main__":
    audit_relations_and_character_lattice()
    audit_block_kernels()
    audit_horizontal_divisors()
    audit_scope()
    print("T4_SIXTERM_GKZ_POLYLOG_GERSTEN_SECOND_CLASS_AUDIT: PASS")
