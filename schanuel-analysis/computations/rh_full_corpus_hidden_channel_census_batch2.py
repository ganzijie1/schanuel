from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
MANIFEST = WORK / "RH-SHORT-MODULE-MANIFEST.json"
DOC = WORK / "RH-FULL-CORPUS-HIDDEN-CHANNEL-CENSUS-BATCH2.md"
REPO = Path(r"E:\schanuel\sources\grh-lean-short\grh-lean-main\grh")

FILES = {
    "statements": "src/Statements.lean",
    "main": "src/Main.lean",
    "new_main": "src/New/Main.lean",
    "one_sided": "src/New/Reduction/OneSidedBound.lean",
    "main_ineq": "src/New/Reduction/MainInequality.lean",
    "criterion": "src/New/Reduction/Zeros/Criterion.lean",
    "existence": "src/New/Reduction/Data/Existence.lean",
    "data": "src/New/Reduction/Data/AdmissibleData.lean",
    "magnitudes": "src/New/Reduction/Data/Magnitudes.lean",
    "twists": "src/New/Reduction/Data/LevelAndTwists.lean",
    "twist_supply": "src/New/Congruences/FitTwistsExist.lean",
    "twist_iface": "src/New/Determinant/Twist/FitTwists.lean",
    "long_forms": "src/New/Determinant/Twist/LongForms.lean",
}


def read_fixed(relative: str) -> str:
    path = REPO / relative
    assert path.is_file(), path
    return path.read_text(encoding="utf-8")


assert MANIFEST.is_file() and DOC.is_file() and REPO.is_dir()

# Read only the manifest header, stopping before the 803-record payload.
header_lines = []
with MANIFEST.open(encoding="utf-8") as stream:
    for line in stream:
        if '"records"' in line:
            break
        header_lines.append(line)
        assert len(header_lines) < 100, "manifest header unexpectedly large"
header = "".join(header_lines)
assert '"module_count": 803' in header
assert '"main_closure_count": 803' in header
assert '"line_count": 477124' in header
assert str(REPO).replace("\\", "\\\\") in header

source = {key: read_fixed(path) for key, path in FILES.items()}
assert len(source) == 13

# Whole-record suppliers and actual projections.
for anchor in (
    "structure New.Data (P : Parameters) where",
):
    assert anchor in source["data"]
for anchor in (
    "structure Parameters.IsAdmissibleData",
    "structure Data.HasFields",
    "lemma Parameters.IsAdmissibleData.exists_hasFields",
    "theorem eventually_exists_data_of_isAdmissibleData",
    "theorem eventually_exists_data (P : Parameters)",
    "h_fields.m_eq",
    "h_fields.r_eq",
    "h_fields.natB_eq",
    "h_fields.towerExp_eq",
    "h_fields.natX_eq",
    "h_fields.natX₁_eq",
):
    assert anchor in source["existence"], anchor
assert "eventually_exists_data P hε hε_lt" in source["one_sided"]

# Typeclass channel: declarations, suppliers and expected-type consumers.
for anchor in (
    "class HasLogBound",
    "lemma HasLogBound.pos",
    "protected lemma le_of_hasLogBound",
    "HasLogBound D u D.logB",
    "HasLogBound D u D.m",
    "HasLogBound D u D.a",
):
    assert anchor in source["magnitudes"], anchor
assert source["one_sided"].count("Data.HasLogBound.pos D") >= 5
assert "(star_inequality D)" in source["one_sided"]
assert source["main_ineq"].count("D.le_of_hasLogBound") >= 2
assert source["main_ineq"].count("HasLogBound.pos D") >= 2

# Two-step coercion and its normQ consumer.
for anchor in (
    "abbrev TameChar.normQ",
    "structure Twist extends D.TameChar",
    "instance : Coe D.Twist D.TameChar",
    "structure MFoldTwist extends D.Twist",
    "instance : Coe D.MFoldTwist D.Twist",
    "def MFoldTwist.powTwist",
):
    assert anchor in source["twists"], anchor
for anchor in (
    "lemma New.Selmer.exists_mFoldTwist_hasDenominatorsLe",
    "lemma New.exists_isRegularFamily",
    "τ.normQ",
):
    assert anchor in source["twist_supply"], anchor

# Parent-record projection and the active LongForms -> main inequality edge.
assert "structure HasSmallRatios" in source["twist_iface"]
assert "structure IsRegularFamily" in source["twist_iface"]
assert "extends D.HasSmallRatios θ" in source["twist_iface"]
for anchor in (
    "theorem exists_hasSmallRatios_heightLe_liftDeterminant_div",
    "hθ.toHasSmallRatios",
    "theorem integral_forms_long",
):
    assert anchor in source["long_forms"], anchor
assert "integral_forms_long h_indep h_many h_index h_cov" in source["main_ineq"]

# Exact top-chain adapters.
assert "theorem star_inequality" in source["main_ineq"]
for anchor in (
    "lemma Data.primeRemainder_le",
    "lemma eventually_primeRemainder_natCast_le",
    "theorem eventually_primeRemainder_le_rpow",
    "theorem grh : DirichletLNonvanishingRightOfHalf",
    "LFunction_ne_zero_of_primeRemainder_le",
):
    assert anchor in source["one_sided"], anchor
assert "theorem New.LFunction_ne_zero_of_primeRemainder_le" in source["criterion"]
assert "lemma New.zeros_on_line" in source["new_main"]
assert "lemma New.zeta_zeros_on_line" in source["new_main"]
for anchor in (
    "theorem riemannHypothesis",
    "theorem riemannZeta_eq_zero_re",
    "theorem LFunction_ne_zero_of_half_lt_re",
    "theorem LFunction_eq_zero_re",
    "theorem LFunction_eq_zero_re_of_isPrimitive",
):
    assert anchor in source["main"], anchor

doc = DOC.read_text(encoding="utf-8")
for anchor in (
    "803 个模块",
    "477124 行",
    "13 个模块、3884 行、39 个声明或隐式接口节点",
    "MFoldTwist -> Twist -> TameChar",
    "full_census=false",
    "compiled_trace=false",
    "mathematical_completion_claim=NONE",
    "不证明 RH",
):
    assert anchor in doc, anchor

print({
    "authoritative_manifest_modules": 803,
    "authoritative_manifest_lines": 477124,
    "batch_modules": 13,
    "batch_lines": 3884,
    "audited_declaration_or_interface_nodes": 39,
    "channels": ["whole-record", "typeclass", "coercion", "adapter"],
    "full_census": False,
    "compiled_trace": False,
    "mathematical_completion_claim": "NONE",
    "RH_FULL_CORPUS_HIDDEN_CHANNEL_CENSUS_BATCH2": "PASS",
})
