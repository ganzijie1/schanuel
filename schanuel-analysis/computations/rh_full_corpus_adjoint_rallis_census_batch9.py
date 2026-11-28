from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
REPO = Path(r"E:\schanuel\sources\grh-lean-short\grh-lean-main\grh")
MANIFEST = WORK / "RH-SHORT-MODULE-MANIFEST.json"
DOC = WORK / "RH-FULL-CORPUS-ADJOINT-RALLIS-CENSUS-BATCH9.md"

FILES = {
    "adjoint": "src/New/Determinant/Norms/AdjointThetaLift.lean",
    "kernel": "src/New/Determinant/Norms/VectorKernel.lean",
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
assert line_count == 1253, line_count

for anchor in (
    "def vectorKernel",
    "lemma gramForm_vectorKernel",
    "def vectorKernelForm",
    "lemma normalizedDescent_eq_inner_vectorKernelForm",
):
    assert anchor in source["kernel"], anchor

for anchor in (
    "lemma DescentPair.inner_thetaLift",
    "theorem coe_adjoint_singleLift",
    "theorem singleLift_eq_integral",
    "lemma DescentPair.chosenFactor_ne_zero",
    "theorem singleLift_injective",
    "theorem exists_hasSum_rallisTerm_inner_singleLift",
    "theorem exists_hasSum_inner_singleLift",
    "theorem exists_adjoint_singleLift_comp_eq",
):
    assert anchor in source["adjoint"], anchor

doc = DOC.read_text(encoding="utf-8")
for token in (
    "64/803` modules",
    "35,580/477,124` lines",
    "full_census=false",
    "ChangedOwnerRoyRallisWitness",
    "SNF(F)=(1^12)",
    "RH NONZERO GRAM CONSTANT AND LOCAL FACTORS               CLOSED",
    "COMMONROY MATCHED SQUARE = POSITIVE GRAM PATH            OPEN",
    "COMMONROY kappa != 0                                     OPEN",
    "G1 / CRC-1 / GATE I / SCHANUEL                            OPEN",
):
    assert token in doc, token

print({
    "authoritative_modules": 803,
    "authoritative_lines": 477124,
    "batch_modules": 2,
    "batch_lines": line_count,
    "cumulative_audited_modules": 64,
    "cumulative_audited_lines": 35580,
    "transfer": "changed-owner-rallis-nonvanishing-witness",
    "commonroy_primitive_first_edge": True,
    "commonroy_matched_square_equals_positive_gram": False,
    "commonroy_kappa_nonzero": False,
    "gate_i_proved": False,
    "schanuel_proved": False,
    "full_census": False,
    "RH_FULL_CORPUS_ADJOINT_RALLIS_CENSUS_BATCH9": "PASS",
})
