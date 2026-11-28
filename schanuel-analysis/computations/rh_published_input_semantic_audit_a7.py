from pathlib import Path


SRC = Path(r"E:\schanuel\anthropic-rh-grh\lean-source\src")
WORK = Path(__file__).resolve().parents[1]
DOC = WORK / "RH-PUBLISHED-INPUT-SEMANTIC-AUDIT-A7.md"

main = SRC / "Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean"
sofstar = SRC / "Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/SOfStar.lean"
spairs = SRC / "Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/SPairs.lean"

for path in (DOC, main, sofstar, spairs):
    assert path.is_file(), path

doc = DOC.read_text(encoding="utf-8")
main_text = main.read_text(encoding="utf-8")
sofstar_text = sofstar.read_text(encoding="utf-8")
spairs_text = spairs.read_text(encoding="utf-8")

# Exact three-field interface and active projections.
for field in ("caraianiLocalGlobalDual", "localLanglandsExists", "galoisRepOfPolarizedPairLit"):
    assert field in main_text
assert "O.localLanglandsExists" in main_text
assert "O.galoisRepOfPolarizedPairLit" in main_text
assert "O.caraianiLocalGlobalDual" in main_text
assert "car := O.caraianiLocalGlobalDual" in main_text

# Ignored-premise witnesses are source bodies, not absence-of-projection guesses.
assert "theorem field_of_starFull_alt (_ : _root_.UpperTheory.Zero.LLC.RecTExists) (_ : GlobalTheory.Published.LocalConverseGL)" in sofstar_text
assert "(_ : GlobalTheory.Published.LanglandsExhaustionGL) (H : _root_.UpperTheory.One.M.Row)" in sofstar_text
assert "pairU_of_star_alt H" in sofstar_text
assert "theorem carU_of_finite_gl_recT" in spairs_text
assert "fun _ _ h => h" in spairs_text

# Name/type/model mismatch and substantive adapter-only wrappers.
assert "siegel_eisenstein_simple_pole" in main_text
assert ": GlobalTheory.Published.UnusedSlot72 :=\n  trivial" in main_text
assert "unramified_doubling_gl_of_literature" in main_text
assert "GlobalTheory.UnramDoublingProof.unramifiedDoublingGL" in main_text
assert "weil_siegel_formula_unitary_of_literature" in main_text
assert "UpperTheory.Lit.Sw47.weilUnitary" in main_text

for item in ("P1", "P2", "P3", "W1", "W2", "W3", "W4", "W5", "W6", "W7", "D1", "D2", "D3"):
    assert item in doc, item
for column in ("intended proposition", "actual normalized type", "assumption use", "normalization", "active consequence", "source", "compiled", "axiom", "semantic"):
    assert column in doc, column
for required in (
    "MISMATCH: name/type/model",
    "MISMATCH: ignored-premise/thin-adapter",
    "deep_published_semantics=false",
    "compiled_axiom_join=false",
    "mathematical_completion_claim=NONE",
):
    assert required in doc, required

print({
    "scope": "R3_active_projections_and_deep_published_frontier",
    "direct_record_fields": 3,
    "wrapper_rows": 7,
    "deep_frontiers": 3,
    "explicit_mismatch_classes": ["ignored-premise", "name-type-model"],
    "deep_published_semantics": False,
    "compiled_axiom_join": False,
    "mathematical_completion_claim": "NONE",
    "RH_PUBLISHED_INPUT_SEMANTIC_AUDIT_A7": "PASS",
})
