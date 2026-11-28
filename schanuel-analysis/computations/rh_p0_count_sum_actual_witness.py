#!/usr/bin/env python3
"""Low-memory audit for the actual-source Count/Sum witness certificate.

This checker verifies exact source bindings and claim boundaries.  It does not
substitute for compiling the Lean file with the pinned toolchain.
"""

from __future__ import annotations

import json
from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
DATA = WORK / "computations/rh_p0_count_sum_actual_witness.json"
LEAN = WORK / "computations/rh_count_sum_actual_witness.lean"
DOC = WORK / "RH-P0-COUNT-SUM-ACTUAL-WITNESS-CERTIFICATE.md"
PROJECT = Path("E:/schanuel/anthropic-rh-grh/lean-source")


def require(text: str, needles: list[str]) -> None:
    for needle in needles:
        assert needle in text, needle


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    assert data["audit_id"] == "RH_P0_COUNT_SUM_ACTUAL_WITNESS"
    assert data["claim_boundary"] == {
        "real_rh_types_bound": True,
        "lean_source_constructed": True,
        "lean_compiled": False,
        "formula_trace_exported": False,
        "g1_closed": False,
        "rh_proved": False,
        "schanuel_proved": False,
    }

    toolchain = (PROJECT / "lean-toolchain").read_text(encoding="utf-8").strip()
    assert toolchain == data["lean_toolchain"]

    counts = (PROJECT / "src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/Counts.lean").read_text(encoding="utf-8")
    layer = (PROJECT / "src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/LayerLe.lean").read_text(encoding="utf-8")
    final = (PROJECT / "src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/FinalLe.lean").read_text(encoding="utf-8")
    outside = (PROJECT / "src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/SumOut.lean").read_text(encoding="utf-8")
    require(counts, ["def CountI : Prop :=", "def CountShape", "def CountZ : Prop := CountShape"])
    require(layer, ["def CountIV : Prop :=", "def SumIn : Prop :=", "def SumOut : Prop :="])
    require(final, ["theorem UpperTheory.V.HV.sumIn", "C4 + 2 * Cm + 9 + (l : ℕ) * χ.N"])
    require(outside, ["theorem UpperTheory.V.HV.sumOut", "C1 + 3 * max CZ (max C2 C3) + 4"])

    lean = LEAN.read_text(encoding="utf-8")
    require(lean, [
        "import Development.AutomorphicArithmetic.AutomorphicVarieties.HeightAndVanishing.FinalLe",
        "import Development.AutomorphicArithmetic.AutomorphicVarieties.HeightAndVanishing.SumOut",
        "structure SumInCert where",
        "structure SumOutCert where",
        "output_eq : output = UpperTheory.V.HV.sumIn countII countV countVs countIV",
        "output_eq : output = UpperTheory.V.HV.sumOut countI countZ countII countIII",
        "def assembleIn",
        "def assembleOut",
    ])
    for name in data["projection_laws"]:
        require(lean, [f"theorem {name}"])
    for name in data["witness_projections"]:
        require(lean, [f"def {name}"])
    for name in data["prime_recovery_lemmas"]:
        require(lean, [f"theorem {name}"])
    assert lean.count("output_eq := rfl") == 2
    assert lean.count(":= rfl") >= 12

    result = data["result"]
    assert result == {
        "exact_theorem_application_edges": 2,
        "definitional_projection_laws": 10,
        "real_existential_choice_projections": 9,
        "prime_recovery_lemmas": 4,
        "lean_source_status": "CONSTRUCTED",
        "lean_compile_status": "BLOCKED_MISSING_TOOLCHAIN_NETWORK_RESET",
        "formula_trace_status": "OPEN_REFACTOR",
        "g1_status": "PARTIAL_SOURCE_CERTIFICATE_NOT_COMPILED",
        "completion_claim": False,
    }

    doc = DOC.read_text(encoding="utf-8")
    require(doc, [
        "actual-source witness certificate",
        "output_eq",
        "definitional_projection_laws=10",
        "BLOCKED_MISSING_TOOLCHAIN_NETWORK_RESET",
        "formula_trace_status=OPEN_REFACTOR",
        "RH_completion_claim=NONE",
        "Schanuel_completion_claim=NONE",
    ])

    print("real_RH_types_bound=YES")
    print("exact_theorem_application_edges=2")
    print("definitional_projection_laws=10")
    print("real_existential_choice_projections=9")
    print("prime_recovery_lemmas=4")
    print("lean_source_status=CONSTRUCTED")
    print("lean_compile_status=BLOCKED_MISSING_TOOLCHAIN_NETWORK_RESET")
    print("formula_trace_status=OPEN_REFACTOR")
    print("G1=PARTIAL_SOURCE_CERTIFICATE_NOT_COMPILED")
    print("completion_claim=NONE")
    print("RH_P0_COUNT_SUM_ACTUAL_WITNESS=PASS")


if __name__ == "__main__":
    main()

