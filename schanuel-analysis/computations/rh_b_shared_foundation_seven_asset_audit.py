from pathlib import Path


SRC = Path(r"E:\schanuel\anthropic-rh-grh\lean-source\src")
WORK = Path(__file__).resolve().parents[1]
FILES = {
    "iii3_local": SRC / "Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/InertCharpoly/GaloisLocalGlobalOfLocalGlobalCompatibility.lean",
    "iii3_trace": SRC / "Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/ClosedPhiFunctoriality/TraceEqNextCoeff.lean",
    "iii1_coord": SRC / "Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeDeformations/AbsCoord.lean",
    "iii1_dvr": SRC / "Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeDeformations/WPresEx.lean",
    "ii4_measure": SRC / "Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/DualFamilyCounting/NcValVolOrdA.lean",
    "ii4_trace": SRC / "Formalism/LocalToGlobal/SiegelLatticeTheory/CasimirVolumeRatios/SobTEqSobTM.lean",
    "ii4_density": SRC / "CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/SiegelDensitiesOfHermitianForm.lean",
}


def read(name):
    path = FILES[name]
    assert path.is_file(), f"missing source witness: {path}"
    return path.read_text(encoding="utf-8")


text = {name: read(name) for name in FILES}

# Local-prime object key: exact field/prime/completion/place and normalization.
for anchor in ("HeightOneSpectrum (𝓞 E)", "w.adicCompletion E", "IsPlaceOver A w", "rc (algNorm σ)"):
    assert anchor in text["iii3_local"]
assert "HeightOneSpectrum (𝓞 F)" in text["ii4_measure"]
assert "Ideal.absNorm v.asIdeal" in text["ii4_measure"]

# The deformation coefficient category and its actual length consumer share one DVR.
for anchor in ("maximalIdeal O", "ResidueField O"):
    assert anchor in text["iii1_dvr"] and anchor in text["iii1_coord"]
assert "Module.length O M ≤ V" in text["iii1_coord"]

# Haar existence is separate from the selected/self-dual normalization.
for anchor in ("Measure (", "IsAddHaarMeasure", "sdE"):
    assert anchor in text["ii4_measure"]
for anchor in ("CoordinateHaarMeasureStatement", "GramFiberMeasures", "Selfdual"):
    assert anchor in text["ii4_density"]

# Trace is a shared API with different object keys and roles.
assert "LinearMap.trace_eq_matrix_trace" in text["iii3_trace"]
assert "charpoly.nextCoeff" in text["iii3_trace"]
assert "Matrix.trace (A * Bᴴ)" in text["ii4_trace"]

package = (WORK / "RH-B-SHARED-FOUNDATION-SEVEN-ASSET-PACKAGE.md").read_text(encoding="utf-8")
registry = (WORK / "RH-METHODOLOGY-ASSET-REGISTRY.md").read_text(encoding="utf-8")
gap = (WORK / "RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md").read_text(encoding="utf-8")
for heading in ("active reuse graph", "normalization and object-key graph", "constants and hypothesis-use ledger", "reusable interfaces", "failure certificates", "applicability boundary", "low-memory audit"):
    assert heading in package
for layer in ("MATHLIB", "PROJECT", "SOURCE", "COMPILED", "AXIOM"):
    assert layer in package
assert "B 标准背景与共享基础库" in registry
assert "load-bearing-leaf census" in package
assert "版本锁定" in gap and "共享基础" in gap

print({
    "source_witnesses": len(FILES),
    "contract_families": ["local-prime", "DVR-length", "Haar", "trace-charpoly"],
    "source_reconciliation": True,
    "compiled_closure": False,
    "axiom_closure": False,
    "B_SHARED_FOUNDATION_SEVEN_ASSET_AUDIT": "PASS",
})
