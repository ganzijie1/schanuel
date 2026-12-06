#!/usr/bin/env python3
"""Exact check of the mixed Hermite-excess block formula.

This checks the symbolic identity behind Note 1161.  It is deliberately a
local operator check; it does not assert the unresolved wall-injection bound.
"""

from __future__ import annotations

import argparse
import sympy as sp


t, w, z = sp.symbols("t w z")


def stirling2(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    return sum((-1) ** (k-j) * sp.binomial(k, j) * j**n
               for j in range(k + 1)) // sp.factorial(k)


def check(s: int) -> int:
    checked = 0
    for v in range(s + 1):
        q = s - v
        n = 2 * q + 1
        for a in range(n + 1):
            for r in range(q + 1):
                # Only honest chart kinds are needed; the identity itself is
                # valid for every displayed (a,r,v) with a+r<=n.
                if a + r > n:
                    continue
                F = z**(a + r) * (2 + z)**r * (1 + z)**(n - a)
                for ell in range(v, v + s + 1):
                    c = sp.Rational(sp.factorial(v) * stirling2(ell, v),
                                    sp.factorial(ell))
                    if c == 0:
                        continue
                    lhs = c * w**a * (t*w)**r * (2 + t*w)**r
                    lhs *= t**ell * w**(2 * ell) * (1 + t*w)**(n - a)
                    rhs = c * t**(-a - ell) * (t*w)**(2 * ell)
                    rhs *= F.subs(z, t*w)
                    assert sp.simplify(lhs - rhs) == 0, (s, a, r, v, ell)

                    # Every monomial has q-degree minus w-degree equal to
                    # -a-ell; a source factor t^u shifts this to u-a-ell.
                    expanded = sp.Poly(sp.expand(lhs), t, w)
                    slopes = {mon[0] - mon[1] for mon, coeff in expanded.terms()
                              if coeff != 0}
                    assert slopes == {-a - ell}, (s, a, r, v, ell, slopes)
                    checked += 1
    return checked


def main(max_s: int) -> None:
    total = 0
    for s in range(1, max_s + 1):
        count = check(s)
        total += count
        print(f"s={s} exact_excess_terms={count}")
    print(f"PASS over Q: mixed Hermite excess decomposition ({total} terms)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-s", type=int, default=4)
    args = parser.parse_args()
    main(args.max_s)
