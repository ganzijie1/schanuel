#!/usr/bin/env python3
"""Finite actual-alpha anchor certificates for critical endpoint quotients.

The endpoint entry retains the factor alpha^(j+zeta) term by term.  Passing
at several nonzero alpha values is evidence only; it is not interpolation
or an all-alpha proof.
"""

import argparse
import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "anchor_general", HERE / "check-general-endpoint-reflection-blocks.py")
assert spec is not None and spec.loader is not None
GEN = importlib.util.module_from_spec(spec)
spec.loader.exec_module(GEN)


def audit(s, L, alphas, prime):
    reports = []
    for alpha in alphas:
        assert alpha % prime
        report = GEN.audit(s, L, prime, anchor=True, alpha=alpha)
        assert report["anchor_gain"] == 1
        reports.append({
            "alpha": alpha,
            "parity_ranks": report["parity_ranks"],
            "anchor_parity_gains": report["anchor_parity_gains"],
        })
    return {"s": s, "L": L, "prime": prime, "specializations": reports}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pair", help="s:L")
    parser.add_argument("--alphas", default="1,2,3,5,7,11,13")
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    s, L = map(int, args.pair.split(":"))
    alphas = [int(value) for value in args.alphas.split(",")]
    print(audit(s, L, alphas, args.prime))
    print("PASS: finite actual-alpha anchor specializations")
