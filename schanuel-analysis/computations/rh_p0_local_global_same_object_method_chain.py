#!/usr/bin/env python3
"""Low-memory evidence checker for the P0 local-to-global method chain.

The checker pins source text and validates the audit schema.  It does not
compile Lean or prove RH/Schanuel.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
DATA = WORK / "computations/rh_p0_local_global_same_object_method_chain.json"
DOC = WORK / "RH-P0-LOCAL-GLOBAL-SAME-OBJECT-METHOD-CHAIN.md"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    assert data["audit_id"] == "RH_P0_LOCAL_GLOBAL_SAME_OBJECT_METHOD_CHAIN"
    assert data["claim_boundary"] == {
        "methodology_chain_extracted": True,
        "finite_partition_source_semantic_closed": True,
        "witness_records_implemented": False,
        "witness_source_certificate_constructed": True,
        "witness_source_certificate_compiled": False,
        "compiled_axiom_artifact_join_closed": False,
        "p0_stage_complete": False,
        "rh_proved": False,
        "schanuel_proved": False,
    }

    root = Path(data["source_root"])
    texts: dict[str, str] = {}
    for relative, expected in data["source_files"].items():
        path = root / relative
        assert path.is_file(), path
        assert sha256(path).lower() == expected.lower(), f"source changed: {relative}"
        texts[relative] = path.read_text(encoding="utf-8")

    def source(suffix: str) -> str:
        matches = [text for path, text in texts.items() if path.endswith(suffix)]
        assert len(matches) == 1, suffix
        return matches[0]

    point = source("HeightAndVanishing/PointArith.lean")
    for needle in (
        "theorem UpperTheory.V.HV.point",
        "Cl : ℕ → ℕ",
        "∑ l ∈ Bchi χ, Cl l",
        "Finset.sum_filter_add_sum_filter_not",
        "Finset.card_le_card_of_injOn",
        "have key := point_arith",
        "C0 + D + (Bchi χ).card + (Bchi χ).card * D",
    ):
        assert needle in point, needle

    layer = source("HeightAndVanishing/LayerLe.lean")
    for needle in ("def SumIn : Prop :=", "def SumOut : Prop :=", "def PointHV : Prop :="):
        assert needle in layer, needle

    thm_hv = source("HeightAndVanishing/ThmHV.lean")
    for needle in (
        "theorem UpperTheory.V.HV.thmHV",
        "Nat.log l (K.Rl l (Lchi ψ l)) + 3",
        "have hbig : Host.Big",
        "rw [hostCond",
    ):
        assert needle in thm_hv, needle

    prime = source("PrimeSetBoundDataOfPrimitiveChar.lean")
    for needle in (
        "def ThmHV",
        "def JointWin",
        "theorem jointWin_of",
        "max X0 X1",
        "List.le_sum_of_mem",
    ):
        assert needle in prime, needle

    vwin = source("CMFieldExponentialBounds/AdmissibleOfPageN.lean")
    for needle in (
        "theorem vwinAt_of_joint",
        "max J 1",
        "max P (ψ.N : ℝ)",
        "VVle.mono",
        "theorem vwin_of_joint",
    ):
        assert needle in vwin, needle

    joint = source("HeightAndVanishing/JointWinOfCounts.lean")
    for needle in ("pointHV_of_counts", "thmHV_of_counts", "jointWin_of_counts", "vwin_of_counts"):
        assert needle in joint, needle

    chain = data["method_chain"]
    assert [row["id"] for row in chain] == [f"M{i}" for i in range(1, 8)]
    assert sum(row["status"] == "CLOSED_SOURCE_SEMANTIC" for row in chain) == 1
    assert next(row for row in chain if row["id"] == "M3")["status"] == "CLOSED_SOURCE_SEMANTIC"
    assert next(row for row in chain if row["id"] == "M2")["status"] == (
        "PARTIAL_SOURCE_CERTIFICATE_NOT_COMPILED"
    )
    assert data["claim_boundary"]["witness_source_certificate_constructed"] is True
    assert data["claim_boundary"]["witness_source_certificate_compiled"] is False

    fp = data["finite_partition_substage"]
    assert fp["status"] == "CLOSED_SOURCE_SEMANTIC"
    assert fp["numeric_reverse_return"] == "IMPOSSIBLE_FROM_OUTPUT_PROP"
    assert len(fp["steps"]) == 6
    assert fp["output_formula"] == "C_point=C0+D+K+K*D where K=card(Bchi chi)"

    assert len(data["quantifier_rules"]) == 4
    assert len(data["cost_owners"]) == 7
    assert len({row["term"] for row in data["cost_owners"]}) == 7
    assert len(data["failure_repairs"]) == 6
    assert sum(row["status"] == "REPAIRED_IN_SOURCE" for row in data["failure_repairs"]) == 3
    assert len(data["formal_interfaces"]) == 5
    assert len(data["transcendence_transfer_tools"]) == 6

    assert data["result"] == {
        "method_chain_nodes": 7,
        "closed_source_semantic_substages": 1,
        "finite_partition_substage": "CLOSED_SOURCE_SEMANTIC",
        "witness_record_implementation": "PARTIAL_SOURCE_CERTIFICATE_NOT_COMPILED",
        "compiled_axiom_artifact_join": "OPEN",
        "p0_local_global_same_object": "PARTIAL",
        "rh_stage_completion_increment": 0,
        "completion_claim": False,
    }

    doc = DOC.read_text(encoding="utf-8")
    for needle in (
        "输入对象与不变量",
        "局部引理到全局消费者的七段链",
        "统一性与量词规则",
        "成本归属与组合律",
        "失败模式与修复",
        "形式化接口",
        "可迁移到超越数论的工具",
        "finite_partition_substage=CLOSED_SOURCE_SEMANTIC",
        "PARTIAL_SOURCE_CERTIFICATE_NOT_COMPILED",
        "RH_stage_completion_increment=0",
        "completion_claim=NONE",
    ):
        assert needle in doc, needle

    print("method_chain_nodes=7")
    print("finite_partition_substage=CLOSED_SOURCE_SEMANTIC")
    print("witness_record_implementation=PARTIAL_SOURCE_CERTIFICATE_NOT_COMPILED")
    print("compiled_axiom_artifact_join=OPEN")
    print("P0_LOCAL_GLOBAL_SAME_OBJECT=PARTIAL")
    print("RH_stage_completion_increment=0")
    print("completion_claim=NONE")
    print("RH_P0_LOCAL_GLOBAL_SAME_OBJECT_METHOD_CHAIN=PASS")


if __name__ == "__main__":
    main()
