#!/usr/bin/env python3
"""Symbolically check the universal R/Q factorization of both top chains."""

import sympy as sp


def audit(s: int):
    x, y = sp.symbols("x y")
    A = (sp.exp(y)-1)/y
    R = 2*(1+x)/(2+x)*A
    Q = 1-R
    checked = 0
    for d in (2*s, 2*s+1):
        for m in range(1, s+1):
            B = (2+x)**m*(1+x)**(-(d-m))
            columns = []
            for v in range(m+1):
                C = (2**v*(2+x)**(m-v)
                     *(1+x)**(-(d-m-v))*A**v)
                assert sp.simplify(C-B*R**v) == 0
                columns.append(C)
            for v in range(m):
                assert sp.simplify(columns[v]-columns[v+1]
                                   -B*R**v*Q) == 0
                checked += 1
    return {"s": s, "adjacent_identities": checked}


if __name__ == "__main__":
    for s in range(1, 11):
        print(audit(s))
    print("PASS: both cross-v chains are exact universal Q-power flags")
