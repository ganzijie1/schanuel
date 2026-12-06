"""Exact determinant audit for a channel-separated Farey chain model."""
from math import gcd
from fractions import Fraction
import sympy as sp


def farey_cusp(h, eps=Fraction(1, 2)):
    out = []
    for n in range(1, h + 1):
        for m in range(1, n + 1):
            if gcd(m, n) == 1 and Fraction(m, n) < eps:
                out.append((m, n))
    return sorted(out, key=lambda z: Fraction(*z))


def edge_block(left, right):
    m, n = left
    mp, np = right
    assert mp * n - m * np == 1
    r2 = 2 ** (m * np)
    r3 = 2 * 3 ** (mp * n)
    # The two channels are kept as separate diagonal maps.
    return sp.diag(r2, r3), r2 * r3


def main():
    chain = farey_cusp(9)
    blocks = []
    expected = 1
    for left, right in zip(chain, chain[1:]):
        block, det = edge_block(left, right)
        blocks.append(block)
        expected *= det
    if blocks:
        total = sp.diag(*blocks)
        assert int(total.det()) == expected
        assert total.det() == sp.prod(b.det() for b in blocks)
    print(f"two-channel Farey chain: {len(blocks)} edge blocks, determinant product verified")


if __name__ == "__main__":
    main()
