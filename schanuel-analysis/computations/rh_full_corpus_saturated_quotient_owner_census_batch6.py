from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
REPO = Path(r"E:\schanuel\sources\grh-lean-short\grh-lean-main\grh")
MANIFEST = WORK / "RH-SHORT-MODULE-MANIFEST.json"
DOC = WORK / "RH-FULL-CORPUS-SATURATED-QUOTIENT-OWNER-CENSUS-BATCH6.md"

FILES = {
    "corank": "src/New/Spanning/RemainingTerms/LatticesOfCorank.lean",
    "parts": "src/New/Spanning/RemainingTerms/FrameParts.lean",
    "frames": "src/New/Spanning/RemainingTerms/FramesOverLattice.lean",
    "gain": "src/New/Spanning/RemainingTerms/Gain.lean",
    "edges": "src/New/UpperBound/ElementaryDivisors/Edges.lean",
    "elementary": "src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean",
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
assert line_count == 5111, line_count

for anchor in (
    "def originFunctions",
    "exists_originFunctions_factorization_det_dvd",
    "mulVec_mulVec_eq_self_of_mem_originFunctions",
    "def allEdgesForms",
):
    assert anchor in source["edges"], anchor

for anchor in (
    "def complementLattice",
    "coe_mem_complementLattice",
    "submoduleIndex_smul_complementLattice",
    "submoduleIndex_gram_eq_discriminant_sq",
):
    assert anchor in source["parts"], anchor

for anchor in (
    "exists_saturatedLattice_encard_rowVanishesModPiN_le",
    "tsum_index_saturatedLattice_le",
    "sum_discriminant_inv_le",
):
    assert anchor in source["corank"], anchor

for anchor in (
    "submoduleIndex_pairLattice_dvd_torsionIndex",
    "pairDiscriminant_sq_le",
):
    assert anchor in source["gain"], anchor

for anchor in (
    "exists_frameImage_mul_eq_of_sub_mem",
    "encard_le_of_le_termLattice",
):
    assert anchor in source["frames"], anchor

for anchor in (
    "def pairingMap",
    "def nearInverse",
    "exists_colengthDvd_range_pairingMap_mul_edgeRestriction",
    "theorem elementary_divisors",
):
    assert anchor in source["elementary"], anchor

doc = DOC.read_text(encoding="utf-8")
for token in (
    "44/803 modules",
    "22,133/477,124 lines",
    "full_census=false",
    "Do not split the quotient: saturate the image",
    "SaturatedRoyQuotientFrame",
    "without choosing a rational complement",
    "No `SaturatedRoyQuotientFrame` is proved",
    "G1,\nCRC-1, Gate I, and Schanuel remain open",
):
    assert token in doc, token

print({
    "authoritative_modules": 803,
    "authoritative_lines": 477124,
    "batch_modules": len(FILES),
    "batch_lines": line_count,
    "cumulative_audited_modules": 44,
    "cumulative_audited_lines": 22133,
    "transfer": "saturated-image-with-determinant-owner",
    "saturated_roy_quotient_frame_proved": False,
    "full_census": False,
    "RH_FULL_CORPUS_SATURATED_QUOTIENT_OWNER_CENSUS_BATCH6": "PASS",
})
