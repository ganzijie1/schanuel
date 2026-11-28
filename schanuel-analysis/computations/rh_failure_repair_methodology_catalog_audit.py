#!/usr/bin/env python3
"""Validate the RH failure/repair methodology catalog and its scope guards."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
JSON_PATH = Path(__file__).with_name("rh_failure_repair_methodology_catalog.json")
DOC_PATH = ROOT / "RH-FAILURE-REPAIR-METHODOLOGY-CATALOG.md"


def require(path: Path, anchors: tuple[str, ...]) -> None:
    text = path.read_text(encoding="utf-8")
    for anchor in anchors:
        assert anchor in text, (path.name, anchor)


def main() -> None:
    data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    patterns = data["patterns"]
    ids = [row["id"] for row in patterns]
    assert ids == [f"P{i:02d}" for i in range(1, 14)]
    assert len(ids) == len(set(ids))
    assert data["coverage"] == "PARTIAL_COVERAGE"
    assert data["rh_completion_claim"] == "NONE"
    assert data["schanuel_completion_claim"] == "NONE"
    assert len(data["unreviewed_regions"]) == 9
    assert data["required_schanuel_layers"] == [
        "RawSupportCertificate",
        "ComplexCertificate",
        "HChangeCertificate",
        "MetricTerminalCertificate",
    ]

    fields = (
        "symptom",
        "wrong_abstraction",
        "minimal_counterexample",
        "repair_interface",
        "machine_certificates",
        "schanuel_value",
        "status",
    )
    for row in patterns:
        assert all(row[field] for field in fields)
        for certificate in row["machine_certificates"]:
            assert (ROOT / certificate).exists(), (row["id"], certificate)

    # The catalog must include exclusions, real fallbacks, and open frontiers.
    statuses = {row["status"] for row in patterns}
    assert any(status.startswith("EXCLUDED") for status in statuses)
    assert any(status.startswith("FALLBACK") for status in statuses)
    assert any(status.startswith("OPEN") for status in statuses)

    require(
        ROOT / "RH-F13-O2-TRACE-TO-A4-ROUTE-AUDIT.md",
        ("平行 provider", "distinct_direct_routes_no_recorded_adapter"),
    )
    require(
        ROOT / "RH-HIDDEN-CHANNEL-INTERFACE-AUDIT-BATCH1.md",
        ("缺少文本投影只能得到 `open`", "D7 -> TV.XV"),
    )
    require(
        ROOT / "RH-PUBLISHED-INPUT-SEMANTIC-AUDIT-A7.md",
        ("UnusedSlot72", "field_of_starFull_alt _ _ _ H"),
    )
    require(
        ROOT / "RH-TOP-CHAIN-OBJECT-KEY-AUDIT-BATCH1.md",
        ("K_ROW=K_ROWT=K_MROW", "RowToVWinObjectKeyCertificate"),
    )
    require(
        ROOT / "RH-A6-FOUR-LEDGER-ARTIFACT-JOIN-AUDIT.md",
        ("fully joined rows", "missing compiled object hashes"),
    )
    require(
        ROOT / "RH-I2-ACTIVE-FOURIER-CONSUMER-AUDIT.md",
        ("F2_GROUP_HALF", "same `IdentU` object"),
    )
    require(
        ROOT / "RH-II4-DEEP-BUDGET-METHODOLOGY.md",
        ("QUAL-FINITE", "QUANT-RATE"),
    )
    require(
        ROOT / "RH-III2-F14-L3-TERMINAL-CONSUMER-AUDIT.md",
        ("ChainCompositionCertificate", "不能人为添加 `m(X)`"),
    )
    require(
        ROOT / "RH-INFINITE-DETERMINANT-TRANSFER-AUDIT.md",
        ("ArithmeticNuclearSlopeDeterminant", "rank-one certificate quotient"),
    )
    require(
        ROOT / "RH-III1-UNIFORM-SELMER-METHODOLOGY.md",
        ("six-term", "dual Selmer correction"),
    )
    require(
        ROOT / "RH-END-TO-END-FAILURE-DAG-AUDIT-A8.md",
        ("excluded", "fallback", "uncovered"),
    )
    require(
        ROOT / "SCHANUEL-RELATION-HASSE-HCHANGE-SUPPLIER-AUDIT.md",
        ("strict partial supplier for `H_change`", "actual production/four-face"),
    )
    require(
        DOC_PATH,
        (
            "症状 -> 错误抽象 -> 最小反例 -> 修复接口 -> 机器证书 -> Schanuel 价值",
            "raw node/box support 即使 CLOSED，也不能代替最终 `H_change`",
            "RH 所有 18 个方法包的逐失败分支 census",
            "Schanuel_completion_claim=NONE",
        ),
    )

    print(
        {
            "failure_patterns": len(patterns),
            "unreviewed_regions": len(data["unreviewed_regions"]),
            "required_schanuel_layers": len(data["required_schanuel_layers"]),
            "raw_support_separated_from_hchange": True,
            "rh_completion_claim": "NONE",
            "schanuel_completion_claim": "NONE",
        }
    )
    print("RH_FAILURE_REPAIR_METHODOLOGY_CATALOG=PASS")


if __name__ == "__main__":
    main()
