#!/usr/bin/env python3
"""Audit the all-page diagonal/source filtration of Note 1109."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "residual_shells", HERE / "check-residual-kernel-shell-labels.py")
assert SPEC is not None and SPEC.loader is not None
SHELLS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(SHELLS)


def audit(s: int):
    B = s * s + 3 * s + 1
    reports = []
    for level in range(s + 1):
        matrix, rows, columns = SHELLS.page_data(s, level)
        normalized = SHELLS.normalize_source_basis(matrix, s, level)
        nonzero = 0
        tight = 0
        for i, (q, d, _layer) in enumerate(rows):
            delta = d - q
            for j, (_u, a, _r, v) in enumerate(columns):
                if not normalized[i, j]:
                    continue
                nonzero += 1
                bound = a + v - B - level + 1
                assert delta >= bound, (
                    s, level, rows[i], columns[j], delta, bound)
                tight += int(delta == bound)
        assert tight > 0

        n = s - level
        component_bounds = []
        for b in range((n + 1) // 2):
            delta = 1 + 2 * b - B - level
            max_source_weight = delta + B + level - 1
            assert max_source_weight == 2 * b
            component_bounds.append((b, delta, max_source_weight))
        reports.append({
            "level": level,
            "distance": n,
            "nonzero_entries": nonzero,
            "tight_entries": tight,
            "component_bounds": component_bounds,
        })
    return {"s": s, "pages": reports}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[1, 2, 3])
    args = parser.parse_args()
    for page in args.pages:
        print(audit(page), flush=True)
    print("PASS: normalized endpoint diagonal filtration verified")
