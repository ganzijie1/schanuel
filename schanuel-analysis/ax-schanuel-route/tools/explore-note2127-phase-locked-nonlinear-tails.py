#!/usr/bin/env python3
"""Nonlinear phase-locked tails for the exact e+pi Catalan packet."""

from __future__ import annotations

import argparse
import importlib.util
import math
from pathlib import Path

from flint import arb, arb_mat, ctx


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "explore-note2093-two-jump-actual-ratios.py"
spec = importlib.util.spec_from_file_location("note2093_for_2127", SOURCE)
note2093 = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(note2093)


def clipped_cut(length: int, density: float) -> int:
    return max(1, min(length - 1, round(length * density)))


def tail_laws():
    """Named density pairs as functions of normalized tail row t."""
    return (
        ("locked-40-64", lambda t: (0.40, 0.64)),
        ("fan-right-linear", lambda t: (0.40, 0.64 + 0.26 * t)),
        ("fan-right-quadratic", lambda t: (0.40, 0.64 + 0.26 * t * t)),
        ("fan-right-sqrt", lambda t: (0.40, 0.64 + 0.26 * math.sqrt(t))),
        ("fan-right-reverse", lambda t: (0.40, 0.90 - 0.26 * t)),
        ("parallel-band-right", lambda t: (0.20 + 0.20 * t, 0.44 + 0.20 * t)),
        ("parallel-band-left", lambda t: (0.40 - 0.20 * t, 0.64 - 0.20 * t)),
        ("widen-around-lock", lambda t: (0.40 - 0.20 * t, 0.64 + 0.26 * t)),
        ("narrow-to-lock", lambda t: (0.20 + 0.20 * t, 0.90 - 0.26 * t)),
        ("step-right-quarter", lambda t: (0.40, 0.64 if t < 0.25 else 0.90)),
        ("step-right-half", lambda t: (0.40, 0.64 if t < 0.50 else 0.90)),
        ("step-right-three-quarter", lambda t: (0.40, 0.64 if t < 0.75 else 0.90)),
        ("reverse-step-half", lambda t: (0.40, 0.90 if t < 0.50 else 0.64)),
        ("bow-out", lambda t: (0.40 - 0.20 * 4 * t * (1 - t),
                               0.64 + 0.26 * 4 * t * (1 - t))),
        ("bow-right", lambda t: (0.40,
                                 0.64 + 0.26 * 4 * t * (1 - t))),
        ("sine-shift", lambda t: (0.30 + 0.10 * math.sin(math.pi * t),
                                  0.54 + 0.10 * math.sin(math.pi * t))),
    )


def row_pairs(packet, core_density, law):
    core = tuple(clipped_cut(packet.length, value) for value in core_density)
    tail_start = 2 * packet.g + 1
    tail_count = packet.n - tail_start
    pairs = []
    for row in range(packet.n):
        if row < tail_start:
            pair = core
        else:
            j = row - tail_start
            t = j / max(1, tail_count - 1)
            densities = law(t)
            pair = tuple(clipped_cut(packet.length, value)
                         for value in densities)
        if pair[0] >= pair[1]:
            raise ValueError((row, pair))
        pairs.append(pair)
    return tuple(pairs)


def score(packet, cache, pairs):
    rows = []
    for row, (m1, m2) in enumerate(pairs):
        prefix1 = cache[row][m1]
        prefix2 = cache[row][m2]
        full = cache[row][packet.length]
        rows.append([prefix1[k] - prefix2[k] + full[k]
                     for k in range(packet.n)])
    determinant = arb_mat(rows).det()
    if not determinant.is_finite() or determinant.contains(0):
        return None
    raw = abs(determinant).log() / packet.n**2
    logden = sum((arb(value).log() for value in packet.deltas_exact), arb(0))
    energy = raw + logden / packet.n**2
    energy -= (packet.g / packet.n) ** 2 * arb(2).log()
    return energy, raw


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--bits", type=int, default=1536)
    parser.add_argument("--keep", type=int, default=20)
    args = parser.parse_args()
    ctx.prec = args.bits

    packet = note2093.note2086.Packet(1, exact_only=True)
    cores = ((0.1, 0.2), (0.2, 0.3), (0.3, 0.5), (0.4, 0.6))
    candidates = []
    cuts = {packet.length}
    for core in cores:
        for name, law in tail_laws():
            pairs = row_pairs(packet, core, law)
            candidates.append((core, name, pairs))
            for pair in pairs:
                cuts.update(pair)
    cache = packet.exact_selected_row_cache(cuts, args.bits)

    records = []
    unresolved = []
    for core, name, pairs in candidates:
        result = score(packet, cache, pairs)
        if result is None:
            unresolved.append((core, name))
            continue
        energy, raw = result
        records.append((float(energy), core, name, energy, raw, pairs))
    records.sort(key=lambda item: item[0])
    print({"tested": len(candidates), "certified": len(records),
           "unresolved": unresolved, "cuts": sorted(cuts)})
    for _, core, name, energy, raw, pairs in records[:args.keep]:
        tail = pairs[2 * packet.g + 1:]
        print({"core": core, "law": name,
               "first_tail": tail[0], "middle_tail": tail[len(tail) // 2],
               "last_tail": tail[-1], "energy": str(energy),
               "raw_logdet_per_n2": str(raw)})


if __name__ == "__main__":
    main()
