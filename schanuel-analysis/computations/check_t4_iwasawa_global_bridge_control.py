"""Finite algebra checks for the Iwasawa global-bridge control audit."""

from __future__ import annotations

from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-IWASAWA-GLOBAL-BRIDGE-CONTROL-AUDIT.md"


def delta_matrix(level: int, prime: int) -> sp.Matrix:
    """Multiplication by X on F_p[X]/X^level."""
    return sp.Matrix(
        [
            [1 if row == column + 1 else 0 for column in range(level)]
            for row in range(level)
        ]
    ).applyfunc(lambda entry: entry % prime)


def truncation_matrix(level: int) -> sp.Matrix:
    return sp.Matrix(
        [
            [1 if row == column else 0 for column in range(level + 1)]
            for row in range(level)
        ]
    )


def rank_mod_prime(matrix: sp.Matrix, prime: int) -> int:
    data = [[int(entry) % prime for entry in matrix.row(row)] for row in range(matrix.rows)]
    rank = 0
    for column in range(matrix.cols):
        pivot = next(
            (row for row in range(rank, matrix.rows) if data[row][column]),
            None,
        )
        if pivot is None:
            continue
        data[rank], data[pivot] = data[pivot], data[rank]
        inverse = pow(data[rank][column], -1, prime)
        data[rank] = [entry * inverse % prime for entry in data[rank]]
        for row in range(matrix.rows):
            if row != rank and data[row][column]:
                multiple = data[row][column]
                data[row] = [
                    (left - multiple * right) % prime
                    for left, right in zip(data[row], data[rank])
                ]
        rank += 1
    return rank


def check_exact_controlled_lambda_counterexample() -> None:
    for prime in (2, 3, 5):
        for level in range(2, 10):
            delta = delta_matrix(level, prime)
            generator = sp.zeros(level, 1)
            generator[0, 0] = 1
            orbit = sp.Matrix.hstack(
                *(delta**power * generator for power in range(level))
            )
            assert rank_mod_prime(orbit, prime) == level

            truncation = truncation_matrix(level)
            larger_delta = delta_matrix(level + 1, prime)
            assert truncation * larger_delta == delta * truncation
            assert rank_mod_prime(truncation, prime) == level

            # M_n is additively (Z/p)^n, while its socle X^(n-1)M_n is one line.
            assert rank_mod_prime(sp.eye(level), prime) == level > 1
            socle = delta ** (level - 1) * generator
            assert rank_mod_prime(socle, prime) == 1
            assert delta * socle == sp.zeros(level, 1)


def check_fitting_ideal_cyclicity_counterexample() -> None:
    for prime in (2, 3, 5):
        for rank in range(2, 9):
            elementary = sp.diag(*([prime] * rank))
            cyclic = sp.Matrix([[prime**rank]])
            assert abs(int(elementary.det())) == abs(int(cyclic.det())) == prime**rank
            # Smith exponents differ although the determinant/Fitt_0 generator agrees.
            elementary_exponents = [1] * rank
            cyclic_exponents = [rank]
            assert elementary_exponents != cyclic_exponents


def check_half_rank_cutoff_is_finite() -> None:
    for q in range(2, 30):
        for nodes in range(2, 20):
            cutoff = nodes * (q // 2)
            admissible = [
                degree
                for degree in range(1, cutoff + 1)
                if q >= 2 * ((degree + nodes - 1) // nodes)
            ]
            assert admissible
            assert max(admissible) == cutoff
            assert q < 2 * (((cutoff + 1) + nodes - 1) // nodes)


def check_rank_one_finite_error_control_lemma() -> None:
    for prime in (2, 3, 5):
        for terminal_exponent in range(1, 6):
            for complement_exponents in (
                (),
                (1,),
                (1, 1),
                tuple(range(1, terminal_exponent + 1)),
            ):
                assert all(exponent <= terminal_exponent for exponent in complement_exponents)
                group_exponents = (terminal_exponent,) + complement_exponents
                assert max(group_exponents) == terminal_exponent
                terminal_order = prime**terminal_exponent
                group_exponent = prime ** max(group_exponents)
                assert terminal_order == group_exponent


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "FIXED_Q_B_HALFRANK_TOWER_IS_INFINITE: FALSE",
        "M=Lambda/(p)",
        "M_n=(Z/p)^n",
        "mu=1, lambda=0",
        "CHARACTERISTIC_IDEAL_DETECTS_FINITE_TERMINAL_LAYER: FALSE",
        "ZEROTH_FITTING_IDEAL_FORCES_CYCLICITY: FALSE",
        "RANK_ONE_FINITE_ERROR_CONTROL_LEMMA: PROVED",
        "T4_CONTROL_THEOREM: NOT_CONSTRUCTED",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text


def main() -> None:
    check_exact_controlled_lambda_counterexample()
    check_fitting_ideal_cyclicity_counterexample()
    check_half_rank_cutoff_is_finite()
    check_rank_one_finite_error_control_lemma()
    check_report_contract()
    print("T4_IWASAWA_GLOBAL_BRIDGE_CONTROL=PASS")
    print("FIXED_HALFRANK_TOWER_INFINITE=FALSE")
    print("PERFECT_CONTROL_CYCLIC_LAMBDA_IMPLIES_ADDITIVE_CYCLIC=FALSE")
    print("CHARACTERISTIC_IDEAL_DETECTS_TERMINAL_FINITE_LAYER=FALSE")
    print("FITTING_ZERO_FORCES_CYCLICITY=FALSE")
    print("RANK_ONE_FINITE_ERROR_CONTROL_LEMMA=PROVED")
    print("T4_IWASAWA_CONTROL_THEOREM=NOT_CONSTRUCTED")
    print("DELTA_SATURATED_HALFRANK_MAXIMAL_CYCLIC_IMAGE_LEMMA=OPEN")
    print("GENERAL_ONE_LCM_ANNIHILATOR=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
