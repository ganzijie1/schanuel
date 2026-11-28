import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "RH-WHOLE-PROOF-METHODOLOGY-TAXONOMY-AUDIT.md"
DATA = ROOT / "computations" / "rh_whole_proof_methodology_taxonomy.json"


def table_rows(text: str, begin: str, end: str) -> list[list[str]]:
    block = text.split(begin, 1)[1].split(end, 1)[0]
    rows = []
    for line in block.splitlines():
        if not line.startswith("| ") or line.startswith("|---"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if cells[0] in {"类别", "优先级"}:
            continue
        rows.append(cells)
    return rows


def main() -> None:
    text = DOC.read_text(encoding="utf-8")
    data = json.loads(DATA.read_text(encoding="utf-8"))

    assert data["schema_version"] == 1
    assert data["audit_id"] == "RH_WHOLE_PROOF_METHODOLOGY_TAXONOMY"
    assert data["scope"] == "entire_proof_methodology_not_single_conclusion"

    boundary = data["claim_boundary"]
    assert set(boundary.values()) == {False}

    categories = data["categories"]
    expected_ids = [
        "C1_DECOMPOSITION",
        "C2_PARADIGMS",
        "C3_DEPENDENCY",
        "C4_FAILURE_REPAIR",
        "C5_FORMAL_TOOLS",
        "C6_METRIC_FINITE",
        "C7_TRANSFER",
    ]
    assert [category["id"] for category in categories] == expected_ids
    assert sum(len(category["nodes"]) for category in categories) == 32
    assert all(category["status"] in {"partial", "open"} for category in categories)
    assert any(category["status"] == "open" for category in categories)

    required = {"id", "name", "question", "status", "nodes", "evidence", "gap"}
    for category in categories:
        assert set(category) == required
        assert category["nodes"] and category["evidence"] and category["gap"]
        for relative in category["evidence"]:
            assert (ROOT / relative).is_file(), (category["id"], relative)

    taxonomy_rows = table_rows(
        text, "<!-- TAXONOMY-TABLE-BEGIN -->", "<!-- TAXONOMY-TABLE-END -->"
    )
    priority_rows = table_rows(
        text, "<!-- PRIORITY-TABLE-BEGIN -->", "<!-- PRIORITY-TABLE-END -->"
    )
    assert len(taxonomy_rows) == 7
    assert len(priority_rows) == len(data["priorities"]) == 5
    assert [row[-1] for row in taxonomy_rows] == [c["status"] for c in categories]
    assert [row[0] for row in priority_rows] == [p["priority"] for p in data["priorities"]]

    counts = data["coverage_counts"]
    assert counts == {
        "structured_proof_stages": 18,
        "completion_contract_complete_stages": 0,
        "taxonomy_categories": 7,
        "taxonomy_nodes": 32,
    }
    verdict = data["verdict"]
    assert verdict["more_than_single_conclusion"] is True
    assert verdict["methodology_skeleton_across_complete_proof"] is True
    assert verdict["whole_methodology_finished"] is False

    completion = (ROOT / "RH-METHODOLOGY-COMPLETION-CONTRACT.md").read_text(
        encoding="utf-8"
    )
    maturity = (ROOT / "RH-TO-SCHANUEL-TOOLCHAIN-MATURITY-AUDIT.md").read_text(
        encoding="utf-8"
    )
    assert "`0/18`" in completion
    assert "NOT_READY" in maturity
    assert "整个证明过程所产生的方法论" in text
    assert "不证明 RH" in text

    print("PASS categories=7 taxonomy_nodes=32 priorities=5")
    print("structured_stages=18 completion_contract_complete=0")
    print("whole_methodology_finished=false RH_claim=NONE Schanuel_claim=NONE")


if __name__ == "__main__":
    main()
