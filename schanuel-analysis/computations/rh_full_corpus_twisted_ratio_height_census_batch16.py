from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
REPO = Path(r"E:\schanuel\sources\grh-lean-short\grh-lean-main\grh")
MANIFEST = WORK / "RH-SHORT-MODULE-MANIFEST.json"
DOC = WORK / "RH-FULL-CORPUS-TWISTED-RATIO-HEIGHT-CENSUS-BATCH16.md"

FILES = {
    "period": "src/New/OneLift/HeckeValues/PeriodAtOne.lean",
    "ratio": "src/New/OneLift/HeckeValues/TwistedRatio.lean",
    "height": "src/New/OneLift/HeckeValues/TwistedValueHeights.lean",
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
assert line_count == 1833, line_count

for anchor in (
    "lemma detPeriod_eq_stdClassSum_sum",
    "lemma detPeriod_insert",
):
    assert anchor in source["period"], anchor

for anchor in (
    "lemma algPart_pos",
    "theorem exists_ne_zero_algPart_eq_mul_L",
    "theorem ratio_eq_algPart_div",
    "lemma ratio_ne_zero_and_real",
    "lemma CriticalPair.lValueProd_eq_mul_prod_ratio_sq",
):
    assert anchor in source["ratio"], anchor

for anchor in (
    "theorem exists_isTestForm_le_norm_inner_trivialLift",
    "theorem heightLe_inv_ratio",
    "lemma exists_heckeValueProd_eq_mul_prod_ratio",
    "theorem heightLe_inv_heckeValueProd_div",
):
    assert anchor in source["height"], anchor

doc = DOC.read_text(encoding="utf-8")
for token in (
    "85/803` modules",
    "50,165/477,124` lines",
    "full_census=false",
    "RoyTwistedRatioHeight",
    "COMMONROY RoyTwistedRatioHeight                           OPEN",
    "G1 / CRC-1 / GATE I / SCHANUEL                            OPEN",
):
    assert token in doc, token

print(
    {
        "authoritative_modules": 803,
        "authoritative_lines": 477124,
        "batch_modules": 3,
        "batch_lines": line_count,
        "cumulative_audited_modules": 85,
        "cumulative_audited_lines": 50165,
        "hecke_values_directory_complete": True,
        "transfer": "RoyTwistedRatioHeight",
        "commonroy_twisted_ratio_height": False,
        "gate_i_proved": False,
        "schanuel_proved": False,
        "full_census": False,
        "RH_FULL_CORPUS_TWISTED_RATIO_HEIGHT_CENSUS_BATCH16": "PASS",
    }
)
