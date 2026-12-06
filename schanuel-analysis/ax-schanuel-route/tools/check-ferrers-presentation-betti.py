#!/usr/bin/env python3
"""Exact Betti/rank audit of the Ferrers presentation in Notes 1013--1014.

The edge e(c,H) has support on (c+1,H), (c,H), (c,H-1).  Its coefficient
at the first vertex is a nonzero power of P.  Ordering edges by decreasing
c therefore gives a distinct pivot for every edge.  The calculations below
check the resulting full-column-rank minors over Q and over finite fields.
"""

from fractions import Fraction


def mu(c: int, h: int) -> int:
    return min(h, max(h - c - 1, (h + c) // 2))


def r(c: int, h: int) -> int:
    return mu(c, h) + 1


def vertices(L: int, Hmax: int):
    return [(c, h) for c in range(L) for h in range(Hmax + 1)]


def edges(L: int, Hmax: int):
    return [(c, h) for c in range(L - 1) for h in range(1, Hmax + 1)]


def scalar_matrix(L: int, Hmax: int, P, Pprime, z):
    """Specialize each normal-form Weyl coefficient to exact scalars."""
    vs = vertices(L, Hmax)
    es = edges(L, Hmax)
    vi = {v: i for i, v in enumerate(vs)}
    a = [[P * 0 for _ in es] for _ in vs]
    pivot_product = P * 0 + 1
    for j, (c, h) in enumerate(es):
        rn, rl, rd = r(c + 1, h), r(c, h), r(c, h - 1)
        R = max(rn, rl, rd + 1)
        an = P ** (R - rn)
        al = -(P ** (R - rl))
        ad = -(z * P ** (R - rd) + R * Pprime * P ** (R - 1 - rd))
        a[vi[(c + 1, h)]][j] = an
        a[vi[(c, h)]][j] = al
        a[vi[(c, h - 1)]][j] = ad
        pivot_product *= an
    return a, pivot_product


def rank_q(a):
    a = [[Fraction(x) for x in row] for row in a]
    m, n = len(a), len(a[0]) if a else 0
    row = 0
    for col in range(n):
        pivot = next((i for i in range(row, m) if a[i][col]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        inv = 1 / a[row][col]
        a[row] = [x * inv for x in a[row]]
        for i in range(m):
            if i != row and a[i][col]:
                q = a[i][col]
                a[i] = [x - q * y for x, y in zip(a[i], a[row])]
        row += 1
    return row


def rank_fp(a, p: int):
    a = [[int(x) % p for x in row] for row in a]
    m, n = len(a), len(a[0]) if a else 0
    row = 0
    for col in range(n):
        pivot = next((i for i in range(row, m) if a[i][col]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        inv = pow(a[row][col], p - 2, p)
        a[row] = [(x * inv) % p for x in a[row]]
        for i in range(m):
            if i != row and a[i][col]:
                q = a[i][col]
                a[i] = [(x - q * y) % p for x, y in zip(a[i], a[row])]
        row += 1
    return row


def corners(L: int, Hmax: int):
    return [
        (c, 3 * c + 1, 2 * c - 1, r(c, 3 * c + 1))
        for c in range(1, L)
        if 3 * c + 1 <= Hmax
    ]


def main():
    rational = []
    for L in range(2, 7):
        Hmax = 4 * L
        a, piv = scalar_matrix(L, Hmax, Fraction(2), Fraction(3), Fraction(5))
        E = len(edges(L, Hmax))
        rq = rank_q(a)
        assert piv and rq == E
        rational.append((L, len(a), E, rq, len(a) - rq))

    finite = []
    for prime in (1000003, 1000033):
        for L in (7, 10, 15, 20):
            Hmax = 4 * L
            a, piv = scalar_matrix(L, Hmax, 2, 3, 5)
            E = len(edges(L, Hmax))
            rf = rank_fp(a, prime)
            assert piv % prime and rf == E
            finite.append((prime, L, len(a), E, rf, len(a) - rf))

    # The surviving fraction-field rank is the left/bottom boundary count:
    # L vertices at H=0 and Hmax vertices on c=0, hence L+Hmax.
    for L, V, E, rank, cokernel in rational:
        assert V - E == L + 4 * L == cokernel

    print({"Q": rational})
    print({"Fp": finite})
    print({"corners_L8": corners(8, 32)})
    print("PASS: beta_2=0 for the stated edge map; all edge columns have distinct Weyl pivots")


if __name__ == "__main__":
    main()
