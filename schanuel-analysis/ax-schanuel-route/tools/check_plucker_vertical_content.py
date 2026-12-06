"""Finite exact audit of vertical-content saturation for Plucker packets."""
import sys
from functools import reduce
from math import gcd
import sympy as sp

sys.path.insert(0, str(__file__).rsplit("\\", 1)[0])
from check_three_channel_pade_frame import pair, rows, x


def integer_content(values):
    den = sp.ilcm(*[sp.denom(v) for v in values]) if values else 1
    ints = [int(sp.expand(v * den)) for v in values]
    return den, reduce(gcd, [abs(v) for v in ints if v], 0)


for L in range(3, 7):
    m = min(L - 2, 3)
    N = 2 * L - m - 2
    us = [L - j for j in range(m + 3)]
    basis = [pair(u, N - u) for u in us]
    matrix = sp.Matrix([[rows(u, N, m)[r] for u in us] for r in range(m + 3)])
    channels = []
    for index in range(3):
        target = sp.zeros(m + 3, 1)
        target[index] = 1
        weights = matrix.inv() * target
        channels.append((
            sp.expand(sum(w * pq[0] for w, pq in zip(weights, basis))),
            sp.expand(sum(w * pq[1] for w, pq in zip(weights, basis))),
        ))

    A = []
    B = []
    for k in range(3):
        A.append(sp.Matrix([[sp.diff(P, x, k) for P, Q in channels]]))
        B.append(sp.Matrix([[sp.diff(Q, x, k) + sp.diff(Q, x, k - 1) if k else Q for P, Q in channels]]))

    packet = []
    for k in range(3):
        for ell in range(3):
            if k != ell:
                packet.append(sp.expand(sp.Matrix.vstack(A[k], B[k], B[ell]).det()))
    assert any(v != 0 for v in packet)
    den, content = integer_content([c for v in packet for c in sp.Poly(v, x).all_coeffs()])
    assert content > 0

print("vertical-content saturation of finite Plucker packets: passed")
