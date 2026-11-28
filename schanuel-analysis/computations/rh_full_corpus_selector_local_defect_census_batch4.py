from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
REPO = Path(r"E:\schanuel\sources\grh-lean-short\grh-lean-main\grh")
MANIFEST = WORK / "RH-SHORT-MODULE-MANIFEST.json"
DOC = WORK / "RH-FULL-CORPUS-SELECTOR-AND-LOCAL-DEFECT-CENSUS-BATCH4.md"

FILES = {
    "positive": "src/New/Spanning/SecondMoment/PositiveType.lean",
    "few": "src/New/Spanning/SecondMoment/FewTranslates.lean",
    "spanning": "src/New/Spanning/SecondMoment/SpanningTheorem.lean",
    "class_count": "src/New/UpperBound/Size/ClassCount.lean",
    "estimates": "src/New/UpperBound/Size/Estimates.lean",
    "short_columns": "src/New/UpperBound/Size/ShortColumns.lean",
    "arch_size": "src/New/UpperBound/Size/ArchimedeanSize.lean",
    "local_div": "src/New/UpperBound/Divisibility/LocalDivisibility.lean",
    "seesaw": "src/New/UpperBound/Seesaw/SeesawIdentity.lean",
}


def read(relative: str) -> str:
    path = REPO / relative
    assert path.is_file(), path
    return path.read_text(encoding="utf-8")


assert REPO.is_dir() and MANIFEST.is_file() and DOC.is_file()
header = MANIFEST.read_text(encoding="utf-8")[:1000]
assert '"module_count": 803' in header
assert '"main_closure_count": 803' in header
assert '"line_count": 477124' in header

source = {key: read(path) for key, path in FILES.items()}
assert len(source) == 9
assert sum(text.count("\n") + (not text.endswith("\n")) for text in source.values()) == 4495

# Abstract second-moment selector and its concrete supplier.
for anchor in (
    "def IsSpread",
    "def hilbertSchmidtNorm",
    "def IsNearIsometry",
    "theorem isSpread_of_second_moment",
    "theorem IsSpread.exists_few_le_finrank_iSup_range",
):
    assert anchor in source["few"], anchor
for anchor in (
    "theorem isNearIsometry_e₀_comp_scaledPoincare",
    "lemma targetDim_mul_sum_hilbertSchmidtNorm_sq_le",
    "theorem isSpread_goodPoincare",
    "isSpread_of_second_moment h_unitary",
):
    assert anchor in source["spanning"], anchor

# Difference-operator imposition of local conditions with rank and size control.
for anchor in (
    "def ramifyingOp",
    "lemma ramifiedSourceForms_eq_range",
    "lemma finrank_ker_ramifyingOp_le",
    "lemma isShort_ramifyingOp",
    "lemma span_isShort_ramifiedSourceForms_eq_top",
):
    assert anchor in source["short_columns"], anchor

# A single local defect controls both valuation and colength.
for anchor in (
    "theorem IsMarked.isOntoUpToColength_prod_scaledHeckeOperator_pow",
    "theorem exists_colengthDvd_gaugeLe_compositeLift",
    "theorem exists_err_gaugeLe_compositeLift",
    "sum p in U, err p * log p <= D.errorUnit",
    "l <= err p * finrank C D.SourceForm",
):
    # Normalize source Unicode to ASCII-like tokens only where possible below.
    if anchor == "sum p in U, err p * log p <= D.errorUnit":
        assert "err p * log p" in source["local_div"]
    elif anchor == "l <= err p * finrank C D.SourceForm":
        assert "l ≤ err p * finrank ℂ D.SourceForm" in source["local_div"]
    else:
        assert anchor in source["local_div"], anchor

# Same input-independent scalar binds the two realizations.
for anchor in (
    "theorem seesaw_identity",
    "exists c : Cx",
    "forall vartheta : D.Twist",
    "forall phi : D.ramifiedSourceForms",
):
    if anchor == "exists c : Cx":
        assert "∃ c : ℂˣ" in source["seesaw"]
    elif anchor == "forall vartheta : D.Twist":
        assert "∀ ϑ : D.Twist" in source["seesaw"]
    elif anchor == "forall phi : D.ramifiedSourceForms":
        assert "∀ φ : D.ramifiedSourceForms" in source["seesaw"]
    else:
        assert anchor in source["seesaw"], anchor

# Exact Archimedean accounting of the same finite-place gains.
for anchor in (
    "lemma mainAmount_sub_add_two_mul_sum_gain",
    "theorem weylNormSq_compositeLift_le",
    "lemma normSqAt_goodProjTranslate_le",
):
    assert anchor in source["arch_size"], anchor

# Actual downstream consumers in ShortAndEnough.
consumer = read("src/New/Reduction/ShortAndEnough.lean")
for anchor in (
    "D.exists_err_gaugeLe_compositeLift.choose",
    "D.seesaw_identity D.besselForm D.besselPoint",
    "D.span_isShort_ramifiedSourceForms_eq_top",
    "weylNormSq_compositeLift_le hPsi",
    "normSqAt_goodProjTranslate_le h_chain",
    "D.isSpread_goodPoincare.exists_few_le_finrank_iSup_range",
):
    if anchor == "weylNormSq_compositeLift_le hPsi":
        assert "weylNormSq_compositeLift_le hΨ" in consumer
    else:
        assert anchor in consumer, anchor

doc = DOC.read_text(encoding="utf-8")
for anchor in (
    "32/803",
    "11720/477124",
    "771 个模块",
    "465404 行",
    "full_census=false",
    "near-isometry and Hilbert--Schmidt moment",
    "同一个局部误差同时支付 valuation 与 colength",
    "seesaw 的同对象绑定",
    "不声称 RH 或 Schanuel 已证明",
):
    assert anchor in doc, anchor

print({
    "authoritative_modules": 803,
    "authoritative_lines": 477124,
    "batch_modules": 9,
    "batch_lines": 4495,
    "cumulative_audited_modules": 32,
    "cumulative_audited_lines": 11720,
    "transfer_interfaces": [
        "second-moment-distributed-selector",
        "difference-operator-codimension-control",
        "shared-local-defect-valuation-colength",
        "input-independent-seesaw-binding",
    ],
    "full_census": False,
    "mathematical_completion_claim": "NONE",
    "RH_FULL_CORPUS_SELECTOR_LOCAL_DEFECT_CENSUS_BATCH4": "PASS",
})
