import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "RH-COMPLETE-PROOF-METHODOLOGY-COVERAGE-MATRIX-AUDIT.md"
DATA = ROOT / "computations" / "rh_complete_proof_methodology_coverage_matrix.json"


def document_rows(text: str) -> list[list[str]]:
    block = text.split("<!-- METHOD-COVERAGE-TABLE-BEGIN -->", 1)[1].split(
        "<!-- METHOD-COVERAGE-TABLE-END -->", 1
    )[0]
    rows = []
    for line in block.splitlines():
        if not line.startswith("| ") or line.startswith("|---") or line.startswith("| 阶段"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        assert len(cells) == 9, (len(cells), line)
        rows.append(cells)
    return rows


def main() -> None:
    text = DOC.read_text(encoding="utf-8")
    data = json.loads(DATA.read_text(encoding="utf-8"))
    rows = data["rows"]

    assert data["schema_version"] == 1
    assert data["audit_id"] == "RH_COMPLETE_PROOF_METHODOLOGY_COVERAGE_MATRIX"
    assert data["novelty_axes"] == ["idea", "paradigm", "framework", "tool"]
    expected_ids = ["A18", "A01", "A02", "A03", "A04", "A05", "A13", "A14", "A06", "A07", "A08", "A09", "A10", "A11", "A12", "A15", "A16", "A17"]
    assert [row["id"] for row in rows] == expected_ids

    required = {"id", "stage", "mechanism", "novelty", "input_output", "failure", "transfer", "evidence", "gap", "status"}
    for row in rows:
        assert set(row) == required, row["id"]
        assert all(str(row[key]).strip() for key in required - {"novelty", "evidence"})
        assert set(row["novelty"]) == set(data["novelty_axes"])
        assert all(value.strip() for value in row["novelty"].values())
        assert row["status"] == "PARTIAL"
        assert row["evidence"]
        for relative in row["evidence"]:
            assert (ROOT / relative).is_file(), (row["id"], relative)

    doc_rows = document_rows(text)
    assert len(doc_rows) == len(rows) == 18
    assert all(row[-1] == "PARTIAL" for row in doc_rows)
    assert all(all(cell for cell in row) for row in doc_rows)

    result = data["coverage_result"]
    assert result["structured_stage_rows"] == 18
    assert result["completion_contract_complete_rows"] == 0
    assert result["full_coverage_claim"] is False
    assert result["mathematical_completion_claim"] == "NONE"

    completion = (ROOT / "RH-METHODOLOGY-COMPLETION-CONTRACT.md").read_text(encoding="utf-8")
    assert "`0/18`" in completion
    assert "新思路、新范式、新框架、新工具" in completion
    assert "不能据此声称“完整证明的方法论已经全量覆盖”" in text
    assert "checker 本身不证明数学真伪" in text
    assert "`18/18`" in text and "`0/18`" in text

    print("PASS stages=18 required_dimensions=8 novelty_axes=4")
    print("structured_rows=18 completion_contract_complete=0 full_coverage_claim=false")
    print("mathematical_completion_claim=NONE")


if __name__ == "__main__":
    main()
