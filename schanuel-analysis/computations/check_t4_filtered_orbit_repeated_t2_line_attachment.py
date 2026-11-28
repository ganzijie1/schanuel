#!/usr/bin/env python3
"""Exact filtered derivative-orbit attachment to repeated actual T2 lines."""

from __future__ import annotations

from math import gcd
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_t2_b5_minimal_rank2_chain_extension import primitive_bottom_row
from check_t4_derivative_orbit_high_precision_theta_pairing import (
    exact_order_vector,
)
from check_t4_derivative_topconormal_multiplicity import invariant_derivative_matrix
from check_t4_single_prime_confluent_high_precision_pairing import (
    hasse_matrix,
    high_tails,
)
from check_t4_single_prime_repeated_t2_line_weighted_halo_bridge import (
    actual_weighted_line,
)
from check_t4_growing_level_top_smith_rankone import origin_matrix


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-FILTERED-ORBIT-REPEATED-T2-LINE-ATTACHMENT-AUDIT.md"


def filtered_packet() -> dict[str, object]:
    A, B, rank, nu = 3, 4, 3, 10
    T = nu - 2 * rank + 1
    seed = exact_order_vector(A, B, nu)
    derivative = invariant_derivative_matrix(A, B)
    orbit = [derivative**h * seed for h in range(2 * rank)]

    jet_rows = sp.Matrix(origin_matrix(A, B, T + rank))[T : T + rank, :]
    deep = sp.Matrix.hstack(*orbit[:rank])
    clean_orbit = sp.Matrix.hstack(*orbit[rank:])
    assert jet_rows * deep == sp.zeros(rank, rank)
    clean = jet_rows * clean_orbit
    assert clean.rank() == rank
    assert all(value.q == 1 for value in clean)

    tails = high_tails(A, B, rank, nu)
    clearing = sp.ilcm(
        *[coefficient.q for poly in tails for coefficient in poly.all_coeffs()]
    )
    cleared = [sp.Poly(clearing * poly.as_expr(), poly.gens[0]) for poly in tails]
    boundary_at_zero = hasse_matrix(cleared, range(rank), 0)
    assert boundary_at_zero.det() != 0
    prime = int(sp.nextprime(nu + 1))
    while int(boundary_at_zero.det()) % prime == 0:
        prime = int(sp.nextprime(prime))
    boundary = hasse_matrix(cleared, range(rank), prime)
    assert boundary.rank() == rank
    assert int(boundary.det()) % prime != 0

    grade = sp.diag(clean, boundary)
    assert grade.rank() == 2 * rank
    orbit_embedding = clean_orbit.row_join(deep)
    smith = smith_normal_form(orbit_embedding, domain=ZZ)
    smith_factors = tuple(abs(int(smith[i, i])) for i in range(2 * rank))
    assert all(value > 0 for value in smith_factors)
    orbit_index = sp.prod(smith_factors)

    return {
        "parameters": (A, B, rank, nu, T, prime),
        "clean": clean,
        "boundary": boundary,
        "grade": grade,
        "orbit_embedding": orbit_embedding,
        "smith_factors": smith_factors,
        "orbit_index": orbit_index,
    }


def attach_actual_lines(packet: dict[str, object]) -> None:
    record, source_gram, q_star = actual_weighted_line()
    grade = packet["grade"]
    assert isinstance(grade, sp.MatrixBase)
    size = grade.rows
    rank = size // 2
    primitive = record["primitive"]
    l_sat = record["L_sat"]

    differential = sp.diag(*([l_sat] * size))
    production = 3 * sp.eye(size)
    source_map = sp.zeros(10 * size, size)
    target_map = sp.zeros(45 * size, size)
    for block in range(size):
        for column in range(size):
            coefficient = grade[block, column]
            source_map[10 * block + 6, column] = 3 * coefficient
            target_map[45 * block : 45 * (block + 1), column] = (
                coefficient * primitive
            )

    assert differential * source_map == target_map * production
    assert target_map.rank() == size
    assert gcd(*(abs(int(value)) for value in primitive)) == 1

    target_pullback = q_star * grade.T * grade
    source_pullback = sp.zeros(size)
    for block in range(size):
        block_map = source_map[10 * block : 10 * (block + 1), :]
        source_pullback += block_map.T * source_gram * block_map
    assert source_pullback == 9 * target_pullback

    old = target_pullback[:rank, :rank]
    cross = target_pullback[:rank, rank:]
    deep = target_pullback[rank:, rank:]
    assert cross == sp.zeros(rank)
    schur = deep - cross.T * old.inv() * cross
    boundary = packet["boundary"]
    assert isinstance(boundary, sp.MatrixBase)
    assert schur == q_star * boundary.T * boundary
    assert schur.det() == q_star**rank * boundary.det() ** 2

    beta, _, _ = primitive_bottom_row()
    delta = int((beta * primitive)[0])
    assert delta != 0
    bottom = delta * grade
    assert bottom.det() == delta**size * grade.det()


def report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "FILTERED CLEAN/DEEP GRADE MATRIX:                    CONSTRUCTED",
        "REPEATED ACTUAL T2 LINE CHAIN MAP:                   PROVED",
        "ORBIT INDEX HEIGHT AT ACTIVE SCALE:                  SUBCRITICAL",
        "AMBIENT T4 FOUR-FACE DESCENT:                        OPEN",
        "ROY ANALYTIC NORM TO FILTERED T2 NORM:               OPEN",
        "SCHANUEL PROVED:                                     FALSE",
    ):
        assert token in text, token


def main() -> None:
    packet = filtered_packet()
    attach_actual_lines(packet)
    report_contract()
    print(f"parameters={packet['parameters']}")
    print(f"orbit_smith_factors={packet['smith_factors']}")
    print(f"orbit_saturation_index={packet['orbit_index']}")
    print("FILTERED_PAIRED_GRADE_MATRIX=PASS")
    print("REPEATED_ACTUAL_T2_LINE_ATTACHMENT=PASS")
    print("PROJECTED_DEEP_GRAM=q_star*B_hp^T*B_hp")
    print("AMBIENT_T4_FOUR_FACE_DESCENT=OPEN")
    print("ROY_ANALYTIC_TO_FILTERED_T2_NORM=OPEN")


if __name__ == "__main__":
    main()
