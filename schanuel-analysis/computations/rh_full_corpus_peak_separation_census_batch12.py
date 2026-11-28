from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
REPO = Path(r"E:\schanuel\sources\grh-lean-short\grh-lean-main\grh")
MANIFEST = WORK / "RH-SHORT-MODULE-MANIFEST.json"
DOC = WORK / "RH-FULL-CORPUS-PEAK-SEPARATION-CENSUS-BATCH12.md"

FILES = {
    "one": "src/New/OneLift/ComparisonOperator/OneExchange.lean",
    "span": "src/New/OneLift/ComparisonOperator/ProductsSpan.lean",
    "estimate": "src/New/OneLift/ComparisonOperator/ThetaKernelEstimates.lean",
    "three": "src/New/OneLift/ComparisonOperator/ThreeExchanges.lean",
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
assert line_count == 3557, line_count

for anchor in (
    "lemma integrable_and_mul_stdClassSum_eq_integral_mul",
    "lemma mul_stdClassSum_eq_integral_mul_modKernel",
    "lemma stdClassSum_rowStabilizer_eq",
):
    assert anchor in source["one"], anchor

for anchor in (
    "theorem exists_choiceFn_approx",
    "def thetaKernelPairing",
    "theorem eq_zero_of_integral_choiceFn_thetaKernelPairing",
):
    assert anchor in source["span"], anchor

for anchor in (
    "norm_fockInner_realHeisenbergOp_le",
    "exists_norm_modKernel_sub_fockInner_le",
    "theorem norm_apply_one_le_of_forall_isPeak",
):
    assert anchor in source["estimate"], anchor

for anchor in (
    "def heckeValueProd",
    "lemma carrierForm_mem_rapidOfLevel_and_isAdelicHol",
    "lemma exists_mul_thirdExchangeLeftSide_eq_choiceFn",
    "lemma thirdExchangeLeftSide_eq_kernelClassSum",
):
    assert anchor in source["three"], anchor

doc = DOC.read_text(encoding="utf-8")
for token in (
    "75/803` modules",
    "44,247/477,124` lines",
    "full_census=false",
    "RoyPeakSeparation",
    "COMMONROY RoyPeakSeparation                              OPEN",
    "G1 / CRC-1 / GATE I / SCHANUEL                           OPEN",
):
    assert token in doc, token

print(
    {
        "authoritative_modules": 803,
        "authoritative_lines": 477124,
        "batch_modules": 4,
        "batch_lines": line_count,
        "cumulative_audited_modules": 75,
        "cumulative_audited_lines": 44247,
        "comparison_operator_directory_complete": True,
        "transfer": "RoyPeakSeparation",
        "commonroy_peak_separation": False,
        "gate_i_proved": False,
        "schanuel_proved": False,
        "full_census": False,
        "RH_FULL_CORPUS_PEAK_SEPARATION_CENSUS_BATCH12": "PASS",
    }
)
