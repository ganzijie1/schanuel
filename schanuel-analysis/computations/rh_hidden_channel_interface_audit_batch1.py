from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
SRC = Path(r"E:\schanuel\anthropic-rh-grh\lean-source\src")
DOC = WORK / "RH-HIDDEN-CHANNEL-INTERFACE-AUDIT-BATCH1.md"

final_file = SRC / "Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean"
threshold_file = SRC / "Formalism/SharpRestriction/ParamsHeightRankConstant.lean"
hidden_file = SRC / "Formalism/SharpRestriction/ValuationFrobeniusEpsilon/InstLocalRingSymplecticCoefficients.lean"

for path in (DOC, final_file, threshold_file, hidden_file):
    assert path.is_file(), path

doc = DOC.read_text(encoding="utf-8")
final = final_file.read_text(encoding="utf-8")
threshold = threshold_file.read_text(encoding="utf-8")
hidden = hidden_file.read_text(encoding="utf-8")

# Whole-record fields and a direct terminal consumer.
for field in ("caraianiLocalGlobalDual", "localLanglandsExists", "galoisRepOfPolarizedPairLit"):
    assert field in final
assert "every_character_of_literature_of_vWin" in final
assert "local_langlands_gl_recT_exists_of_literature O) hV" in final

# Scoped dead certificate: the field exists and structural operations preserve it,
# but the audited Large consumer has literal True and its proofs return trivial.
for field in ("pre : ℝ", "t : List ℝ → ℝ", "mid : List ℝ → ℝ", "last : List ℝ → ℝ"):
    assert field in threshold
assert "(∀ c ∈ Fm.cPre, K.pre ≤ c) ∧ True ∧" in threshold
assert threshold.count("trivial") >= 2

# Coercion, abbreviation, and typeclass registration anchors.
assert "structure XV where" in hidden
assert "instance : CoeOut D7 XV" in hidden
assert "def condV (D : XV)" in hidden
assert "variable {D : D7} (V : VData D)" in hidden
assert "def artA : (ZMod (TV.condV D))ˣ →* TV.GalE D" in hidden
for abbreviation in ("abbrev QbarL", "abbrev GalE", "abbrev Chi"):
    assert abbreviation in hidden
for instance in ("VDataX.instRing", "VDataX.instDomain", "VDataX.instLocal", "VDataX.instAlg", "VDataX.instFin"):
    assert instance in hidden

# Higher-order predicates are applied in the body, not classified by projection search.
assert "def Closed (𝒞 : FamClass) (P :" in threshold
assert "theorem Closed.and" in threshold
assert "P Fm CH ∧ Q Fm CH" in threshold

for required in (
    "缺少文本投影只能得到 `open`，不能得到 `dead`",
    "`used=14`、`dead=1`、`open=5`",
    "S2",
    "full_census=false",
    "compiled_trace=false",
    "mathematical_completion_claim=NONE",
):
    assert required in doc, required

print({
    "channels": ["whole-record", "typeclass", "coercion", "abbreviation", "higher-order"],
    "ledger_rows": 20,
    "status_counts": {"used": 14, "dead_scoped": 1, "open": 5},
    "minimum_active_evidence": "S2",
    "textual_projection_absence_implies_dead": False,
    "full_census": False,
    "compiled_trace": False,
    "mathematical_completion_claim": "NONE",
    "RH_HIDDEN_CHANNEL_INTERFACE_AUDIT_BATCH1": "PASS",
})
