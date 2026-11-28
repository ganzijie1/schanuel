from pathlib import Path
import re


WORK = Path(__file__).resolve().parents[1]
DOC = WORK / "RH-END-TO-END-METHODOLOGY-SECOND-PASS.md"
text = DOC.read_text(encoding="utf-8")

for checkpoint in ("R0", "R1", "R2", "R3", "R4"):
    assert checkpoint in text, checkpoint

for axis in ("对象身份 O", "量词顺序 Q", "预算唯一收费 B", "活动性 A", "证据分层 E"):
    assert axis in text, axis

blockers = re.findall(r"^### (X\d+) ", text, flags=re.MULTILINE)
assert blockers == [f"X{i}" for i in range(1, 7)], blockers

audits = re.findall(r"\| (A\d+) \| `([^`]+)`", text)
assert [audit_id for audit_id, _ in audits] == [f"A{i}" for i in range(1, 9)], audits

for field in (
    "固定输入",
    "输出证书",
    "PASS 条件",
    "失败见证",
    "source_evidence",
    "compiled_evidence",
    "axiom_evidence",
    "semantic_evidence",
    "completion_claim = false",
):
    assert field in text, field

for reference in (
    "RH-LEAN-TOP-CHAIN.md",
    "RH-LEAN-FINAL-PACKAGE-FIELDS.md",
    "RH-END-TO-END-ASSEMBLY-SEVEN-ASSET-PACKAGE.md",
    "RH-CORPUS-INTERFACE-FIDELITY-SEVEN-ASSET-PACKAGE.md",
    "RH-METHODOLOGY-ASSET-REGISTRY.md",
    "RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md",
):
    assert reference in text, reference
    assert (WORK / reference).is_file(), reference

assert "RH 证明闭合" in text
assert "OPEN/PARTIAL" in text

print({
    "checkpoints": 5,
    "orthogonal_axes": 5,
    "integration_blockers": len(blockers),
    "next_executable_audits": len(audits),
    "four_evidence_ledgers_separate": True,
    "completion_claim": False,
    "RH_END_TO_END_METHODOLOGY_SECOND_PASS_AUDIT": "PASS",
})
