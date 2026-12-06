#!/usr/bin/env python3
"""Recompute and audit Note 2127's 64 exact-ball determinants."""

from __future__ import annotations

import importlib.util
from pathlib import Path

from flint import ctx


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "explore-note2127-phase-locked-nonlinear-tails.py"
spec = importlib.util.spec_from_file_location("note2127", SOURCE)
note2127 = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(note2127)

ctx.prec = 1536
packet = note2127.note2093.note2086.Packet(1, exact_only=True)
cores = ((0.1, 0.2), (0.2, 0.3), (0.3, 0.5), (0.4, 0.6))
candidates = []
cuts = {packet.length}
for core in cores:
    for name, law in note2127.tail_laws():
        pairs = note2127.row_pairs(packet, core, law)
        candidates.append((core, name, pairs))
        for pair in pairs:
            cuts.update(pair)

assert len(candidates) == 64
cache = packet.exact_selected_row_cache(cuts, 1536)
records = []
for core, name, pairs in candidates:
    result = note2127.score(packet, cache, pairs)
    assert result is not None
    energy, raw = result
    records.append((float(energy), core, name, float(raw)))

records.sort()
best = records[0]
assert best[1] == (0.4, 0.6)
assert best[2] == "locked-40-64"
assert abs(best[0] - 6.181900641038273) < 1e-12
assert abs(best[3] - 4.235556232616146) < 1e-12
assert all(record[0] > 0 for record in records)

print("PASS: Note 2127 certified 64 nonlinear phase-locked tails")
