from pathlib import Path
import re


WORK = Path(__file__).resolve().parents[1]
DOC = WORK / "RH-TRANSFERABLE-METHODOLOGY-TOOLBOX.md"
text = DOC.read_text(encoding="utf-8")

expected = {
    "I": 6,
    "P": 6,
    "F": 6,
    "T": 7,
}
fields = (
    "**原 RH 环节**",
    "**抽象模板**",
    "**适用条件**",
    "**失败模式**",
    "**对 Schanuel 可测试预测**",
    "**证据状态**",
)

entries = re.split(r"(?=^### [IPFT]-\d+ )", text, flags=re.MULTILINE)[1:]
ids = []
for entry in entries:
    match = re.match(r"### ([IPFT]-\d+) ", entry)
    assert match, entry[:80]
    entry_id = match.group(1)
    ids.append(entry_id)
    for field in fields:
        assert field in entry, f"{entry_id} missing {field}"

for prefix, count in expected.items():
    actual = [entry_id for entry_id in ids if entry_id.startswith(prefix + "-")]
    assert len(actual) == count, (prefix, actual)
    assert actual == [f"{prefix}-{index}" for index in range(1, count + 1)]

candidate_entries = [entry for entry in entries if "候选" in entry]
assert candidate_entries
assert all("**证据状态**" in entry for entry in candidate_entries)

for anchor in (
    "RH-METHODOLOGY-ASSET-REGISTRY.md",
    "RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md",
    "determinant-line",
    "OncePaidDeterminantTower",
    "Smith/exterior",
    "Schur",
    "TypedLocalToGlobalCompiler",
    "SameObjectCertificate",
    "quantifier-first",
    "低内存可机核证书",
    "S-1 actual 非零 coupling",
):
    assert anchor in text, anchor

registry = (WORK / "RH-METHODOLOGY-ASSET-REGISTRY.md").read_text(encoding="utf-8")
gap = (WORK / "RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md").read_text(encoding="utf-8")
for anchor in ("II2", "II3", "III2", "V1"):
    assert anchor in registry
for anchor in ("D_DETERMINANT", "E_END_TO_END", "L_LEAN"):
    assert anchor in gap

print({
    "orthogonal_categories": expected,
    "entries": len(ids),
    "six_fields_per_entry": True,
    "candidate_status_explicit": True,
    "registry_cross_reference": True,
    "whole_gap_cross_reference": True,
    "completion_claim": False,
    "RH_TRANSFERABLE_METHODOLOGY_TOOLBOX_AUDIT": "PASS",
})
