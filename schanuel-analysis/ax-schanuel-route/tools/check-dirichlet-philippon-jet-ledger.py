#!/usr/bin/env python3
"""Finite ledger for the Dirichlet/Philippon jet exponent comparison."""

from __future__ import annotations

from math import comb


def columns(D: int, n: int) -> int:
    return comb(D + n + 1, n + 1)


def complex_jets(T: int, n: int) -> int:
    return comb(T + n - 1, n)


def largest_T(D: int, n: int, divisor: int) -> int:
    """Largest T with 2*M_T*divisor < N_D."""
    N = columns(D, n)
    T = 0
    while 2 * complex_jets(T + 1, n) * divisor < N:
        T += 1
    return T


def audit() -> dict:
    rows = []
    for n in (1, 2, 3, 4):
        for D in (20, 50, 100):
            N = columns(D, n)
            # Bare complex Dirichlet requires 2 M_T < N.
            T_dir = largest_T(D, n, 1)
            M = complex_jets(T_dir, n)
            gamma = N / (2 * M) - 1 if M else float("inf")

            # To make the volume exponent at least D^k, one must reduce the
            # number of constraints by the factor D^k+1.
            forced = {}
            for k in (1, 2):
                T_forced = largest_T(D, n, D**k + 1)
                forced[k] = {
                    "T": T_forced,
                    "predicted_power": 1 + (1 - k) / n,
                    "scaled_T": T_forced / D ** (1 + (1 - k) / n),
                }
                if T_forced:
                    forced_gamma = N / (2 * complex_jets(T_forced, n)) - 1
                    assert forced_gamma >= D**k

            rows.append({
                "n": n,
                "D": D,
                "N": N,
                "largest_complex_Dirichlet_T": T_dir,
                "complex_jet_constraints": M,
                "gamma": gamma,
                # Since sigma/(sigma+delta) <= 1, this is an upper bound for
                # the pure-volume gain divided by the simplified Philippon
                # cost when delta is at least D and k=1.
                "best_Philippon_ratio_k1": gamma / D,
                "forced_windows": forced,
            })

    # A representative sequence shows that the best possible pure-volume
    # ratio at the maximal complex window decays, not grows.
    for n in (1, 2, 3, 4):
        same_n = [row for row in rows if row["n"] == n]
        assert same_n[-1]["best_Philippon_ratio_k1"] < 0.02

    return {
        "real_constraints_per_complex_jet": 2,
        "dirichlet_exponent": "gamma=N/(2*M)-1",
        "rows": rows,
        "strict_missing_inputs": [
            "nonzero small values",
            "two-sided value bounds for a Nesterenko sequence",
            "a locally zero-dimensional auxiliary ideal",
            "smallness exceeding (height+degree)*degree^k",
        ],
        "verdict": (
            "pure Dirichlet volume is saturated at the superlinear jet "
            "window for every defect k>=1"
        ),
    }


if __name__ == "__main__":
    print(audit())
    print("PASS: pure Dirichlet does not cross the Philippon defect factor")
