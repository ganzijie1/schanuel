"""Reproducible source-level checker for the Selmer -> CountV object crosswalk."""

from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
SOURCE = Path(r"E:\schanuel\anthropic-rh-grh\lean-source")
DATA = WORK / "computations" / "rh_selmer_countv_same_object_crosswalk.json"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def text(relative: str) -> str:
    return (SOURCE / relative).read_text(encoding="utf-8")


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    assert data["audit_id"] == "A3_SELMER_COUNTV_SAME_OBJECT_CROSSWALK"
    head = subprocess.run(
        ["git", "rev-parse", "HEAD"], cwd=SOURCE, check=True,
        text=True, capture_output=True,
    ).stdout.strip()
    assert head == data["artifact"]["source_commit"]
    assert sha256(WORK / data["artifact"]["a4_artifact"]) == data["artifact"]["a4_sha256"]

    for relative, expected in data["evidence_files"].items():
        path = SOURCE / relative
        assert path.is_file(), relative
        assert sha256(path) == expected, f"source hash changed: {relative}"
        assert subprocess.run(
            ["git", "diff", "--quiet", "HEAD", "--", relative], cwd=SOURCE
        ).returncode == 0, f"source file differs from HEAD: {relative}"

    a4 = json.loads((WORK / data["artifact"]["a4_artifact"]).read_text(encoding="utf-8"))
    declarations = {node["declaration"] for node in a4["nodes"]}
    assert "CountI/CountII/CountIII/CountV/CountZ suppliers" in declarations
    assert "UpperTheory.V.HV.vwin_of_counts" in declarations
    assert "UpperTheory.V.HV.DescentVanishingReductions.vwin_of_hypotheses_H_E_alt" in declarations

    anchors = {
        "src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/LinkedUnlE.lean": [
            "count_v_of_printed_bound_k_reduced_unitary_lift", "hN.coh.lf hN.coh.lt hN.coh.le", "hN.coh.gf hN.coh.ge hN.coh.pt",
        ],
        "src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/CountVOf.lean": [
            "countV_of_finiteness_duality_euler_host", "exists_hostFrame Ω c e ψ", "hostFrame_count hLF hLT hLE hGF hGE hPT", "abstract_count hM hM'",
        ],
        "src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/WindowBoundOfLiteratureLevel.lean": [
            "vwin_of_hypotheses_H_E_alt", "count_v_of_printed_bound_k_reduced_unitary_lift hH hK hE.2",
        ],
        "src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/HVCore.lean": [
            "(h5 : CountV)", "h1 h2 h3 h5 (countZ X.propZ)",
        ],
        "src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeDeformations/AdjointDiagonalRepPreservesWeightPiece.lean": [
            "abbrev gbar (j : ℤ)", "abbrev gloc (j : ℤ)", "def ZL (j : ℤ)", "def Count : Prop := ∀ j : ℤ",
        ],
        "src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeDeformations/SelmerComplexFiniteAndEulerCharacteristic.lean": [
            "theorem UpperTheory.selmerComplex_finite_and_euler_characteristic", "F.selmerCohomologyQuotient j", "F.Ob j", "F.ZL j v",
        ],
        "src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeDeformations/HostCount.lean": [
            "private theorem hc_count", "Frame.defect j", "theorem UpperTheory.V.UnitaryThreeInertia.hostFrame_count", "global_cohomology_finite_set hPT",
        ],
        "src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeDeformations/HostEx.lean": [
            "F : Frame c.O", "Ψ :=", "D := fun v => Dec (A v)", "vl :=",
        ],
        "src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeDeformations/AbstractCount.lean": [
            "F.LocVan → F.Count → F.VanE", "change _ + Frame.defect j ≤ _", "rw [← hd]",
        ],
        "src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeDeformations/ExistsRelations.lean": [
            "F.LocVan → F.Count →", "F.Ob j", "exists_relations",
        ],
        "src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/Counts.lean": [
            "def CountShape", "def CountV : Prop := CountShape",
        ],
        "src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeDeformations/GlobalCohomologyFiniteSet.lean": [
            "global_cohomology_finite_set", "twDual_inv_eq_zero", "∃ z : Z2 ρ",
        ],
    }
    for relative, needles in anchors.items():
        body = text(relative)
        for needle in needles:
            assert needle in body, f"missing anchor {relative}: {needle}"

    rows = data["crosswalk"]
    assert len(rows) == 9
    assert len({row["field_id"] for row in rows}) == len(rows)
    for row in rows:
        assert row["source_status"].startswith("MATCH")
        assert row["drift"] is None
        assert row["compiled_status"].startswith("OPEN")
        assert row["semantic_status"].startswith("OPEN")

    assert data["drift_audit"]["source_drifts_found"] == 0
    assert data["drift_audit"]["duplicate_charge_found"] is False
    result = data["result"]
    assert result["source_same_object_crosswalk"] == "CLOSED"
    assert result["a4_actual_countv_consumer"] == "SOURCE_MATCHED"
    assert result["charge_unique"] == "CLOSED_AT_SOURCE"
    assert result["compiled_column"] == "OPEN"
    assert result["semantic_column"] == "OPEN"
    assert result["axiom_column"] == "OPEN"
    assert result["overall"] == "OPEN" and result["completion_claim"] is False

    print({
        "crosswalk_rows": len(rows),
        "source_matches": sum(row["source_status"].startswith("MATCH") for row in rows),
        "source_drifts": data["drift_audit"]["source_drifts_found"],
        "a4_actual_countv_consumer": result["a4_actual_countv_consumer"],
        "charge_unique": result["charge_unique"],
        "compiled": result["compiled_column"],
        "semantic": result["semantic_column"],
        "axiom": result["axiom_column"],
        "overall": result["overall"],
        "A3_SELMER_COUNTV_CROSSWALK": "PASS",
    })


if __name__ == "__main__":
    main()
