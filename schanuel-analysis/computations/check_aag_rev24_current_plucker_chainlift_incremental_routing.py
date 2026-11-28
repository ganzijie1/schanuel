#!/usr/bin/env python3
"""Contract checks for the rev24 Pluecker/chain-lift incremental routing."""

from __future__ import annotations

from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "AAG-REV24-CURRENT-PLUCKER-CHAINLIFT-INCREMENTAL-ROUTING-AUDIT.md"


def arbitrary_archimedean_ratio() -> None:
    # Fix the rational determinant line, its finite lattice and its finite
    # map.  The analytic metric may still be rescaled arbitrarily.
    finite_map = sp.eye(2)
    assert finite_map.det() == 1
    for height in (2, 7, 101):
        finite_norm = sp.Rational(1)
        analytic_norm = sp.Rational(1, height)
        assert finite_norm / analytic_norm == height
        assert finite_map.det() == 1


def label_sensitive_chain_lift() -> None:
    # Two identical two-term complexes Z -> Z^2 with production image Ze_1.
    differential = sp.Matrix([[1], [0]])

    # This label placement preserves the production image and has J_1=1.
    good_j0 = sp.Matrix([[1, 1], [0, 1]])
    good_j1 = sp.Matrix([[1]])
    assert good_j0 * differential == differential * good_j1

    # Conjugating by the label swap preserves determinant and Smith data but
    # moves e_1 outside the production image, so no rational J_1 exists.
    swap = sp.Matrix([[0, 1], [1, 0]])
    bad_j0 = swap * good_j0 * swap
    assert bad_j0.det() == good_j0.det() == 1
    assert bad_j0 * differential == sp.Matrix([[1], [1]])
    augmented = differential.row_join(bad_j0 * differential)
    assert augmented.rank() > differential.rank()


def report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for anchor in (
        "A. NonoriginFiniteAnalyticPlueckerBridge:",
        "B. GrowingLabelledAfinChainLift:",
        "LOW-ORIGIN EXACT TRANSITION CLOSES A:                FALSE, POWER COLLAPSE",
        "REV24 DIRECT SUPPLIER FOR A:                         NONE",
        "REV24 DIRECT SUPPLIER FOR B:                         NONE",
        "ARAK/HERMITIAN ROLE:                                 CONDITIONAL CONSUMER",
        "DERIVED DEFORMATION/PATCHING ROLE:                   OBSTRUCTION COMPILER",
        "NonoriginFiniteAnalyticPlueckerBridge(N,p,r)",
        "GrowingLabelledAfinChainLift(N,p,r)",
        "ArithmeticPlueckerGraphBound:",
        "RoyLabelledDeformationProblem",
        "RoyOrbitRealization:",
        "SCHANUEL PROVED:                                     FALSE",
    ):
        assert anchor in text, anchor


def source_contract() -> None:
    derivative = (ROOT / "T4-DERIVATIVE-ORBIT-ANALYTIC-TOP-EXTERIOR-AUDIT.md").read_text(
        encoding="utf-8"
    )
    assert "ROY-SMALL ANALYTIC TOP EXTERIOR:               PROVED" in derivative
    assert "SAME LINE, RATIO OPEN" in derivative

    collapse = (ROOT / "T4-LOW-JET-FINITE-ANALYTIC-POWER-COLLAPSE-AUDIT.md").read_text(
        encoding="utf-8"
    )
    assert "TRANSITION-NORMALIZED EXTERIOR:                      I^(2r)" in collapse
    assert "NEW GAIN BEYOND INDIVIDUAL CAUCHY INTEGRALITY:       FALSE" in collapse

    chain = (ROOT / "T4-COEFFICIENT-FIBRE-AFIN-LITERAL-CHAIN-LIFT-AUDIT.md").read_text(
        encoding="utf-8"
    )
    assert "ALTERNATIVE LABEL SMALL-PACKET LIFT:                   FALSE OVER Q" in chain
    assert "ACTUAL GROWING CHANNEL-TO-T4 LABEL IDENTIFICATION:     OPEN" in chain


def main() -> None:
    arbitrary_archimedean_ratio()
    label_sensitive_chain_lift()
    report_contract()
    source_contract()
    print("finite data versus arbitrary Archimedean Pluecker ratio: PASS")
    print("label-sensitive rational chain-lift obstruction: PASS")
    print("rev24 A/B typed-interface contract: PASS")
    print("REV24_DIRECT_SUPPLIER_A=NONE")
    print("REV24_DIRECT_SUPPLIER_B=NONE")


if __name__ == "__main__":
    main()
