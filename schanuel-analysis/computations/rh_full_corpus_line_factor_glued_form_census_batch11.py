from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
REPO = Path(r"E:\schanuel\sources\grh-lean-short\grh-lean-main\grh")
MANIFEST = WORK / "RH-SHORT-MODULE-MANIFEST.json"
DOC = WORK / "RH-FULL-CORPUS-LINE-FACTOR-GLUED-FORM-CENSUS-BATCH11.md"

FILES = {
    "line": "src/New/OneLift/ComparisonOperator/LineCoordinates.lean",
    "first": "src/New/OneLift/ComparisonOperator/FirstFactors.lean",
    "glued": "src/New/OneLift/ComparisonOperator/GluedForms.lean",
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
assert len(source) == 3
assert line_count == 2169, line_count

for anchor in (
    "def New.HasWeightNormSqLe",
    "lemma New.HasWeightNormSqLe.mul",
    "lemma New.HasWeightNormSqLe.prod",
    "lemma toPoly_stackedDetProdCoords",
    "lemma weylNormSq_comp_eval_stackedDetProdCoords_le",
    "lemma exists_isHomogeneousOverEntries_smul_stackedDetProdCoords",
):
    assert anchor in source["line"], anchor

for anchor in (
    "lemma firstFactorSize_sq_le_exp",
    "lemma modKernelBilin_stackedDetProdCoords_equivariant",
    "structure IsIntegralAndSmall",
    "lemma exists_star_leftSideSeries_eq_classSum",
    "lemma exists_isIntegralAndSmall_leftSideSeries",
):
    assert anchor in source["first"], anchor

for anchor in (
    "lemma normalizedDescent_productForm",
    "lemma normalizedDescent_stdClassSum_productForm",
    "lemma weylGauge_cartanProduct_le",
    "denominatorExponent",
):
    assert anchor in source["glued"], anchor

doc = DOC.read_text(encoding="utf-8")
for token in (
    "71/803` modules",
    "40,690/477,124` lines",
    "full_census=false",
    "RoyLineFactorGluing",
    "COMMONROY RoyLineFactorGluing                              OPEN",
    "G1 / CRC-1 / GATE I / SCHANUEL                             OPEN",
):
    assert token in doc, token

print(
    {
        "authoritative_modules": 803,
        "authoritative_lines": 477124,
        "batch_modules": 3,
        "batch_lines": line_count,
        "cumulative_audited_modules": 71,
        "cumulative_audited_lines": 40690,
        "transfer": "RoyLineFactorGluing",
        "commonroy_line_factor_gluing": False,
        "gate_i_proved": False,
        "schanuel_proved": False,
        "full_census": False,
        "RH_FULL_CORPUS_LINE_FACTOR_GLUED_FORM_CENSUS_BATCH11": "PASS",
    }
)
