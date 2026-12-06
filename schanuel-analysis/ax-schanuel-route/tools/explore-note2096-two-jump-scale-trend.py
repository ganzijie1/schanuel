#!/usr/bin/env python3
"""Fixed-density two-jump scale trend for the exact e+pi packet."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import ctx


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "explore-note2093-two-jump-actual-ratios.py"
spec = importlib.util.spec_from_file_location("note2093", SOURCE)
note2093 = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(note2093)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--scale", type=int, default=2)
    parser.add_argument("--bits", type=int, default=1536)
    parser.add_argument("--only", default="",
                        help="optional comma-separated tenth pairs a:b")
    args = parser.parse_args()
    ctx.prec = args.bits

    packet = note2093.note2086.Packet(args.scale, exact_only=True)
    densities = range(1, 10)
    requested = None
    if args.only:
        requested = {tuple(map(int, item.split(":")))
                     for item in args.only.split(",")}
    pairs = []
    cuts = {packet.length}
    for a in densities:
        for b in densities:
            if b <= a:
                continue
            if requested is not None and (a, b) not in requested:
                continue
            m1 = max(1, min(packet.length - 2, round(packet.length * a / 10)))
            m2 = max(m1 + 1, min(packet.length - 1,
                                 round(packet.length * b / 10)))
            pairs.append((a, b, m1, m2))
            cuts.update((m1, m2))
    cache = packet.exact_selected_row_cache(cuts, args.bits)
    records = []
    unresolved = []
    for a, b, m1, m2 in pairs:
        result = note2093.two_jump_score(packet, cache, m1, m2)
        if result is None:
            unresolved.append((a, b, m1, m2))
            continue
        energy, raw = result
        records.append((float(energy), a, b, m1, m2, energy, raw))
    records.sort(key=lambda row: row[0])
    print({"scale": args.scale, "n": packet.n, "length": packet.length,
           "certified": len(records), "unresolved": unresolved,
           "log_denominator_per_n2": packet.log_denominator / packet.n**2})
    for _, a, b, m1, m2, energy, raw in records[:10]:
        print({"densities": (a/10, b/10), "cutoffs": (m1, m2),
               "energy": str(energy), "raw_logdet_per_n2": str(raw)})


if __name__ == "__main__":
    main()
