"""Low-memory semantic anchors for RH full-corpus census batch 8."""

import json
from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
REPO = Path(r"E:\schanuel\sources\grh-lean-short\grh-lean-main\grh")
MANIFEST = WORK / "RH-SHORT-MODULE-MANIFEST.json"
DOC = WORK / "RH-FULL-CORPUS-EXCHANGE-SUPPLIER-CENSUS-BATCH8.md"

FILES = {
    "cone": "src/New/Determinant/Exchange/ConeImage.lean",
    "difference": "src/New/Determinant/Exchange/EquivariantDifference.lean",
    "explicit": "src/New/Determinant/Exchange/ExplicitMatching.lean",
    "large": "src/New/Determinant/Exchange/LargeTriple.lean",
    "partners": "src/New/Determinant/Exchange/MatchingPartners.lean",
    "negative": "src/New/Determinant/Exchange/NegativeIndices.lean",
    "square": "src/New/Determinant/Exchange/OneSquare.lean",
    "real": "src/New/Determinant/Exchange/RealVectors.lean",
    "planes": "src/New/Determinant/Exchange/RemovingPlanes.lean",
    "stable": "src/New/Determinant/Exchange/StableSpacesStandardData.lean",
    "theorem": "src/New/Determinant/Exchange/TheoremForPartners.lean",
    "descent": "src/New/Determinant/Exchange/VanishingDescends.lean",
}

EXPECTED_LINES = {
    FILES["cone"]: 475,
    FILES["difference"]: 351,
    FILES["explicit"]: 939,
    FILES["large"]: 1185,
    FILES["partners"]: 641,
    FILES["negative"]: 514,
    FILES["square"]: 1042,
    FILES["real"]: 788,
    FILES["planes"]: 685,
    FILES["stable"]: 848,
    FILES["theorem"]: 1109,
    FILES["descent"]: 185,
}


def read(relative):
    path = REPO / relative
    assert path.is_file(), path
    return path.read_text(encoding="utf-8")


def physical_lines(text):
    return text.count("\n") + int(bool(text) and not text.endswith("\n"))


assert REPO.is_dir() and MANIFEST.is_file() and DOC.is_file()
manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
assert manifest["module_count"] == 803
assert manifest["main_closure_count"] == 803
assert manifest["line_count"] == 477124

source = {key: read(path) for key, path in FILES.items()}
actual_lines = {path: physical_lines(source[key]) for key, path in FILES.items()}
assert actual_lines == EXPECTED_LINES, actual_lines
assert sum(actual_lines.values()) == 8762


def require(key, anchors):
    body = source[key]
    for anchor in anchors:
        assert anchor in body, (key, anchor)


require("partners", (
    "lemma New.Rows.areMatched_block",
    "def sameSectionPairs",
    "lemma sameSectionPairs.exists_linear_factor",
    "lemma mem_sameSectionPairs",
))
require("difference", (
    "lemma exists_isEquivariantLift_eq_thetaLarge_sub_smul",
    "sameSectionPairs",
    "IsEquivariantLift",
))
require("stable", (
    "lemma match_mem_of_stdColDatum",
    "def New.Space.Splitting.VanishesAtSelfDual",
    "theorem New.Exchange.IsEquivariantLift.apply_eq_zero_of_areMatched",
    "(hΦΨ : AreMatched O σ 𝔠.semilocalChar Φ Ψ)",
))
require("negative", (
    "lemma New.Exchange.centreCoeff_eq_zero_of_not_representedBy",
    "lemma New.Exchange.apply_eq_zero_of_forall_fixed_eq_zero",
))
require("large", (
    "def RowColExchangeIdentity",
    "def IsPeriodIdentity",
    "lemma exists_thetaLarge_eq_smul_of_isPeriodIdentity",
    "lemma rowColExchangeIdentity_of_periods",
))
require("real", (
    "theorem exists_contDiff_witt",
    "lemma IsWittBump.isPeriodIdentity",
    "theorem exists_rowColExchangeIdentity_sum",
))
require("cone", (
    "theorem exists_coneIntegrand_eq_smul",
    "theorem exists_thetaLarge_cone_eq_mul",
    "theorem exists_thetaLarge_cone_eq",
))
require("planes", (
    "theorem RowColExchangeIdentity.cone",
    "theorem RowColExchangeIdentity.dualCone",
    "lemma exists_rowColExchangeIdentity_removing_planes",
))
require("descent", (
    "theorem ThetaLargeVanishes.of_add_plane",
    "theorem ThetaLargeVanishes.of_add_planes",
    "(h_zero : ThetaLargeVanishes",
))
require("theorem", (
    "lemma exists_areMatched_modDatum_eq",
    "lemma exchange_of_matches",
    "lemma exchange_theorem",
    "theorem exchange_identity",
    "C * lValueProd 𝔪.places ν e ≠ 0",
))
require("square", (
    "structure IsSquare",
    "theorem exists_sum_pairLift_comp_pairTransposedLift_eq_smul",
    "theorem equivariant_and_exists_sum_eq_of_areMatched",
    "lemma one_square_identity_of_isEdgeFamily",
    "∃ C : ℝ, 0 < C ∧ ∃ κ : ℂ",
    "c ≠ 0 ∧",
    "SquareLaw (χ i) σ (κ / c)",
))
require("explicit", (
    "def matchedPoly",
    "theorem exists_stdClassSum_eq_mul_integral_modKernel",
    "lemma exists_mul_stdClassSum_eq_integral_modKernel",
))

doc = DOC.read_text(encoding="utf-8")
for token in (
    "62/803` modules",
    "34,327/477,124` lines",
    "`full_census=false`",
    "possibly-zero `SquareLaw`",
    "ChangedOwnerRoyExchangeSquare",
    "Smith factors `(1,1,2,2)`",
    "RH COMMON SQUARE SCALAR kappa != 0                       NOT SUPPLIED",
    "RH FIRST-EDGE INJECTIVITY BY EXCHANGE MODULES             NOT SUPPLIED",
    "COMMONROY COMBINED PRIMITIVE FIRST EDGE                  CLOSED FINITELY",
    "G1 / CRC-1 / GATE I / SCHANUEL                            OPEN",
):
    assert token in doc, token

print({
    "authoritative_modules": 803,
    "authoritative_lines": 477124,
    "batch_modules": 12,
    "batch_lines": 8762,
    "cumulative_audited_modules": 62,
    "cumulative_audited_lines": 34327,
    "transfer": "changed-owner-matched-exchange-square",
    "exchange_constant_c_nonzero": True,
    "common_square_scalar_kappa_nonzero_supplied": False,
    "first_edge_injectivity_supplied": False,
    "commonroy_changed_owner_square_proved": False,
    "gate_i_proved": False,
    "schanuel_proved": False,
    "full_census": False,
    "RH_FULL_CORPUS_EXCHANGE_SUPPLIER_CENSUS_BATCH8": "PASS",
})
