"""Exact budget checks for theta/jet-lifted endpoint survival."""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-THETA-JET-LIFTED-ENDPOINT-SURVIVAL-BUDGET-AUDIT.md"


def exponent_budget() -> None:
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    u = Fraction(27, 20)
    rho = Fraction(33, 50)
    short_codim = 2 * u - 1
    threshold = short_codim - t0
    lifted = min(t0 + t1, t0 + rho)

    assert short_codim == Fraction(17, 10)
    assert threshold == Fraction(1, 2)
    assert t0 + rho == Fraction(93, 50)
    assert t0 + t1 == Fraction(9, 5)
    assert lifted == Fraction(9, 5)
    assert lifted > short_codim > rho
    assert threshold < rho < u


def exact_dimension_models() -> None:
    # A codimension-C subspace S and rank-R endpoint Q attain dim Q(S)=R-C.
    n, c, r = 13, 4, 9
    s = sp.eye(n)[:, c:]
    q = sp.zeros(r, n)
    q[:, :r] = sp.eye(r)
    assert s.rank() == n - c
    assert q.rank() == r
    assert (q * s).rank() == r - c

    # Repeating one endpoint has exactly the old rank.
    repeated = sp.Matrix.vstack(q, q, q)
    assert repeated.rank() == r

    # Independent jet symbols can grow to the coefficient-space cap.
    base_rank, depth, ambient = 3, 4, 11
    rows = []
    for level in range(depth):
        block = sp.zeros(base_rank, ambient)
        start = level * base_rank
        for index in range(base_rank):
            column = start + index
            if column < ambient:
                block[index, column] = 1
        rows.append(block)
    jet = sp.Matrix.vstack(*rows)
    assert jet.rank() == min(ambient, base_rank * depth)

    # Against codimension two this exact lift forces at least nine survivors.
    short = sp.eye(ambient)[:, 2:]
    assert (jet * short).rank() >= jet.rank() - 2 == 9


def report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "SINGLE_LEVEL_ENDPOINT_RANK_BEATS_SHORT_CODIMENSION: FALSE",
        "THETA_JET_RANK_THRESHOLD: rho>1/2",
        "CURRENT_RHO_33_OVER_50_CLEARS_THRESHOLD: TRUE",
        "LIFTED_DIMENSION_FORCES_R_SMALL_SURVIVORS_CONDITIONALLY: TRUE",
        "FORMAL_REPEATED_SAME_ENDPOINT_GAINS_RANK: FALSE",
        "GRAPH_CONORMAL_COCYCLES_IMPLY_SYMBOL_RANK: FALSE",
        "ACTUAL_THETA_JET_ENDPOINT_RANK: OPEN",
        "RESTRICTED_MULTI_AUXILIARY_ROY_SURVIVAL: OPEN",
        "GATE_I: OPEN",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    exponent_budget()
    exact_dimension_models()
    report_contract()
    print({
        "short_codimension_exponent": "17/10",
        "theta_rank_threshold": "rho>1/2",
        "current_rho": "33/50",
        "capped_lifted_rank_exponent": "9/5",
        "actual_theta_jet_endpoint_rank": "OPEN",
        "T4_THETA_JET_LIFTED_ENDPOINT_SURVIVAL_BUDGET": "PASS",
    })


if __name__ == "__main__":
    main()
