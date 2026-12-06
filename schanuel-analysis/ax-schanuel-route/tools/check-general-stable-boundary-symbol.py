#!/usr/bin/env python3
"""Audit the finite rectangular symbol behind a stable clean boundary.

This is deliberately a pressure test, not an all-s proof.  It uses all
honest source types and only the canonical deficit window 0,...,R-1.
Reduction modulo a prime certifies the displayed characteristic-zero lower
bounds.  The matching all-s determinant is stated in Note 1069.
"""

from __future__ import annotations

from functools import lru_cache
from math import comb, factorial

from flint import nmod_mat
import sympy as sp


PRIME = 1_000_003


def saturated_chart(s: int, types):
    """Decreasing-a saturated chart, constructed block by block."""
    p = sp.symbols("p")
    D = 2*s+1
    chart = []
    for v in range(s+1):
        block = [kind for kind in types if kind[2] == v]
        n = D-2*v
        polynomials = [sp.Poly(sp.expand((p-1)**(a+r)*(p+1)**r
                                         * p**(n-a)), p)
                       for a, r, _ in block]
        degree = max(poly.degree() for poly in polynomials)
        matrix = sp.Matrix(degree+1, len(block), lambda i, j:
                           polynomials[j].coeff_monomial(p**i))
        chosen = []
        rank = 0
        for j in sorted(range(len(block)),
                        key=lambda k: (-block[k][0], block[k][1])):
            new_rank = matrix[:, chosen+[j]].rank()
            if new_rank > rank:
                chosen.append(j)
                rank = new_rank
        assert rank == 2*n
        chart.extend(block[j] for j in chosen)
    assert len(chart) == 2*(s+1)**2
    return tuple(chart)


@lru_cache(None)
def stirling2(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    return sum((-1) ** (k-j) * comb(k, j) * j**n
               for j in range(k+1)) // factorial(k)


@lru_cache(None)
def stirling1_signed(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    row = [0]*(n+1)
    row[0] = 1
    for m in range(n):
        nxt = [0]*(n+1)
        for j in range(m+1):
            nxt[j] -= m*row[j]
            nxt[j+1] += row[j]
        row = nxt
    return row[k]


@lru_cache(None)
def coefficient(kind, deficit: int, t_degree: int, prime: int) -> int:
    """[t^q w^d] of one normalized honest source, modulo prime."""
    a, r, v = kind
    answer = 0
    for alpha in range(r+1):
        for ell in range(v, t_degree+1):
            beta = t_degree-r-alpha-ell
            if beta < 0 or deficit != a+r+alpha+beta+2*ell:
                continue
            if a == 0 and beta:
                continue
            nb = (1 if beta == 0 else
                  (-1)**beta * comb(a+beta-1, beta))
            num = (comb(r, alpha) * 2**(r-alpha) * nb
                   * factorial(v) * stirling2(ell, v))
            answer += num * pow(factorial(ell), -1, prime)
    return answer % prime


@lru_cache(None)
def newton_coefficient(kind, deficit: int, q: int, prime: int) -> int:
    """[T^q w^d] after t=log(1+T)."""
    answer = 0
    for k in range(q+1):
        answer += (coefficient(kind, deficit, k, prime)
                   * factorial(k) * stirling1_signed(q, k)
                   * pow(factorial(q), -1, prime))
    return answer % prime


@lru_cache(None)
def source_stirling_multiplier(u: int, h: int, prime: int) -> int:
    """[t^h] ((exp(t)-1)/t)^u, modulo prime."""
    if u == 0:
        return int(h == 0)
    return (factorial(u) * stirling2(u+h, u)
            * pow(factorial(u+h), -1, prime)) % prime


def audit_page(s: int, prime: int = PRIME, chart_only: bool = False,
               raw_t: bool = False, stirling_levels: int | None = None):
    D = 2*s+1
    R = 2*(s+1)**2
    B = s*s+3*s+1
    F = s*(s+1)*(3*s*s+8*s+7)//3
    honest_types = tuple((a, r, v) for a in range(D+1) for r in range(a+1)
                         for v in range((D-a-r)//2+1))
    types = saturated_chart(s, honest_types) if chart_only else honest_types

    def row(q: int, d: int):
        values = [0]*(len(types)*B)
        for u in range(max(0, q-B+1), min(B-1, q)+1):
            k = q-u
            off = u*len(types)
            for j, kind in enumerate(types):
                if stirling_levels is not None:
                    c = sum(source_stirling_multiplier(u, h, prime)
                            * coefficient(kind, d, k-h, prime)
                            for h in range(min(stirling_levels, k)+1)) % prime
                else:
                    c = (coefficient(kind, d, k, prime) if raw_t else
                         newton_coefficient(kind, d, k, prime))
                if c:
                    values[off+j] = c
        return values

    layers = [[row(q, d) for q in range(B) for d in range(R)]]
    layers += [[row(q, d) for d in range(2, R)]
               for q in range(B, B+s)]
    layers += [[row(B+s, d) for d in range(2, D+1)]]
    rows = []
    ranks = []
    for layer in layers:
        rows.extend(layer)
        ranks.append(nmod_mat(rows, prime).rank())
    lower = B*R-F
    expected = [lower+j*(R-2) for j in range(s+1)]
    expected.append(lower+s*(R-2)+2*s)
    if not chart_only and not raw_t and stirling_levels is None:
        assert ranks == expected, (s, ranks, expected)
    return {
        "s": s, "source": "chart" if chart_only else "rectangular",
        "radial_coordinate": (f"stirling_levels_0_to_{stirling_levels}"
                              if stirling_levels is not None else
                              ("t" if raw_t else "T=exp(t)-1")),
        "types": len(types), "R": R, "B": B, "F": F,
        "ranks": ranks, "expected": expected,
    }


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[1, 2, 3, 4])
    parser.add_argument("--chart-only", action="store_true")
    parser.add_argument("--raw-t", action="store_true")
    parser.add_argument("--stirling-levels", type=int)
    args = parser.parse_args()
    for page in args.pages:
        print(audit_page(page, chart_only=args.chart_only,
                         raw_t=args.raw_t,
                         stirling_levels=args.stirling_levels), flush=True)
    if args.stirling_levels is not None:
        print("PASS: truncated Stirling-level chains reported")
    elif args.raw_t:
        print("PASS: raw-t associated-graded chains reported (no full-rank "
              "assertion is made)")
    elif args.chart_only:
        print("PASS: chart-only chains reported (they are not asserted to "
              "equal the honest rectangular boundary chains)")
    else:
        print("PASS: finite rectangular boundary symbol matches the predicted "
              "rank chain on every audited page")
