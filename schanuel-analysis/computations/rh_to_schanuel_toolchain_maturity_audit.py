import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "RH-TO-SCHANUEL-TOOLCHAIN-MATURITY-AUDIT.md"
DATA = ROOT / "computations" / "rh_to_schanuel_toolchain_maturity.json"


def parse_doc_statuses(text: str) -> dict[str, str]:
    block = text.split("<!-- MATURITY-GATE-TABLE-BEGIN -->", 1)[1].split(
        "<!-- MATURITY-GATE-TABLE-END -->", 1
    )[0]
    statuses = {}
    for line in block.splitlines():
        if not line.startswith("| G"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        assert len(cells) == 5, (len(cells), line)
        gate_id, _name, status, exit_criteria, evidence = cells
        assert gate_id not in statuses, gate_id
        assert exit_criteria and evidence
        statuses[gate_id] = status
    return statuses


def main() -> None:
    text = DOC.read_text(encoding="utf-8")
    data = json.loads(DATA.read_text(encoding="utf-8"))

    assert data["schema_version"] == 1
    assert data["audit_id"] == "RH_TO_SCHANUEL_TOOLCHAIN_MATURITY"
    assert data["status_vocabulary"] == ["CLOSED", "OPEN", "NO_GO"]

    gates = data["gates"]
    expected_ids = [f"G{i}" for i in range(1, 10)]
    assert [gate["gate_id"] for gate in gates] == expected_ids
    allowed = set(data["status_vocabulary"])
    doc_statuses = parse_doc_statuses(text)
    assert list(doc_statuses) == expected_ids

    for gate in gates:
        gate_id = gate["gate_id"]
        status = gate["status"]
        assert status in allowed, (gate_id, status)
        assert doc_statuses[gate_id] == status, (gate_id, doc_statuses[gate_id], status)
        assert gate["exit_criteria"].strip()
        assert gate["evidence"]
        assert gate["checkers"]
        assert gate["local_closed"]
        assert gate["no_go"]
        for relative in gate["evidence"] + gate["checkers"]:
            path = ROOT / relative
            assert path.is_file(), (gate_id, relative)
        if status == "OPEN":
            assert gate.get("first_blocker", "").strip(), gate_id
            assert "exit_certificate" not in gate, gate_id
        elif status == "CLOSED":
            assert gate.get("exit_certificate", "").strip(), gate_id
            assert "first_blocker" not in gate, gate_id
        else:
            assert gate.get("obstruction_certificate", "").strip(), gate_id

    all_closed = all(gate["status"] == "CLOSED" for gate in gates)
    decision = data["decision"]
    assert decision["all_gates_closed"] is all_closed
    expected_readiness = "READY" if all_closed else "NOT_READY"
    assert decision["SCHANUEL_MAIN_ATTACK_READINESS"] == expected_readiness
    assert decision["completion_claim"] == "NONE"
    assert decision["current_allowed_mode"] == "TRANSFER_PRESSURE_TESTS_ONLY"

    completion_contract = (ROOT / "RH-METHODOLOGY-COMPLETION-CONTRACT.md").read_text(
        encoding="utf-8"
    )
    gap_matrix = (ROOT / "RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md").read_text(
        encoding="utf-8"
    )
    charge_data = json.loads(
        (ROOT / "computations" / "rh_global_charge_owner_audit_a3.json").read_text(
            encoding="utf-8"
        )
    )
    assert "`0/18`" in completion_contract
    end_to_end_line = next(
        line for line in gap_matrix.splitlines() if line.startswith("| E_END_TO_END |")
    )
    end_to_end_cells = [
        cell.strip() for cell in end_to_end_line.strip().strip("|").split("|")
    ]
    assert end_to_end_cells[-8:] == [
        "partial",
        "partial",
        "open",
        "open",
        "partial",
        "partial",
        "open",
        "partial",
    ]
    assert charge_data["result"]["global_charge_ownership"] == "OPEN"
    assert charge_data["result"]["open_rows"] == 18
    assert charge_data["result"]["orphan_rows"] == 17
    assert "SCHANUEL_MAIN_ATTACK_READINESS = NOT_READY" in text
    assert "不验证任何猜想的数学真伪" in text
    assert "不得把它们写成工具链已经足以" in text

    print(
        "PASS gates=9 readiness="
        f"{decision['SCHANUEL_MAIN_ATTACK_READINESS']} no_go_ledger={gates[-1]['status']}"
    )
    print("completion_claim=NONE")


if __name__ == "__main__":
    main()
