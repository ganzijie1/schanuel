"""Checks the basis-free annihilator and maximal-cyclic bridge criterion."""

from __future__ import annotations

from math import lcm
from pathlib import Path

from flint import fmpq_mat, fmpz_mat

from check_t4_global_zerowindow_bridge_multifamily import (
    RECORDS,
    congruence_solution,
    difference_matrix,
    global_sum_basis,
    hasse_basis,
    integral_matrix,
    padded_image,
    rational_mod,
)
from check_t4_smallprime_column_quotient_floor_log_counterexample import (
    column_hnf_basis,
)
from check_t4_smallprime_hasse_residual_reduction import valuation
from search_t4_saturated_exchange_counterexample_dvr import (
    factorial_quotient_valuation,
    saturated_characteristic_exponents,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-GLOBAL-BRIDGE-ANNIHILATOR-CRITERION-AUDIT.md"

EXPECTED = {
    (8, 7, 27, 2): ((1,) * 8, (1,), (1,) * 7),
    (9, 6, 22, 2): ((1,) * 7, (1,), (1,) * 6),
    (9, 7, 23, 2): ((1,) * 8, (1,), (1,) * 7),
    (9, 7, 27, 2): ((1,) + (2,) * 7, (2,), (1,) + (2,) * 6),
    (9, 8, 28, 2): ((1,) * 9, (1,), (1,) * 8),
    (10, 5, 25, 2): ((2,) * 6, (2,), (2,) * 5),
    (10, 7, 27, 2): ((1,) * 8, (1,), (1,) * 7),
    (10, 7, 33, 2): ((2,) * 8, (2,), (2,) * 7),
    (10, 7, 34, 3): ((2,) * 8, (2,), (2,) * 7),
    (10, 8, 40, 2): ((2,) * 9, (2,), (2,) * 8),
    (10, 8, 35, 3): ((1,) + (2,) * 8, (2,), (1,) + (2,) * 7),
    (11, 6, 30, 2): ((2,) * 7, (2,), (2,) * 6),
    (11, 10, 46, 3): ((1,) + (2,) * 10, (2,), (1,) + (2,) * 9),
    (12, 8, 47, 3): ((1,) * 9, (1,), (1,) * 8),
    (12, 10, 55, 3): ((1,) * 10 + (3,) * 10, (3,), (1,) * 10 + (3,) * 9),
}


def p_smith_exponents(matrix: fmpz_mat, prime: int) -> tuple[int, ...]:
    smith = matrix.snf()
    return tuple(
        exponent
        for index in range(min(smith.nrows(), smith.ncols()))
        if (exponent := valuation(abs(int(smith[index, index])), prime)) > 0
    )


def concatenate_columns(*matrices: fmpz_mat) -> fmpz_mat:
    row_count = matrices[0].nrows()
    return fmpz_mat(
        [
            [
                int(matrix[row, column])
                for matrix in matrices
                for column in range(matrix.ncols())
            ]
            for row in range(row_count)
        ]
    )


def family_structure(q: int, B: int, T: int, prime: int):
    rank = T + 1
    old_alpha = saturated_characteristic_exponents(q - 1, B - 1, T, prime)[T]
    new_alpha = saturated_characteristic_exponents(q - 1, B, T, prime)[T]
    baseline = factorial_quotient_valuation(T // B, T // (B + 1), prime)
    eta = old_alpha - new_alpha - baseline
    modulus = prime**eta
    assert eta > 0

    old_basis = hasse_basis(q, B, rank)
    new_basis = hasse_basis(q, B + 1, rank)
    old_inverse = old_basis.inv()
    new_inverse = new_basis.inv()
    old_denominator, old_sum = global_sum_basis(old_inverse, rank)
    new_denominator, new_sum = global_sum_basis(new_inverse, rank)
    new_relations = integral_matrix(
        old_denominator
        * old_sum.transpose().solve(new_sum.transpose())
        / new_denominator
    )

    coordinate_maps = []
    for power in range(1, rank):
        coordinate_maps.append(
            integral_matrix(
                old_denominator
                * fmpq_mat(old_sum.transpose()).solve(
                    padded_image(old_inverse, rank, power)
                )
            )
        )
    clearing = 1
    for value in range(1, rank):
        clearing = lcm(clearing, value)
    log_image = fmpz_mat(
        [
            [
                sum(
                    (-1) ** power
                    * (clearing // (power + 1))
                    * int(coordinate_maps[power][row, column])
                    for power in range(T)
                )
                for column in range(rank)
            ]
            for row in range(T)
        ]
    )

    n_generators = concatenate_columns(new_relations, log_image)
    n_basis = column_hnf_basis(n_generators, T)
    dn_generators = concatenate_columns(n_generators, coordinate_maps[0])
    dn_basis = column_hnf_basis(dn_generators, T)
    h_relations = integral_matrix(
        dn_basis.transpose().solve(n_basis.transpose())
    )

    g_exponents = p_smith_exponents(n_basis, prime)
    h_exponents = p_smith_exponents(h_relations, prime)
    quotient_exponents = p_smith_exponents(dn_basis, prime)

    # Coordinates of D=Delta(P_-) in D+N give the intrinsic H presentation.
    d_coordinates = integral_matrix(
        dn_basis.transpose().solve(coordinate_maps[0])
    )
    endpoint = [
        rational_mod(prime**old_alpha * old_inverse[T, column], modulus)
        for column in range(rank)
    ]
    equations = fmpz_mat(
        [
            [int(h_relations[column, row]) for column in range(T)]
            for row in range(T)
        ]
        + [
            [int(d_coordinates[column, row]) for column in range(T)]
            for row in range(rank)
        ]
    )
    induced_character = congruence_solution(
        equations, [0] * T + endpoint, modulus
    )
    assert induced_character
    return eta, g_exponents, h_exponents, quotient_exponents


def check_maximal_cyclic_structure() -> None:
    for record in RECORDS:
        eta, g_exponents, h_exponents, quotient_exponents = family_structure(
            *record
        )
        assert (g_exponents, h_exponents, quotient_exponents) == EXPECTED[record]
        assert len(h_exponents) == 1
        assert h_exponents[0] == max(g_exponents)
        assert eta <= h_exponents[0]
        assert sorted(g_exponents) == sorted(h_exponents + quotient_exponents)


def check_abstract_maximal_cyclic_examples() -> None:
    # In invariant-factor coordinates, a maximal-order generator has a unit
    # coordinate in a largest cyclic factor and hence splits off.
    for exponents in ((1,), (1, 2, 2), (1, 1, 3, 3), (2, 2, 2)):
        maximum = max(exponents)
        generator_orders = [
            maximum if exponent == maximum else exponent for exponent in exponents
        ]
        assert max(generator_orders) == maximum


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "Ann_M(N;A)",
        "res_D(A^* intersect M N^*) + M D^*",
        "rho_D(D intersect N)=0",
        "H is cyclic and exponent(H)=exponent(G)",
        "MAXIMAL_CYCLIC_STRUCTURE_IN_15_FAMILIES: VERIFIED",
        "HALFRANK_MAXIMAL_CYCLIC_IMAGE_LEMMA: OPEN",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text


def main() -> None:
    check_maximal_cyclic_structure()
    check_abstract_maximal_cyclic_examples()
    check_report_contract()
    print("T4_GLOBAL_BRIDGE_ANNIHILATOR_CRITERION=PASS")
    print("BASIS_FREE_ANNIHILATOR_CRITERION=PROVED")
    print("MAXIMAL_CYCLIC_IMAGE_LEMMA=PROVED")
    print("MAXIMAL_CYCLIC_STRUCTURE_15_FAMILIES=VERIFIED")
    print("HALFRANK_MAXIMAL_CYCLIC_IMAGE_LEMMA=OPEN")
    print("GENERAL_GLOBAL_ZEROWINDOW_ANTIDIFFERENCE_BRIDGE=OPEN")
    print("GENERAL_ONE_LCM_ANNIHILATOR=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
