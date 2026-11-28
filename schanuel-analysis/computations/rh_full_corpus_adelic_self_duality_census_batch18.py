from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
REPO = Path(r"E:\schanuel\sources\grh-lean-short\grh-lean-main\grh")
MANIFEST = WORK / "RH-SHORT-MODULE-MANIFEST.json"
DOC = WORK / "RH-FULL-CORPUS-ADELIC-SELF-DUALITY-CENSUS-BATCH18.md"

FILES = {
    "character": "src/Lib/Adelic/Adeles/AdditiveCharacter.lean",
    "basic": "src/Lib/Adelic/Adeles/Basic.lean",
    "idele": "src/Lib/Adelic/Adeles/IdeleModulus.lean",
    "local": "src/Lib/Adelic/Adeles/LocalFactors.lean",
    "semilocal": "src/Lib/Adelic/Adeles/SemilocalProducts.lean",
    "strong": "src/Lib/Adelic/Adeles/StrongApproximation.lean",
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
assert line_count == 3982, line_count

for anchor in (
    "def stdAddChar",
    "class IsCovolOneLattice",
    "instance isCovolOneLattice_ratAdeles",
    "instance isCovolOneLattice_ratMatrices",
):
    assert anchor in source["character"], anchor

for anchor in (
    "lemma denseRange_algebraMap_finAdele",
    "def idem",
    "lemma exists_idele_eq_uniformizer_zpow",
):
    assert anchor in source["basic"], anchor

for anchor in (
    "lemma ideleAbs_toAdele",
    "lemma ideleAbs_star",
    "lemma finIdeleAbs_adeleNorm",
):
    assert anchor in source["idele"], anchor

for anchor in (
    "lemma exists_reduction_and_idele_generator",
    "class SemilocalField",
    "def HasIntegralConductor",
):
    assert anchor in source["local"], anchor

for anchor in (
    "lemma evalPlaces_adeleOfLocal",
    "lemma map_evalPlaces_restrict_volume",
    "lemma sqrt_genIndex_le_prod_norm",
    "lemma adeleOfLocal_star",
):
    assert anchor in source["semilocal"], anchor

for anchor in (
    "lemma eq_of_forall_ψf_mul_eq",
    "lemma mem_ratAdeles_of_stdAddChar_eq_one",
    "instance isDualFamily_ratAdeles",
    "lemma strong_approximation",
):
    assert anchor in source["strong"], anchor

doc = DOC.read_text(encoding="utf-8")
for token in (
    "94/803` modules",
    "56,885/477,124` lines",
    "full_census=false",
    "RoyAdelicCharacterCompiler",
    "RH E IS ITS OWN ADELIC ANNIHILATOR                       CLOSED",
    "COMMONROY RoyAdelicCharacterCompiler                     OPEN",
    "G1 / CRC-1 / GATE I / SCHANUEL                            OPEN",
):
    assert token in doc, token

print(
    {
        "authoritative_modules": 803,
        "authoritative_lines": 477124,
        "batch_modules": 6,
        "batch_lines": line_count,
        "cumulative_audited_modules": 94,
        "cumulative_audited_lines": 56885,
        "adeles_directory_complete": True,
        "transfer": "RoyAdelicCharacterCompiler",
        "commonroy_adelic_character_compiler": False,
        "gate_i_proved": False,
        "schanuel_proved": False,
        "full_census": False,
        "RH_FULL_CORPUS_ADELIC_SELF_DUALITY_CENSUS_BATCH18": "PASS",
    }
)
