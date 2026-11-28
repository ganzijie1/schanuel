"""Low-memory checker for the Pi_B template exclusions and margin target."""

from __future__ import annotations

import argparse
from functools import lru_cache
from pathlib import Path

import sympy as sp

from check_t2_b_plus_two_augmented_transfer import augmented_connection
from t2_boundary_signed_cone import boundary_data
from t2_defect_quotient_minor import missing_coordinate_constraints


PRIME = 1_000_003
RESIDUES = {
    5: 222556, 6: 951071, 7: 484739, 8: 896705,
    9: 372001, 10: 618526, 11: 516482, 12: 101920,
    13: 762392, 14: 680592, 15: 646528, 16: 989369,
    17: 219801, 18: 633503, 19: 462807, 20: 527646,
}


def residue(value: sp.Rational) -> int:
    value = sp.Rational(value)
    denominator = int(value.q) % PRIME
    assert denominator
    return int(value.p) % PRIME * pow(denominator, -1, PRIME) % PRIME


def determinant_mod(matrix: sp.Matrix) -> int:
    rows = [
        [residue(matrix[i, j]) for j in range(matrix.cols)]
        for i in range(matrix.rows)
    ]
    result = 1
    for column in range(len(rows)):
        pivot = next(
            row for row in range(column, len(rows)) if rows[row][column]
        )
        if pivot != column:
            rows[column], rows[pivot] = rows[pivot], rows[column]
            result = -result
        pivot_value = rows[column][column]
        result = result * pivot_value % PRIME
        inverse = pow(pivot_value, -1, PRIME)
        for row in range(column + 1, len(rows)):
            scale = rows[row][column] * inverse % PRIME
            for j in range(column, len(rows)):
                rows[row][j] = (
                    rows[row][j] - scale * rows[column][j]
                ) % PRIME
    return result % PRIME


@lru_cache(maxsize=None)
def fixed_section(B: int) -> sp.Matrix:
    frame = boundary_data(B)["pre_defect"]
    constraints, _ = missing_coordinate_constraints(B)
    return (constraints * frame)[:, :2]


def pi_residue(B: int) -> int:
    frame = boundary_data(B)["pre_defect"]
    current_constraints, _ = missing_coordinate_constraints(B)
    current = current_constraints * frame

    next_frame = boundary_data(B + 2)["pre_defect"]
    next_constraints, _ = missing_coordinate_constraints(B + 2)
    next_map = next_constraints * next_frame

    change = (augmented_connection(B) * frame)[:4, :]
    return (
        determinant_mod(change) ** 2
        * determinant_mod(current[:, :2])
        * determinant_mod(next_map[:, :2])
    ) % PRIME


def rank_mod(rows: list[list[int]]) -> int:
    return sp.polys.matrices.DomainMatrix.from_list_sympy(
        len(rows), len(rows[0]), rows
    ).convert_to(sp.GF(PRIME)).rank()


def rational_rank(Bs: list[int]) -> int:
    rows = []
    for B in Bs:
        value = RESIDUES[B]
        rows.append(
            [pow(B, degree, PRIME) for degree in range(4)]
            + [
                -value * pow(B, degree, PRIME) % PRIME
                for degree in range(4)
            ]
        )
    return rank_mod(rows)


def ore_ranks(Bs: list[int]) -> dict[tuple[int, int], int]:
    values = [RESIDUES[B] for B in Bs]
    boxes = ((1, 0), (1, 1), (1, 2), (2, 0), (2, 1), (3, 0))
    result = {}
    for order, degree in boxes:
        rows = []
        for n in range(len(values) - order):
            rows.append([
                values[n + shift] * pow(n, power, PRIME) % PRIME
                for shift in range(order + 1)
                for power in range(degree + 1)
            ])
        result[(order, degree)] = rank_mod(rows)
        assert result[(order, degree)] == (order + 1) * (degree + 1)
    return result


def margin_record(B: int) -> dict:
    current = fixed_section(B)
    target = fixed_section(B + 2)
    transfer = target * current.inv(method="DM")
    alpha, beta, gamma, delta = tuple(transfer)
    x, y, z, w = -alpha, beta, -gamma, delta
    assert x > 0 and y > 0 and z > 0 and w > 0

    k = 2 if B % 2 else 20
    gap = sp.factor(y / x - w / z)
    remainder = sp.factor(k * B**4 * (y * z - x * w) - x * z)
    assert sp.factor(remainder - x * z * (k * B**4 * gap - 1)) == 0
    assert remainder > 0

    a, b, c, d = tuple(current)
    A, H, C, D = tuple(target)
    A0 = A * d - H * c
    B0 = H * a - A * b
    G0 = C * d - D * c
    D0 = D * a - C * b
    assert A0 > 0 and B0 < 0 and G0 > 0 and D0 < 0
    assert sp.factor(A0 * D0 - B0 * G0 - current.det() * target.det()) == 0

    cleared = sp.factor(k * B**4 * (A0 * D0 - B0 * G0) - A0 * G0)
    assert sp.factor(cleared - current.det() ** 2 * remainder) == 0
    assert cleared > 0
    return {
        "B": B,
        "branch_k": k,
        "entry_signs": (-1, 1, -1, 1),
        "scaled_gap_exceeds_one_over_k": sp.factor(B**4 * gap) > sp.Rational(1, k),
        "cleared_remainder_positive": True,
    }


def check_report() -> None:
    root = Path(__file__).resolve().parents[1]
    text = (root / "T2-PI-HOLONOMIC-MARGIN-AUDIT.md").read_text(
        encoding="utf-8"
    )
    for anchor in (
        "deg p<=3, deg q<=3",
        "rank eight modulo `1000003`",
        "(order, coefficient degree)",
        "Delta_B>1/(2B^4)",
        "Delta_B>1/(20B^4)",
        "R_B^(k)",
        "FINITE SCAN",
        "No such expansion with a rigorous error term is currently available",
        "`Pi_B>0` and `m_B<0` for all `B`",
    ):
        assert anchor in text, f"missing report anchor: {anchor!r}"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--full-margin-scan", action="store_true")
    args = parser.parse_args()
    check_report()

    odd = list(range(5, 21, 2))
    even = list(range(6, 21, 2))
    assert rational_rank(odd) == rational_rank(even) == 8
    odd_ore = ore_ranks(odd)
    even_ore = ore_ranks(even)

    # Reconstruct a small prefix from the original rational matrices.  The
    # optional mode below reconstructs the full margin window, which is the
    # expensive part; the rank certificates themselves use exact residues.
    reconstructed = {B: pi_residue(B) for B in range(5, 9)}
    assert all(reconstructed[B] == RESIDUES[B] for B in reconstructed)

    margin_values = range(5, 21) if args.full_margin_scan else range(5, 11)
    margins = [margin_record(B) for B in margin_values]
    print({
        "global_template_exclusions": {
            "rational_degree_3_odd_rank": rational_rank(odd),
            "rational_degree_3_even_rank": rational_rank(even),
            "odd_ore_ranks": odd_ore,
            "even_ore_ranks": even_ore,
        },
        "reconstructed_residue_prefix": reconstructed,
        "finite_margin_records_only": margins,
        "all_B_margin_proved": False,
        "new_consumer": {
            "odd": "R_B^(2)>0",
            "even": "R_B^(20)>0",
        },
        "T2_PI_HOLONOMIC_MARGIN_AUDIT": "PASS",
    })


if __name__ == "__main__":
    main()
