from pathlib import Path


SRC = Path(r"E:\schanuel\anthropic-rh-grh\lean-source\src")
WORK = Path(__file__).resolve().parents[1]
FILES = {
    "dead": SRC / "Development/WeilBound/RepresentationTheoryGL/EisensteinResidues/AnisotropicGlobalForms/DmOfHyp.lean",
    "threshold": SRC / "Formalism/SharpRestriction/ParamsHeightRankConstant.lean",
    "literature": SRC / "Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean",
    "aggregator": SRC / "Formalism/FockGram/SymGramPosSemidef.lean",
}


def read(name):
    path = FILES[name]
    assert path.is_file(), f"missing representative source: {path}"
    return path.read_text(encoding="utf-8")


text = {name: read(name) for name in FILES}

# Dead middle conjunct, while the declaration retains substantive neighbors.
dead = text["dead"]
assert "def DM : Prop" in dead
assert "EisRegularAt" in dead and "∧ True ∧" in dead
assert "theorem dm_of_two" in dead and "trivial" in dead

# A disconnected threshold channel is a field-level finding, not a claim that the
# other threshold channels are vacuous.
threshold = text["threshold"]
assert "structure TransportedAlt where" in threshold
assert "K.pre ≤ c) ∧ True ∧" in threshold
assert threshold.count("trivial") >= 2

# Genuine name/type mismatch versus ignored parameters with substantive suppliers.
lit = text["literature"]
assert "siegel_eisenstein_simple_pole" in lit
assert ": GlobalTheory.Published.UnusedSlot72 :=\n  trivial" in lit
assert "unramified_doubling_gl_of_literature" in lit
assert "GlobalTheory.UnramDoublingProof.unramifiedDoublingGL" in lit
assert "weil_siegel_formula_unitary_of_literature" in lit
assert "UpperTheory.Lit.Sw47.weilUnitary" in lit
assert "siegelEisensteinSimplePole :=" in lit

# Imports and filename do not create absent exports.
aggregator = text["aggregator"]
for exported in ("theorem fockHerm", "theorem subIndexNorm", "theorem hermDual"):
    assert exported in aggregator
assert "theorem SymGramPosSemidef" not in aggregator
assert "theorem SymGramPosDef" not in aggregator

method = (WORK / "RH-INTERFACE-FIDELITY-METHODOLOGY.md").read_text(encoding="utf-8")
package = (WORK / "RH-CORPUS-INTERFACE-FIDELITY-SEVEN-ASSET-PACKAGE.md").read_text(encoding="utf-8")
registry = (WORK / "RH-METHODOLOGY-ASSET-REGISTRY.md").read_text(encoding="utf-8")
gap = (WORK / "RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md").read_text(encoding="utf-8")
for level in ("S0 signal", "S1 source-confirmed", "S2 consumer-confirmed", "S3 route-confirmed", "S4 compiled"):
    assert level in method and level in package
for permission in ("full", "restricted", "adapter-only", "excluded", "open"):
    assert f"`{permission}`" in package
for risk in ("whole-record", "typeclass", "coercion", "adapter"):
    assert risk in package
assert "corpus-wide 规格忠实性" in registry
assert "semantic interface" in gap and "whole-record/typeclass/adapter" in gap

print({
    "representative_sources": len(FILES),
    "risk_classes_checked": ["dead-field", "ignored-parameter", "conclusion-mismatch", "thin-aggregator"],
    "evidence_scale": "S0--S4",
    "full_census": False,
    "CORPUS_INTERFACE_FIDELITY_SEVEN_ASSET_AUDIT": "PASS",
})
