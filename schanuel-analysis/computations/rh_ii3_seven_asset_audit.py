from pathlib import Path


SRC = Path(r"E:\schanuel\anthropic-rh-grh\lean-source\src")
WORK = Path(__file__).resolve().parents[1]
FILES = {
    "rows": SRC / "Development/AbelianVarietyTheory/Proofs/DivisorProofs/ColumnsMemberRowsOfLogLevelLe.lean",
    "merge": SRC / "Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsHtNumsOfKerSideLastSide.lean",
    "frame": SRC / "Development/AbelianVarietyTheory/Proofs/DivisorProofs/KerChainMatricesWithNormBounds.lean",
    "inputs": SRC / "Formalism/LocalToGlobal/Divisibility/Inputs.lean",
    "chain": SRC / "Formalism/LocalToGlobal/Divisibility/ConstantGeTwentyEight.lean",
    "height": SRC / "Formalism/DivisorInequality/DivisorInequalityProofs/EvenDegreeWeightBounds.lean",
    "correction": SRC / "Formalism/LocalToGlobal/Divisibility/DivisionHeightBoundStatement.lean",
    "bridge": SRC / "Formalism/LocalToGlobal/Divisibility/RecBridge.lean",
    "inactive": SRC / "Formalism/BranchSandwichDivisors/BranchIsometryProofs/GlobalBoundRefinements.lean",
}


def read(name):
    path = FILES[name]
    assert path.is_file(), f"missing source: {path}"
    return path.read_text(encoding="utf-8")


text = {name: read(name) for name in FILES}
assert "theorem rowsBody_colFace" in text["rows"]
assert "exists_htNums_of_kerSide_lastSide" in text["rows"]
for anchor in ("theorem exists_htNums_of_kerSide_lastSide", "KerSide R Emb C P", "LastSide R CT A", "HtNums R Emb"):
    assert anchor in text["merge"]
for anchor in ("theorem rowsBody_of_framed", "FactorBounds Q no hn.sz", "RowsBody Dc u Q f0 R"):
    assert anchor in text["frame"]
for anchor in ("structure HtNums", "def HtNums.sz"):
    assert anchor in text["inputs"]
assert "theorem height_chain_atR" in text["chain"]
assert "theorem height_bound_at_set" in text["height"]
for anchor in ("theorem HtNums.le_hu", "theorem exists_cu"):
    assert anchor in text["correction"]
for anchor in ("theorem meanEmb_eq_meanLog", "theorem wordFacts_of_clauses", "theorem wordFacts_of_face"):
    assert anchor in text["bridge"]
assert "theorem third_descent_inequality" in text["inactive"]

package = (WORK / "RH-II3-SEVEN-ASSET-PACKAGE.md").read_text(encoding="utf-8")
registry = (WORK / "RH-METHODOLOGY-ASSET-REGISTRY.md").read_text(encoding="utf-8")
gap = (WORK / "RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md").read_text(encoding="utf-8")
for heading in (
    "active causal and consumer graph",
    "metric, place and exact-mean object graph",
    "unique charging points and cancellation budget",
    "consumer interfaces",
    "failure certificates",
    "applicability boundary",
    "low-memory audit",
):
    assert heading in package
for anchor in (
    "CommonThresholdHtNums",
    "MeanPreservingMajorant",
    "CancellationFirstErrorLedger",
    "factor of two",
    "21 hypotheses",
    "FrameNumberBoundFamily",
    "Compl3",
    "LinkS",
    "third_descent_inequality",
    "theta-period",
    "same-object",
):
    assert anchor in package
assert "II3 阿基米德高度预算" in registry
for anchor in ("共同阈值", "21 条件", "exact-log-mean", "same-object", "compiled"):
    assert anchor in registry
for anchor in ("II3", "HtNums", "same-object", "21 条件"):
    assert anchor in gap

print({
    "fixed_source_files": len(FILES),
    "active_chain": "KerSide+LastSide->HtNums->height_bound_at_set->wordFacts",
    "mean_correction": "one-common-scalar",
    "inactive_third_descent_credited": False,
    "deep_21_supplier_ledger_closed": False,
    "compiled_closure": False,
    "II3_SEVEN_ASSET_AUDIT": "PASS",
})
