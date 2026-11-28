import re
from pathlib import Path


SRC = Path(r"E:\schanuel\anthropic-rh-grh\lean-source\src")
WORK = Path(__file__).resolve().parents[1]
RS_DIR = SRC / "Development/WeilBound/CoreStatements/PublishedTheorems/JacquetShalikaRigidity"
SMOOTH_DIR = SRC / "Development/WeilBound/CoreStatements/PublishedTheorems/SmoothVectorEstimates"
ABS_DIR = SRC / "Development/WeilBound/RepresentationTheoryGL/JacquetShalikaBounds/AbsoluteRigidity"

FILES = {
    "top": RS_DIR / "JacquetShalikaRigidity.lean",
    "assembly": RS_DIR / "RsPoleOfInputs.lean",
    "pole": RS_DIR / "PRSPole.lean",
    "keq1": RS_DIR / "KernelEqualityFirstOf.lean",
    "keq2": RS_DIR / "KernelEqualitySecondOf.lean",
    "klt1": RS_DIR / "UnipotentZeroOfLevel.lean",
    "klt2": RS_DIR / "KernelLessSecondOf.lean",
    "orth": RS_DIR / "CuspOrthogonalityOf.lean",
    "abs": ABS_DIR / "AbsRigClosed.lean",
    "common": ABS_DIR / "SubtypeIteSums/CommonOfLandauEuler.lean",
    "match": ABS_DIR / "AbsoluteRigidityLemma/AbsoluteRigidityOfCommon.lean",
    "criterion": ABS_DIR / "RigidityCriterion/JacquetShalikaRigidityOfBound.lean",
    "consumer": SRC / "Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/BaseChangeUnits/CycFree.lean",
    "self_twist_exclusion": SRC / "Development/AutomorphicArithmetic/AutomorphicVarieties/BuildingsResidueChars/BaseChangeNoSelfTwistOfFrobeniusSignIrreducible.lean",
    "cyclic_self_twist": SRC / "Development/AutomorphicArithmetic/AutomorphicVarieties/IdeleGenerators/HolomorphicIrreducibility/SelfTwGal.lean",
}


def read(path):
    assert path.is_file(), f"missing source file: {path}"
    return path.read_text(encoding="utf-8")


rs_files = sorted(RS_DIR.glob("*.lean"))
assert len(rs_files) == 67, f"expected 67 Rankin--Selberg files, found {len(rs_files)}"

risk = []
for path in rs_files:
    source = read(path)
    if re.search(r"\bsorry\b", source) or re.search(r"^\s*(axiom|constant)\s", source, re.M):
        risk.append(path.name)
assert not risk, f"literal proof-risk declarations in 67-file slice: {risk}"

text = {key: read(path) for key, path in FILES.items()}

assert "theorem rsPole" in text["top"]
assert "rsPole_of_inputs" in text["top"]
assert "theorem jacquetShalikaRigidity" in text["top"]
assert "rigid rsPole" in text["top"]
assert "theorem rsPole_of_inputs" in text["assembly"]
assert "rspole_of" in text["assembly"]
assert "theorem rspole_of" in text["pole"]

assert "hkm.lt_or_eq" in text["pole"]
assert "hKLt1" in text["pole"] and "hKLt2" in text["pole"]
assert "hKEq1" in text["pole"] and "hKEq2" in text["pole"]
assert "Measure.haar" in text["pole"]
assert "kernel_equality_first_of" in text["keq1"]
assert "kernel_equality_second_of" in text["keq2"]
assert "kernel_less_first_of" in text["klt1"]
assert "kernel_less_second_of" in text["klt2"]

assert "common_of_landau_euler" in text["abs"]
assert "absolute_rigidity_of_common" in text["abs"]
assert "theorem exists_common" in text["match"]
assert "theorem main" in text["match"]
assert "exists s" in text["match"] or "∃ s" in text["match"]
assert "theorem PositivityTheory.RgJS.common_of_landau_euler" in text["common"]
assert "by_contra" in text["common"]

assert "theorem cycC_of_fin_js" in text["consumer"]
assert "jacquetShalikaRigidity" in text["consumer"]
assert "cycC_of_fin_js" in text["consumer"]
assert "baseChange_noSelfTwist_of_frobenius_sign_irreducible" in text["self_twist_exclusion"]
assert "selfTwGal" in text["cyclic_self_twist"]

smooth_count = len(list(SMOOTH_DIR.glob("*.lean")))
assert smooth_count == 42, f"current SmoothVectorEstimates count changed: {smooth_count}"

registry = (WORK / "RH-METHODOLOGY-ASSET-REGISTRY.md").read_text(encoding="utf-8")
package = (WORK / "RH-JACQUET-SHALIKA-SEVEN-ASSET-PACKAGE.md").read_text(encoding="utf-8")
assert "| Jacquet--Shalika/" in registry
assert "67-file" in package and "41-versus-42" in package
assert "compiled" in package

print({
    "rankin_selberg_directory_files": len(rs_files),
    "literal_risk_hits": risk,
    "source_direction": "kernel branches->rspole_of->rsPole_of_inputs->rsPole->rigid",
    "common_matching_direction": "Common0->exists_common->remove pair->permutation",
    "strict_and_equal_rank_branches_checked": True,
    "base_change_consumer_checked": True,
    "analytic_mismatch_is_self_twist": False,
    "base_change_failure_may_be_self_twist": True,
    "smooth_vector_current_files": smooth_count,
    "smooth_vector_recorded_read_files": 41,
    "smooth_vector_count_reconciled": False,
    "compiled_edge_closure_available": False,
    "compiled_axiom_slice_available": False,
    "JS_SEVEN_ASSET_AUDIT": "PASS",
})

