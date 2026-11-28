"""Check the analytic Roy-halo absorption theorem and its open interface."""

from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "CRC1-ROY-HALO-ABSORPTION.md"
DATA = ROOT / "computations" / "crc1_roy_halo_absorption.json"


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    assert data["audit_id"] == "CRC1_ROY_HALO_ABSORPTION"

    params = {key: Fraction(value) for key, value in data["parameter_tuple"].items()}
    assert params == {
        "t0": Fraction(6, 5),
        "t1": Fraction(3, 5),
        "s0": Fraction(32, 25),
        "s1": Fraction(33, 50),
        "u": Fraction(27, 20),
    }
    gap = params["u"] - params["s0"]
    assert gap == Fraction(data["exact_exponent_gap_u_minus_s0"])
    assert gap == Fraction(7, 100) > 0

    # After division by N^u, the factorial/height loss is bounded by a
    # constant times N^(-7/100) log N and therefore tends to zero.
    def normalized_loss(n: int, constant: float = 3.0) -> float:
        return constant * n ** (-float(gap)) * (
            math.log(constant) + float(params["s0"]) * math.log(n)
        )

    samples = [10**k for k in (20, 40, 80, 160)]
    losses = [normalized_loss(n) for n in samples]
    assert all(a > b for a, b in zip(losses, losses[1:]))
    assert losses[-1] < 1.0

    theorem = data["closed_theorem"]
    assert theorem["name"] == "RoyHaloAbsorption"
    assert theorem["status"] == "CLOSED"
    assert theorem["output_bound"] == "exp(-N^u)"

    actual = data["actual_supplier_audit"]
    assert actual == {
        "displayed_spencer_preserves_mode": "CLOSED",
        "raw_column_node_and_box_support": "CLOSED",
        "raw_evaluation_B_raw_is_subcritical": "CLOSED",
        "augmented_endpoint_change_H_change_is_subcritical": "OPEN",
    }
    assert data["remaining_equation"].startswith("d_N*C_N=P_N*X'_N+Y'_N*R_N")
    assert data["crc1_subfield_status"] == "OPEN"
    assert data["gate_i"] == "OPEN"
    assert data["schanuel_proved"] is False
    assert data["completion_claim"] is False

    body = DOC.read_text(encoding="utf-8")
    for anchor in (
        "Roy-node-preserving adaptive halo",
        "u-s0=27/20-32/25=7/100",
        "raw-column node/box support                                 CLOSED",
        "raw evaluation ledger B_raw=o(N^u)                         CLOSED",
        "augmented endpoint change H_change=o(N^u)                   OPEN",
        "CRC-1 ROY-HALO subfield                                     OPEN",
        "d_N C_N=P_N X'_N+Y'_N R_N",
        "weighted terminal estimate",
    ):
        assert anchor in body, anchor

    source = (ROOT / "WALDSCHMIDT-ORIGIN-FILTRATION.md").read_text(encoding="utf-8")
    assert "U=2N^u" in source
    assert "r=1+cN^s1" in source
    production = (ROOT / "T4-PRODUCTION-CONORMAL-WINDOW-EMBEDDING-AUDIT.md").read_text(encoding="utf-8")
    assert "(s,m,k) -> (s-1,m,k-1)" in production
    adjacency = (ROOT / "T4-FFR-HASSE-ADJACENCY-AUDIT.md").read_text(encoding="utf-8")
    assert "do not display the complete signed integer differential" in adjacency
    descent = (ROOT / "T4-EVALUATED-ENDPOINT-DESCENT.md").read_text(encoding="utf-8")
    assert "B_raw(N)" in descent and "=o(N^u)" in descent
    assert "B_eval(N) <= B_raw(N)+H_change(N)" in descent

    print({
        "u_minus_s0": str(gap),
        "normalized_loss_samples": losses,
        "analytic_halo_absorption": theorem["status"],
        "raw_node_support": actual["raw_column_node_and_box_support"],
        "endpoint_change": actual["augmented_endpoint_change_H_change_is_subcritical"],
        "crc1_roy_halo": data["crc1_subfield_status"],
        "completion_claim": data["completion_claim"],
        "CRC1_ROY_HALO_ABSORPTION": "PASS",
    })


if __name__ == "__main__":
    main()
