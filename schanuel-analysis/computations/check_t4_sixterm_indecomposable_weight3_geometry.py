#!/usr/bin/env python3
"""Exact geometry and lattice checks for the six-term weight-three search."""

from __future__ import annotations

from collections import Counter
from itertools import combinations
from math import gcd

import sympy as sp


VERTICES = (
    (0, 0, 0),
    (1, 4, 7),
    (-1, 0, 0),
    (0, -1, 0),
)

# Characters of G=(Z/7)^2 on (u0,u1,u2,u3).  The quotient torus has
# character lattice equal to the original six-term lattice.
CHARACTERS = ((0, 0), (1, 0), (6, 3), (0, 1))
PURE_EXPONENTS = (
    (7, 0, 0, 0),
    (0, 7, 0, 0),
    (0, 0, 7, 0),
    (0, 0, 0, 7),
)
INTERIOR_EXPONENTS = ((1, 1, 1, 4), (2, 2, 2, 1))


def primitive(values: sp.Matrix) -> sp.Matrix:
    entries = [int(value) for value in values]
    common = 0
    for value in entries:
        common = gcd(common, abs(value))
    assert common
    entries = [value // common for value in entries]
    return sp.Matrix(entries)


def outward_normals() -> tuple[sp.Matrix, ...]:
    vertices = [sp.Matrix(vertex) for vertex in VERTICES]
    answer = []
    for face in combinations(range(4), 3):
        opposite = next(index for index in range(4) if index not in face)
        a, b, c = (vertices[index] for index in face)
        normal = primitive((b - a).cross(c - a))
        if normal.dot(vertices[opposite] - a) > 0:
            normal = -normal
        answer.append(normal)
    return tuple(answer)


def character(exponents: tuple[int, ...]) -> tuple[int, int]:
    return tuple(
        sum(exponents[i] * CHARACTERS[i][j] for i in range(4)) % 7
        for j in range(2)
    )


def negative_hirzebruch_jung(n: int, a: int) -> tuple[int, ...]:
    answer = []
    while a:
        quotient = (n + a - 1) // a
        answer.append(quotient)
        n, a = a, quotient * a - n
    return tuple(answer)


def chain_matrix(chain: tuple[int, ...]) -> sp.Matrix:
    size = len(chain)
    matrix = sp.zeros(size)
    for i, value in enumerate(chain):
        matrix[i, i] = -value
        if i:
            matrix[i - 1, i] = matrix[i, i - 1] = 1
    return matrix


def audit_toric_cover() -> None:
    vertices = [sp.Matrix(vertex) for vertex in VERTICES]
    volume = abs(sp.Matrix.hstack(*(vertices[i] - vertices[0] for i in (1, 2, 3))).det())
    assert volume == 7

    normals = outward_normals()
    cone_indices = []
    for vertex in range(4):
        incident = [normal for face, normal in zip(combinations(range(4), 3), normals) if vertex in face]
        cone_indices.append(abs(int(sp.Matrix.hstack(*incident).det())))
    assert cone_indices == [49] * 4
    assert sum(normals, sp.zeros(3, 1)) == sp.zeros(3, 1)

    assert all(character(exponents) == (0, 0) for exponents in PURE_EXPONENTS)
    assert all(character(exponents) == (0, 0) for exponents in INTERIOR_EXPONENTS)

    # The residue form transforms by the determinant character.  Hence a
    # cubic numerator must have character minus sum(q_i)=(0,3).
    determinant_character = tuple(sum(q[j] for q in CHARACTERS) % 7 for j in range(2))
    assert determinant_character == (0, 4)
    invariant_residue_numerators = []
    for a in range(4):
        for b in range(4 - a):
            for c in range(4 - a - b):
                exponents = (a, b, c, 3 - a - b - c)
                if tuple((x + y) % 7 for x, y in zip(character(exponents), determinant_character)) == (0, 0):
                    invariant_residue_numerators.append(exponents)
    assert invariant_residue_numerators == [(0, 0, 0, 3), (1, 1, 1, 0)]

    print("NORMAL_FAN_MAXIMAL_CONE_INDICES: 49,49,49,49")
    print("PROJECTIVE3_COVER_GROUP: (Z/7)^2")
    print("PROJECTIVE3_COVER_DEGREE: 7")
    print("INVARIANT_H20_NUMERATORS:", invariant_residue_numerators)


def audit_quotient_singularities() -> tuple[int, int]:
    local_types = []
    equality_lines = []
    for i, j in combinations(range(4), 2):
        difference = tuple((CHARACTERS[i][k] - CHARACTERS[j][k]) % 7 for k in range(2))
        generator = (difference[1], -difference[0] % 7)
        equality_lines.append({
            tuple((multiple * x) % 7 for x in generator)
            for multiple in range(1, 7)
        })
        others = [index for index in range(4) if index not in (i, j)]
        weights = []
        for index in others:
            relative = tuple((CHARACTERS[index][k] - CHARACTERS[i][k]) % 7 for k in range(2))
            weights.append(sum(relative[k] * generator[k] for k in range(2)) % 7)
        assert all(weights)
        normalized = weights[1] * pow(weights[0], -1, 7) % 7
        local_types.append(normalized)

    equality_elements = set().union(*equality_lines)
    assert len(equality_elements) == 36
    assert Counter(local_types) == Counter({5: 3, 6: 3})

    # A smooth degree-seven surface has Euler number d(d^2-4d+6)=189.
    # Every equality element fixes seven points of the surface; the twelve
    # remaining nonidentity elements fix no point.  Burnside gives e=9.
    cover_euler = 7 * (7**2 - 4 * 7 + 6)
    quotient_euler = (cover_euler + 36 * 7) // 49
    assert cover_euler == 189 and quotient_euler == 9

    chains = [negative_hirzebruch_jung(7, value) for value in local_types]
    assert Counter(chains) == Counter({(2, 2, 3): 3, (2, 2, 2, 2, 2, 2): 3})
    blocks = [chain_matrix(chain) for chain in chains]
    exceptional_rank = sum(block.rows for block in blocks)
    exceptional_discriminant = 1
    for block in blocks:
        assert abs(int(block.det())) == 7
        exceptional_discriminant *= abs(int(block.det()))
    assert exceptional_rank == 27
    assert exceptional_discriminant == 7**6
    assert exceptional_discriminant % 3 == 1

    resolved_euler = quotient_euler + exceptional_rank
    pg, q = 2, 0
    h11 = resolved_euler - 2 + 4 * q - 2 * pg
    chi_o = 1 - q + pg
    canonical_square = 12 * chi_o - resolved_euler
    b2 = resolved_euler - 2 + 4 * q
    assert (resolved_euler, h11, canonical_square, b2) == (36, 30, 0, 34)

    ns_lower, ns_upper = exceptional_rank + 1, h11
    transcendental_lower = b2 - ns_upper
    transcendental_upper = b2 - ns_lower
    assert (ns_lower, ns_upper) == (28, 30)
    assert (transcendental_lower, transcendental_upper) == (4, 6)

    print("QUOTIENT_SINGULARITIES: 3x1/7(1,5) + 3x1/7(1,6)")
    print("EXCEPTIONAL_CHAIN_RANK: 27")
    print("EXCEPTIONAL_DISCRIMINANT: 7^6")
    print("EXCEPTIONAL_LATTICE_AT_3: UNIMODULAR")
    print("RESOLUTION_HODGE: pg=2,q=0,h11=30,b2=34")
    print("RESOLUTION_C2_K2: 36,0")
    print("NS_RANK_INTERVAL: [28,30]")
    print("TRANSCENDENTAL_RANK_INTERVAL: [4,6]")
    return exceptional_rank, h11


def audit_weight_and_next_matrix() -> None:
    # Motivic degree/twist bookkeeping.  The desired class is CH^3(S,3),
    # whereas the standard indecomposable surface cycle is CH^2(S,1).
    desired = (3, 3)  # H_M degree, twist
    ch2_1 = (2 * 2 - 1, 2)
    assert desired == (3, 3)
    assert ch2_1 == (3, 2) and ch2_1 != desired
    # Cupping CH^2(S,1) with a base unit raises both degree and twist.
    assert (ch2_1[0] + 1, ch2_1[1] + 1) == (4, 3)

    # At p=3, |G|=49 is a unit.  The averaging projector introduces no
    # denominator, and ord_7(3)=6 gives the unramified splitting degree.
    assert gcd(49, 3) == 1
    order = next(k for k in range(1, 7) if pow(3, k, 7) == 1)
    assert order == 6

    print("DESIRED_GROUP: CH^3(S,3)=H_M^3(S,Z(3))")
    print("CLASSICAL_INDECOMPOSABLE_SURFACE_GROUP: CH^2(S,1)=H_M^3(S,Z(2))")
    print("CH2_1_TIMES_BASE_UNIT: H_M^4(S,Z(3)), NOT_THE_DESIRED_GROUP")
    print("SUSLIN_K3_IND_DIRECT_SUPPLIER: NO_DUE_TO_WEIGHT_MISMATCH")
    print("P3_GROUP_AVERAGING_PROJECTOR: INTEGRAL")
    print("P3_CHARACTER_SPLITTING_UNRAMIFIED_DEGREE: 6")
    print("NEXT_GERSTEN_MATRIX: NON_BOOLEAN_NORM_PENCIL_BOUNDARY")
    print("NEXT_NYGAARD_MATRIX: CONE_D3_PLUS_TWO_REGULATOR_COLUMNS")
    print("SECOND_WEIGHT3_CLASS: NOT_CONSTRUCTED")
    print("SCHANUEL_PROVED: FALSE")


def audit_report_contract() -> None:
    from pathlib import Path

    text = (Path(__file__).resolve().parents[1] / "T4-SIXTERM-INDECOMPOSABLE-WEIGHT3-GEOMETRY-AUDIT.md").read_text(encoding="utf-8")
    required = (
        "TRANSCENDENTAL_RANK_INTERVAL: [4,6]",
        "CH^2(S,1) does not directly supply the missing class",
        "M_norm",
        "M_syn,xi,eta",
        "SECOND_WEIGHT3_CLASS: NOT_CONSTRUCTED",
        "SCHANUEL_PROVED: FALSE",
    )
    for needle in required:
        assert needle in text, needle


if __name__ == "__main__":
    audit_toric_cover()
    audit_quotient_singularities()
    audit_weight_and_next_matrix()
    audit_report_contract()
    print("T4_SIXTERM_INDECOMPOSABLE_WEIGHT3_GEOMETRY_AUDIT: PASS")
