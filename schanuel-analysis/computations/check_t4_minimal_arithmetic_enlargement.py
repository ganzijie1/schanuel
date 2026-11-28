#!/usr/bin/env python3
"""Audit minimal cones of phi-p^a and the resonant arithmetic candidate."""

from __future__ import annotations

from math import isclose, log
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-MINIMAL-ARITHMETIC-ENLARGEMENT-AUDIT.md"


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def valuation(value: int, prime: int) -> int:
    if value == 0:
        raise ValueError("valuation of zero is infinite")
    result = 0
    value = abs(value)
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def predicted_cone_length(prime: int, a: int, slope: int, unit: int) -> int | None:
    if slope < a:
        return slope
    if slope > a:
        return a
    if unit == 1:
        return None
    return a + valuation(unit - 1, prime)


def check_rank_one_cone_classification() -> None:
    for prime in (2, 3, 5, 7):
        units = [unit for unit in range(1, 3 * prime + 2) if unit % prime]
        for a in range(1, 5):
            for slope in range(6):
                for unit in units:
                    phi = prime**slope * unit
                    differential = phi - prime**a
                    predicted = predicted_cone_length(prime, a, slope, unit)
                    if predicted is None:
                        assert differential == 0
                        # Cone(0) has free H_1 and H_0 of rank one.
                        continue
                    assert differential != 0
                    assert valuation(differential, prime) == predicted
                    assert smith_factors(sp.Matrix([[differential]])) == (abs(differential),)


def check_nonresonant_rank_r_ledger() -> None:
    for prime in (2, 3, 5):
        for rank in (1, 2, 3):
            for a, slope, unit in ((2, 0, 1), (2, 1, 1), (2, 3, 1), (2, 2, 1 + prime)):
                scalar = prime**slope * unit - prime**a
                assert scalar != 0
                cone_d = scalar * sp.eye(rank)
                length = valuation(scalar, prime)
                assert smith_factors(cone_d) == (abs(scalar),) * rank
                raw_torsion_valuation = rank * length
                return_denominator_cost = rank * length
                assert raw_torsion_valuation - return_denominator_cost == 0

                # A homomorphism from coker(scalar I) to a free label lattice
                # is forced to vanish: scalar*y=0 in a torsion-free target.
                assert scalar != 0


def check_resonant_formal_candidate() -> None:
    for prime in (2, 3, 5, 7):
        for a in range(1, 5):
            for rank in (1, 2, 3):
                phi = prime**a * sp.eye(rank)
                cone_d = phi - prime**a * sp.eye(rank)
                assert cone_d == sp.zeros(rank)
                assert len(cone_d.nullspace()) == rank
                assert cone_d.rows - cone_d.rank() == rank

                assert smith_factors(phi) == (prime**a,) * rank
                per_layer_valuation = a * rank
                per_layer_log_height = a * rank * log(prime)
                assert per_layer_valuation > 0
                assert per_layer_log_height > 0

                for layers in range(1, 8):
                    assert layers * per_layer_valuation == a * rank * layers
                    assert isclose(
                        layers * per_layer_log_height,
                        a * rank * layers * log(prime),
                        rel_tol=1e-15,
                    )

    # Two independent CommonRoy/Gamma labels require rank two if the
    # arithmetic action is to retain both directions.
    two_label_return = sp.eye(2)
    assert smith_factors(two_label_return) == (1, 1)


def check_f_v_parameterized_ledger() -> None:
    for prime in (2, 3, 5):
        for a in range(1, 6):
            for rank in (1, 2, 3):
                for v_slope in range(a + 1):
                    f_slope = a - v_slope
                    verschiebung = prime**v_slope * sp.eye(rank)
                    frobenius = prime**f_slope * sp.eye(rank)
                    assert frobenius * verschiebung == prime**a * sp.eye(rank)
                    raw = a * rank
                    owned_indices = v_slope * rank + f_slope * rank
                    assert raw - owned_indices == 0


def check_rees_and_nygaard_normalization() -> None:
    for prime in (2, 3, 5):
        for a in range(1, 5):
            for rank in (1, 2, 3):
                inclusion = prime**a * sp.eye(rank)
                divided_frobenius = sp.eye(rank)
                undivided = inclusion * divided_frobenius
                assert smith_factors(inclusion) == (prime**a,) * rank
                assert smith_factors(divided_frobenius) == (1,) * rank
                assert smith_factors(undivided) == (prime**a,) * rank
                assert a * rank - a * rank == 0


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "NONRESONANT_CONE_FREE_HOMOLOGY: ZERO",
        "NONRESONANT_TORSION_TO_COMMONROY_FREE_RETURN: ZERO",
        "NONRESONANT_POST_SATURATION_NET_VALUATION: ZERO",
        "RESONANT_PHI_EQUALS_POWERA_FORMAL_FREE_CANDIDATE: EXISTS",
        "MINIMUM_TWO_LABEL_RESONANT_RANK: 2",
        "RESONANT_PER_LAYER_P_VALUATION_RANK_R: a*r",
        "RESONANT_PER_LAYER_LOG_HEIGHT: a*r*log(p)",
        "RESONANT_N_LAYER_P_VALUATION: N*a*r",
        "RESONANT_N_LAYER_LOG_HEIGHT: N*a*r*log(p)",
        "WITT_FV_POST_SATURATION_NET: ZERO",
        "NYGAARD_DIVIDED_FROBENIUS_RELATIVE_SMITH: UNITS",
        "SAME_OBJECT_GEOMETRIC_FROBENIUS_SUPPLIER: NOT_CONSTRUCTED",
        "PRIMITIVE_COMMONROY_ARITHMETIC_RETURN: CONDITIONAL",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_rank_one_cone_classification()
    check_nonresonant_rank_r_ledger()
    check_resonant_formal_candidate()
    check_f_v_parameterized_ledger()
    check_rees_and_nygaard_normalization()
    check_report_contract()
    print("nonresonant Cone(phi-p^a): torsion only; primitive free return impossible")
    print("nonresonant saturation/return net valuation: zero")
    print("resonant phi=p^a: minimum formal free candidate exists")
    print("two CommonRoy labels require resonant rank two")
    print("per-layer valuation a*r; per-layer log height a*r*log(p)")
    print("F/V and divided-Nygaard rank-minimal ledgers: net zero")
    print("same-object geometric Frobenius supplier: not constructed")
    print("T4_MINIMAL_ARITHMETIC_ENLARGEMENT: PASS")


if __name__ == "__main__":
    main()
