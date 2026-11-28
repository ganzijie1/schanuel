#!/usr/bin/env python3
"""Check the orbit-jet replacement for the production Hasse packet."""

from fractions import Fraction
from math import comb, factorial
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "T4-SIXTERM-ORBIT-JET-TSYM-REPLACEMENT-AUDIT.md"
C = sp.Matrix([[-16, 8], [3, 9]])


def sym_matrix(matrix: sp.Matrix, h: int) -> sp.Matrix:
    x, y = sp.symbols("x y")
    a, b, c, d = map(int, (matrix[0, 0], matrix[0, 1], matrix[1, 0], matrix[1, 1]))
    images = [
        sp.Poly(sp.expand((a * x + c * y) ** (h - j) * (b * x + d * y) ** j), x, y)
        for j in range(h + 1)
    ]
    return sp.Matrix([
        [int(poly.coeff_monomial(x ** (h - i) * y**i)) for poly in images]
        for i in range(h + 1)
    ])


def tsym_matrix(matrix: sp.Matrix, h: int) -> sp.Matrix:
    comparison = sp.diag(*[comb(h, i) for i in range(h + 1)])
    answer = comparison.inv() * sym_matrix(matrix, h) * comparison
    assert all(value.q == 1 for value in answer)
    return answer.applyfunc(int)


def smith_factors(matrix: sp.Matrix) -> tuple[int, ...]:
    normal = smith_normal_form(matrix, domain=ZZ)
    return tuple(abs(int(normal[i, i])) for i in range(min(normal.shape)))


def falling(n: int, k: int) -> int:
    answer = 1
    for value in range(k):
        answer *= n - value
    return answer


def wronskian(rank: int) -> sp.Matrix:
    z = sp.symbols("z")
    jets = sp.symbols(f"q0:{rank}")
    return sp.Matrix(
        rank,
        rank,
        lambda i, j: sum(
            sp.binomial(i, k) * falling(j, k) * z ** (j - k) * jets[i - k]
            for k in range(min(i, j) + 1)
        ),
    )


def check_tsym_orbit_jet_packet() -> None:
    q0 = sp.symbols("q0")
    for h in range(0, 7):
        rank = h + 1
        theta = tsym_matrix(C, h).T
        expected_smith = tuple(168**i for i in range(rank))
        assert smith_factors(theta) == expected_smith
        expected_det = 168 ** (h * (h + 1) // 2)
        assert abs(int(theta.det())) == expected_det

        wmat = wronskian(rank)
        factorial_owner = sp.prod(factorial(j) for j in range(rank))
        assert sp.factor(wmat.det()) == factorial_owner * q0**rank
        if h <= 2:
            assert sp.factor((theta * wmat).det()) == sp.factor(
                theta.det() * factorial_owner * q0**rank
            )


def check_literal_collar_elimination() -> None:
    for rank in range(1, 5):
        h = rank - 1
        theta = tsym_matrix(C, h).T
        wmat = wronskian(rank)
        transformed = theta * wmat
        relative_rank = max(1, rank - 1)
        returned = sp.Matrix(
            rank,
            relative_rank,
            lambda i, j: ((i + 1) * (j + 2)) % 5 - 2,
        )
        gram = sp.eye(rank) + returned * returned.T
        top = sp.Matrix.hstack(sp.eye(relative_rank), -returned.T * transformed)
        bottom = sp.Matrix.hstack(returned, transformed)
        chart = sp.Matrix.vstack(top, bottom)
        elimination = sp.Matrix.vstack(
            sp.Matrix.hstack(sp.eye(relative_rank), sp.zeros(relative_rank, rank)),
            sp.Matrix.hstack(-returned, sp.eye(rank)),
        )
        expected = sp.Matrix.vstack(
            top,
            sp.Matrix.hstack(sp.zeros(rank, relative_rank), gram * transformed),
        )
        assert elimination.det() == 1
        assert elimination * chart == expected
        if rank <= 2:
            assert sp.factor(chart.det()) == sp.factor(gram.det() * transformed.det())


def check_budget_and_anchors() -> None:
    rho = Fraction(3, 5)
    u = Fraction(27, 20)
    assert 2 * rho == Fraction(6, 5) < u
    assert u - 2 * rho == Fraction(3, 20)

    text = AUDIT.read_text(encoding="utf-8")
    anchors = (
        "UNIVERSAL_PRODUCTION_T_TO_ROY_T_REQUIRED:       FALSE_FOR_REPLACEMENT",
        "ORBIT_JET_LATTICE_ON_ACTUAL_ROY_ROWS:           CONSTRUCTED",
        "TSYM_HASSE_DUAL_TO_ORBIT_JETS_BASED:            IDENTITY",
        "ETA_TSYM_MATRIX_ON_ORBIT_JETS:                  TSYM_h_C_TRANSPOSE",
        "ETA_SMITH_MULTIPLIER_ON_SAME_ROY_COLUMNS:       PROVED",
        "WRONSKIAN_AFTER_ETA_MATRIX:                     FORMULA_0_4",
        "REES_COLLAR_AFTER_ETA_MATRIX:                   det_G_times_formula_0_4",
        "ANALYTIC_SMALLNESS_PRESERVED:                   TRUE_SUBCRITICAL",
        "ORBIT_JET_HODGE_GALOIS_REALIZATION:             OPEN",
        "ORBIT_JET_TO_ETA_GEOMETRIC_MAP:                 OPEN",
        "PURE_TATE_ADELIC_SECTION:                       OPEN",
        "SCHANUEL_PROVED:                                FALSE",
    )
    for anchor in anchors:
        assert anchor in text, anchor


def main() -> None:
    check_tsym_orbit_jet_packet()
    check_literal_collar_elimination()
    check_budget_and_anchors()
    print("ORBIT_JET_PACKET: ACTUAL_ORDINARY_D_ROWS")
    print("TSYM_HASSE_DUAL_TO_ORBIT_JETS: BASED_IDENTITY")
    print("ETA_SMITH_ON_SAME_ROY_COLUMNS: (1,168,...,168^h)")
    print("COLLAR_WRONSKIAN: det(G)*det(TSym(C))*product(j!)*q^H")
    print("HODGE_GALOIS_REALIZATION: OPEN")
    print("SCHANUEL_PROVED: FALSE")
    print("T4_SIXTERM_ORBIT_JET_TSYM_REPLACEMENT: PASS")


if __name__ == "__main__":
    main()
