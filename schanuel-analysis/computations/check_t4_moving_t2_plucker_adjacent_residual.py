"""Low-memory audit of moving-cutoff Pluecker lines in formal T2 residuals."""

from __future__ import annotations

from functools import reduce
from math import gcd, lcm, prod
from pathlib import Path

import sympy as sp

from check_t2_actual_postframe_gamma2_transverse_gram import (
    actual_integral_frame,
    divided_square_map,
    vector_maps,
    wedge,
)
from check_t4_to_postframe_gamma2_seven_layer_assembly import bezout_row
from t2_corrected_mode_spectral import calibrated_data, corrected_step
from t2_local_graph_gauge import UPPER_COL_J, diagonal_powers
from t2_weighted_assembly_adjacent_window import compound2


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-MOVING-T2-PLUCKER-ADJACENT-RESIDUAL-AUDIT.md"


def content(vector: sp.Matrix) -> int:
    return abs(int(sp.gcd_list(list(vector))))


def finite_packets() -> list[dict[str, object]]:
    """Stream four real cutoffs; retain only their 45-coordinate lines."""
    records: list[dict[str, object]] = []
    for cutoff in range(5, 9):
        frame, denominators = actual_integral_frame(cutoff)
        left, right = vector_maps(frame)
        raw_map = divided_square_map(left, right)
        raw_line = wedge(frame[:, 0], frame[:, 1])
        divisor = content(raw_line)
        assert divisor > 1
        primitive = raw_line.applyfunc(lambda value: int(value) // divisor)
        assert content(primitive) == 1

        saturated = raw_map.applyfunc(lambda value: int(value) // divisor)
        assert saturated[:, 6] == primitive
        assert saturated[:, 7] == -primitive
        assert saturated.rank() == 1

        # Literal local square: L_sat(3 ad)=p_prim*(3 E).
        source = sp.zeros(10, 1)
        source[6] = 3
        target = primitive
        assert saturated * source == target * 3

        coefficients = bezout_row([int(value) for value in primitive])
        assert sum(
            coefficient * int(value)
            for coefficient, value in zip(coefficients, primitive)
        ) == 1
        grade = cutoff - 5
        assert sum(
            (3**grade) * coefficient * int(value)
            for coefficient, value in zip(coefficients, primitive)
        ) == 3**grade

        records.append({
            "cutoff": cutoff,
            "branch": "odd" if cutoff % 2 else "even_recovered",
            "frame_denominators": denominators,
            "content": divisor,
            "primitive": primitive,
            "bezout_height_bits": max(abs(value).bit_length() for value in coefficients),
        })
        del frame, left, right, raw_map, raw_line, saturated
    return records


def actual_transfers() -> tuple[list[sp.Matrix], list[int]]:
    """Three successive legal rational changing-mode compounds."""
    upper, graph = calibrated_data()
    transfers: list[sp.Matrix] = []
    denominator_bits: list[int] = []
    for color, incoming_mode in ((3, 12), (4, 10), (5, 8)):
        vector_step = diagonal_powers(
            sp.Rational(color + 1, color), UPPER_COL_J
        ) * corrected_step(upper, graph, sp.Integer(incoming_mode))
        assert vector_step.det(method="domain-ge") != 0
        layer_step = compound2(vector_step)
        denominator = reduce(sp.ilcm, (sp.denom(value) for value in layer_step), 1)
        assert denominator > 1
        denominator_bits.append(int(denominator).bit_length())
        transfers.append(layer_step)
    return transfers, denominator_bits


def formal_residual_assembly(
    records: list[dict[str, object]], transfers: list[sp.Matrix]
) -> sp.Matrix:
    """Check rank through one coordinate in every first-appearance block."""
    count = len(records)
    assert len(transfers) == count - 1
    current: list[sp.Matrix] = []
    witness = sp.zeros(count, count)
    for block in range(count):
        if block:
            current = [transfers[block - 1] * column for column in current]
        primitive = records[block]["primitive"]
        assert isinstance(primitive, sp.MatrixBase)
        current.append(primitive)
        diagonal_coordinate = next(
            index for index, value in enumerate(primitive) if value != 0
        )
        for column, value in enumerate(current):
            witness[block, column] = value[diagonal_coordinate]
        assert witness[block, block] == primitive[diagonal_coordinate]
        assert witness[block, block] != 0
        assert witness[block, block + 1 :] == sp.zeros(1, count - block - 1)

    assert witness.det() == prod(witness[index, index] for index in range(count))
    assert witness.det() != 0
    return witness


def cumulative_saturation(records: list[dict[str, object]]) -> dict[str, int]:
    values = [int(record["content"]) for record in records]
    running_lcm = 1
    lcm_bits = []
    for value in values:
        running_lcm = lcm(running_lcm, value)
        lcm_bits.append(running_lcm.bit_length())
    product_value = prod(values)
    assert all(right > left for left, right in zip(lcm_bits, lcm_bits[1:]))
    assert running_lcm <= product_value
    assert gcd(values[0], values[1]) == 8
    return {
        "last_lcm_bits": running_lcm.bit_length(),
        "product_bits": product_value.bit_length(),
        "lcm_growth_steps": len(lcm_bits),
    }


def audit_scope() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "moving-chain replacement of the rank-28 provider             FAILS AS TYPED",
        "same-cutoff actual source identification J_s in (1.2)",
        "actual changing-mode map on the standard Z^45 lattices      NOT INTEGRAL",
        "d_sat(q)=lcm(g_5,g_6,...,g_(q+5))",
        "O(q^2 log(q+2))",
        "does not replace the missing\nrank-28 same-object provider",
    ):
        assert token in text, token

    sources = {
        "T2-WEIGHTED-ASSEMBLY-ADJACENT-WINDOW.md": (
            "z_(k+1)=T_k z_k+r_(k+1)",
            "unit lower-triangular matrix",
        ),
        "T2-ACTUAL-SOURCE-TO-STATE-TYPING-AUDIT.md": (
            "linear residuals live in the equation-row space",
            "F_raw(B) = cap direct-sum (45-dimensional residual per window) direct-sum H",
        ),
        "T2-ACTUAL-EXTERIOR-DETERMINANT-LINE-CHAIN.md": (
            "D_B does not annihilate the actual top determinant generator",
            "a positive Gram on F_raw(B)",
        ),
        "T2-Q-INITIAL-BLOCK-CHAIN.md": (
            "log ||T_2 ... T_(B-2)|| = O(B log(B+1))",
        ),
        "RAW-TO-ACTUAL-WEIGHTED-TERMINAL-SPECTRAL-TRANSFER.md": (
            "finite cokernel exponent owned by D_fin(N)",
            "primitive constant and evaluation preservation",
        ),
    }
    for filename, anchors in sources.items():
        source = (ROOT / filename).read_text(encoding="utf-8")
        for anchor in anchors:
            assert anchor in source, (filename, anchor)


def main() -> None:
    records = finite_packets()
    transfers, denominator_bits = actual_transfers()
    witness = formal_residual_assembly(records, transfers)
    saturation = cumulative_saturation(records)
    audit_scope()
    print({
        "finite_cutoffs": tuple(record["cutoff"] for record in records),
        "branches": tuple(record["branch"] for record in records),
        "contents_bits": tuple(int(record["content"]).bit_length() for record in records),
        "changing_mode_denominator_bits": tuple(denominator_bits),
        "formal_lower_triangular_witness_rank": witness.rank(),
        "formal_positive_gram_by_full_column_rank": True,
        "gradewise_saturated_integral_square": True,
        "cumulative_saturation": saturation,
        "finite_sample_used_as_all_parameter_theorem": False,
        "actual_same_cutoff_source_identification": False,
        "actual_integral_changing_mode_lattice_bundle": False,
        "MOVING_T2_PLUCKER_ADJACENT_RESIDUAL": "PASS",
    })


if __name__ == "__main__":
    main()
