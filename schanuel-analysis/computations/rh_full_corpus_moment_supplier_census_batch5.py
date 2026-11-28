from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
REPO = Path(r"E:\schanuel\sources\grh-lean-short\grh-lean-main\grh")
MANIFEST = WORK / "RH-SHORT-MODULE-MANIFEST.json"
DOC = WORK / "RH-FULL-CORPUS-MOMENT-SUPPLIER-CENSUS-BATCH5.md"

FILES = {
    "moments": "src/New/Spanning/Unfolding/Moments.lean",
    "bounds": "src/New/Spanning/Unfolding/MomentBounds.lean",
    "square": "src/New/Spanning/Unfolding/SquareExpansion.lean",
    "energy": "src/New/Spanning/MainTerm/EnergyEstimate.lean",
    "global_to_local": "src/New/Spanning/MainTerm/GlobalToLocal.lean",
    "sieve": "src/New/Spanning/MainTerm/GlobalSieve.lean",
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
line_count = sum(text.count("\n") + (not text.endswith("\n")) for text in source.values())
assert len(source) == 6
assert line_count == 5302, line_count

for anchor in (
    "HasAmplitudeBlocks.hilbertSchmidtNorm_sq_eq_secondMoment",
    "lemma besselTranslate_one",
    "lemma besselTranslate_mul",
    "lemma adjoint_besselTranslate",
    "HasAmplitudeBlocks.rep_comp_eq_comp_besselTranslate",
    "HasAmplitudeBlocks.sum_hilbertSchmidtNorm_sq_le",
    "HasAmplitudeBlocks.isNearIsometry_piTensorElem_comp",
):
    assert anchor in source["moments"], anchor

for anchor in (
    "secondMoment_univ_eq_secondMoment_compl_besselS",
    "theorem sum_secondMoment_le",
):
    assert anchor in source["bounds"], anchor

assert "theorem secondMoment_compl_besselS_le" in source["square"]
assert "theorem linkSecondMoment_isOpenElement_le" in source["energy"]

for anchor in (
    "IsFillingData.cosetAmplitude_eq_kloostermanSum_smul",
    "IsFillingData.scaledOrbitalIntegral_smul_eq_cosetAmplitude",
):
    assert anchor in source["global_to_local"], anchor

for anchor in (
    "noncomputable def globalWeight",
    "lemma globalWeight_nonneg",
    "theorem sieve",
):
    assert anchor in source["sieve"], anchor

doc = DOC.read_text(encoding="utf-8")
for token in (
    "38/803 modules",
    "17,022/477,124 lines",
    "full_census=false",
    "exact block owner",
    "RationalWeightedRoyFrame",
    "Arbitrary real whitening is insufficient",
    "No such Roy frame is",
    "Gate I",
    "Schanuel remain open",
):
    assert token in doc, token

print({
    "authoritative_modules": 803,
    "authoritative_lines": 477124,
    "batch_modules": len(FILES),
    "batch_lines": line_count,
    "cumulative_audited_modules": 38,
    "cumulative_audited_lines": 17022,
    "transfer": "exact-owner-to-positive-weighted-sieve",
    "roy_replacement_proved": False,
    "full_census": False,
    "RH_FULL_CORPUS_MOMENT_SUPPLIER_CENSUS_BATCH5": "PASS",
})
