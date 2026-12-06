#!/usr/bin/env python3
"""Exact finite checks for Note 2043's signed Catalan phase masks."""

import argparse
import importlib.util
from fractions import Fraction
from math import factorial, lcm
from pathlib import Path

import mpmath as mp


HERE = Path(__file__).resolve().parent


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


SCAN = load("scan2043", "scan-note2043-signed-catalan-energy.py")
OLD = load("search2002", "search-note1998-signed-ferrers-mkas.py")


def masked_data(n, g, h, cap_c, nodes, left, right):
    nodes = tuple(nodes)
    pa, pb, da, db = OLD.endpoint_blocks(n, g, h, cap_c, nodes)
    base0 = [[[0, 0] for _ in range(n)] for _ in range(n)]
    base1 = [[[0, 0] for _ in range(n)] for _ in range(n)]
    for k in range(n):
        lv = [OLD.beta(m, k, *left) for m in nodes]
        rv = [OLD.beta(m, k, *right) for m in nodes]
        delta = 1
        for value in lv + rv:
            delta = lcm(delta, value.denominator)
        for r in range(n):
            p0 = p1 = 0
            for j in range(len(nodes)):
                li = lv[j].numerator * (delta // lv[j].denominator)
                p1 += pa[r][j] * li
                p0 -= pb[r][j] * li
            base0[r][k][0], base1[r][k][0] = p0, p1
            # Per-feature D contributions are stored separately below.
    d0 = [[[[0] * len(nodes) for _ in range(n)] for _ in range(n)]][0]
    d1 = [[[[0] * len(nodes) for _ in range(n)] for _ in range(n)]][0]
    for k in range(n):
        rv = [OLD.beta(m, k, *right) for m in nodes]
        lv = [OLD.beta(m, k, *left) for m in nodes]
        delta = 1
        for value in lv + rv:
            delta = lcm(delta, value.denominator)
        for r in range(n):
            for j in range(len(nodes)):
                ri = rv[j].numerator * (delta // rv[j].denominator)
                d1[r][k][j] = da[r][j] * ri
                d0[r][k][j] = -db[r][j] * ri
    return base0, base1, d0, d1


def enumerate_masks(n, g, h, cap_c, nodes, left, right):
    nodes = tuple(nodes)
    b0, b1, d0, d1 = masked_data(n, g, h, cap_c, nodes, left, right)
    count = nondegenerate = uncertified = 0
    best_energy, best = mp.inf, None
    for bits in range(1 << (n * len(nodes))):
        count += 1
        c0 = [[b0[r][k][0] for k in range(n)] for r in range(n)]
        c1 = [[b1[r][k][0] for k in range(n)] for r in range(n)]
        for r in range(n):
            for j in range(len(nodes)):
                sign = 1 if (bits >> (r * len(nodes) + j)) & 1 else -1
                for k in range(n):
                    c0[r][k] += sign * d0[r][k][j]
                    c1[r][k] += sign * d1[r][k][j]
        coefficients, content = SCAN.primitive(c0, c1)
        if len(coefficients) < 2 or sum(c != 0 for c in coefficients) < 2:
            continue
        nondegenerate += 1
        if not SCAN.certified_abs_gt_one(coefficients):
            uncertified += 1
        value = mp.polyval(tuple(reversed(coefficients)), mp.e + mp.pi)
        energy = mp.log(abs(value)) / (n * n)
        if energy < best_energy:
            best_energy = energy
            best = coefficients, content, bits
    return count, nondegenerate, uncertified, float(best_energy), best


def check_exhaustive():
    n3 = enumerate_masks(3, 1, 0, 3, (1, 2, 3), (1, 2), (0, 2))
    assert n3[:3] == (512, 448, 0)
    assert abs(n3[3] - 0.16648663296209615) < 1e-14
    assert n3[4][0] == (840, -356, 1, 6) and n3[4][1] == 12

    n4 = enumerate_masks(4, 1, 0, 3, (0, 1, 2, 3), (0, 0), (0, 1))
    assert n4[:3] == (65536, 61440, 0)
    assert abs(n4[3] - 0.5043647601671664) < 1e-14
    assert n4[4][0] == (840, -100359, 90205, -25834, 2277)
    assert n4[4][1] == 288
    return n3, n4


def check_records():
    mask4 = ((-1, -1, -1, -1), (-1, -1, -1, -1),
             (-1, 1, -1, -1), (1, -1, 1, -1))
    r4 = SCAN.packet(4, 1, 0, 3, 4, (0, 0), (0, 1), mask4)
    assert r4["coefficients"] == (840, -100359, 90205, -25834, 2277)
    assert r4["content"] == 288 and r4["certified_abs_gt_one"]

    mask5 = ((-1, 1, 1, 1, -1), (1, -1, 1, 1, -1),
             (-1, -1, -1, -1, 1), (-1, -1, -1, 1, -1),
             (-1, -1, 1, -1, -1))
    r5 = SCAN.packet(5, 2, 0, 3, 5, (2, 1), (2, 2), mask5)
    assert r5["coefficients"] == (-34514721216, 63147947688, -44573621460,
                                   15171938521, -2480717031, 154459494)
    assert r5["content"] == 16 and r5["certified_abs_gt_one"]
    assert abs(r5["energy"] - 0.5838652492998158) < 1e-14

    # A proportional-redundancy record from the new 46,656-tuple grid.
    r = SCAN.packet(5, 2, 0, 3, 6, (0, 1), (1, 1), "feature-mod4")
    assert r["coefficients"] == (1589184, 3949956, -9557394, 6392415,
                                  -1755098, 173326)
    assert r["content"] == 101376 and r["certified_abs_gt_one"]
    assert abs(r["energy"] - 0.7409833648451938) < 1e-14


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--skip-exhaustive", action="store_true")
    args = parser.parse_args()
    mp.mp.dps = 100
    check_records()
    if not args.skip_exhaustive:
        n3, n4 = check_exhaustive()
        print("exhaustive masks:", n3[:4], n4[:4])
    print("Note 2043 signed Catalan phase-mask audit: PASS")


if __name__ == "__main__":
    main()
