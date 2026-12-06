#!/usr/bin/env python3
"""Audit the weighted-delay ledger and the s=2 Hall obstruction (Note 1075)."""

from math import comb

import sympy as sp


def c_a(q: int, a: int) -> int:
    return min(a+1,
               1+int(q <= a <= 2*q)+int(q+1 <= a <= 2*q-1))


def delay_sum(s: int):
    N = (s+1)**2
    chart_a_sum = sum(5*q*q+3*q+1 for q in range(s+1))
    hermite_j_sum = sum((2*q+1)*(2*q) for q in range(s+1))
    value = N*N+hermite_j_sum-chart_a_sum
    expected = s*(s+1)*(3*s*s+8*s+7)//3
    assert value == expected
    return value


def outer_chart(s: int):
    """The decreasing-a greedy chart in the v=0 polynomial block."""
    p = sp.symbols("p")
    n = 2*s+1
    block = [(a, r) for a in range(n+1) for r in range(a+1)
             if a+r <= n]
    polys = [sp.Poly(sp.expand((p-1)**(a+r)*(p+1)**r*p**(n-a)), p)
             for a, r in block]
    degree = max(f.degree() for f in polys)
    matrix = sp.Matrix(degree+1, len(block), lambda i, j:
                       polys[j].coeff_monomial(p**i))
    chosen, rank = [], 0
    for j in sorted(range(len(block)), key=lambda k: (-block[k][0], block[k][1])):
        new_rank = matrix[:, chosen+[j]].rank()
        if new_rank > rank:
            chosen.append(j)
            rank = new_rank
    assert rank == 4*s+2
    return [block[j] for j in chosen]


def s2_high_delay_maximum():
    """Exact bit-mask assignment: at most six of ten v=0 modes have h>=2."""
    s = 2
    x = sp.symbols("x")
    chart = outer_chart(s)
    size = 4*s+2
    supports = []
    for a, r in chart:
        f = sp.series(x**(a+r)*(2+x)**r*(1+x)**(-a),
                      x, 0, size).removeO().expand()
        supports.append([(k, int(k-a >= s)) for k in range(size)
                         if f.coeff(x, k) != 0])
    # dp[mask] is the maximum number of high-delay assignments after the
    # first popcount(mask) chart columns.
    dp = {0: 0}
    for edges in supports:
        nxt = {}
        for mask, score in dp.items():
            for k, high in edges:
                if not (mask >> k) & 1:
                    new = mask | (1 << k)
                    nxt[new] = max(nxt.get(new, -1), score+high)
        dp = nxt
    result = dp[(1 << size)-1]
    assert result == 6
    return chart, result


if __name__ == "__main__":
    defects = {s: delay_sum(s) for s in range(1, 11)}
    chart, maximum = s2_high_delay_maximum()
    print({"delay_sums_equal_F_s": defects})
    print({"s": 2, "outer_chart": chart,
           "maximum_modes_with_delay_at_least_s": maximum,
           "required_by_naive_two-zero_model": 8})
    print("PASS: the delay total is exact, but the single-leading-matching "
          "model already fails Hall's condition at s=2")
