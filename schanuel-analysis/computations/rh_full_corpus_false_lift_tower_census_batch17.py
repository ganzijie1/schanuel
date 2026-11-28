from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
REPO = Path(r"E:\schanuel\sources\grh-lean-short\grh-lean-main\grh")
MANIFEST = WORK / "RH-SHORT-MODULE-MANIFEST.json"
DOC = WORK / "RH-FULL-CORPUS-FALSE-LIFT-TOWER-CENSUS-BATCH17.md"

FILES = {
    "bottom": "src/New/OneLift/FalseLifts/BottomOfTower.lean",
    "step": "src/New/OneLift/FalseLifts/HyperbolicPlaneStep.lean",
    "periods": "src/New/OneLift/FalseLifts/PeriodsOfFalseLifts.lean",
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
assert line_count == 2738, line_count

assert "theorem descentsVanish_of_hyperplaneSumsAnnihilate" in source["bottom"]
for anchor in (
    "lemma eq_zero_of_heckePolyOp_eq_zero",
    "lemma descentsVanish_add_planes",
):
    assert anchor in source["step"], anchor

for anchor in (
    "lemma lift_polyVector_blockDatum_eq_zero",
    "lemma descentsVanish_hyperbolicSum",
    "theorem stdClassSum_gramForm_eq_zero",
    "theorem stdClassSum_gramForm_eq_zero_of_rank_one",
    "lemma stdClassSum_period_eq_zero",
    "lemma DividedSplitting.stdClassSum_inner_productForm_eq_zero",
):
    assert anchor in source["periods"], anchor

doc = DOC.read_text(encoding="utf-8")
for token in (
    "88/803` modules",
    "52,903/477,124` lines",
    "full_census=false",
    "RoyFalseRelationTower",
    "COMMONROY RoyFalseRelationTower                          OPEN",
    "G1 / CRC-1 / GATE I / SCHANUEL                            OPEN",
):
    assert token in doc, token

print(
    {
        "authoritative_modules": 803,
        "authoritative_lines": 477124,
        "batch_modules": 3,
        "batch_lines": line_count,
        "cumulative_audited_modules": 88,
        "cumulative_audited_lines": 52903,
        "false_lifts_directory_complete": True,
        "transfer": "RoyFalseRelationTower",
        "commonroy_false_relation_tower": False,
        "gate_i_proved": False,
        "schanuel_proved": False,
        "full_census": False,
        "RH_FULL_CORPUS_FALSE_LIFT_TOWER_CENSUS_BATCH17": "PASS",
    }
)
