"""Check the independent 18-package RH methodology coverage audit."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "RH-18-PACKAGE-METHODOLOGY-COVERAGE-INDEPENDENT-AUDIT.md"


def main() -> None:
    body = REPORT.read_text(encoding="utf-8")
    rows = []
    for line in body.splitlines():
        if line.startswith("| A") and line[3:5].isdigit():
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            if len(cells) == 8:
                rows.append(cells)

    expected = [f"A{index:02d}" for index in range(1, 19)]
    found = [row[0].split()[0] for row in rows]
    assert found == expected, found
    assert all(len(row) == 8 for row in rows)
    assert all(row[-1] == "`PARTIAL`" for row in rows)

    for interface in (
        "II2SameObjectBridge",
        "ChainCompositionCertificate",
        "MetrizedAugmentedEndpointBridge",
        "EndToEndWindowContradictionAssembly",
    ):
        assert interface in body
    assert "0/18 complete" in body
    assert "不得以文件数、checker 数、字段填充率" in body

    print({
        "packages": len(rows),
        "unique_packages": len(set(found)),
        "package_status": "PARTIAL",
        "complete_packages": 0,
        "critical_open_interfaces": 4,
        "RH_18_PACKAGE_METHODOLOGY_COVERAGE_INDEPENDENT_AUDIT": "PASS",
    })


if __name__ == "__main__":
    main()
