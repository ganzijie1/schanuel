#!/usr/bin/env python3
"""Exact rank test for two relabeled +2 arms with finite wall corrections."""

from __future__ import annotations

import sympy as sp

t, z = sp.symbols("t z")


def H(v, kmax, dmax):
    x = t*z**2
    base = sp.series((sp.exp(x)-1)/x, x, 0, kmax+1).removeO()
    return sp.series(base**v, t, 0, kmax+1).removeO().expand()


def phi(a, r, v, kmax, dmax):
    expr = z**(a+r)*(2+t)**r*(1+t)**(-a)*H(v, kmax, dmax)
    return sp.series(expr, t, 0, kmax+1).removeO().expand()


def vector(expr, kmax, dmax):
    poly = sp.Poly(sp.series(expr, t, 0, kmax+1).removeO().expand(), t, z)
    return [poly.coeff_monomial(t**k*z**d)
            for k in range(kmax+1) for d in range(dmax+1)]


def audit(s, v, kmax=6, dmax=10, wall_degree=4):
    q = s-v
    n = 2*q+1
    arms = [(n-r, r) for r in range(1, q+1)] + [
        (n-r-1, r) for r in range(1, q+1)]
    targets = [vector(phi(a, r, v, kmax, dmax), kmax, dmax)
               for a, r in arms]
    # Lower arms under the two natural +2 relabelings, then H_1 lift.
    lifts = []
    for a, r in arms:
        candidates = [(a+2, r), (a+1, r+1)]
        for aa, rr in candidates:
            lifts.append(vector(phi(aa, rr, v-1, kmax, dmax)*H(1, kmax, dmax),
                                kmax, dmax))
    # Finite wall corrections: t^j times the two current spines.
    walls = []
    for j in range(wall_degree+1):
        for a, r in ((0, 0), (1, 0)):
            walls.append(vector(t**j*phi(a, r, v, kmax, dmax), kmax, dmax))
    base = sp.Matrix.hstack(*[sp.Matrix(col) for col in lifts+walls])
    augmented = sp.Matrix.hstack(base, *[sp.Matrix(col) for col in targets])
    report = {"s": s, "v": v, "arms": arms,
              "lift_count": len(lifts), "wall_count": len(walls),
              "kmax": kmax, "dmax": dmax,
              "base_rank": base.rank(),
              "augmented_rank": augmented.rank(),
              "target_in_span": augmented.rank() == base.rank()}
    print(report, flush=True)
    return report


if __name__ == "__main__":
    audit(2, 1)
    audit(3, 1)
    audit(3, 2)
