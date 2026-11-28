"""Delta-stability and cyclic-module checks for the global bridge."""

from __future__ import annotations

from math import lcm
from pathlib import Path

from flint import fmpq_mat, fmpz_mat

from check_t4_global_bridge_annihilator_criterion import (
    concatenate_columns,
    p_smith_exponents,
)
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
REPORT = ROOT / "T4-HALFRANK-DELTA-CYCLIC-MODULE-MAXIMAL-IMAGE-AUDIT.md"

# The prior fifteen representatives plus the first raw-stability failure.
AUDITED = RECORDS + ((11, 9, 45, 3),)

UNSTABLE_EXPECTED = {
    (11, 9, 45, 3): (1, (1,) * 2 + (2,) * 8, (2,)),
    (11, 10, 46, 3): (2, (1,) * 3 + (2,) * 8, (2,)),
    (12, 10, 55, 3): (2, (1,) * 12 + (3,) * 8, (3,)),
}


def rank_mod_prime(matrix: fmpz_mat, prime: int) -> int:
    data = [
        [int(matrix[row, column]) % prime for column in range(matrix.ncols())]
        for row in range(matrix.nrows())
    ]
    rank = 0
    for column in range(matrix.ncols()):
        pivot = next(
            (row for row in range(rank, matrix.nrows()) if data[row][column]),
            None,
        )
        if pivot is None:
            continue
        data[rank], data[pivot] = data[pivot], data[rank]
        inverse = pow(data[rank][column], -1, prime)
        data[rank] = [entry * inverse % prime for entry in data[rank]]
        for row in range(matrix.nrows()):
            if row != rank and data[row][column]:
                multiple = data[row][column]
                data[row] = [
                    (left - multiple * right) % prime
                    for left, right in zip(data[row], data[rank])
                ]
        rank += 1
    return rank


def ambient_delta_matrix(old_sum: fmpz_mat, degree: int) -> fmpz_mat:
    short = difference_matrix(degree, 1)
    raw = fmpz_mat(
        [
            [short[row, column] if row < degree - 1 else 0 for column in range(degree)]
            for row in range(degree)
        ]
    )
    return integral_matrix(
        fmpq_mat(old_sum.transpose()).solve(
            raw * fmpq_mat(old_sum.transpose())
        )
    )


def p_integral(entry, prime: int) -> bool:
    return not entry or valuation(int(entry.p), prime) >= valuation(int(entry.q), prime)


def stable_closure(
    relation_basis: fmpz_mat, delta: fmpz_mat, degree: int
) -> tuple[fmpz_mat, int]:
    current = relation_basis
    steps = 0
    while True:
        enlarged = column_hnf_basis(
            concatenate_columns(current.transpose(), delta * current.transpose()),
            degree,
        )
        if enlarged == current:
            return current, steps
        current = enlarged
        steps += 1
        assert steps <= degree


def family_closure_data(q: int, B: int, T: int, prime: int):
    rank = T + 1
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
    coordinate_maps = [
        integral_matrix(
            old_denominator
            * fmpq_mat(old_sum.transpose()).solve(
                padded_image(old_inverse, rank, power)
            )
        )
        for power in range(1, rank)
    ]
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
    relation_basis = column_hnf_basis(
        concatenate_columns(new_relations, log_image), T
    )
    delta = ambient_delta_matrix(old_sum, T)
    transition = relation_basis.transpose().solve(
        delta * relation_basis.transpose()
    )
    raw_stable = all(
        p_integral(transition[row, column], prime)
        for row in range(T)
        for column in range(T)
    )
    closure, steps = stable_closure(relation_basis, delta, T)

    distinguished_basis = column_hnf_basis(
        concatenate_columns(closure.transpose(), coordinate_maps[0]), T
    )
    h_relations = integral_matrix(
        distinguished_basis.transpose().solve(closure.transpose())
    )
    g_exponents = p_smith_exponents(closure, prime)
    h_exponents = p_smith_exponents(h_relations, prime)

    nakayama_generators = T - rank_mod_prime(
        concatenate_columns(closure.transpose(), delta), prime
    )

    old_alpha = saturated_characteristic_exponents(q - 1, B - 1, T, prime)[T]
    new_alpha = saturated_characteristic_exponents(q - 1, B, T, prime)[T]
    baseline = factorial_quotient_valuation(T // B, T // (B + 1), prime)
    eta = old_alpha - new_alpha - baseline
    modulus = prime**eta
    d_coordinates = integral_matrix(
        distinguished_basis.transpose().solve(coordinate_maps[0])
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
    induced = congruence_solution(
        equations, [0] * T + endpoint, modulus
    )
    assert induced
    return raw_stable, transition, steps, g_exponents, h_exponents, nakayama_generators


def check_all_families() -> None:
    results = {}
    for record in AUDITED:
        results[record] = family_closure_data(*record)
        raw_stable, _, _, g_exponents, h_exponents, generators = results[record]
        assert generators == 1
        assert len(h_exponents) == 1
        assert h_exponents[0] == max(g_exponents)

    for record, expected in UNSTABLE_EXPECTED.items():
        raw_stable, _, steps, g_exponents, h_exponents, _ = results[record]
        assert not raw_stable
        assert (steps, g_exponents, h_exponents) == expected

    stable_records = set(AUDITED) - set(UNSTABLE_EXPECTED)
    assert all(results[record][0] and results[record][2] == 0 for record in stable_records)

    # Exact coordinate certificate for the first scanned failure.
    transition = results[(11, 9, 45, 3)][1]
    assert str(transition[35, 10]) == "1302542861595744023319134/3"


def check_cyclic_module_does_not_force_additive_cyclic_image() -> None:
    # R=F_p[d]/d^2 is generated by 1 as an R-module, but its additive group
    # has F_p-dimension two and is not cyclic as a p-group.
    for prime in (2, 3, 5):
        delta = fmpz_mat([[0, 0], [1, 0]])
        generator = fmpz_mat([[1], [0]])
        orbit = fmpz_mat(
            [[generator[row, 0], (delta * generator)[row, 0]] for row in range(2)]
        )
        assert rank_mod_prime(orbit, prime) == 2
        additive_exponent = 1
        additive_generator_count = 2
        assert additive_generator_count > 1 == additive_exponent


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "RAW_N_IS_DELTA_STABLE: FALSE",
        "(q,B,T,p)=(11,9,45,3)",
        "1302542861595744023319134/3",
        "Nbar=N+Delta N+Delta^2 N+...",
        "dim_Fp Gbar/(p,delta)Gbar = 1",
        "CYCLIC_OPERATOR_MODULE_ALONE_IMPLIES_H_CYCLIC: FALSE",
        "DELTA_SATURATED_HALFRANK_MAXIMAL_CYCLIC_IMAGE_LEMMA: OPEN",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text


def main() -> None:
    check_all_families()
    check_cyclic_module_does_not_force_additive_cyclic_image()
    check_report_contract()
    print("T4_HALFRANK_DELTA_CYCLIC_MODULE_MAXIMAL_IMAGE=PASS")
    print("RAW_N_DELTA_STABILITY=FALSE")
    print("SMALLEST_SCANNED_FAILURE=q11_B9_T45_p3")
    print("DELTA_STABLE_CLOSURE=CONSTRUCTED")
    print("CYCLIC_OPERATOR_MODULE_AFTER_CLOSURE_16_FAMILIES=VERIFIED")
    print("MAXIMAL_CYCLIC_TERMINAL_IMAGE_16_FAMILIES=VERIFIED")
    print("CYCLIC_MODULE_ALONE_IMPLIES_H_CYCLIC=FALSE")
    print("DELTA_SATURATED_HALFRANK_MAXIMAL_CYCLIC_IMAGE_LEMMA=OPEN")
    print("GENERAL_ONE_LCM_ANNIHILATOR=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
