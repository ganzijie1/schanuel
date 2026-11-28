from __future__ import annotations

import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
DATA_PATH = HERE / "rh_methodology_lifecycle_incremental_audit.json"
DOC_PATH = ROOT / "RH-METHODOLOGY-LIFECYCLE-INCREMENTAL-AUDIT.md"
LEAN_ROOT = ROOT.parent / "anthropic-rh-grh" / "lean-source" / "src"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    doc = DOC_PATH.read_text(encoding="utf-8")

    require(data["scope"] == "methodology_not_conclusion", "wrong audit scope")
    for key, value in data["claim_boundary"].items():
        require(value is False, f"claim boundary {key} must remain false")

    lifecycle = data["lifecycle"]
    require(len(lifecycle) == 11, "expected eleven lifecycle responsibilities")
    require(len({row["id"] for row in lifecycle}) == len(lifecycle), "duplicate lifecycle id")
    allowed = set(data["status_vocabulary"])
    required = {
        "id",
        "responsibility",
        "method",
        "invariant",
        "status",
        "evidence",
        "gap",
        "exit_certificate",
    }
    for row in lifecycle:
        require(required <= row.keys(), f"missing fields in {row.get('id')}")
        require(row["status"] in allowed, f"invalid status in {row['id']}")
        require(row["status"] != "closed_local", f"unexpected closed stage {row['id']}")
        require(row["evidence"], f"missing evidence in {row['id']}")
        require(row["gap"].strip(), f"missing gap in {row['id']}")
        require(row["exit_certificate"].strip(), f"missing exit certificate in {row['id']}")
        require(row["id"] in doc, f"document omits {row['id']}")

    counts = {status: 0 for status in allowed}
    for row in lifecycle:
        counts[row["status"]] += 1
    summary = data["summary"]
    for status, count in counts.items():
        require(summary[status] == count, f"summary mismatch for {status}")
    require(summary["first_systemic_blocker"] == "L05_GLOBAL", "first blocker changed")
    require(summary["terminal_systemic_blocker"] == "L11_CONSUME", "terminal blocker changed")

    for anchor in data["lean_anchors"]:
        path = LEAN_ROOT / anchor["file"]
        require(path.is_file(), f"missing Lean anchor: {path}")
        text = path.read_text(encoding="utf-8")
        for token in anchor["tokens"]:
            require(token in text, f"missing token {token!r} in {path}")

    required_doc_phrases = [
        "不宣称 RH 或 GRH 已被证明",
        "对象设计",
        "有限化与紧致性",
        "局部到整体",
        "常数、误差与一次收费",
        "证书接口",
        "自动化工具",
        "失败回流",
        "L05_GLOBAL",
        "L11_CONSUME",
    ]
    for phrase in required_doc_phrases:
        require(phrase in doc, f"document omits required phrase: {phrase}")

    print("PASS RH methodology lifecycle incremental audit")
    print(f"lifecycle_stages={len(lifecycle)} partial={counts['partial']} open={counts['open']}")
    print("mathematical_completion=false checker_scope=structure+source-anchor-presence")


if __name__ == "__main__":
    main()
