from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
REPO = Path(r"E:\schanuel\sources\grh-lean-short\grh-lean-main\grh")
MANIFEST = WORK / "RH-SHORT-MODULE-MANIFEST.json"
DOC = WORK / "RH-FULL-CORPUS-CHARACTER-LIFT-RALLIS-CENSUS-BATCH15.md"

FILES = {
    "lift": "src/New/OneLift/HeckeValues/CharacterLift.lean",
    "norm": "src/New/OneLift/HeckeValues/CharacterLiftNorm.lean",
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
assert line_count == 1418, line_count

for anchor in (
    "structure LValueData",
    "def kernelForm",
    "def trivialLift",
    "lemma normalizedDescent_eq_inner_kernelForm",
    "lemma inner_trivialLift",
    "lemma LValueData.map_trivialLift",
):
    assert anchor in source["lift"], anchor

for anchor in (
    "theorem LValueData.trivialLift_eq_smul_thetaLift",
    "lemma LValueData.hasLiftHeckePolynomial_trivialLift",
    "theorem LValueData.inner_thetaLift_constForm_self",
    "lemma eulerProd_placeSign_ne_zero",
    "lemma LValueData.inner_trivialLift_self_eq_L",
):
    assert anchor in source["norm"], anchor

doc = DOC.read_text(encoding="utf-8")
for token in (
    "82/803` modules",
    "48,332/477,124` lines",
    "full_census=false",
    "RoyCharacterLiftLine",
    "COMMONROY RoyCharacterLiftLine                              OPEN",
    "G1 / CRC-1 / GATE I / SCHANUEL                              OPEN",
):
    assert token in doc, token

print(
    {
        "authoritative_modules": 803,
        "authoritative_lines": 477124,
        "batch_modules": 2,
        "batch_lines": line_count,
        "cumulative_audited_modules": 82,
        "cumulative_audited_lines": 48332,
        "transfer": "RoyCharacterLiftLine",
        "commonroy_character_lift_line": False,
        "gate_i_proved": False,
        "schanuel_proved": False,
        "full_census": False,
        "RH_FULL_CORPUS_CHARACTER_LIFT_RALLIS_CENSUS_BATCH15": "PASS",
    }
)
