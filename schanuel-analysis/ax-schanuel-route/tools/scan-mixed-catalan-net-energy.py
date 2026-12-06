#!/usr/bin/env python3
"""Scan the proved Note 1999 net-energy threshold numerically.

This is a reconnaissance tool, not a proof: endpoint and beta data are exact,
while only the final determinant at s=e+pi is evaluated numerically.
"""

from math import lcm
import importlib.util
from pathlib import Path

import mpmath as mp


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "catalan_explorer", HERE / "explore-cauchy-lift-catalan-rows.py"
)
CAT = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(CAT)


def score(n, beta_b, beta_q, g, h):
    length = n + beta_b + beta_q
    c_parameter = length + g
    p_rows, d_rows = CAT.catalan_rows(n, g, h, c_parameter)
    pa, pb = CAT.endpoint_matrices(p_rows, length)
    da, db = CAT.endpoint_matrices(d_rows, length)
    v = CAT.beta_matrix(n, length, beta_b, beta_q)
    w = CAT.beta_matrix(n, length, beta_b + 1, beta_q)

    sval = mp.e + mp.pi
    matrix = mp.matrix(n)
    for r in range(n):
        for k in range(n):
            value = mp.mpf("0")
            for m in range(length):
                p_lam = sval * int(pa[r, m]) - int(pb[r, m])
                d_lam = sval * int(da[r, m]) - int(db[r, m])
                value += p_lam * (mp.mpf(int(v[m, k].p)) / int(v[m, k].q))
                value += d_lam * (mp.mpf(int(w[m, k].p)) / int(w[m, k].q))
            matrix[r, k] = value

    deltas = []
    for k in range(n):
        delta = 1
        for m in range(length):
            delta = lcm(delta, int(v[m, k].q), int(w[m, k].q))
        deltas.append(delta)

    logdet = mp.log(abs(mp.det(matrix)))
    logden = mp.fsum(mp.log(delta) for delta in deltas)
    forced = g * g * mp.log(2)
    net = logdet + logden - forced
    return float(net / (n * n)), float(logdet / (n * n)), float(logden / (n * n))


def main():
    mp.mp.dps = 120
    cases = []
    for n in range(4, 8):
        cases.append((n, 1, 1, min((n - 1) // 2, 4), 1))
    cases += [
        (7, b, q, g, h)
        for b, q, g, h in [
            (0, 1, 3, 1), (2, 1, 3, 1), (1, 0, 3, 1),
            (1, 2, 3, 1), (1, 1, 2, 1), (1, 1, 3, 0),
        ]
    ]
    rows = []
    for n, beta_b, beta_q, g, h in cases:
        try:
            net, real, den = score(n, beta_b, beta_q, g, h)
        except (ValueError, ZeroDivisionError):
            continue
        rows.append((net, n, beta_b, beta_q, g, h, real, den))
    rows.sort()
    print("net/n^2  n b q g h  log|det|/n^2 logD/n^2")
    for row in rows[:30]:
        print("% .8f %2d %d %d %d %d % .8f % .8f" % row)


if __name__ == "__main__":
    main()
