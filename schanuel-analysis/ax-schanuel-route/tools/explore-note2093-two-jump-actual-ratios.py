#!/usr/bin/env python3
"""Exact-ball scan of the common two-jump e+pi Catalan packet at N=1.

The rational endpoint and beta data come from Note 2086.  Only the final
substitution S=e+pi and determinant are evaluated with Arb balls.
"""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import arb, arb_mat, ctx


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "explore-note2086-moving-tail-actual-ratios.py"
spec = importlib.util.spec_from_file_location("note2086", SOURCE)
note2086 = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(note2086)


def two_jump_score(packet, cache, m1: int, m2: int):
    # + on [0,m1), - on [m1,m2), + on [m2,L).
    rows = []
    for r in range(packet.n):
        row1 = cache[r][m1]
        row2 = cache[r][m2]
        all_plus = cache[r][packet.length]
        rows.append([row1[k] - row2[k] + all_plus[k]
                     for k in range(packet.n)])
    determinant = arb_mat(rows).det()
    if not determinant.is_finite() or determinant.contains(0):
        return None
    logdet = abs(determinant).log()
    logden = sum((arb(d).log() for d in packet.deltas_exact), arb(0))
    energy = (logdet + logden - packet.g * packet.g * arb(2).log()) / packet.n**2
    return energy, logdet / packet.n**2


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--bits", type=int, default=512)
    parser.add_argument("--keep", type=int, default=20)
    parser.add_argument("--min-width", type=int, default=1)
    args = parser.parse_args()

    ctx.prec = args.bits
    packet = note2086.Packet(1)
    cache = packet.exact_row_cache(args.bits)
    records = []
    unresolved = []
    for m1 in range(1, packet.length - 1):
        for m2 in range(m1 + args.min_width, packet.length):
            result = two_jump_score(packet, cache, m1, m2)
            if result is None:
                unresolved.append((m1, m2))
                continue
            energy, raw = result
            records.append((float(energy), m1, m2, energy, raw))
    records.sort(key=lambda x: x[0])
    print({"tested": len(records), "length": packet.length,
           "unresolved": unresolved,
           "log_denominator_per_n2": packet.log_denominator / packet.n**2})
    for _, m1, m2, energy, raw in records[:args.keep]:
        print({"m1": m1, "m2": m2, "energy": str(energy),
               "raw_logdet_per_n2": str(raw)})


if __name__ == "__main__":
    main()
