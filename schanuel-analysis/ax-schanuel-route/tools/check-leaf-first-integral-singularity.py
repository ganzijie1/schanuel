#!/usr/bin/env python3
"""Exact checks for Note 1585's leaf-space singularity audit."""

import sympy as sp


def check_distribution_kernel():
    n = 4
    bs = sp.symbols("b0:%d" % n, nonzero=True)
    omega = sp.zeros(n, 2 * n)
    distribution = sp.zeros(2 * n, n)
    for j, b in enumerate(bs):
        omega[j, j] = -1
        omega[j, n + j] = 1 / b
        distribution[j, j] = 1
        distribution[n + j, j] = b
    assert omega.rank() == n
    assert distribution.rank() == n
    assert omega * distribution == sp.zeros(n, n)
    print("[ok] ker(d log I) is exactly the exponential distribution")


def check_curve_has_no_critical_point():
    t = sp.symbols("t")
    x1, y1 = t**2, t**2 + 1
    x2, y2 = (t - 1) ** 3, (t - 1) ** 3 + 1
    numerators = [sp.expand(sp.diff(y1, t) - y1 * sp.diff(x1, t)),
                  sp.expand(sp.diff(y2, t) - y2 * sp.diff(x2, t))]
    assert all(sp.expand(got - want) == 0 for got, want in zip(
        numerators, [-2 * t**3, -3 * (t - 1) ** 5]))
    assert sp.gcd(*numerators) == 1
    print("[ok] affine curve critical numerators are coprime:", numerators)


def check_reduced_normal_form_and_excess():
    # For s -> (s,0), the fibre ideal is (s), hence quotient length one.
    s = sp.symbols("s")
    gb = sp.groebner([s, 0], s, domain=sp.QQ)
    assert gb.polys == [sp.Poly(s, s, domain=sp.QQ)]
    assert gb.reduce(sp.Integer(1))[1] == 1

    # Koszul differential for (s,0): d1(a,b)=s*a and d2(c)=(0,s*c).
    # Thus ker(d1)={(0,b)} and H1=ker(d1)/im(d2)=Q[s]/(s), length one.
    h1_gb = sp.groebner([s], s, domain=sp.QQ)
    assert h1_gb.reduce(sp.Integer(1))[1] == 1
    assert h1_gb.reduce(s)[1] == 0
    print("[ok] local fibre quotient has length 1; redundant Koszul excess is 1")


def check_essential_boundary_tail():
    w = sp.symbols("w")
    # (w^-2+1) exp(-w^-2).  At truncation N its lowest exponent is
    # -2(N+1), proving that no fixed pole order bounds the Laurent tail.
    lows = []
    for N in range(1, 9):
        trunc = sp.expand((w**-2 + 1) *
                          sum((-1) ** k * w ** (-2 * k) / sp.factorial(k)
                              for k in range(N + 1)))
        low = min(term.as_powers_dict().get(w, 0)
                  for term in sp.Add.make_args(trunc))
        lows.append(int(low))
        assert low == -2 * (N + 1)
    assert lows[-1] < lows[0]
    print("[ok] boundary Laurent truncations have unbounded negative orders:", lows)


if __name__ == "__main__":
    check_distribution_kernel()
    check_curve_has_no_critical_point()
    check_reduced_normal_form_and_excess()
    check_essential_boundary_tail()
    print("All Note 1585 checks passed.")
