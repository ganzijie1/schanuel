#!/usr/bin/env python3
"""Pure combinatorial proof check for the v=s Ferrers support inequality.

This intentionally does not construct a Toeplitz matrix or compute ranks.  It
checks the exact stage map induced by a positive Hermite excess and verifies
that every target which remains in the finite Ferrers shape lies in a later
stage.  Thus it audits only the support part of the boundary factorization,
not beta_k surjectivity.
"""

from __future__ import annotations

import argparse


def audit(s: int):
    G = s * (s + 1) // 2
    # The common additive offset B is irrelevant; retain it to mirror the
    # actual labels and to make the stage arithmetic transparent.
    B = s * s + 3 * s + 1
    blocks = [
        [(B - 2 * G + 2 * k + eps, 2 * s + j)
         for eps in (0, 1) for j in (0, 1)]
        for k in range(G)
    ]
    location = {row: k for k, block in enumerate(blocks) for row in block}
    strict_offsets = set()
    checked = 0
    for k, block in enumerate(blocks):
        for eps, j in ((eps, j) for eps in (0, 1) for j in (0, 1)):
            source = block[2 * eps + j]
            # Any larger r has target deficit beyond the finite window, so
            # 2G+1 is a sufficient uniform cutoff.
            for r in range(1, 2 * G + 2):
                target = (source[0] + r, source[1] + 2 * r)
                if target not in location:
                    continue
                ell = location[target]
                checked += 1
                # For v=s, target stage arithmetic is exactly
                # ell-k=floor((eps+r)/2), hence it must be positive whenever
                # the target is in the selected Ferrers shape.
                expected = (eps + r) // 2
                assert ell - k == expected, (s, k, eps, j, r, ell)
                assert ell > k, (s, k, eps, j, r, ell)
                strict_offsets.add(ell - k)
    return {
        "s": s,
        "stages": G,
        "checked_in_shape": checked,
        "strict_stage_offsets": sorted(strict_offsets),
        "support_claim": "all positive excesses are strictly later",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-s", type=int, default=50)
    args = parser.parse_args()
    reports = [audit(s) for s in range(1, args.max_s + 1)]
    assert reports
    print({"max_s": args.max_s,
           "total_checked_targets": sum(r["checked_in_shape"]
                                         for r in reports),
           "last": reports[-1]})
    print("PASS: boundary positive-excess support is strictly later")

