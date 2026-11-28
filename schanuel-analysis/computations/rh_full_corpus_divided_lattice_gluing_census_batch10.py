from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
REPO = Path(r"E:\schanuel\sources\grh-lean-short\grh-lean-main\grh")
MANIFEST = WORK / "RH-SHORT-MODULE-MANIFEST.json"
DOC = WORK / "RH-FULL-CORPUS-DIVIDED-LATTICE-GLUING-CENSUS-BATCH10.md"

FILES = {
    "lattices": "src/New/OneLift/ComparisonOperator/GluedLattices.lean",
    "maps": "src/New/OneLift/ComparisonOperator/GluingMaps.lean",
    "exchange": "src/New/OneLift/ComparisonOperator/ExchangeData.lean",
    "determinants": "src/New/OneLift/ComparisonOperator/DeterminantProducts.lean",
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
assert len(source) == 4
assert line_count == 2941, line_count

for anchor in (
    "structure DividedLattice",
    "structure IsGlued",
    "lemma IsGlued.indicator_eq_sum",
    "def glueMatrix",
    "lemma exists_mul_glueMatrix_eq",
    "lemma exists_isGlued",
):
    assert anchor in source["lattices"], anchor

for anchor in (
    "def periodLift",
    "theorem twistFactor_smul_adjoint_glue_comp",
    "theorem periodLift_injective",
    "theorem twistFactor_ne_zero",
):
    assert anchor in source["maps"], anchor

for anchor in (
    "def carrierForm",
    "def choiceFn",
    "exists_int_weylRep_invariant_fockPoly_eq_smul_monomial",
):
    assert anchor in source["exchange"], anchor

for anchor in (
    "def stackedDetProd",
    "lemma twoSidedSubst_stackedDetProd",
    "def firstColsCoord",
    "lemma twoSidedSubst_firstColsCoord",
):
    assert anchor in source["determinants"], anchor

doc = DOC.read_text(encoding="utf-8")
for token in (
    "68/803` modules",
    "38,521/477,124` lines",
    "full_census=false",
    "RoyDividedLatticeGluing",
    "Smith factors `(1,1,2,2)`",
    "RH UNIQUE CONGRUENCE-ORBIT INDICATOR IDENTITY           CLOSED",
    "COMMONROY MOD-FOUR DIVIDED-LATTICE GLUING               OPEN",
    "COMMONROY NONZERO MATCHED-SQUARE SCALAR                  OPEN",
    "G1 / CRC-1 / GATE I / SCHANUEL                           OPEN",
):
    assert token in doc, token

print({
    "authoritative_modules": 803,
    "authoritative_lines": 477124,
    "batch_modules": 4,
    "batch_lines": line_count,
    "cumulative_audited_modules": 68,
    "cumulative_audited_lines": 38521,
    "transfer": "mod-four-divided-lattice-gluing",
    "commonroy_mod_four_gluing": False,
    "commonroy_nonzero_matched_square_scalar": False,
    "gate_i_proved": False,
    "schanuel_proved": False,
    "full_census": False,
    "RH_FULL_CORPUS_DIVIDED_LATTICE_GLUING_CENSUS_BATCH10": "PASS",
})
