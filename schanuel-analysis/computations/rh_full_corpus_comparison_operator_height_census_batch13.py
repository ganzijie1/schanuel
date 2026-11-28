from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
REPO = Path(r"E:\schanuel\sources\grh-lean-short\grh-lean-main\grh")
MANIFEST = WORK / "RH-SHORT-MODULE-MANIFEST.json"
DOC = WORK / "RH-FULL-CORPUS-COMPARISON-OPERATOR-HEIGHT-CENSUS-BATCH13.md"

FILES = {
    "height": "src/New/OneLift/LiftVolumeHeight.lean",
    "tested": "src/New/OneLift/TestedForms.lean",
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
assert len(source) == 2
assert line_count == 1403, line_count

for anchor in (
    "structure IsComparisonOperator",
    "noncomputable def comparisonOp",
    "lemma inner_goodLift_comparisonOp",
    "lemma exists_tight_frame_formTuples",
    "lemma comparisonOp_eq_sum",
    "theorem isComparisonOperator_comparisonOp",
    "lemma normDet_sq_mul_det_compression",
    "lemma heightLe_liftDeterminant_ratio",
):
    assert anchor in source["height"], anchor

for anchor in (
    "def IsOrthogonalToFalseLifts",
    "def IsTestForm",
    "def _root_.New.Selmer.DenominatorLe",
    "lemma exists_adjoint_heckePolyOnForms_comm",
    "lemma mem_sup_ker_sup_range_of_isOrthogonalToFalseLifts",
    "lemma normSqAt_starProjection_le",
):
    assert anchor in source["tested"], anchor

doc = DOC.read_text(encoding="utf-8")
for token in (
    "77/803` modules",
    "45,650/477,124` lines",
    "full_census=false",
    "RoyComparisonOperator",
    "COMMONROY RoyComparisonOperator                           OPEN",
    "G1 / CRC-1 / GATE I / SCHANUEL                             OPEN",
):
    assert token in doc, token

print(
    {
        "authoritative_modules": 803,
        "authoritative_lines": 477124,
        "batch_modules": 2,
        "batch_lines": line_count,
        "cumulative_audited_modules": 77,
        "cumulative_audited_lines": 45650,
        "transfer": "RoyComparisonOperator",
        "commonroy_comparison_operator": False,
        "gate_i_proved": False,
        "schanuel_proved": False,
        "full_census": False,
        "RH_FULL_CORPUS_COMPARISON_OPERATOR_HEIGHT_CENSUS_BATCH13": "PASS",
    }
)
