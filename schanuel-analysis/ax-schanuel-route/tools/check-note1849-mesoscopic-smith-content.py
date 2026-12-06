#!/usr/bin/env python3
"""Exact checks for Note 1849."""

import importlib.util
import math
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parent


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, ROOT / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


kernel = load("factorial_kernel", "check-factorial-popov-kernel-transfer.py")
scale = load("pluecker_scale", "check-note1846-prefix-pluecker-scale.py")


def endpoint(D, T):
    return kernel.normalized_matrix(kernel.endpoint_matrix(D, T), D)


def smith_delta(C):
    S = C.snf()
    delta = 1
    for k in range(C.nrows()):
        delta *= abs(int(S[k, k]))
    return delta


def rank_mod_2_scaled(C, D):
    """Rank over F_2 after column (i,j) is divided by 2^i."""
    rows = []
    for n in range(C.nrows()):
        bits = 0
        for i in range(D):
            for j in range(D):
                z = int(C[n, i*D+j])
                assert z % (2**i) == 0
                bits |= ((z // (2**i)) & 1) << (i*D+j)
        rows.append(bits)

    rank = 0
    for col in range(D*D):
        pivot = next((r for r in range(rank, len(rows))
                      if (rows[r] >> col) & 1), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for r in range(len(rows)):
            if r != rank and ((rows[r] >> col) & 1):
                rows[r] ^= rows[rank]
        rank += 1
    return rank


def weight_min(D, T):
    q, r = divmod(T, D)
    return D*q*(q-1)//2 + r*q


def v2(n):
    e = 0
    while n and n % 2 == 0:
        n //= 2
        e += 1
    return e


def main():
    expected = {
        4: (8, 4),
        5: (11, 7),
        6: (14, 12),
        7: (18, 24),
        8: (22, 44),
        9: (27, 61),
        10: (31, 82),
        11: (36, 120),
        12: (41, 174),
        13: (46, 216),
        14: (52, 302),
    }
    for D, (T, exponent) in expected.items():
        C = endpoint(D, T)
        # Exact visible column divisibility.
        for i in range(D):
            for j in range(D):
                for n in range(T):
                    assert int(C[n, i*D+j]) % (2**i) == 0
        delta = smith_delta(C)
        assert delta == 2**exponent
        assert exponent >= weight_min(D, T)

    assert rank_mod_2_scaled(endpoint(8, 22), 8) == 16

    near_square = {
        (4, 15): 2**41 * 3,
        (6, 35): 2**300 * 3**3,
        (7, 48): 2**608 * 3,
    }
    for (D, T), want in near_square.items():
        assert smith_delta(endpoint(D, T)) == want

    # Exchanged-minor exact factorizations.
    r24 = abs(int(scale.true_rectangle(2, 4).det()))
    r33 = abs(int(scale.true_rectangle(3, 3).det()))
    assert sp.factorint(r24) == {2: 4, 3: 1, 13: 1, 1487: 1}
    assert sp.factorint(r33) == {2: 15, 5: 1, 73: 1, 5807: 1}

    # The finite ratios in (4.3), with a safe rounding tolerance.
    targets = {
        (2, 8): (0.2858, 0.1374),
        (2, 12): (0.3357, 0.1351),
        (2, 15): (0.3679, 0.1358),
        (3, 8): (0.4556, 0.2191),
        (3, 12): (0.5268, 0.2120),
        (3, 15): (0.5712, 0.2109),
    }
    for (I, D), want in targets.items():
        z = abs(int(scale.true_rectangle(I, D).det()))
        T = I*D
        got = (math.log(z)/(T*T), math.log(z)/(T*T*math.log(D)))
        assert all(abs(a-b) < 6e-5 for a, b in zip(got, want))

    print("PASS: Note 1849 mesoscopic Smith content and exchanged-minor audit")


if __name__ == "__main__":
    main()
