#!/usr/bin/env python3
"""Finite audit of Note 1065's pointed Ferrers assignment bound."""

from math import comb

import sympy as sp


def selected_chart(q):
    """The decreasing-a saturated chart in one block n=2q+1."""
    n = 2*q + 1
    p = sp.symbols("p")
    kinds = [(a, r) for a in range(n + 1) for r in range(a + 1)
             if a + r <= n]
    polys = [sp.Poly(sp.expand((p - 1)**(a + r)*(p + 1)**r*p**(n-a)), p)
             for a, r in kinds]
    degree = max(poly.degree() for poly in polys)
    matrix = sp.Matrix(degree + 1, len(kinds), lambda i, j:
                       polys[j].coeff_monomial(p**i))
    chosen = []
    rank = 0
    for j in sorted(range(len(kinds)),
                    key=lambda j: (-kinds[j][0], kinds[j][1])):
        new_rank = matrix[:, chosen + [j]].rank()
        if new_rank > rank:
            chosen.append(j)
            rank = new_rank
    assert rank == 2*n
    return [kinds[j] for j in chosen]


def taylor_coefficient(a, r, k):
    """[x^k] x^(a+r)(2+x)^r(1+x)^(-a), exactly."""
    z = k - a - r
    if z < 0:
        return 0
    if a == 0:
        return comb(r, z)*2**(r-z) if z <= r else 0
    return sum(comb(r, h)*2**(r-h)*(-1)**(z-h)
               * comb(a+z-h-1, z-h)
               for h in range(min(r, z) + 1))


def inverse_support_audit(q):
    n = 2*q + 1
    chart = selected_chart(q)
    jets = sp.Matrix(2*n, 2*n, lambda k, c:
                     taylor_coefficient(*chart[c], k))
    inverse = jets.inv()
    for c, (a, _r) in enumerate(chart):
        support = [k for k in range(2*n) if inverse[c, k] != 0]
        assert support
        assert all(k//2 <= a+q for k in support), (q, chart[c], support)
        if a < q:
            assert chart[c] == (a, 0)
            assert max(support) <= a, (q, chart[c], support)


def majorization_audit(n):
    baseline = 2*comb(n, 2)
    for x in range(-n, n + 1):
        even, odd = n+x, n-x
        if even >= 0 and odd >= 0:
            assert comb(even, 2)+comb(odd, 2) == baseline+x*x
    # One-column-deleted block, parameterized by even=n-1+x.
    for x in range(-n+1, n+1):
        even, odd = n-1+x, n-x
        if even >= 0 and odd >= 0:
            pointed = comb(even, 2)+comb(odd, 2)
            assert pointed == (n-1)**2+x*(x-1)


def final_ledger_audit(s):
    n_total = (s+1)**2
    m = n_total+s
    for v in range(s+1):
        q = s-v
        for i in range(n_total):
            for epsilon in (0, 1):
                # Equation (16), after the column weight cancels.
                assert i+epsilon+q <= m


def equality_audit(s):
    """Audit the explicit sharp cofactor for s>=1."""
    q = s
    n = 2*q+1
    chart = selected_chart(q)
    assert (q, q) in chart and (q+1, q) in chart
    jets = sp.Matrix(2*n, 2*n, lambda k, c:
                     taylor_coefficient(*chart[c], k))
    sharp = sp.factor(jets.inv()[chart.index((q, q)), 2*n-1])
    assert sharp == -3*q

    # Pointed odd Hermite board: delete (v,j)=(0,2s) and its last row.
    multiplicities = [2*s] + [2*(s-v)+1 for v in range(1, s+1)]
    size = sum(multiplicities)
    columns = [(v, j) for v, count in enumerate(multiplicities)
               for j in range(count)]
    exponential = sp.Matrix(size, size, lambda i, c:
        (sp.Rational(columns[c][0]**(i-columns[c][1]),
                     sp.factorial(i-columns[c][1]))
         if i >= columns[c][1] else 0))
    assert exponential.det() != 0


if __name__ == "__main__":
    for q in range(7):
        inverse_support_audit(q)
        majorization_audit(2*q+1)
    for s in range(10):
        final_ledger_audit(s)
    for s in range(1, 5):
        equality_audit(s)
    print("PASS: PHF(s) assignment bound and sharp cofactor audited")
