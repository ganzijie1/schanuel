from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
REPO = Path(r"E:\schanuel\sources\grh-lean-short\grh-lean-main\grh")
MANIFEST = WORK / "RH-SHORT-MODULE-MANIFEST.json"
DOC = WORK / "RH-FULL-CORPUS-INTEGRAL-MEASURE-CENTRAL-LINE-CENSUS-BATCH14.md"

FILES = {
    "integral": "src/New/OneLift/HeckeValues/AlgebraicPartIntegrality.lean",
    "size": "src/New/OneLift/HeckeValues/AlgebraicPartSize.lean",
    "central": "src/New/OneLift/HeckeValues/CentralAction.lean",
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
assert line_count == 1264, line_count

for anchor in (
    "def TameChar.IsIntegralMeasure",
    "lemma TameChar.IsIntegralMeasure.norm_sq",
    "lemma integralAlgebraicPart_mem_integralAway",
    "lemma isIntegralMeasure_integralAlgebraicPart",
):
    assert anchor in source["integral"], anchor

for anchor in (
    "lemma New.Data.CriticalPair.norm_map_integralAlgebraicPart_le",
    "lemma heightLe_norm_trivialLift_sq",
):
    assert anchor in source["size"], anchor

for anchor in (
    "def LValueData.centralRep",
    "def LValueData.normalizedCentralOp",
    "lemma LValueData.normalizedCentralOp_trivialLift",
    "lemma Selmer.DenominatorLe.norm_inner_starProjection_le",
):
    assert anchor in source["central"], anchor

doc = DOC.read_text(encoding="utf-8")
for token in (
    "80/803` modules",
    "46,914/477,124` lines",
    "full_census=false",
    "RoyIntegralMeasureLine",
    "COMMONROY RoyIntegralMeasureLine                          OPEN",
    "G1 / CRC-1 / GATE I / SCHANUEL                             OPEN",
):
    assert token in doc, token

print(
    {
        "authoritative_modules": 803,
        "authoritative_lines": 477124,
        "batch_modules": 3,
        "batch_lines": line_count,
        "cumulative_audited_modules": 80,
        "cumulative_audited_lines": 46914,
        "transfer": "RoyIntegralMeasureLine",
        "commonroy_integral_measure_line": False,
        "gate_i_proved": False,
        "schanuel_proved": False,
        "full_census": False,
        "RH_FULL_CORPUS_INTEGRAL_MEASURE_CENTRAL_LINE_CENSUS_BATCH14": "PASS",
    }
)
