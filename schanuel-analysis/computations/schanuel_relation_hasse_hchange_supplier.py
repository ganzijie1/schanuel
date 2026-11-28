"""Audit the fixed-relation Hasse contribution to H_change."""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "computations" / "schanuel_relation_hasse_hchange_supplier.json"
DOC = ROOT / "SCHANUEL-RELATION-HASSE-HCHANGE-SUPPLIER-AUDIT.md"


def require(path: Path, anchors: tuple[str, ...]) -> None:
    body = path.read_text(encoding="utf-8")
    for anchor in anchors:
        assert anchor in body, (path.name, anchor)


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    assert data["audit_id"] == "SCHANUEL_RELATION_HASSE_HCHANGE_SUPPLIER"
    p = {key: Fraction(value) for key, value in data["parameter_tuple"].items()}
    assert p == {
        "t0": Fraction(6, 5),
        "t1": Fraction(3, 5),
        "s0": Fraction(32, 25),
        "s1": Fraction(33, 50),
        "u": Fraction(27, 20),
    }
    exponent = max(p["t0"], p["s0"])
    assert exponent == Fraction(data["relation_factor_exponent"])
    assert p["u"] - exponent == Fraction(data["margin_to_u"]) == Fraction(7, 100)
    assert len(data["closed"]) == 3
    assert len(data["open"]) == 5
    assert data["h_change_closed"] is False
    assert data["gate_i"] == "OPEN"
    assert data["schanuel_proved"] is False
    assert data["completion_claim"] is False

    require(DOC, (
        "O_p(T+h log(T+h+2))",
        "u-s0=7/100",
        "d_N C_N=P_N X'_N+Y'_N R_N",
        "actual production/four-face augmented null-homotopy          OPEN",
    ))
    require(ROOT / "T4-BIR-HASSE-CONTRACTION-EXISTENCE.md", (
        "log ||J_h(H_T)||=O_p(T+h log(T+h+2))",
        "same `2^T`, not",
        "literal identification with the complete four-face production bulk",
    ))
    require(ROOT / "T2-T4-AUGMENTED-EXTENSION-BLOCK-REDUCTION.md", (
        "D_fin C_N=P_N X'_N+Y'_N R_N",
        "constructive Bockstein null-homotopy",
        "log(1+||X'_N||_1)+log(1+||Y'_N||_1)=o(N^u)",
    ))

    print({
        "relation_factor_exponent": str(exponent),
        "margin_to_u": str(p["u"] - exponent),
        "closed_components": len(data["closed"]),
        "remaining_components": len(data["open"]),
        "h_change_closed": data["h_change_closed"],
        "SCHANUEL_RELATION_HASSE_HCHANGE_SUPPLIER": "PASS",
    })


if __name__ == "__main__":
    main()
