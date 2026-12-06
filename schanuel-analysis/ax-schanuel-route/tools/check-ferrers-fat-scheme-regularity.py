#!/usr/bin/env python3
"""Exact/modular audit of the filtered quotient Q[K,S]/I_D.

I_D = intersection_s (S-s,Q_s(K)),
Q_s(K)=prod_{k=0}^s (K-k)^(D-s+1).

The rank over F_p of evaluation modulo all Q_s is the filtered Hilbert
function in every characteristic for which the computed minor stays nonzero.
We use two large primes; agreement is evidence, not an all-D proof.
"""

from math import floor
from math import comb

import sympy as sp
from sympy import ZZ
from sympy.polys.matrices import DomainMatrix


PRIMES = (1_000_000_007, 1_000_000_009)


def polymul(a, b, p):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] = (c[i + j] + x * y) % p
    return c


def fibre_data(D, p, max_power):
    out = []
    for s in range(D + 1):
        q = [1]
        for k in range(s + 1):
            factor = [(-k) % p, 1]
            for _ in range(D - s + 1):
                q = polymul(q, factor, p)
        r = len(q) - 1
        powers = []
        v = [1] + [0] * (r - 1)
        for _ in range(max_power + 1):
            powers.append(v)
            w = [0] + v
            leading = w.pop()
            for u in range(r):
                w[u] = (w[u] - leading * q[u]) % p
            v = w
        out.append((s, r, powers))
    return out


def insert_column(v, basis, p):
    # basis[pivot] is normalized and has zero entries before pivot.
    for pivot in sorted(basis):
        if v[pivot]:
            c = v[pivot]
            b = basis[pivot]
            v = [(x - c * y) % p for x, y in zip(v, b)]
    for pivot, x in enumerate(v):
        if x:
            inv = pow(x, p - 2, p)
            basis[pivot] = [(inv * z) % p for z in v]
            return True
    return False


def hilbert_layers(D, p):
    tau = floor((D + 2) ** 2 / 4)
    fibres = fibre_data(D, p, tau)
    length = sum(r for _, r, _ in fibres)
    basis = {}
    layers = []
    for total_degree in range(tau + 1):
        increment = 0
        for s_degree in range(total_degree + 1):
            k_degree = total_degree - s_degree
            col = []
            for s, r, powers in fibres:
                scalar = pow(s, s_degree, p)
                col.extend((scalar * a) % p for a in powers[k_degree])
            increment += insert_column(col, basis, p)
        layers.append(increment)
    return length, layers, len(basis)


def expected_top(D):
    # D=1 is the small exceptional case: layers [1,2,1].
    return 1 if D == 1 or D % 2 == 0 else 2


def staircase_lengths(D):
    """Row lengths of the conjectured graded initial staircase."""
    if D % 2:
        d = (D - 1) // 2
        tau = (d + 1) * (d + 2)
        return [tau - j * (j + 1) for j in range(d + 1) for _ in (0, 1)]
    d = D // 2
    tau = (d + 1) ** 2
    return [tau] + [tau - j * j for j in range(1, d + 1) for _ in (0, 1)]


def exact_terminal_ranks(D):
    """Ranks over Q (computed by exact integer-domain elimination)."""
    K = sp.symbols("K")
    tau = floor((D + 2) ** 2 / 4)
    fibres = []
    for s in range(D + 1):
        q = sp.Poly(
            sp.prod((K - k) ** (D - s + 1) for k in range(s + 1)),
            K,
            domain=ZZ,
        )
        r = q.degree()
        powers = []
        for i in range(tau + 1):
            rem = sp.rem(sp.Poly(K**i, K, domain=ZZ), q)
            powers.append([int(rem.nth(u)) for u in range(r)])
        fibres.append((s, r, powers))

    ranks = []
    for total_bound in (tau - 1, tau):
        cols = []
        for s_degree in range(total_bound + 1):
            for k_degree in range(total_bound - s_degree + 1):
                col = []
                for s, _, powers in fibres:
                    col.extend(s**s_degree * a for a in powers[k_degree])
                cols.append(col)
        nrows = sum(r for _, r, _ in fibres)
        rows = [[cols[c][u] for c in range(len(cols))] for u in range(nrows)]
        ranks.append(DomainMatrix.from_list(rows, ZZ).rank())
    return tuple(ranks)


def exact_ferrers_determinant(D):
    """Exact Ferrers block alternant and its closed product (absolute value)."""
    lam = staircase_lengths(D)
    rows = []
    for s in range(D + 1):
        m = D - s + 1
        for k in range(s + 1):
            for h in range(m):
                rows.append(
                    [
                        (comb(i, h) * k ** (i - h) * s**v if i >= h else 0)
                        for v, width in enumerate(lam)
                        for i in range(width)
                    ]
                )
    determinant = int(DomainMatrix.from_list(rows, ZZ).det())
    predicted = 1
    lengths = [(s + 1) * (D - s + 1) for s in range(D + 1)]
    for s in range(D + 1):
        m = D - s + 1
        for k in range(s + 1):
            for ell in range(k + 1, s + 1):
                predicted *= (ell - k) ** (m * m)
    for s in range(D + 1):
        for t in range(s + 1, D + 1):
            predicted *= (t - s) ** min(lengths[s], lengths[t])
    return determinant, predicted


def main():
    # The asserted formula starts at D=1.  For D=0 the quotient is Q and its
    # last nonzero filtered degree is 0, whereas floor((D+2)^2/4)=1.
    for D in range(1, 11):
        records = [hilbert_layers(D, p) for p in PRIMES]
        assert records[0] == records[1], (D, records)
        length, layers, rank = records[0]
        tau = floor((D + 2) ** 2 / 4)
        assert length == (D + 1) * (D + 2) * (D + 3) // 6
        assert rank == length, (D, rank, length)
        assert layers[-1] == expected_top(D), (D, layers)
        assert all(x > 0 for x in layers), (D, layers)
        lam = staircase_lengths(D)
        assert sum(lam) == length
        staircase_layers = [
            sum(1 for v, width in enumerate(lam) if v <= t < v + width)
            for t in range(tau + 1)
        ]
        assert layers == staircase_layers, (D, layers, staircase_layers)
        if D <= 8:
            exact = exact_terminal_ranks(D)
            assert exact == (length - expected_top(D), length), (D, exact)
        if D <= 6:
            determinant, predicted = exact_ferrers_determinant(D)
            assert abs(determinant) == predicted, (D, determinant, predicted)
        print(
            f"D={D:2d} length={length:4d} tau={tau:2d} "
            f"top={layers[-1]} layers={layers}"
        )
    # These identities are formula checks, independent of the finite rank audit.
    for D in range(1, 101):
        lam = staircase_lengths(D)
        tau = floor((D + 2) ** 2 / 4)
        length = (D + 1) * (D + 2) * (D + 3) // 6
        assert sum(lam) == length
        ends = [v + width - 1 for v, width in enumerate(lam)]
        assert max(ends) == tau
        assert ends.count(tau) == expected_top(D)
    print(
        "PASS (exact Q terminal ranks through D=8; exact determinant product "
        "through D=6; the script is an audit of the all-D block-alternant proof)"
    )


if __name__ == "__main__":
    main()
