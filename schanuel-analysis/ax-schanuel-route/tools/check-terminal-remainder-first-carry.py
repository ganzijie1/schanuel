#!/usr/bin/env python3
"""Exact arithmetic behind the historical, now-refuted first-carry guess."""

from __future__ import annotations

from math import ceil, floor


def data(L: int):
    B = 2 * L + 1
    Q = (8 * L * L + 11 * L + 4) // 4
    quotient, rho = divmod(Q, B)
    assert quotient == L and 0 < rho < B
    m, r = divmod(L, 4)
    rho_formula = (7 * m + 1, 7 * m + 2, 7 * m + 4, 7 * m + 6)[r]
    assert rho == rho_formula
    qstar = Q - 1
    cstar = (3 * L + 1) // 2
    heights = tuple(ceil((cstar - L - epsilon) / 2)
                    for epsilon in (0, 1))
    height_formula = ((m, m), (m + 1, m), (m + 1, m),
                      (m + 1, m + 1))[r]
    assert heights == height_formula
    endpoints = tuple(
        ((heights[e], qstar - e - heights[e]),
         (qstar - e - heights[e], heights[e]))
        for e in (0, 1)
    )
    delta = (-1, 1, 0, -1)[r]
    candidate = max(0, B - rho + delta)
    formula = (max(m - 1, 0), m + 2, m + 1, m)[r]
    assert candidate == formula
    return {"L": L, "B": B, "Q": Q, "rho": rho,
            "terminal_q": qstar, "center_cutoff": cstar,
            "heights": heights, "wall_endpoints": endpoints,
            "B-rho": B - rho, "delta": delta,
            "candidate_d": candidate}


if __name__ == "__main__":
    reports = [data(L) for L in range(1, 65)]
    assert [x["candidate_d"] for x in reports[:5]] == [2, 1, 0, 0, 3]
    # The arithmetic candidate predicts 2 at L=6, while the actual matrix
    # computation in analyze-first-amplitude-border-birth.py proves nullity 0.
    assert reports[5]["candidate_d"] == 2
    for report in reports[:12]:
        print(report)
    print("PASS: exact remainder/wall arithmetic; its rank formula is refuted at L=6")
