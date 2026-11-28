from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "RH-METHODOLOGY-COMPLETION-CONTRACT.md"


def main() -> None:
    text = DOC.read_text(encoding="utf-8")
    block = text.split("<!-- COMPLETION-TABLE-BEGIN -->", 1)[1].split(
        "<!-- COMPLETION-TABLE-END -->", 1
    )[0]
    rows = []
    for line in block.splitlines():
        if not line.startswith("| A"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != 10:
            raise AssertionError(f"expected 10 cells, got {len(cells)}: {line}")
        rows.append(cells)

    expected_ids = [f"A{i:02d}" for i in range(1, 19)]
    actual_ids = [row[0] for row in rows]
    assert actual_ids == expected_ids, (actual_ids, expected_ids)

    allowed = {"closed", "partial", "open"}
    for row in rows:
        package_id, branch, *tail = row
        gates = tail[:6]
        package_status = tail[6]
        blocker = tail[7]
        assert all(gate in allowed for gate in gates), (package_id, gates)
        assert package_status in {"partial", "complete"}, (package_id, package_status)
        if package_status == "complete":
            assert gates == ["closed"] * 6, (package_id, gates)
            assert "退出证书" in blocker, (package_id, blocker)
        else:
            assert any(gate != "closed" for gate in gates), (package_id, gates)
            assert blocker, (package_id, branch)

    complete = sum(row[8] == "complete" for row in rows)
    assert f"`{complete}/18`" in text
    assert "不是汇总顶层结论" in text
    assert "新思路、新范式、新框架、新工具" in text
    assert "任何单一结论的闭合只计入相应环节的局部证据" in text
    assert "只作为迁移压力测试" in text
    assert "不能替代 RH" in text
    assert "不按结论数、文件数、checker 数或字段填充率折算" in text
    assert "same-object" in text and "quantifier-uniform" in text
    assert "finite-charge-once" in text and "weighted-metric" in text
    assert "不宣称 Schanuel 已证明" in text

    print(f"PASS rows={len(rows)} complete={complete} incomplete={len(rows) - complete}")
    print("completion_claim=NONE")


if __name__ == "__main__":
    main()
