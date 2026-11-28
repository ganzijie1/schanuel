"""Checks for the A=2 Z1 two-chart common-root audit.

Bounded gcd and square-free tests are evidence, not an all-n proof.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "A2-Z1-TWO-CHART-COMMON-ROOT-AUDIT.md"
sys.path.insert(0, str(Path(__file__).resolve().parent))

from check_a2_z1_block_casoratian_boundary_weyl import (
    block_casoratian,
    chart_polynomials,
)


def signed_cofactor_kernel(S: sp.Matrix) -> sp.Matrix:
    columns = S.cols
    values = []
    for column in range(columns):
        keep = [index for index in range(columns) if index != column]
        sign = (-1) ** (columns + column + 1)
        values.append(sign * S[:, keep].det(method="domain-ge"))
    return sp.Matrix(values)


def check_cofactor_and_transfer() -> None:
    lam = sp.symbols("lambda")

    # n=2 keeps the exact rational transfer check small.
    n = 2
    V = block_casoratian(n, lam)
    W = V[: 3 * n, :]
    S = W[:-1, :]
    w = W[-1, :]
    r = V[3 * n, :]
    h = signed_cofactor_kernel(S)
    P = sp.expand(W.det(method="domain-ge"))
    Q = sp.expand(sp.Matrix.vstack(S, r).det(method="domain-ge"))

    assert (S * h).applyfunc(sp.expand) == sp.zeros(3 * n - 1, 1)
    assert sp.expand((w * h)[0] - P) == 0
    assert sp.expand((r * h)[0] - Q) == 0

    selector = sp.zeros(3 * n, 1)
    selector[-1, 0] = 1
    transfer = (r * W.inv() * selector)[0]
    assert sp.cancel(transfer - Q / P) == 0


def check_report_guards() -> None:
    text = " ".join(REPORT.read_text(encoding="utf-8").split())
    required = [
        "does not prove `gcd(P_n,Q_n)=1` for every `n`",
        "The converse need not hold",
        "genuine Fitting obstruction of the shared rows",
        "not an autonomous three-dimensional recurrence",
        "true Fitting gcd Delta_n=1 for every n OPEN",
        "Schanuel NOT CLAIMED",
    ]
    for phrase in required:
        assert phrase in text, phrase


def main(max_B: int) -> None:
    check_report_guards()
    check_cofactor_and_transfer()

    lam = sp.symbols("lambda")
    records = []
    for B in range(1, max_B + 1):
        P, Q = chart_polynomials(B, lam)
        chart_gcd = sp.gcd(P, Q)
        repeated_root_gcd = sp.gcd(P, P.diff())
        assert chart_gcd.degree() == 0
        assert repeated_root_gcd.degree() == 0
        assert P.eval(0) != 0
        records.append(
            (B, P.degree(), Q.degree(), chart_gcd.degree(), repeated_root_gcd.degree())
        )

    P1, Q1 = chart_polynomials(1, lam)
    remainder = Q1.rem(P1)
    derivative = P1.diff()
    scale = remainder.LC() / derivative.LC()
    assert not (remainder - scale * derivative).is_zero

    print("all_n_shared_cofactor_dichotomy", True)
    print("all_n_boundary_transfer_identity", True)
    print("finite_records_B_degP_degQ_gcd_squarefree", records)
    print("Q_mod_P_is_scaled_Pprime", False)
    print("all_n_two_chart_coprime_proved", False)
    print("all_n_true_fitting_gcd_proved", False)
    print("counterexample_found", False)
    print("SCHANUEL", False)
    print("PASS")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-B", type=int, default=10)
    args = parser.parse_args()
    main(args.max_B)
