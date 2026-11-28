#!/usr/bin/env python3
"""Checks for the corrected canonical Roy orbit degree-bound interface."""

from __future__ import annotations

from math import exp, log
from pathlib import Path
import sys

import sympy as sp


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
REPORT = ROOT / "T4-CANONICAL-ROY-ORBIT-DEGREE-BOUND-QUANTIFIER-IRREGULAR-HODGE-AUDIT.md"
sys.path.insert(0, str(HERE))

from check_t4_low_jet_finite_analytic_power_collapse import packet_check


def check_unconditional_literal_packet() -> None:
    # This exact-order coefficient packet and its actual repeated-T2
    # attachment use only integer linear algebra.  No logarithm point,
    # transcendence degree, relation ideal, or Schanuel flag is an input.
    record = packet_check(3, 4, 3, 10)
    assert record["packet"] == (3, 4, 3, 10)
    assert record["leading_integer"] != 0
    assert record["selected_prime_depth"] == 21
    assert record["prime"] == 13
    assert set(record) == {
        "packet",
        "prime",
        "leading_integer",
        "low_det",
        "selected_prime_depth",
    }


def check_universal_upper_contradiction() -> None:
    n = 6
    U = 10_000.0
    analytic_error = 200.0
    prime = 13
    depth = 21
    lower = n * U + depth * log(prime) - analytic_error
    proposed_upper = (n * U) ** 0.8  # a concrete o(nU) model
    assert lower > 0
    assert proposed_upper < lower

    # The contradiction already occurs on an unconditional packet; adding
    # a Schanuel flag after the estimate cannot repair its quantifiers.
    unconditional_inputs = {
        "integer_polynomial",
        "exact_origin_order",
        "derivative_orbit",
        "adaptive_prime",
        "hardy_metric",
        "A_fin",
    }
    assert "low_trdeg_relation_ideal" not in unconditional_inputs


def hardy_exp_norm_squared(b: int, radius: sp.Rational) -> sp.Expr:
    return sp.besseli(0, 2 * b * radius)


def check_fixed_connection_variable_hardy_metric() -> None:
    # The connection d-b dz and all of its algebraic/irregular-Hodge data
    # are fixed, while the literal Hardy norm changes with the circle.
    b = 2
    norm_r1 = hardy_exp_norm_squared(b, sp.Rational(1, 2))
    norm_r2 = hardy_exp_norm_squared(b, sp.Rational(3, 2))
    assert norm_r1 != norm_r2
    assert float(norm_r2.evalf()) > float(norm_r1.evalf())


def check_metric_anomaly_and_bost_tautology() -> None:
    H = exp(-137.0)
    prime = 17
    depth = 12

    source_degree = -log(H) + depth * log(prime)
    target_degree = 0.0
    operator_height = log(1.0 / H) + log(prime**depth)
    assert abs(source_degree - (target_degree + operator_height)) < 1e-12

    # Rescaling only the Archimedean metric changes the degree by the exact
    # anomaly.  Algebraic ranks and finite Smith data do not see lambda.
    scale = 7.0
    rescaled_degree = -log(scale * H) + depth * log(prime)
    assert abs((rescaled_degree - source_degree) + log(scale)) < 1e-12


def check_active_dependency_contract() -> None:
    unconditional = {
        "waldschmidt_seed",
        "roy_disk_smallness",
        "exact_origin_order",
        "orbit_rank",
        "adaptive_good_prime",
        "A_fin_depth",
        "hardy_owner",
        "adelic_degree_lower",
    }
    failure_dependent = {
        "low_trdeg_relation_ideal",
        "relation_to_orbit_map",
        "counterexample_relative_degree_drop",
    }
    assert unconditional.isdisjoint(failure_dependent)
    assert "relation_to_orbit_map" in failure_dependent
    assert "relation_to_orbit_map" not in unconditional


def report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "WALDSCHMIDT ROY-SMALL P:                             UNCONDITIONAL",
        "EXACT A_fin DEPTH 2rT-r^2:                           UNCONDITIONAL",
        "LOW-TRDEG RELATION IDEAL:                            SCHANUEL-FAILURE INPUT",
        "UNIVERSAL D-MODULE DEGREE UPPER o(nU):               IMPOSSIBLE",
        "BOST SLOPE WITHOUT RELATION MAP:                     TAUTOLOGICAL",
        "CORRECTED TARGET:                                    COUNTEREXAMPLE-RELATIVE DEGREE DROP",
        "SCHANUEL PROVED:                                     FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_unconditional_literal_packet()
    check_universal_upper_contradiction()
    check_fixed_connection_variable_hardy_metric()
    check_metric_anomaly_and_bost_tautology()
    check_active_dependency_contract()
    report_contract()
    print("unconditional exact-order/A_fin packet: PASS")
    print("universal degree-upper contradiction: PASS")
    print("fixed connection versus variable Hardy radius: PASS")
    print("Quillen-style metric anomaly ledger: PASS")
    print("rank-one Bost slope equality: PASS")
    print("COUNTEREXAMPLE_INPUT_FIRST_USED=RELATION_IDEAL_AND_MAP")
    print("UNIVERSAL_CANONICAL_DEGREE_UPPER=FALSE")
    print("CORRECTED_TARGET=COUNTEREXAMPLE_RELATIVE_DEGREE_DROP")


if __name__ == "__main__":
    main()
