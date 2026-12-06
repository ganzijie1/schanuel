#!/usr/bin/env python3
"""Structured row-dependent two-interface tails for the exact e+pi packet."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import arb, arb_mat, ctx


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "explore-note2093-two-jump-actual-ratios.py"
spec = importlib.util.spec_from_file_location("note2093", SOURCE)
note2093 = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(note2093)


def cut(length: int, tenth: int) -> int:
    return max(1, min(length - 1, round(length * tenth / 10)))


def interpolate(start: int, end: int, index: int, count: int) -> int:
    if count <= 1:
        return start
    return round(start + (end - start) * index / (count - 1))


def row_cut_pairs(packet, core, tail_start, tail_end):
    core_pair = tuple(cut(packet.length, x) for x in core)
    start_pair = tuple(cut(packet.length, x) for x in tail_start)
    end_pair = tuple(cut(packet.length, x) for x in tail_end)
    pairs = []
    tail_count = packet.n - (2 * packet.g + 1)
    for r in range(packet.n):
        if r <= 2 * packet.g:
            pair = core_pair
        else:
            j = r - (2 * packet.g + 1)
            pair = (
                interpolate(start_pair[0], end_pair[0], j, tail_count),
                interpolate(start_pair[1], end_pair[1], j, tail_count),
            )
        if pair[0] >= pair[1]:
            raise ValueError(f"interfaces collide at row {r}: {pair}")
        pairs.append(pair)
    return pairs


def score(packet, cache, pairs):
    rows = []
    for r, (m1, m2) in enumerate(pairs):
        row1 = cache[r][m1]
        row2 = cache[r][m2]
        all_plus = cache[r][packet.length]
        rows.append([row1[k] - row2[k] + all_plus[k]
                     for k in range(packet.n)])
    determinant = arb_mat(rows).det()
    if not determinant.is_finite() or determinant.contains(0):
        return None
    raw = abs(determinant).log() / packet.n**2
    logden = sum((arb(d).log() for d in packet.deltas_exact), arb(0))
    energy = raw + logden / packet.n**2
    energy -= (packet.g / packet.n) ** 2 * arb(2).log()
    return energy, raw


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--bits", type=int, default=1536)
    args = parser.parse_args()
    ctx.prec = args.bits

    packet = note2093.note2086.Packet(1, exact_only=True)
    cores = ((1, 2), (2, 3), (3, 5), (4, 6))
    laws = (
        ("constant", (1, 2), (1, 2)),
        ("parallel-right", (1, 2), (7, 8)),
        ("parallel-left", (7, 8), (1, 2)),
        ("widen", (4, 6), (1, 9)),
        ("narrow", (1, 9), (4, 6)),
        ("left-fixed-widen", (2, 3), (2, 9)),
        ("right-fixed-widen", (7, 8), (1, 8)),
        ("opposed-right", (1, 5), (5, 9)),
    )
    candidates = []
    cuts = {packet.length}
    for core in cores:
        for name, start, end in laws:
            pairs = row_cut_pairs(packet, core, start, end)
            candidates.append((core, name, start, end, pairs))
            for pair in pairs:
                cuts.update(pair)

    cache = packet.exact_selected_row_cache(cuts, args.bits)
    records = []
    unresolved = []
    for core, name, start, end, pairs in candidates:
        result = score(packet, cache, pairs)
        if result is None:
            unresolved.append((core, name, start, end))
            continue
        energy, raw = result
        records.append((float(energy), core, name, start, end, energy, raw))
    records.sort(key=lambda item: item[0])
    print({"tested": len(candidates), "certified": len(records),
           "unresolved": unresolved, "cuts_retained": len(cuts)})
    for _, core, name, start, end, energy, raw in records:
        print({"core": core, "law": name, "tail": (start, end),
               "energy": str(energy), "raw_logdet_per_n2": str(raw)})


if __name__ == "__main__":
    main()
