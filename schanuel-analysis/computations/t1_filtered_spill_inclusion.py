"""Exact small-grid audit of the filtered spill closure for T1.

The source filtration degree is delta=a-h (U degree minus X degree), and
the output filtration degree is delta=t-r.  The principal block preserves
delta.  This script tests whether every higher filtered block from a source
grade lands in the image of the principal block at the target grade.

This is discovery evidence only; a successful bounded scan is not a proof.
"""

from math import comb, factorial

import sympy as sp


def falling(h: int, r: int) -> int:
    return factorial(h) // factorial(h - r) if r <= h else 0


def data_change(A: int, B: int) -> sp.Matrix:
    c = B + 1
    return sp.Matrix([
        [
            sp.Integer(2) ** (j * m) * sp.Integer(comb(h, r)) * sp.Integer(j) ** (h-r)
            if r <= h else 0
            for h in range(A + 1) for m in range(c)
        ]
        for j in range(c) for r in range(A + 1)
    ])


def coefficient_matrices(A: int, B: int):
    c = B + 1
    n = (A + 1) * c
    V = data_change(A, B)
    Vinv = V.inv()
    Cpoly = sp.diag(*[m for h in range(A + 1) for m in range(c)])
    C = V * Cpoly * Vinv
    L = sp.zeros(n)
    for j in range(c):
        for r in range(1, A + 1):
            L[j * (A + 1) + r, j * (A + 1) + r - 1] = 1
    D = sp.diag(*[
        sp.Integer(2) ** (j * c)
        for j in range(c) for _r in range(A + 1)
    ])
    mats = []
    for channel in range(2):
        channel_mats = []
        for s in range(A + 1):
            if channel == 0:
                raw = L**s * C**s / factorial(s)
            else:
                raw = D * L**s * (C + c * sp.eye(n))**s * D.inv() / factorial(s)
            channel_mats.append(sp.simplify(Vinv * raw * V))
        mats.append(channel_mats)
    return mats


def block(A: int, B: int, q: int, mats, source_delta: int, output_delta: int):
    c = B + 1
    source = [
        (ch, a, h, m)
        for ch in range(2) for a in range(q + 1) for h in range(A + 1)
        for m in range(c) if a - h == source_delta
    ]
    output = [
        (t, r, j)
        for t in range(A + q + 1) for r in range(A + 1) for j in range(c)
        if t - r == output_delta
    ]
    M = sp.zeros(len(output), len(source))
    for col, (ch, a, h, m) in enumerate(source):
        for row, (t, r, j) in enumerate(output):
            s = t - a
            if 0 <= s <= A:
                M[row, col] = mats[ch][s][r*c+j, h*c+m]
    return M, source, output


def audit(A: int, B: int):
    q = A // 2
    mats = coefficient_matrices(A, B)
    deltas = range(-A, q + 1)
    failures = []
    for source_delta in deltas:
        for output_delta in range(source_delta + 1, q + A + 1):
            spill, source, output = block(
                A, B, q, mats, source_delta, output_delta
            )
            if not source or not output or spill.rank() == 0:
                continue
            principal, _, principal_output = block(
                A, B, q, mats, output_delta, output_delta
            )
            assert output == principal_output
            if principal.row_join(spill).rank() != principal.rank():
                failures.append({
                    "from": source_delta,
                    "to": output_delta,
                    "principal_rank": principal.rank(),
                    "spill_rank": spill.rank(),
                    "joined_rank": principal.row_join(spill).rank(),
                    "output_dim": len(output),
                })
    result = {"A": A, "B": B, "q": q, "failures": failures}
    print(result, flush=True)
    return result


if __name__ == "__main__":
    for A in range(1, 5):
        for B in range(0, 4):
            audit(A, B)
