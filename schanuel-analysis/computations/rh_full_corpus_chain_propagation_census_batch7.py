"""Low-memory semantic anchors for RH full-corpus census batch 7."""

import json
from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
REPO = Path(r"E:\schanuel\sources\grh-lean-short\grh-lean-main\grh")
MANIFEST = WORK / "RH-SHORT-MODULE-MANIFEST.json"
DOC = WORK / "RH-FULL-CORPUS-CHAIN-PROPAGATION-CENSUS-BATCH7.md"

FILES = {
    "chain_norms": "src/New/Determinant/Chain/ChainNorms.lean",
    "moduli": "src/New/Determinant/Chain/Moduli.lean",
    "norm_of_chain": "src/New/Determinant/Chain/NormOfChain.lean",
    "square_law": "src/New/Determinant/Chain/SquareLaw.lean",
    "triangle_lifts": "src/New/Determinant/Chain/TriangleLifts.lean",
    "triangle_norms": "src/New/Determinant/Chain/TriangleNorms.lean",
}

EXPECTED_LINES = {
    FILES["chain_norms"]: 807,
    FILES["moduli"]: 430,
    FILES["norm_of_chain"]: 528,
    FILES["square_law"]: 511,
    FILES["triangle_lifts"]: 658,
    FILES["triangle_norms"]: 498,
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
assert sum(actual_lines.values()) == 3432


def require(key, anchors):
    body = source[key]
    for anchor in anchors:
        assert anchor in body, (key, anchor)


require("square_law", (
    "structure SquareLaw",
    "lemma SquareLaw.card_mul_apply_fromRows_eq",
    "lemma _root_.New.AreMatched.unique",
    "lemma SquareLaw.exists_sum_matrixFourier_eq_sum_nextDatum",
    "hψ : ψ.IsPrimitive",
    "hχ : IsPrimitiveMulChar χ",
))
require("triangle_lifts", (
    "def triangleLift",
    "def triangleBase",
    "theorem Exchange.IsEdgeFamily.exists_inner_modLift_eq_inner_modTransposedLift",
    "theorem exists_hasSum_inner_triangleFirstLift",
    "lemma eq_zero_of_triangleFirstLift_eq_zero",
    "rallis_inner_product_cosetTerm",
))
require("moduli", (
    "def HasAbsUpToNormPower",
    "lemma HasAbsUpToNormPower.mul",
    "lemma HasAbsUpToNormPower.prod",
    "def IsRamifiedRatio",
    "theorem HasSmallRatios.heightLe_inv_rpow_mul_prod",
    "lemma isRamifiedRatio_quotientRatio",
))
require("chain_norms", (
    "theorem exists_triangleLift_triangleTransposedLift_comm",
    "theorem exists_triangleTransposedLift_adjoint_comm",
    "theorem exists_isTriangle",
    "lemma inner_lowerChainAtLevel",
    "lemma lowerChainAtLevel_injective",
))
require("triangle_norms", (
    "structure IsTriangle",
    "structure HasSquareModuli",
    "lemma ChainCommutes.succ",
    "lemma ChainAdjoint.succ",
    "lemma IsTriangle.eq_zero_of_weightedChain_eq_zero",
    "lemma IsTriangle.exists_inner_weightedChain_eq",
    "[∀ (t : I) (n : ℕ), NeZero (w t n)]",
))
require("norm_of_chain", (
    "def liftDeterminant",
    "def chainDeterminant",
    "theorem normDet_goodLift_sq_pos",
    "theorem chainDeterminant_pos",
    "theorem exists_adjoint_chain_comp_eq_smul_rallisProduct",
    "lemma exists_chainDeterminant_eq_pow_mul_prod_liftDeterminant",
    "theorem exists_div_chainDeterminant_one_eq",
))

doc = DOC.read_text(encoding="utf-8")
for token in (
    "50/803` modules",
    "25,565/477,124` lines",
    "`full_census=false`",
    "square-local commutation to triangular-chain propagation",
    "This is same-owner elimination",
    "powerful consumers of typed hypotheses",
    "BasedRoySquareTriangle",
    "COMMONROY OWNER-PRESERVING LOCAL SQUARE                 OPEN",
    "G1 / CRC-1 / GATE I / SCHANUEL                          OPEN",
):
    assert token in doc, token

print({
    "authoritative_modules": 803,
    "authoritative_lines": 477124,
    "batch_modules": 6,
    "batch_lines": 3432,
    "cumulative_audited_modules": 50,
    "cumulative_audited_lines": 25565,
    "transfer": "based-square-triangle-same-owner-determinant",
    "commonroy_local_square_proved": False,
    "gate_i_proved": False,
    "schanuel_proved": False,
    "full_census": False,
    "RH_FULL_CORPUS_CHAIN_PROPAGATION_CENSUS_BATCH7": "PASS",
})
