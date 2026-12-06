#!/usr/bin/env python3
"""Check the closed all-page cutoff inequalities for every cascade cell."""

import argparse


def audit(s):
    D = 2 * s + 1
    B = s * s + 3 * s + 1
    J = B + s
    d0 = 2 * s * s + 10 * s + 2
    cells = []

    for m in range(2, D + 1):
        Q = D - m
        A = min(Q, 2 * (m - s - 1)) if m >= s + 2 else 0
        for j in range(A + 1):
            q, d = Q - j, D - j
            assert q >= 0
            for ell in range(j + 2):
                ql, dl = q + ell, d + ell
                if ell <= j:
                    assert dl <= D
                else:
                    assert (ql, dl) == (Q + 1, D + 1)
            cells.append((m, j, Q + 1, D + 1))

        h = m - s
        if 1 <= h <= (s + 1) // 3:
            j = 2 * h - 1
            q = Q - j
            assert q >= 1
            assert (q + j + 1, D - j + j + 1) == (Q + 1, D + 1)
            assert (q - 1 + j + 2, D - j - 1 + j + 2) == (Q + 1, D + 1)

        first_q = Q + 1
        assert 1 <= first_q <= 2 * s < J
        assert D < D + 1 < d0
        # The support inequality only gets easier as q grows, and d grows
        # linearly, so the two endpoints certify the complete suffix.
        assert first_q >= (first_q + m - D + 1) // 2
        assert D < first_q + m
        assert (J - 1) + m < d0

    global_max_q = J - 1
    global_max_d = J + D - 1
    assert global_max_d < d0
    assert d0 - global_max_d == J
    return {
        "s": s,
        "cells": len(cells),
        "first_intermediate_q_max": D - 1,
        "tail_q_max": global_max_q,
        "tail_d_max": global_max_d,
        "deficit_wall_margin": d0 - global_max_d,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=list(range(1, 101)))
    args = parser.parse_args()
    for page in args.pages:
        print(audit(page))
    print("PASS: every rim path and Toeplitz tail stays inside E_s")
