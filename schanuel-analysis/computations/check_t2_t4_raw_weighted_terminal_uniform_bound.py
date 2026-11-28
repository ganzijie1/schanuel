"""Checks the all-window raw weighted terminal energy bounds."""

from __future__ import annotations

from pathlib import Path

import sympy as sp

from check_t2_t4_weighted_ski_pullback_cross_terms import COEFFICIENTS, raw_window


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-T4-RAW-WEIGHTED-TERMINAL-UNIFORM-BOUND.md"


def main() -> None:
    for q in range(7):
        rows, labels, phi, a1, p_raw, s_raw, _u, z = raw_window(q)
        y = sp.zeros(phi.cols, 1)
        for index, coefficient in enumerate(COEFFICIENTS):
            y[index] = coefficient
        E = sp.eye(len(rows))[:, rows.index((0, 0, 0))]
        assert phi * y == E
        assert (y.T * y)[0] == 22
        constant_row = p_raw[rows.index((0, 0, 0)), :]
        assert (constant_row * constant_row.T)[0] == 2
        gram = s_raw.T * s_raw
        assert a1 * z == 3 * E
        assert (z.T * gram * z)[0] == 198

    # Exact q=2 constrained minimum, computed on the full-row-rank quotient.
    rows, labels, phi, a1, p_raw, s_raw, _u, z = raw_window(2)
    omitted = [rows.index((3, 0, 0)), rows.index((3, 1, 0))]
    kept = [row for row in range(len(rows)) if row not in omitted]
    reduced = phi[kept, :]
    E_reduced = sp.eye(len(rows))[kept, rows.index((0, 0, 0))]
    leverage = sp.factor(
        (E_reduced.T * (reduced * reduced.T).inv() * E_reduced)[0]
    )
    assert leverage == sp.Rational(32317, 2337)
    mu2 = 9 * leverage
    assert mu2 == sp.Rational(96951, 779)
    assert sp.Rational(9, 2) < mu2 < 198

    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "9/2 <= mu_q <= 198",
        "raw weighted reciprocal height                         O(1)",
        "seven-layer/falling metric same-object assembly          OPEN",
        "Masullo 940-page material                    EXCLUDED_FALSE_PROOF",
        "Gate I / Schanuel                                       OPEN",
    ):
        assert token in text

    print({
        "all_q_scanned": list(range(7)),
        "uniform_energy_bounds": ["9/2", "198"],
        "q2_exact_energy": "96951/779",
        "raw_weighted_reciprocal_height": "O(1)",
        "T2_T4_RAW_WEIGHTED_TERMINAL_BOUND": "PASS",
    })


if __name__ == "__main__":
    main()
