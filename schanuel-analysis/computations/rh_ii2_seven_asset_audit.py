from pathlib import Path


SRC = Path(r"E:\schanuel\anthropic-rh-grh\lean-source\src")
WORK = Path(__file__).resolve().parents[1]
FILES = {
    "top": SRC / "Formalism/DivisorInequality/DivisorInequalityProofs/BaseLevelBoundsWithCovolumeHolds.lean",
    "untwist": SRC / "Formalism/QuotientMetricDivisors/HermitianTwistDivisors/PlaceSumSquares.lean",
    "weak": SRC / "Formalism/QuotientMetricDivisors/HermitianTwistDivisors/ConjugateWeightLatticeOfGeneral.lean",
    "lemma_rb": SRC / "Formalism/QuotientMetricDivisors/HermitianTwistDivisors/ReductionLemmaSecond.lean",
    "sum": SRC / "Formalism/QuotientMetricDivisors/HermitianTwistDivisors/BoundsSum.lean",
    "dual_mu": SRC / "Formalism/QuotientMetricDivisors/HermitianTwistDivisors/DualMu.lean",
    "dual_polygon": SRC / "Formalism/HarderNarasimhan/HarderNarasimhanProofs/DualPl.lean",
    "size_mu": SRC / "Formalism/HarderNarasimhan/HarderNarasimhanProofs/SizeMu.lean",
    "layer_cake": SRC / "Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean",
}


def read(name):
    path = FILES[name]
    assert path.is_file(), f"missing source: {path}"
    return path.read_text(encoding="utf-8")


text = {name: read(name) for name in FILES}

for anchor in ("theorem slope_bounds", "untwisted_choice", "divisor_bounds_chain_weak", "dual_lattice_measure", "log_covolume_slope_mu"):
    assert anchor in text["top"]
assert "theorem untwisted_choice" in text["untwist"]
for anchor in ("theorem second_step_refined_weak", "lemmaRb", "theorem divisor_bounds_chain_weak", "divisor_bounds_sum"):
    assert anchor in text["weak"]
for anchor in ("theorem lemmaRb_of", "prod_formula", "determinant_cauchy_schwarz", "index_change_formula"):
    assert anchor in text["lemma_rb"]
assert "theorem divisor_bounds_sum" in text["sum"]
for anchor in ("theorem dual_lattice_measure", "dual_polygon_identity", "size_maximal_slope"):
    assert anchor in text["dual_mu"]
for anchor in ("dualLat A ⊓ annO N", "theorem dual_polygon_identity", "size_maximal_slope"):
    assert anchor in text["dual_polygon"]
assert "theorem size_maximal_slope" in text["size_mu"]
assert "layer_cake_formula" in text["layer_cake"]

package = (WORK / "RH-II2-SEVEN-ASSET-PACKAGE.md").read_text(encoding="utf-8")
registry = (WORK / "RH-METHODOLOGY-ASSET-REGISTRY.md").read_text(encoding="utf-8")
gap = (WORK / "RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md").read_text(encoding="utf-8")
for heading in ("active causal graph", "trace-dual and quotient-metric object graph", "four charges and averaged budget", "II2 consumer interfaces", "failure certificates", "applicability boundary", "low-memory audit"):
    assert heading in package
for anchor in ("finite relative index", "infinite Gram loss", "field normalization", "frame defect", "II1", "II4", "same-object"):
    assert anchor in package
assert "II2 平均 Bost 斜率与 frame defect" in registry
assert "II2" in gap and "same-object" in gap

print({
    "fixed_source_files": len(FILES),
    "active_chain": "untwist->weak divisor chain->sum->slope_bounds",
    "charges": ["finite-index", "infinite-Gram", "field-shift", "frame-defect"],
    "horizontal_assets_recounted": False,
    "ii1_ii4_same_object_closed": False,
    "compiled_closure": False,
    "II2_SEVEN_ASSET_AUDIT": "PASS",
})
