#!/usr/bin/env python3
"""Exact symbolic check for Note 990's all-even-rank no-go matrix."""

import argparse
import sympy as sp


def model(k: int):
    t = sp.symbols("t")
    diag_a = [t] + [sp.Integer(1)] * (k - 1)
    diag_b = [sp.Integer(1)] + [sp.Integer(0)] * (k - 1)
    diag_c = [sp.Integer(-1)] + [sp.Integer(0)] * (k - 1)
    diag_e = [sp.Integer(0)] + [sp.Integer(1)] * (k - 1)
    a = sp.diag(*diag_a)
    b = sp.diag(*diag_b)
    c = sp.diag(*diag_c)
    e = sp.diag(*diag_e)
    matrix = a.row_join(b).col_join(c.row_join(e))
    return t, a, matrix


def check(k: int):
    t, block, matrix = model(k)
    det_full = sp.factor(matrix.det())
    det_block = sp.factor(block.det())
    balanced = sp.factor(det_block**2 / det_full)
    rank_at_zero = matrix.subs(t, 0).rank()
    assert det_full == 1
    assert det_block == t
    assert balanced == t**2
    assert rank_at_zero == 2 * k
    return {
        "r": 2 * k,
        "det_full": det_full,
        "det_middle_block": det_block,
        "balanced_section": balanced,
        "rank_at_t=0": rank_at_zero,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-k", type=int, default=8)
    args = parser.parse_args()
    for k in range(1, args.max_k + 1):
        print(check(k))


if __name__ == "__main__":
    main()
