#!/usr/bin/env python3
"""Exact checks for the multilevel-theta virtual-node capacity audit."""

from fractions import Fraction
from math import factorial
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "T4-MULTILEVEL-THETA-VIRTUAL-NODE-CAPACITY-AUDIT.md"


def check_coordinate_multiple_wronskian() -> None:
    z = sp.symbols("z")
    q = 2 + 3 * z + 5 * z**2 + 7 * z**3 + 11 * z**4
    for h in range(1, 5):
        matrix = sp.Matrix(
            [
                [sp.diff(z**j * q, z, i).subs(z, 0) / factorial(i) for j in range(h)]
                for i in range(h)
            ]
        )
        assert matrix.det() == q.subs(z, 0) ** h


def check_commuting_theta_preserves_primary_support() -> None:
    # Two primary blocks with eigenvalues 2 and 5 and different nilpotent sizes.
    j2 = sp.Matrix([[2, 1, 0], [0, 2, 1], [0, 0, 2]])
    j5 = sp.Matrix([[5, 1], [0, 5]])
    s = sp.diag(j2, j5)
    theta = 3 * sp.eye(5) - 2 * s + s**2
    projector2 = sp.diag(1, 1, 1, 0, 0)
    projector5 = sp.eye(5) - projector2
    assert theta * projector2 == projector2 * theta
    assert theta * projector5 == projector5 * theta
    assert projector5 * theta * projector2 == sp.zeros(5)
    assert projector2 * theta * projector5 == sp.zeros(5)
    assert set(s.eigenvals()) == {sp.Integer(2), sp.Integer(5)}


def vandermonde(nodes):
    return sp.prod(nodes[j] - nodes[i] for i in range(len(nodes)) for j in range(i + 1, len(nodes)))


def check_compressed_virtual_node_ratio() -> None:
    for k in range(2, 8):
        for levels in range(2, 6):
            unit = list(map(sp.Integer, range(k)))
            packed = [sp.Rational(i, levels) for i in range(k)]
            ratio = sp.factor(vandermonde(packed) / vandermonde(unit))
            assert ratio == sp.Rational(1, levels ** (k * (k - 1) // 2))
            for multiplicity in range(1, 4):
                confluent_ratio = ratio ** (multiplicity**2)
                expected = sp.Rational(
                    1,
                    levels ** (multiplicity**2 * k * (k - 1) // 2),
                )
                assert confluent_ratio == expected


def check_exponent_budget() -> None:
    r = Fraction(6, 5)
    s = Fraction(3, 5)
    orbit = Fraction(33, 50)
    levels = r - orbit
    n = r + s
    assert levels == Fraction(27, 50)
    assert n == Fraction(9, 5)
    assert 2 * n == Fraction(18, 5)
    assert levels / 2 == Fraction(27, 100)
    assert Fraction(18, 5) > Fraction(52, 15)
    # One translation row has A log L scale N^(6/5) log N, below scalar u.
    assert r < Fraction(27, 20)


def determinantal_divisor(matrix: sp.Matrix, rank: int) -> int:
    from itertools import combinations

    divisor = 0
    for rows in combinations(range(matrix.rows), rank):
        for columns in combinations(range(matrix.cols), rank):
            minor = int(matrix.extract(rows, columns).det())
            divisor = int(sp.igcd(divisor, abs(minor)))
    return divisor


def rank_mod2(matrix: sp.Matrix) -> int:
    rows = [[int(entry) % 2 for entry in matrix.row(i)] for i in range(matrix.rows)]
    rank = 0
    for column in range(matrix.cols):
        pivot = next((i for i in range(rank, matrix.rows) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for i in range(matrix.rows):
            if i != rank and rows[i][column]:
                rows[i] = [a ^ b for a, b in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def check_pstar_finite_quotient_gate() -> None:
    full = sp.Matrix(
        [
            [1, 2, 6, 6, 8, 6],
            [2, 6, 0, 8, 6, 0],
            [3, 0, 0, 3, 0, 0],
            [2, 1, 2, 4, 6, 12],
            [-1, 1, 3, 2, 6, 10],
            [1, 1, 1, 2, 2, 2],
        ]
    )
    normal = smith_normal_form(full, domain=ZZ)
    smith = tuple(abs(int(normal[i, i])) for i in range(6))
    assert smith == (1, 1, 1, 1, 2, 108)
    assert abs(int(full.det())) == 216
    assert rank_mod2(full) == 4

    quotient = sp.Matrix(
        [
            [-18, -3, -28, 54, 0, 0],
            [1943, 324, 3025, -5832, 2, 0],
            [1272, 212, 1980, -3818, 1, 1],
        ]
    )
    old = full[:, :3]
    new = full[:, 3:]
    boundary = quotient * new
    assert quotient * old == sp.zeros(3)
    # Every orbit-packet column is zero in the relative cokernel.
    assert quotient * full == sp.zeros(3, 3).row_join(boundary)

    e_z = sp.eye(6)[:, 1]
    e_zw = sp.eye(6)[:, 4]
    mark2 = 9 * quotient * e_z
    mark4 = quotient * e_zw
    assert mark2 == sp.Matrix([-27, 2916, 1908])
    assert mark4 == sp.Matrix([0, 2, 1])
    assert determinantal_divisor(boundary, 3) == 216
    assert determinantal_divisor(boundary.row_join(mark2), 3) == 108
    assert determinantal_divisor(boundary.row_join(mark4), 3) == 54
    assert determinantal_divisor(boundary.row_join(mark2).row_join(mark4), 3) == 27


def check_document_contract() -> None:
    text = DOC.read_text(encoding="utf-8")
    required = (
        "THETA_JETS_CAN_INCREASE_LOCAL_RANK:                   TRUE",
        "COMMUTING_THETA_INCREASES_SEMISIMPLE_NODE_SUPPORT:    FALSE",
        "FORMAL_MULTIPLICITY_COUNTED_AS_NEW_NODES:             FORBIDDEN",
        "REQUIRED_THETA_LEVELS_PER_ORBIT_CELL:                 N^(27/50+o(1))",
        "DENSE_VIRTUAL_NODE_VANDERMONDE_PENALTY_POWER:         18/5",
        "DENSE_VIRTUAL_NODE_LEADING_CONSTANT:                  27/100",
        "HCIZ_27_OVER_100_DEFICIT_REMOVED:                     FALSE",
        "PSTAR_FULL_ORBIT_PACKET_INDEX:                        216",
        "PSTAR_ORBIT_PACKET_SURJECTS_RELATIVE_2_PRIMARY:        FALSE",
        "PSTAR_TWO_DIRECTIONS_GENERATE_RELATIVE_2_PRIMARY:      TRUE",
        "THETA_SMALL_LATTICE_TO_PSTAR_2_PRIMARY_SURJECTION:     OPEN",
        "PSTAR_RELATIVE_QUOTIENT_CAN_OWN_ORDER16_MARK:           FALSE",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for anchor in required:
        assert anchor in text, anchor


def main() -> None:
    check_coordinate_multiple_wronskian()
    check_commuting_theta_preserves_primary_support()
    check_compressed_virtual_node_ratio()
    check_exponent_budget()
    check_pstar_finite_quotient_gate()
    check_document_contract()
    print("T4_MULTILEVEL_THETA_VIRTUAL_NODE_CAPACITY: PASS")
    print("COMMUTING_THETA_SEMISIMPLE_SUPPORT_GAIN: NONE")
    print("DENSE_VIRTUAL_NODE_PENALTY: (27/100+o(1))*N^(18/5)*log(N)")
    print("SCHANUEL_PROVED: FALSE")


if __name__ == "__main__":
    main()
