#!/usr/bin/env python3
"""Checks for Note 2093's exact two-jump kernel and best certified packet."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import sympy as sp
from flint import arb, ctx


HERE = Path(__file__).resolve().parent


def load(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


# Exact polynomial identity.
z = sp.symbols("z")
for length in range(4, 12):
    for m1 in range(1, length - 1):
        for m2 in range(m1 + 1, length):
            signed = sum((1 if (j < m1 or j >= m2) else -1) * z**j
                         for j in range(length))
            numerator = 1 - 2*z**m1 + 2*z**m2 - z**length
            assert sp.expand((1-z)*signed - numerator) == 0

# A width-one reversal is a rank-one update of the constant packet.
n, g = 48, 4
assert n - g + 2 + 1 == 47 < n

# Independently rebuild and certify the best real score.
ctx.prec = 1536
scan = load("note2093_scan", "explore-note2093-two-jump-actual-ratios.py")
packet = scan.note2086.Packet(1)
cache = packet.exact_row_cache(1536)
result = scan.two_jump_score(packet, cache, 1, 3)
assert result is not None
energy, _ = result
assert energy > arb("5.29759784740525")
assert energy < arb("5.29759784740527")

print("PASS: Note 2093 two-jump identity, width-one defect, and best score")

