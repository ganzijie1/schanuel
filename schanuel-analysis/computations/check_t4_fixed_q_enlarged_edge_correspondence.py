"""Exact first-family check for the enlarged edge correspondence."""

from __future__ import annotations

from pathlib import Path

from check_t4_fixed_q_prequotient_transfer_obstruction import rank_mod_prime
from check_t4_global_bridge_annihilator_criterion import p_smith_exponents
from check_t4_global_zerowindow_bridge_multifamily import (
    family_data,
    global_sum_basis,
    hasse_basis,
    integral_matrix,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-FIXED-Q-ENLARGED-EDGE-CORRESPONDENCE-AUDIT.md"


def inclusion(source, target):
    source_denominator, source_basis = source
    target_denominator, target_basis = target
    return integral_matrix(
        source_denominator
        * source_basis.transpose().solve(target_basis.transpose())
        / target_denominator
    )


def row_times_matrix_mod(row: list[int], matrix, modulus: int) -> list[int]:
    return [
        sum(row[index] * int(matrix[index, column]) for index in range(len(row)))
        % modulus
        for column in range(matrix.ncols())
    ]


def check_first_enlarged_edge() -> None:
    q, B, T, prime = 8, 7, 27, 2
    rank = T + 1
    layers = []
    for nodes in (B, B + 1, B + 2):
        inverse = hasse_basis(q, nodes, rank).inv()
        layers.append(global_sum_basis(inverse, rank))

    x_78 = inclusion(layers[0], layers[1])
    x_89 = inclusion(layers[1], layers[2])
    x_79 = inclusion(layers[0], layers[2])
    assert x_79 == x_78 * x_89

    assert p_smith_exponents(x_78, prime) == (1,) * 8
    assert p_smith_exponents(x_89, prime) == ()
    assert p_smith_exponents(x_79, prime) == (1,) * 8

    assert rank_mod_prime(x_78, prime) == T - 8
    assert rank_mod_prime(x_89, prime) == T
    assert rank_mod_prime(x_79, prime) == T - 8
    assert T - rank_mod_prime(x_78.transpose(), prime) == 8
    assert T - rank_mod_prime(x_79.transpose(), prime) == 8

    eta, exponents, character = family_data(q, B, T, prime)
    assert eta == 1
    assert exponents == (1,) * 8
    assert any(value % prime for value in character)
    assert row_times_matrix_mod(character, x_78, prime) == [0] * T
    assert row_times_matrix_mod(character, x_79, prime) == [0] * T

    # X_89 is invertible mod 2, so X_78 and X_79 have the same mod-2
    # column space.  Their annihilator character spaces therefore coincide.
    assert rank_mod_prime(x_89, prime) == T
    assert rank_mod_prime(x_78, prime) == rank_mod_prime(x_79, prime)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "0 -> S_(b+1) -> E_b -> S_b -> 0",
        "Smith_2(S_8)=empty",
        "Hom(E_7,Z/2)=Hom(S_7,Z/2)",
        "CURRENT_TERMINAL_CHARACTER_LIFTS_TO_TWO_EDGE_MEMORY: PROVED",
        "LITERAL_ADJACENT_EDGE_TRANSFER_PROPAGATES_TERMINAL_CLASS: FALSE",
        "FIXED_ANCHOR_LONG_MEMORY_TOWER: OPEN",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text


def main() -> None:
    check_first_enlarged_edge()
    check_report_contract()
    print("T4_FIXED_Q_ENLARGED_EDGE_CORRESPONDENCE=PASS")
    print("THREE_LEVEL_EDGE_EXACT_SEQUENCE=PROVED")
    print("TWO_EDGE_MEMORY_TERMINAL_LIFT=PROVED_UNIQUE_MOD2")
    print("LITERAL_EDGE_TO_EDGE_TERMINAL_TRANSFER=FALSE")
    print("FIXED_ANCHOR_LONG_MEMORY_TOWER=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
