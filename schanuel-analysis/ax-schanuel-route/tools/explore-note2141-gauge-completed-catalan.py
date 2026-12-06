#!/usr/bin/env python3
"""Small exact reconnaissance for Note 2141's gauge-completed packet."""

from __future__ import annotations

import importlib.util
from fractions import Fraction
from math import lcm
from pathlib import Path

import mpmath as mp

HERE = Path(__file__).resolve().parent


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


OLD = load("old2141", "search-note1998-signed-ferrers-mkas.py")
SCAN = load("scan2141", "scan-note2043-signed-catalan-energy.py")
PHASE = load("phase2141", "explore-note2052-growing-catalan-families.py")


def shifted_integral(poly, shift):
    expr = poly.as_expr()
    answer = Fraction(0)
    for (degree,), coefficient in poly.terms():
        answer += Fraction(int(coefficient), degree + shift + 1)
    return answer


def packet(n, phase_kind, gauge_weight, gauge_enabled=True, orientation=1):
    g = max(1, n // 4)
    h = 0
    # t^(C-1) T_|r-g|(1/t) must remain a polynomial for every row.
    cap_c = max(g, n - 1 - g) + 1
    nodes = tuple(range(n))
    left_weight = (0, 1)
    right_weight = (1, 1)
    pa, pb, da, db = OLD.endpoint_blocks(n, g, h, cap_c, nodes)
    _, d_rows = OLD.CAUCHY.catalan_rows(n, g, h, cap_c)
    mask = PHASE.phase_mask(phase_kind, n, len(nodes))

    c0 = [[0] * n for _ in range(n)]
    c1 = [[0] * n for _ in range(n)]
    denominator_product = 1
    for k in range(n):
        left = [OLD.beta(m, k, *left_weight) for m in nodes]
        right = [OLD.beta(m, k, *right_weight) for m in nodes]
        gauge_beta = [OLD.beta(m, k, *gauge_weight) for m in nodes]
        gauge = [[Fraction(0) for _ in nodes] for _ in range(n)]
        for r in range(n):
            if d_rows[r].is_zero:
                continue
            for j, m in enumerate(nodes):
                gauge[r][j] = shifted_integral(d_rows[r], m) * gauge_beta[j]

        delta = 1
        for value in left + right:
            delta = lcm(delta, value.denominator)
        for row in gauge:
            for value in row:
                delta = lcm(delta, value.denominator)
        denominator_product *= delta

        for r in range(n):
            for j in range(len(nodes)):
                lv = left[j].numerator * (delta // left[j].denominator)
                rv = right[j].numerator * (delta // right[j].denominator)
                gv = gauge[r][j].numerator * (delta // gauge[r][j].denominator)
                # The original two full mixed channels use a common sign.
                c1[r][k] += pa[r][j] * lv + da[r][j] * rv
                c0[r][k] -= pb[r][j] * lv + db[r][j] * rv
                # The new zero-period gauge changes only the rational part.
                if gauge_enabled:
                    c0[r][k] += orientation * mask[r][j] * gv

    coefficients, content = SCAN.primitive(c0, c1)
    if len(coefficients) < 2:
        return None
    value = mp.polyval(tuple(reversed(coefficients)), mp.e + mp.pi)
    return {
        "n": n,
        "phase": phase_kind,
        "phase_name": PHASE.PHASE_NAMES[phase_kind],
        "gauge_weight": gauge_weight,
        "coefficients": coefficients,
        "content": content,
        "denominator_product": denominator_product,
        "energy": float(mp.log(abs(value)) / (n * n)),
    }


def main():
    mp.mp.dps = 100
    for n in range(3, 9):
        records = []
        for gauge_weight in ((0, 1), (1, 1)):
            for phase_kind in range(len(PHASE.PHASE_NAMES)):
                for orientation in (-1, 1):
                    record = packet(n, phase_kind, gauge_weight,
                                    orientation=orientation)
                    if record is not None:
                        record["orientation"] = orientation
                        records.append(record)
        best = min(records, key=lambda item: item["energy"])
        baseline = packet(n, 0, (0, 1), gauge_enabled=False)
        print(
            n,
            f'base={baseline["energy"]:.15f}',
            best["phase_name"],
            best["gauge_weight"],
            best["orientation"],
            f'{best["energy"]:.15f}',
            best["content"],
            best["coefficients"],
        )


if __name__ == "__main__":
    main()
